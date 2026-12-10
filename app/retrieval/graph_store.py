import re
import time
import hashlib
import logging
from datetime import datetime, timezone
from typing import Dict, Any, List, Optional, Tuple
import networkx as nx
from config import NEO4J_URI, NEO4J_USER, NEO4J_PASSWORD

logger = logging.getLogger(__name__)


# Known historical timeline milestones and anchors for official verification
HISTORICAL_ANCHORS = [
    {"entity": "Chandrayaan-3", "event": "Lunar Soft Landing", "date": "2023-08-23", "status": "COMPLETED"},
    {"entity": "Reserve Bank of India", "event": "2000 Note Withdrawal from Circulation", "date": "2023-05-19", "status": "COMPLETED"},
    {"entity": "Reserve Bank of India", "event": "500 Note Ban Rumor Clarification", "date": "2024-04-02", "status": "CONFIRMED_VALID"},
    {"entity": "Election Commission of India", "event": "Lok Sabha Elections 2024", "date": "2024-04-19", "status": "COMPLETED"},
    {"entity": "G20 India", "event": "New Delhi Summit", "date": "2023-09-09", "status": "COMPLETED"},
    {"entity": "Aadhaar UIDAI", "event": "Lifetime Validity Clarification", "date": "2024-01-25", "status": "CONFIRMED_LIFETIME"},
    {"entity": "PM Free Laptop Scheme", "event": "Government Free Device Scheme", "date": "2024-03-15", "status": "NEVER_EXISTED_FAKE"},
    {"entity": "Ministry of Home Affairs", "event": "National Lockdown Rumor", "date": "2024-02-10", "status": "NEVER_EXISTED_FAKE"},
    {"entity": "Ministry of Railways", "event": "Tatkal Agent-Only Restriction Rumor", "date": "2024-05-01", "status": "NEVER_EXISTED_FAKE"},
]


class TemporalGraphEngine:
    """Neo4j Chronological Knowledge Graph & Linearity Verifier:
    Cross-references named entities, event dates, and temporal sequence
    to flag anachronisms, future-predictive fabrications, and timeline contradictions.
    Uses embedded NetworkX directed multi-graph when Neo4j container is offline.
    """
    def __init__(self):
        self.driver = None
        self.using_neo4j = False
        self.nx_graph = nx.DiGraph()
        self.canonical_event_index: Dict[str, Dict[str, Any]] = {}
        self._connect_neo4j()
        self._seed_temporal_graph()

    @staticmethod
    def compute_canonical_event_hash(title: str, text: str) -> str:
        """Canonical Event Hashing: extracts Entity + Action + Location tokens stripped
        of dates/years/days so recycled historical videos/articles match deterministically.
        """
        combined = f"{title or ''} {text or ''}".lower()
        stripped = re.sub(
            r'\b(20[12][0-9]|jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|sep(?:tember)?|oct(?:ober)?|nov(?:ember)?|dec(?:ember)?|today|tonight|yesterday|breaking|watch|happening|urgent|latest|alert)\b',
            ' ',
            combined,
        )
        tokens = sorted(set(re.findall(r'\b[a-z]{4,}\b', stripped)))[:12]
        return hashlib.sha256(" ".join(tokens).encode("utf-8")).hexdigest()[:16]

    def add_article_event_edges(
        self,
        sample_id: str,
        news_id: str,
        title: str,
        text: str,
        published_date: Optional[str] = None,
    ) -> str:
        """Tags NetworkX DiGraph event edges with sample_id & registers canonical event hash."""
        pub_dt = published_date or datetime.now(timezone.utc).strftime("%Y-%m-%d")
        c_hash = self.compute_canonical_event_hash(title, text)
        ent_node = f"SRC_{sample_id}"
        evt_node = f"EVT_{news_id}_{c_hash[:8]}"
        self.nx_graph.add_node(ent_node, type="ARTICLE_ENTITY", sample_id=sample_id, news_id=news_id)
        self.nx_graph.add_node(evt_node, type="CANONICAL_EVENT", sample_id=sample_id, news_id=news_id, date=pub_dt, canonical_hash=c_hash, title=title[:120])
        self.nx_graph.add_edge(ent_node, evt_node, relation="REPORTS_EVENT", sample_id=sample_id, news_id=news_id, date=pub_dt)
        if c_hash not in self.canonical_event_index:
            self.canonical_event_index[c_hash] = {"sample_id": sample_id, "news_id": news_id, "date": pub_dt, "title": title[:120]}
        return c_hash

    def _connect_neo4j(self):
        """Attempts connection to Neo4j graph cluster with fast non-blocking probe
        and graceful fallback to embedded NetworkX multi-graph.
        """
        self.driver = None
        self.using_neo4j = False

        if not NEO4J_URI:
            logger.info("NEO4J_URI not configured; using embedded NetworkX chronological graph engine.")
            return

        try:
            import socket
            from urllib.parse import urlparse
            parsed = urlparse(NEO4J_URI)
            host = parsed.hostname or "localhost"
            port = parsed.port or 7687

            # Quick 0.2s probe so startup never hangs if Neo4j container is offline
            with socket.create_connection((host, port), timeout=0.2):
                pass

            from neo4j import GraphDatabase, basic_auth
            auth = basic_auth(NEO4J_USER, NEO4J_PASSWORD) if NEO4J_USER else None
            driver = GraphDatabase.driver(
                NEO4J_URI,
                auth=auth,
                connection_timeout=1.0,
                max_connection_lifetime=30
            )
            driver.verify_connectivity()
            self.driver = driver
            self.using_neo4j = True
            logger.info("Connected to Neo4j graph cluster at %s", NEO4J_URI)
        except Exception as e:
            if self.driver:
                try:
                    self.driver.close()
                except Exception:
                    pass
            self.driver = None
            self.using_neo4j = False
            logger.info("Neo4j cluster not active (%s); using embedded NetworkX chronological engine.", e)

    def _seed_temporal_graph(self):
        """Populates the directed temporal graph with known timeline anchors."""
        for item in HISTORICAL_ANCHORS:
            entity = item["entity"]
            event = item["event"]
            date_str = item["date"]
            status = item["status"]

            # NetworkX in-memory representation
            self.nx_graph.add_node(entity, type="ENTITY")
            self.nx_graph.add_node(event, type="EVENT", date=date_str, status=status)
            self.nx_graph.add_edge(entity, event, relation="ASSOCIATED_WITH", date=date_str, status=status)

        # Batch seed to Neo4j in single session if cluster is active
        if self.using_neo4j and self.driver:
            try:
                with self.driver.session() as session:
                    for item in HISTORICAL_ANCHORS:
                        session.run(
                            """
                            MERGE (e:Entity {name: $entity})
                            MERGE (v:Event {name: $event})
                            ON CREATE SET v.date = $date, v.status = $status
                            MERGE (e)-[r:ASSOCIATED_WITH {date: $date, status: $status}]->(v)
                            """,
                            entity=item["entity"], event=item["event"], date=item["date"], status=item["status"]
                        )
                logger.info("Seeded %d historical anchors into live Neo4j cluster.", len(HISTORICAL_ANCHORS))
            except Exception as e:
                logger.info("Neo4j seeding notice: %s. Continuing with embedded NetworkX graph.", e)
                try:
                    self.driver.close()
                except Exception:
                    pass
                self.driver = None
                self.using_neo4j = False

    def add_temporal_anchor(self, entity: str, event: str, date_str: str, status: str):
        """Dynamically registers a verified historical or debunked milestone into the knowledge graph."""
        self.nx_graph.add_node(entity, type="ENTITY")
        self.nx_graph.add_node(event, type="EVENT", date=date_str, status=status)
        self.nx_graph.add_edge(entity, event, relation="ASSOCIATED_WITH", date=date_str, status=status)

        if self.using_neo4j and self.driver:
            try:
                with self.driver.session() as session:
                    session.run(
                        """
                        MERGE (e:Entity {name: $entity})
                        MERGE (v:Event {name: $event})
                        ON CREATE SET v.date = $date, v.status = $status
                        MERGE (e)-[r:ASSOCIATED_WITH {date: $date, status: $status}]->(v)
                        """,
                        entity=entity, event=event, date=date_str, status=status
                    )
            except Exception as e:
                logger.warning("Dynamic Neo4j anchor sync error: %s", e)

    def close(self):
        """Closes live Neo4j connection pool cleanly on shutdown."""
        if self.driver:
            try:
                self.driver.close()
            except Exception:
                pass
            self.driver = None

    def get_graph_data(self) -> Dict[str, Any]:
        """Exports graph nodes and edges for visual frontend rendering (Cytoscape / vis.js)."""
        nodes = []
        for node, attrs in self.nx_graph.nodes(data=True):
            node_type = attrs.get("type", "ENTITY")
            status = attrs.get("status", "")
            if node_type == "ENTITY":
                color = "#00e5ff"  # Cyan for entities
            elif status in ["COMPLETED", "CONFIRMED_VALID", "CONFIRMED_LIFETIME"]:
                color = "#00e676"  # Green for verified real milestones
            else:
                color = "#ff1744"  # Red for debunked/fabricated events

            nodes.append({
                "id": node,
                "label": node,
                "type": node_type,
                "date": attrs.get("date", ""),
                "status": status,
                "color": color
            })

        edges = []
        for u, v, attrs in self.nx_graph.edges(data=True):
            edges.append({
                "from": u,
                "to": v,
                "relation": attrs.get("relation", "ASSOCIATED_WITH"),
                "date": attrs.get("date", ""),
                "status": attrs.get("status", "")
            })

        return {
            "nodes": nodes,
            "edges": edges,
            "node_count": len(nodes),
            "edge_count": len(edges),
            "backend": "neo4j_cluster" if self.using_neo4j else "embedded_networkx_graph"
        }

    def extract_temporal_entities(self, text: str) -> Dict[str, Any]:
        """Extracts dates, years, and recognized entities dynamically relative to current server year."""
        safe_text = str(text or "")
        current_year = datetime.now(timezone.utc).year
        # Find explicit 4-digit years (e.g., 2018 to 2035)
        years = re.findall(r'\b(20[1-3][0-9])\b', safe_text)
        explicit_future_years = [y for y in years if int(y) > current_year]

        # Find explicit date patterns (YYYY-MM-DD or DD/MM/YYYY)
        dates = re.findall(r'\b(\d{4}[-/]\d{1,2}[-/]\d{1,2}|\d{1,2}[-/]\d{1,2}[-/]\d{4})\b', safe_text)

        # Future-oriented speculative directive phrasing (only strictly future years > current_year)
        future_markers = re.findall(
            r'\b(will happen tomorrow|starting tomorrow|from midnight|next week|next month|in upcoming months|to be banned soon|will abolish|will cancel)\b',
            safe_text,
            re.IGNORECASE,
        )
        for fy in explicit_future_years:
            if re.search(rf'\b(predicted for|scheduled for|by)\s+{fy}\b', safe_text, re.IGNORECASE):
                future_markers.append(f"future_year_{fy}")

        # Matched historical entities
        found_entities = []
        for anchor in HISTORICAL_ANCHORS:
            if re.search(r'\b' + re.escape(anchor["entity"]) + r'\b', safe_text, re.IGNORECASE) or re.search(r'\b' + re.escape(anchor["event"]) + r'\b', safe_text, re.IGNORECASE):
                found_entities.append(anchor)

        return {
            "years_mentioned": list(set(years)),
            "dates_mentioned": list(set(dates)),
            "future_markers": future_markers,
            "matched_anchors": found_entities
        }

    def verify_timeline(self, title: str, text: str) -> Dict[str, Any]:
        """Runs chronological linearity checks:
        - Detects contradictions with official historical dates
        - Flags claims of past completed events being announced as new/future
        - Returns timeline consistency score [0.0 = severe contradiction, 1.0 = consistent]
        """
        combined = f"{title} {text}"
        extracted = self.extract_temporal_entities(combined)
        anomalies = []
        contradictions = []

        # Check matched anchors
        for anchor in extracted["matched_anchors"]:
            status = anchor["status"]
            event_name = anchor["event"]
            anchor_date = anchor["date"]

            # Contradiction: text claims something is newly happening or active, but official graph states it never existed
            if status == "NEVER_EXISTED_FAKE":
                if "Laptop" in event_name and any(w in combined.lower() for w in ["apply now", "register", "free laptop", "5000", "laptop"]):
                    contradictions.append(
                        f"Fabricated Event Contradiction: Official record shows '{event_name}' was verified as fake on {anchor_date}."
                    )
                elif "Lockdown" in event_name and any(w in combined.lower() for w in ["lockdown", "strict lockdown", "nationwide", "closed"]):
                    contradictions.append(
                        f"Fabricated Event Contradiction: Official record shows '{event_name}' was verified as fake by MHA on {anchor_date}."
                    )
                elif "Tatkal" in event_name and any(w in combined.lower() for w in ["tatkal", "agent only", "booking window"]):
                    contradictions.append(
                        f"Fabricated Event Contradiction: Official record shows '{event_name}' was verified as fake by Railways on {anchor_date}."
                    )

            # Contradiction: 500 currency note ban (word-boundary safe so "bank" never matches "ban")
            if "500 Note Ban" in event_name:
                if (
                    re.search(r'\b(500|banknote|banknotes|currency note|notes)\b', combined, re.IGNORECASE)
                    and re.search(r'\b(ban|banned|banning|withdrawn|withdraw|invalid|invalidated|demonetiz\w*|star mark)\b', combined, re.IGNORECASE)
                ):
                    contradictions.append(
                        f"Chronological Contradiction: RBI reaffirmed 500 Rupee notes are fully valid on {anchor_date}."
                    )

            # Check if an event completed in 2023/2024 is framed as an imminent future crisis
            if status == "COMPLETED" and len(extracted["future_markers"]) > 0:
                anomalies.append(
                    f"Temporal Discontinuity: '{event_name}' concluded on {anchor_date}, but text frames it as a future event."
                )

        # Unanchored futuristic predictive policy/ban claims (avoid flagging ordinary business/weather forecasts)
        future_ban_claim = re.search(
            r'\b(will|going to|scheduled to|starting\s+(?:tomorrow|midnight|next\s+week))\s+(?:[a-z]+\s+){0,4}(?:ban|abolish|shut\s*down|freeze\s+(?:all|bank|accounts)|confiscate|cancel\s+all|demonetize|provide\s+free\s+(?:phone|laptop|cash|electricity))\b',
            combined,
            re.IGNORECASE,
        )
        has_official_gazette = any(k in combined.lower() for k in ("gazette notification", "pib press release", "official circular", "parliament passed", "rbi circular"))
        if future_ban_claim and not has_official_gazette and not contradictions:
            anomalies.append(
                "Unverified Future Policy Assertion: Claim asserts an imminent ban/sweeping directive without referencing an official Gazette notification or Ministerial press circular."
            )

        # Canonical Event Recycled-News Check (RECYCLED_ARCHIVE_HIJACK)
        c_hash = self.compute_canonical_event_hash(title, text)
        recycled_hijack = False
        old_rec = self.canonical_event_index.get(c_hash)
        if old_rec and old_rec.get("date"):
            try:
                old_dt = datetime.strptime(old_rec["date"][:10], "%Y-%m-%d")
                days_diff = (datetime.now(timezone.utc).replace(tzinfo=None) - old_dt).days
                if days_diff > 90 and any(k in combined.lower() for k in ("breaking", "just in", "tonight", "today", "happening now")):
                    recycled_hijack = True
                    anomalies.append(
                        f"RECYCLED_ARCHIVE_HIJACK: Core event signature matches historical dispatch from {old_rec['date']} masquerading as breaking news."
                    )
            except Exception:
                pass

        if contradictions:
            temporal_score = 0.15  # Heavy factual conflict
            verdict = "TIMELINE_CONTRADICTION"
        elif recycled_hijack:
            temporal_score = 0.30
            verdict = "RECYCLED_ARCHIVE_HIJACK"
        elif anomalies:
            temporal_score = 0.40  # Moderate chronological anomaly
            verdict = "TIMELINE_ANOMALY"
        else:
            temporal_score = 0.90  # Linearly consistent
            verdict = "CHRONOLOGICALLY_CONSISTENT"

        return {
            "temporal_consistency_score": round(temporal_score, 3),
            "timeline_verdict": verdict,
            "contradictions": contradictions,
            "anomalies": anomalies,
            "recycled_archive_hijack": recycled_hijack,
            "canonical_event_hash": c_hash,
            "future_assertion_detected": bool(extracted["future_markers"] or future_ban_claim),
            "extracted_entities": [a["entity"] for a in extracted["matched_anchors"]],
            "graph_backend": "neo4j_cluster" if self.using_neo4j else "embedded_networkx_graph"
        }

    def purge_article(self, identifier: str, title: str = "") -> int:
        """Removes all sample_id/news_id tagged edges and matching dynamic event nodes from the temporal graph."""
        removed = 0
        ident_l = (identifier or "").strip().lower()
        title_l = (title or "").strip().lower()[:64]
        try:
            edges_to_drop = [
                (u, v) for u, v, attrs in list(self.nx_graph.edges(data=True))
                if (ident_l and (str(attrs.get("sample_id", "")).lower() == ident_l or str(attrs.get("news_id", "")).lower() == ident_l))
            ]
            for u, v in edges_to_drop:
                self.nx_graph.remove_edge(u, v)
                removed += 1

            nodes_to_drop = []
            for node, attrs in list(self.nx_graph.nodes(data=True)):
                if attrs.get("type") == "ANCHOR_ENTITY":
                    continue
                node_l = " ".join(str(node).lower().split())
                attr_title_l = " ".join(str(attrs.get("title", "")).lower().split())
                title_norm = " ".join(title_l.split())
                if (
                    (ident_l and (str(attrs.get("sample_id", "")).lower() == ident_l or str(attrs.get("news_id", "")).lower() == ident_l or node_l == ident_l))
                    or (title_norm and len(title_norm) >= 12 and (node_l == title_norm or attr_title_l == title_norm))
                ):
                    nodes_to_drop.append(node)
            for node in nodes_to_drop:
                self.nx_graph.remove_node(node)
                removed += 1
            for chash, meta in list(self.canonical_event_index.items()):
                if (ident_l and (str(meta.get("sample_id", "")).lower() == ident_l or str(meta.get("news_id", "")).lower() == ident_l)):
                    self.canonical_event_index.pop(chash, None)
            if self.using_neo4j and self.driver is not None and title:
                try:
                    with self.driver.session() as session:
                        session.run(
                            "MATCH (n) WHERE n.sample_id = $sid OR n.news_id = $sid OR n.name = $title DETACH DELETE n",
                            sid=str(identifier),
                            title=str(title),
                        )
                except Exception as neo_err:
                    logger.debug("Neo4j purge notice: %s", neo_err)
        except Exception as e:
            logger.debug("Graph purge notice: %s", e)
        return removed


# Global temporal graph engine
graph_engine = TemporalGraphEngine()

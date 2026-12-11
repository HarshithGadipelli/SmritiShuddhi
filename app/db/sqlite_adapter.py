"""
Smriti Shuddhi - Lightweight Persistent SQLite Adapter
====================================================
Zero-dependency, thread-safe SQLite database adapter matching the exact
Mongo/Supabase collection interface (`find`, `find_one`, `insert_one`,
`update_one`, `update_many`, `delete_one`, `delete_many`, `count_documents`).
Serves both as:
1. Primary high-speed persistent local DB when Supabase is unconfigured or offline.
2. Instant transparent failover store if Supabase exceeds free-tier quota/egress.
"""

import json
import re
import sqlite3
import threading
import time
import logging
from pathlib import Path
from typing import Any, Dict, List, Optional

logger = logging.getLogger("SQLiteAdapter")


def _apply_projection(doc: Dict[str, Any], projection: Optional[Dict[str, int]]) -> Dict[str, Any]:
    if not projection:
        return doc
    includes = [k for k, v in projection.items() if v and k != "text_preview"]
    if includes:
        out = {k: doc.get(k) for k in includes if k in doc}
        if projection.get("text_preview") and "text" in doc and "text" not in out:
            out["text"] = str(doc.get("text") or "")[:280]
        if "_id" in doc and projection.get("_id", 1):
            out["_id"] = doc["_id"]
        return out
    excludes = {k for k, v in projection.items() if not v}
    out = {k: v for k, v in doc.items() if k not in excludes}
    if projection.get("text_preview") and "text" in excludes and "text" in doc:
        out["text"] = str(doc.get("text") or "")[:280]
    return out


def _match_val(item_val: Any, target_val: Any) -> bool:
    if isinstance(target_val, dict):
        if "$regex" in target_val:
            flags = re.IGNORECASE if "i" in target_val.get("$options", "") else 0
            return bool(re.search(target_val["$regex"], str(item_val or ""), flags))
        if "$in" in target_val:
            return item_val in target_val["$in"]
        if "$nin" in target_val:
            return item_val not in target_val["$nin"]
        if "$ne" in target_val:
            return item_val != target_val["$ne"]
        if "$exists" in target_val:
            return (item_val is not None) == bool(target_val["$exists"])
    return item_val == target_val


def _match_query(item: Dict[str, Any], query: Optional[Dict[str, Any]]) -> bool:
    if not query:
        return True
    if "$or" in query:
        if not any(_match_query(item, subq) for subq in query["$or"]):
            return False
    for k, v in query.items():
        if k == "$or":
            continue
        if not _match_val(item.get(k), v):
            return False
    return True


class SQLiteCursor:
    def __init__(
        self,
        collection: "SQLiteCollection",
        query: Optional[Dict[str, Any]] = None,
        projection: Optional[Dict[str, int]] = None,
    ):
        self.collection = collection
        self.query = query or {}
        self.projection = projection
        self._sort_key = None
        self._sort_desc = False
        self._limit: Optional[int] = None
        self._cached: Optional[List[Dict[str, Any]]] = None

    def sort(self, key_or_list, direction=None):
        if isinstance(key_or_list, list) and len(key_or_list) > 0:
            key, direction = key_or_list[0]
        else:
            key = key_or_list
        self._sort_key = key
        self._sort_desc = (direction == -1 or direction == "descending")
        self._cached = None
        return self

    def limit(self, n: int):
        self._limit = int(n)
        self._cached = None
        return self

    def _fetch(self) -> List[Dict[str, Any]]:
        if self._cached is not None:
            return self._cached
        rows = self.collection._load_matching(self.query)
        if self._sort_key:
            rows.sort(key=lambda x: str(x.get(self._sort_key, "")), reverse=self._sort_desc)
        if self._limit is not None:
            rows = rows[: self._limit]
        self._cached = [_apply_projection(r, self.projection) for r in rows]
        return self._cached

    def __iter__(self):
        return iter(self._fetch())

    def __len__(self):
        return len(self._fetch())

    def to_list(self, length: Optional[int] = None):
        res = self._fetch()
        return res[:length] if length is not None else res


class SQLiteCollection:
    def __init__(self, name: str, db_ref: "SQLiteDB"):
        self.name = name
        self.db = db_ref

    def _doc_pk(self, doc: Dict[str, Any], rowid_hint: int = 0) -> str:
        for field in ("news_id", "sample_id", "request_id", "job_id", "user_id", "setting_key", "_id"):
            val = doc.get(field)
            if val:
                return f"{field}:{val}"
        return f"row_{int(time.time() * 1000)}_{rowid_hint}"

    def _load_all(self) -> List[tuple]:
        with self.db._lock:
            cur = self.db._conn.execute(
                "SELECT doc_key, doc_json FROM kv_collections WHERE col_name = ? ORDER BY seq_id DESC",
                (self.name,),
            )
            rows = cur.fetchall()
        out = []
        for dk, dj in rows:
            try:
                out.append((dk, json.loads(dj)))
            except Exception:
                continue
        return out

    def _load_matching(self, query: Optional[Dict[str, Any]]) -> List[Dict[str, Any]]:
        matched = []
        for _, doc in self._load_all():
            if _match_query(doc, query):
                matched.append(doc)
        return matched

    def insert_one(self, doc: Dict[str, Any]):
        doc_copy = dict(doc)
        if "_id" not in doc_copy:
            doc_copy["_id"] = (
                doc_copy.get("news_id")
                or doc_copy.get("request_id")
                or doc_copy.get("user_id")
                or doc_copy.get("job_id")
                or f"{self.name}_{int(time.time() * 1000)}"
            )
        dk = self._doc_pk(doc_copy)
        payload = json.dumps(doc_copy, default=str)
        with self.db._lock:
            self.db._conn.execute(
                """INSERT INTO kv_collections (col_name, doc_key, status, created_at, doc_json)
                   VALUES (?, ?, ?, ?, ?)
                   ON CONFLICT(col_name, doc_key) DO UPDATE SET
                     status = excluded.status,
                     doc_json = excluded.doc_json""",
                (
                    self.name,
                    dk,
                    str(doc_copy.get("status") or ""),
                    str(doc_copy.get("created_at") or ""),
                    payload,
                ),
            )
            self.db._conn.commit()

        class InsertResult:
            inserted_id = doc_copy.get("_id") or dk

        return InsertResult()

    def find_one(
        self,
        query: Optional[Dict[str, Any]] = None,
        projection: Optional[Dict[str, int]] = None,
    ) -> Optional[Dict[str, Any]]:
        for _, doc in self._load_all():
            if _match_query(doc, query):
                return _apply_projection(doc, projection)
        return None

    def find(
        self,
        query: Optional[Dict[str, Any]] = None,
        projection: Optional[Dict[str, int]] = None,
    ) -> SQLiteCursor:
        return SQLiteCursor(self, query, projection=projection)

    def count_documents(self, query: Optional[Dict[str, Any]] = None) -> int:
        if not query:
            with self.db._lock:
                cur = self.db._conn.execute(
                    "SELECT COUNT(*) FROM kv_collections WHERE col_name = ?",
                    (self.name,),
                )
                return int(cur.fetchone()[0])
        if query.keys() == {"status"} and isinstance(query.get("status"), str):
            with self.db._lock:
                cur = self.db._conn.execute(
                    "SELECT COUNT(*) FROM kv_collections WHERE col_name = ? AND status = ?",
                    (self.name, query["status"]),
                )
                return int(cur.fetchone()[0])
        return len(self._load_matching(query))

    def update_one(self, query: Dict[str, Any], update: Dict[str, Any], upsert: bool = False):
        set_vals = update.get("$set", update)
        for dk, doc in self._load_all():
            if _match_query(doc, query):
                doc.update(set_vals)
                payload = json.dumps(doc, default=str)
                with self.db._lock:
                    self.db._conn.execute(
                        "UPDATE kv_collections SET status = ?, doc_json = ? WHERE col_name = ? AND doc_key = ?",
                        (str(doc.get("status") or ""), payload, self.name, dk),
                    )
                    self.db._conn.commit()
                return True
        if upsert:
            merged = {k: v for k, v in (query or {}).items() if not str(k).startswith("$")}
            merged.update(set_vals)
            self.insert_one(merged)
            return True
        return False

    def update_many(self, query: Dict[str, Any], update: Dict[str, Any], upsert: bool = False):
        set_vals = update.get("$set", update)
        count = 0
        with self.db._lock:
            for dk, doc in self._load_all():
                if _match_query(doc, query):
                    doc.update(set_vals)
                    payload = json.dumps(doc, default=str)
                    self.db._conn.execute(
                        "UPDATE kv_collections SET status = ?, doc_json = ? WHERE col_name = ? AND doc_key = ?",
                        (str(doc.get("status") or ""), payload, self.name, dk),
                    )
                    count += 1
            if count > 0:
                self.db._conn.commit()

        class UpdateResult:
            modified_count = count

        return UpdateResult()

    def delete_one(self, query: Dict[str, Any]):
        for dk, doc in self._load_all():
            if _match_query(doc, query):
                with self.db._lock:
                    self.db._conn.execute(
                        "DELETE FROM kv_collections WHERE col_name = ? AND doc_key = ?",
                        (self.name, dk),
                    )
                    self.db._conn.commit()
                return True
        return False

    def delete_many(self, query: Dict[str, Any]):
        deleted = 0
        with self.db._lock:
            for dk, doc in self._load_all():
                if _match_query(doc, query):
                    self.db._conn.execute(
                        "DELETE FROM kv_collections WHERE col_name = ? AND doc_key = ?",
                        (self.name, dk),
                    )
                    deleted += 1
            if deleted:
                self.db._conn.commit()
        return deleted

    def create_index(self, *args, **kwargs):
        pass


class SQLiteDB:
    def __init__(self, db_path: Path, migrate_json_path: Optional[Path] = None):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._lock = threading.RLock()
        self._conn = sqlite3.connect(str(self.db_path), check_same_thread=False)
        self._conn.execute("PRAGMA journal_mode=WAL;")
        self._conn.execute("PRAGMA synchronous=NORMAL;")
        self._conn.execute(
            """CREATE TABLE IF NOT EXISTS kv_collections (
                seq_id INTEGER PRIMARY KEY AUTOINCREMENT,
                col_name TEXT NOT NULL,
                doc_key TEXT NOT NULL,
                status TEXT DEFAULT '',
                created_at TEXT DEFAULT '',
                doc_json TEXT NOT NULL,
                UNIQUE(col_name, doc_key)
            )"""
        )
        self._conn.execute("CREATE INDEX IF NOT EXISTS idx_kv_col_status ON kv_collections(col_name, status);")
        self._conn.commit()

        if migrate_json_path and migrate_json_path.exists():
            cur = self._conn.execute("SELECT COUNT(*) FROM kv_collections")
            if int(cur.fetchone()[0]) == 0:
                self._migrate_from_json(migrate_json_path)

    def _migrate_from_json(self, json_path: Path):
        try:
            raw = json.loads(json_path.read_text(encoding="utf-8"))
            migrated = 0
            for col_name, docs in raw.items():
                if not isinstance(docs, list):
                    continue
                col = self[col_name]
                for item in docs:
                    if isinstance(item, dict):
                        col.insert_one(item)
                        migrated += 1
            if migrated:
                logger.info("Migrated %d records from %s into SQLite store.", migrated, json_path.name)
        except Exception as e:
            logger.debug("SQLite JSON migration notice: %s", e)

    def get_telemetry_counts(self) -> Dict[str, int]:
        with self._lock:
            rows = self._conn.execute(
                "SELECT col_name, status, COUNT(*) FROM kv_collections GROUP BY col_name, status"
            ).fetchall()
            prov_row = self._conn.execute(
                "SELECT COUNT(*) FROM kv_collections WHERE col_name = 'news' AND status = 'PUBLISHED' AND doc_json LIKE '%PROVISIONAL_ADMIN_REVIEW_24H%'"
            ).fetchone()
        counts: Dict[str, int] = {}
        news_status: Dict[str, int] = {}
        for col_name, status, cnt in rows:
            counts[col_name] = counts.get(col_name, 0) + int(cnt)
            if col_name == "news":
                news_status[status] = int(cnt)
        blocked_n = news_status.get("BLOCKED_HIGH_RISK_FAKE", 0)
        provisional_n = int(prov_row[0] or 0) if prov_row else 0
        pending_n = news_status.get("PENDING_ADMIN_REVIEW", 0) + provisional_n
        ledger_n = counts.get("unlearning_ledger", 0)
        return {
            "news": counts.get("news", 0),
            "published_news": news_status.get("PUBLISHED", 0),
            "provisional_review_news": provisional_n,
            "blocked_fake_news": blocked_n,
            "quarantined_fake_news": blocked_n,
            "pending_review": pending_n,
            "unlearned_revoked": news_status.get("REVOKED_AND_UNLEARNED", 0),
            "training_samples": counts.get("training_samples", 0),
            "removal_requests": counts.get("removal_requests", 0),
            "users": counts.get("users", 0),
            "unlearning_ledger": ledger_n,
            "unlearning_ledger_records": ledger_n,
            "audit_logs": counts.get("audit_logs", 0),
        }

    def prune_old_synced_news(self, keep_limit: int = 100) -> int:
        with self._lock:
            rows = self._conn.execute(
                """SELECT seq_id, doc_json FROM kv_collections
                   WHERE col_name = 'news' AND status = 'PUBLISHED'
                   ORDER BY seq_id DESC"""
            ).fetchall()
            synced_seq_ids = []
            for seq_id, dj in rows:
                try:
                    d = json.loads(dj)
                    if str(d.get("sample_id", "")).startswith("SYN_LIVE_") and not d.get("is_user_submission"):
                        synced_seq_ids.append(seq_id)
                except Exception:
                    continue
            to_drop = synced_seq_ids[max(25, keep_limit) :]
            if to_drop:
                placeholders = ",".join("?" for _ in to_drop)
                self._conn.execute(f"DELETE FROM kv_collections WHERE seq_id IN ({placeholders})", to_drop)
                self._conn.commit()
            return len(to_drop)

    def __getitem__(self, name: str) -> SQLiteCollection:
        return SQLiteCollection(name, self)

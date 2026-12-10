import os
import json
import time
import logging
from datetime import datetime, timezone
from pathlib import Path
from typing import Dict, Any, List, Optional
from config import MONGO_URI, MONGO_DB, DATA_DIR, DATABASE_URL, SECONDARY_DATABASE_URL, USE_LOCAL_DB_ONLY
from app.db.sqlite_adapter import SQLiteDB, _apply_projection

logger = logging.getLogger("Database")

# Local persistent fallback storage paths
LOCAL_DB_FILE = DATA_DIR / "local_store.json"
SQLITE_DB_FILE = DATA_DIR / "smritishuddhi.db"


class FallbackCursor:
    def __init__(self, items: List[Dict[str, Any]], projection: Optional[Dict[str, int]] = None):
        self._items = items
        self._projection = projection

    def sort(self, key_or_list, direction=None):
        if isinstance(key_or_list, list) and len(key_or_list) > 0:
            key, direction = key_or_list[0]
        else:
            key = key_or_list
        reverse = (direction == -1 or direction == "descending")
        self._items.sort(key=lambda x: str(x.get(key, '')), reverse=reverse)
        return self

    def limit(self, n: int):
        self._items = self._items[:n]
        return self

    def __iter__(self):
        return iter(self.to_list())

    def to_list(self, length: Optional[int] = None):
        res = self._items[:length] if length is not None else self._items
        if self._projection:
            return [_apply_projection(dict(r), self._projection) for r in res]
        return res


def _match_val(item_val: Any, target_val: Any) -> bool:
    if isinstance(target_val, dict):
        if "$regex" in target_val:
            import re
            pattern = target_val["$regex"]
            flags = re.IGNORECASE if "i" in target_val.get("$options", "") else 0
            return bool(re.search(pattern, str(item_val or ""), flags))
        if "$in" in target_val:
            return item_val in target_val["$in"]
        if "$nin" in target_val:
            return item_val not in target_val["$nin"]
        if "$ne" in target_val:
            return item_val != target_val["$ne"]
        if "$exists" in target_val:
            exists = item_val is not None
            return exists == bool(target_val["$exists"])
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


class LocalFallbackCollection:
    """Thread-safe, file-persisted JSON fallback collection (kept for legacy compatibility)."""
    def __init__(self, name: str, db_ref: 'LocalFallbackDB'):
        self.name = name
        self.db = db_ref

    def _get_items(self) -> List[Dict[str, Any]]:
        self.db.load()
        return self.db.data.setdefault(self.name, [])

    def insert_one(self, doc: Dict[str, Any]):
        doc_copy = dict(doc)
        if "_id" not in doc_copy:
            doc_copy["_id"] = f"{self.name}_{int(time.time()*1000)}_{len(self._get_items())}"
        self._get_items().append(doc_copy)
        self.db.save()

        class InsertResult:
            inserted_id = doc_copy["_id"]
        return InsertResult()

    def find_one(self, query: Dict[str, Any] = None, projection: Optional[Dict[str, int]] = None) -> Optional[Dict[str, Any]]:
        query = query or {}
        for item in reversed(self._get_items()):
            if _match_query(item, query):
                doc = dict(item)
                return _apply_projection(doc, projection) if projection else doc
        return None

    def find(self, query: Dict[str, Any] = None, projection: Optional[Dict[str, int]] = None) -> FallbackCursor:
        query = query or {}
        matches = [
            dict(item) for item in reversed(self._get_items())
            if _match_query(item, query)
        ]
        return FallbackCursor(matches, projection=projection)

    def count_documents(self, query: Dict[str, Any] = None) -> int:
        query = query or {}
        return sum(1 for item in self._get_items() if _match_query(item, query))

    def update_one(self, query: Dict[str, Any], update: Dict[str, Any], *args, **kwargs):
        set_vals = update.get("$set", update)
        for item in self._get_items():
            if _match_query(item, query):
                item.update(set_vals)
                self.db.save()
                return True
        if kwargs.get("upsert"):
            merged = {k: v for k, v in (query or {}).items() if not str(k).startswith("$")}
            merged.update(set_vals)
            self.insert_one(merged)
            return True
        return False

    def update_many(self, query: Dict[str, Any], update: Dict[str, Any], *args, **kwargs):
        count = 0
        set_vals = update.get("$set", update)
        for item in self._get_items():
            if _match_query(item, query):
                item.update(set_vals)
                count += 1
        if count > 0:
            self.db.save()

        class UpdateResult:
            modified_count = count
        return UpdateResult()

    def delete_one(self, query: Dict[str, Any]):
        items = self._get_items()
        for idx, item in enumerate(items):
            if _match_query(item, query):
                del items[idx]
                self.db.save()
                return True
        return False

    def delete_many(self, query: Dict[str, Any]):
        items = self._get_items()
        initial_len = len(items)
        self.db.data[self.name] = [item for item in items if not _match_query(item, query)]
        self.db.save()
        return initial_len - len(self.db.data[self.name])

    def create_index(self, *args, **kwargs):
        pass


class LocalFallbackDB:
    def __init__(self, path: Path):
        self.path = path
        self.data: Dict[str, List[Dict[str, Any]]] = {}
        self.load()

    def load(self):
        if self.path.exists():
            try:
                self.data = json.loads(self.path.read_text(encoding="utf-8"))
            except Exception:
                self.data = {}

    def save(self):
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text(json.dumps(self.data, indent=2, default=str), encoding="utf-8")
        except Exception:
            pass

    def __getitem__(self, name: str) -> LocalFallbackCollection:
        return LocalFallbackCollection(name, self)


def _probe_mongo(timeout: float = 0.2) -> bool:
    try:
        import socket
        with socket.create_connection(("localhost", 27017), timeout=timeout):
            return True
    except Exception:
        return False


class ResilientCursorProxy:
    """Wraps primary cursor; fails over transparently to SQLite/secondary if quota/connection drops mid-fetch."""
    def __init__(self, col_proxy: 'ResilientCollectionProxy', primary_cursor, query, projection):
        self.col_proxy = col_proxy
        self.primary_cursor = primary_cursor
        self.query = query
        self.projection = projection
        self._sorts: list = []
        self._limit: Optional[int] = None

    def sort(self, key_or_list, direction=None):
        self._sorts.append((key_or_list, direction))
        self.primary_cursor.sort(key_or_list, direction)
        return self

    def limit(self, n: int):
        self._limit = n
        self.primary_cursor.limit(n)
        return self

    def _run_fallback_fetch(self, length: Optional[int] = None):
        fb_col = self.col_proxy.router.get_failover_db()[self.col_proxy.name]
        cur = fb_col.find(self.query, projection=self.projection)
        for key_or_list, direction in self._sorts:
            cur.sort(key_or_list, direction)
        if self._limit is not None:
            cur.limit(self._limit)
        return cur.to_list(length)

    def to_list(self, length: Optional[int] = None):
        router = self.col_proxy.router
        if router.in_failover():
            return self._run_fallback_fetch(length)
        try:
            res = self.primary_cursor.to_list(length)
            if router.is_primary_degraded():
                router.activate_failover(getattr(router.primary_db, "last_error", "Primary DB degraded"))
                return self._run_fallback_fetch(length)
            return res
        except Exception as e:
            router.activate_failover(str(e))
            return self._run_fallback_fetch(length)

    def __iter__(self):
        return iter(self.to_list())

    def __len__(self):
        return len(self.to_list())


class ResilientCollectionProxy:
    """Transparent DB collection proxy routing primary PostgreSQL -> Secondary PostgreSQL -> Persistent SQLite."""
    def __init__(self, name: str, router: 'ResilientDBRouter'):
        self.name = name
        self.router = router

    def _target(self):
        return self.router.get_active_db()[self.name]

    def _call_with_failover(self, method_name: str, *args, **kwargs):
        if self.router.in_failover():
            return getattr(self.router.get_failover_db()[self.name], method_name)(*args, **kwargs)
        try:
            res = getattr(self._target(), method_name)(*args, **kwargs)
            if self.router.is_primary_degraded():
                self.router.activate_failover(getattr(self.router.primary_db, "last_error", "Primary DB quota/connection error"))
                return getattr(self.router.get_failover_db()[self.name], method_name)(*args, **kwargs)
            return res
        except Exception as e:
            self.router.activate_failover(str(e))
            return getattr(self.router.get_failover_db()[self.name], method_name)(*args, **kwargs)

    def find(self, query: Dict[str, Any] = None, projection: Optional[Dict[str, int]] = None):
        if self.router.in_failover():
            return self.router.get_failover_db()[self.name].find(query, projection=projection)
        try:
            cur = self._target().find(query, projection=projection)
            return ResilientCursorProxy(self, cur, query, projection)
        except TypeError:
            try:
                cur = self._target().find(query)
                return ResilientCursorProxy(self, cur, query, projection)
            except Exception as e2:
                self.router.activate_failover(str(e2))
                return self.router.get_failover_db()[self.name].find(query, projection=projection)
        except Exception as e:
            self.router.activate_failover(str(e))
            return self.router.get_failover_db()[self.name].find(query, projection=projection)

    def find_one(self, query: Dict[str, Any] = None, projection: Optional[Dict[str, int]] = None):
        if self.router.in_failover():
            return self.router.get_failover_db()[self.name].find_one(query, projection=projection)
        try:
            res = self._target().find_one(query, projection=projection)
            if self.router.is_primary_degraded():
                self.router.activate_failover(getattr(self.router.primary_db, "last_error", "Primary DB degraded"))
                return self.router.get_failover_db()[self.name].find_one(query, projection=projection)
            return res
        except TypeError:
            return self._call_with_failover("find_one", query)
        except Exception as e:
            self.router.activate_failover(str(e))
            return self.router.get_failover_db()[self.name].find_one(query, projection=projection)

    def count_documents(self, query: Dict[str, Any] = None) -> int:
        return int(self._call_with_failover("count_documents", query) or 0)

    def insert_one(self, doc: Dict[str, Any]):
        return self._call_with_failover("insert_one", doc)

    def update_one(self, query: Dict[str, Any], update: Dict[str, Any], *args, **kwargs):
        return self._call_with_failover("update_one", query, update, *args, **kwargs)

    def update_many(self, query: Dict[str, Any], update: Dict[str, Any], *args, **kwargs):
        return self._call_with_failover("update_many", query, update, *args, **kwargs)

    def delete_one(self, query: Dict[str, Any]):
        return self._call_with_failover("delete_one", query)

    def delete_many(self, query: Dict[str, Any]):
        return self._call_with_failover("delete_many", query)

    def create_index(self, *args, **kwargs):
        try:
            return self._target().create_index(*args, **kwargs)
        except Exception:
            return None


class ResilientDBRouter:
    """Unified database router with zero-downtime failover from Supabase -> Secondary PG / Persistent SQLite."""
    def __init__(self, primary_db, sqlite_db: SQLiteDB, secondary_uri: str = "", primary_label: str = "Local SQLite"):
        self.primary_db = primary_db
        self.sqlite_db = sqlite_db
        self.secondary_uri = (secondary_uri or "").strip()
        self.secondary_db = None
        self.primary_label = primary_label
        self.failover_triggered = False
        self.failover_reason = ""

    def is_primary_degraded(self) -> bool:
        return bool(self.primary_db is not None and getattr(self.primary_db, "degraded", False))

    def in_failover(self) -> bool:
        return self.failover_triggered or self.is_primary_degraded()

    def activate_failover(self, reason: str = ""):
        if not self.failover_triggered:
            self.failover_triggered = True
            self.failover_reason = str(reason or "Primary PostgreSQL unavailable or quota exhausted")[:220]
            logger.warning("Database auto-failover activated (%s) -> switching to %s",
                           self.failover_reason, "Secondary PostgreSQL" if self.secondary_uri else "Local Persistent SQLite")
            if self.secondary_uri and self.secondary_db is None:
                try:
                    from app.db.supabase_adapter import SupabaseDB
                    self.secondary_db = SupabaseDB(self.secondary_uri)
                except Exception as se:
                    logger.warning("Secondary PostgreSQL failover failed (%s); using Persistent SQLite.", se)
                    self.secondary_db = None

    def get_failover_db(self):
        if self.secondary_db is not None and not getattr(self.secondary_db, "degraded", False):
            return self.secondary_db
        return self.sqlite_db

    def get_active_db(self):
        if self.primary_db is not None and not self.in_failover():
            return self.primary_db
        return self.get_failover_db()

    def __getitem__(self, name: str) -> ResilientCollectionProxy:
        return ResilientCollectionProxy(name, self)

    def get_telemetry_counts(self) -> Dict[str, int]:
        active = self.get_active_db()
        if hasattr(active, "get_telemetry_counts"):
            res = active.get_telemetry_counts()
            if res and not self.is_primary_degraded():
                return res
            if self.is_primary_degraded():
                self.activate_failover(getattr(self.primary_db, "last_error", "Telemetry quota error"))
                return self.get_failover_db().get_telemetry_counts()
        # MongoDB or generic fallback
        news_c = self["news"]
        blocked_n = news_c.count_documents({"status": "BLOCKED_HIGH_RISK_FAKE"})
        ledger_n = self["unlearning_ledger"].count_documents({})
        return {
            "news": news_c.count_documents({}),
            "published_news": news_c.count_documents({"status": "PUBLISHED"}),
            "blocked_fake_news": blocked_n,
            "quarantined_fake_news": blocked_n,
            "pending_review": news_c.count_documents({"status": "PENDING_ADMIN_REVIEW"}),
            "unlearned_revoked": news_c.count_documents({"status": "REVOKED_AND_UNLEARNED"}),
            "training_samples": self["training_samples"].count_documents({}),
            "removal_requests": self["removal_requests"].count_documents({}),
            "users": self["users"].count_documents({}),
            "unlearning_ledger": ledger_n,
            "unlearning_ledger_records": ledger_n,
            "audit_logs": self["audit_logs"].count_documents({}),
        }

    def prune_old_synced_news(self, keep_limit: int = 100) -> int:
        active = self.get_active_db()
        if hasattr(active, "prune_old_synced_news"):
            return active.prune_old_synced_news(keep_limit=keep_limit)
        return 0

    def get_truth_vector_count(self) -> int:
        active = self.get_active_db()
        return active.get_truth_vector_count() if hasattr(active, "get_truth_vector_count") else 0

    def upsert_truth_vector(self, *args, **kwargs) -> bool:
        active = self.get_active_db()
        return active.upsert_truth_vector(*args, **kwargs) if hasattr(active, "upsert_truth_vector") else False

    def search_truth_vectors(self, *args, **kwargs) -> list:
        active = self.get_active_db()
        return active.search_truth_vectors(*args, **kwargs) if hasattr(active, "search_truth_vectors") else []

    def delete_truth_vector(self, identifier: str) -> bool:
        active = self.get_active_db()
        return active.delete_truth_vector(identifier) if hasattr(active, "delete_truth_vector") else False

    def sync_training_samples_index(self, df_rows: list) -> int:
        active = self.get_active_db()
        return active.sync_training_samples_index(df_rows) if hasattr(active, "sync_training_samples_index") else 0

    def mark_training_samples_unlearned(self, sample_ids: list) -> int:
        active = self.get_active_db()
        return active.mark_training_samples_unlearned(sample_ids) if hasattr(active, "mark_training_samples_unlearned") else 0

    def status_summary(self) -> Dict[str, Any]:
        active = self.get_active_db()
        if active is self.sqlite_db:
            engine_name = "Local Persistent SQLite (Zero-Cost WAL)"
        elif active is self.secondary_db:
            engine_name = "Secondary PostgreSQL Cluster"
        else:
            engine_name = self.primary_label
        return {
            "active_engine": engine_name,
            "primary_configured": bool(DATABASE_URL),
            "secondary_configured": bool(SECONDARY_DATABASE_URL),
            "failover_active": self.in_failover(),
            "failover_reason": self.failover_reason,
            "sqlite_path": str(SQLITE_DB_FILE),
        }


# Database Engine Initialization (Priority: 1. Primary PostgreSQL -> 2. Secondary PG -> 3. MongoDB -> 4. Persistent SQLite)
using_supabase = False
using_mongo = False
using_sqlite = False
DESCENDING = -1

sqlite_store = SQLiteDB(SQLITE_DB_FILE, migrate_json_path=LOCAL_DB_FILE)
primary_backend = None
primary_label = "Local Persistent SQLite (Zero-Cost WAL)"

if USE_LOCAL_DB_ONLY:
    logger.info("USE_LOCAL_DB_ONLY=true -> Bypassing remote Supabase PostgreSQL and running on Persistent SQLite WAL.")
elif DATABASE_URL and ("postgres://" in DATABASE_URL or "postgresql://" in DATABASE_URL):
    try:
        from app.db.supabase_adapter import SupabaseDB
        primary_backend = SupabaseDB(DATABASE_URL)
        using_supabase = True
        primary_label = "Supabase PostgreSQL + pgvector (Lean Egress Mode)"
        logger.info("Connected to live Supabase PostgreSQL cluster in lean egress mode!")
    except Exception as e:
        logger.warning("Could not connect to Primary PostgreSQL (%s). Checking secondary / SQLite store.", e)
        using_supabase = False

if not USE_LOCAL_DB_ONLY and not using_supabase and SECONDARY_DATABASE_URL and ("postgres://" in SECONDARY_DATABASE_URL or "postgresql://" in SECONDARY_DATABASE_URL):
    try:
        from app.db.supabase_adapter import SupabaseDB
        primary_backend = SupabaseDB(SECONDARY_DATABASE_URL)
        using_supabase = True
        primary_label = "Secondary PostgreSQL + pgvector"
        logger.info("Connected to Secondary PostgreSQL cluster!")
    except Exception as e:
        logger.warning("Could not connect to Secondary PostgreSQL (%s). Using Persistent SQLite.", e)
        using_supabase = False

if not using_supabase and _probe_mongo():
    try:
        from pymongo import MongoClient
        client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=800, connectTimeoutMS=800)
        client.admin.command('ping')
        primary_backend = client[MONGO_DB]
        using_mongo = True
        primary_label = f"MongoDB ({MONGO_DB})"
        logger.info("Connected to live MongoDB cluster at %s", MONGO_URI)
    except Exception:
        using_mongo = False

if primary_backend is None:
    primary_backend = sqlite_store
    using_sqlite = True
    logger.info("Initialized Persistent Zero-Cost SQLite Engine at %s", SQLITE_DB_FILE)

db = ResilientDBRouter(
    primary_db=primary_backend,
    sqlite_db=sqlite_store,
    secondary_uri=SECONDARY_DATABASE_URL,
    primary_label=primary_label,
)

news_col = db['news']
training_col = db['training_samples']
requests_col = db['removal_requests']
unlearning_col = db['unlearning_jobs']
models_col = db['model_versions']
actions_col = db['admin_actions']
devices_col = db['devices']
audit_col = db['audit_logs']
users_col = db['users']
unlearning_ledger_col = db['unlearning_ledger']
settings_col = db['app_settings']


def seed_demo_users():
    """Seeds/refreshes default demo users (Krishna as Admin, Sanjay as Journalist, Priya as Citizen)."""
    if users_col.count_documents({}) == 0:
        demo_users = [
            {
                "user_id": "USR_ADMIN_001",
                "email": "admin@veritas.org",
                "password": "admin123",
                "name": "Krishna",
                "role": "ADMIN",
                "title": "Chief Fact-Checking Editor",
                "created_at": now()
            },
            {
                "user_id": "USR_JOURNALIST_002",
                "email": "reporter@times.com",
                "password": "user123",
                "name": "Sanjay",
                "role": "JOURNALIST",
                "title": "Investigative Tech Journalist",
                "created_at": now()
            },
            {
                "user_id": "USR_CITIZEN_003",
                "email": "citizen@wire.in",
                "password": "user123",
                "name": "Priya Sharma",
                "role": "CITIZEN",
                "title": "Community Contributor",
                "created_at": now()
            }
        ]
        for u in demo_users:
            users_col.insert_one(u)
        logger.info("Seeded %d demo authentication user profiles.", len(demo_users))
    else:
        # Ensure updated display names are reflected on existing deployments
        try:
            users_col.update_one({"user_id": "USR_ADMIN_001", "name": "Dr. Sarah Mitchell"}, {"$set": {"name": "Krishna"}}, upsert=False)
            users_col.update_one({"user_id": "USR_JOURNALIST_002", "name": "Alex Rivera"}, {"$set": {"name": "Sanjay"}}, upsert=False)
        except Exception:
            pass


def now():
    return datetime.now(timezone.utc).isoformat()


def get_db_status() -> Dict[str, Any]:
    return db.status_summary()


def init_db():
    seed_demo_users()
    if using_supabase:
        logger.info("PostgreSQL + SQLite Failover router initialized cleanly.")
    elif using_mongo:
        try:
            news_col.create_index([('created_at', DESCENDING)])
            news_col.create_index('news_id', unique=True)
            training_col.create_index('sample_id', unique=True)
            training_col.create_index('news_id')
            requests_col.create_index([('created_at', DESCENDING)])
            unlearning_col.create_index([('created_at', DESCENDING)])
            models_col.create_index('version_id', unique=True)
            actions_col.create_index([('created_at', DESCENDING)])
            devices_col.create_index('client_id', unique=True)
            audit_col.create_index([('created_at', DESCENDING)])
        except Exception as e:
            logger.warning("MongoDB indexing notice: %s", e)
    else:
        logger.info("Persistent SQLite database initialized at %s.", SQLITE_DB_FILE)

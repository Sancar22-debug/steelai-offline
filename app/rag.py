"""Local SQLite FTS5 + BM25 RAG engine with bilingual (RU <-> EN) engineering expansion."""

from __future__ import annotations

from contextlib import contextmanager
import hashlib
import json
import re
import sqlite3
import threading
import time
from pathlib import Path
from typing import Any, Iterator

from . import config
from .ocr import extract_text_from_pdf, run_ocr_image_bytes

# Russian stem -> English Steel Structures (GB 50017) retrieval expansion
RU_EN_EXPANSION: dict[str, list[str]] = {
    "балк": ["beam", "flexural", "girder", "plate girder"],
    "колон": ["column", "compression", "axial"],
    "стойк": ["column", "strut", "compression"],
    "устойч": ["stability", "buckling", "global", "local"],
    "гибк": ["slenderness", "ratio", "equivalent"],
    "шов": ["weld", "fillet", "groove", "butt"],
    "свар": ["weld", "welded", "electrode", "ffw"],
    "углов": ["fillet", "weld", "throat", "ffw"],
    "стыков": ["butt", "groove", "weld", "ftw"],
    "катет": ["leg", "hf", "throat", "fillet"],
    "болт": ["bolt", "bolted", "friction", "bearing", "pretension"],
    "фрикцион": ["friction", "slip", "pretension", "bolt"],
    "высокопроч": ["high-strength", "bolt", "8.8", "10.9", "pretension"],
    "прогиб": ["deflection", "stiffness", "serviceability"],
    "ребр": ["stiffener", "transverse", "longitudinal", "bearing"],
    "стенк": ["web", "tw", "h0", "shear", "stiffener"],
    "полк": ["flange", "compression", "b1", "width-to-thickness"],
    "сталь": ["steel", "Q235", "Q355", "material"],
    "хрупк": ["brittle", "fracture", "cold-brittleness", "temperature"],
    "хладноломк": ["cold-brittleness", "phosphorus", "low temperature"],
    "красноломк": ["hot-brittleness", "sulfur"],
    "синеломк": ["blue-brittleness", "temperature", "200", "300"],
    "устал": ["fatigue", "cyclic", "damage", "accumulation"],
    "нагруз": ["load", "permanent", "variable", "partial", "factor"],
    "момент": ["moment", "bending", "Mx", "Wx"],
    "срез": ["shear", "fv", "Nvb", "tau"],
    "смяти": ["bearing", "local", "compressive", "Ncb", "fce"],
    "растяж": ["tension", "tensile", "net", "An"],
    "сжат": ["compression", "compressive", "axial", "column"],
    "изгиб": ["bending", "flexural", "beam", "Mx"],
    "кручен": ["torsion", "torsional", "torque", "polar"],
    "сквозн": ["lattice", "laced", "battened", "built-up"],
    "планк": ["batten", "battened", "lattice"],
    "решетк": ["laced", "lacing", "lattice", "truss"],
    "двутавр": ["I-section", "H-section", "I45a", "I36b", "HM600"],
    "уголок": ["angle", "double-angle", "T-section"],
    "швеллер": ["channel", "28b", "lattice"],
    "коробч": ["box", "closed", "torsional"],
    "предельн": ["limit", "state", "ULS", "SLS"],
    "допускаем": ["allowable", "stress", "ASD"],
    "надежн": ["reliability", "index", "beta", "partial"],
    "температур": ["temperature", "fire", "cold", "600"],
    "углерод": ["carbon", "weldability", "chemical"],
    "сер": ["sulfur", "hot-brittleness", "harmful"],
    "фосфор": ["phosphorus", "cold-brittleness", "harmful"],
    "марган": ["manganese", "beneficial", "toughness"],
    "кремн": ["silicon", "deoxidizer"],
    "остаточ": ["residual", "stress", "imperfection"],
    "пластич": ["plastic", "plasticity", "ductility", "development"],
    "вязкост": ["toughness", "impact"],
    "пример": ["Example", "solution", "calculation"],
    "задач": ["Example", "calculation", "check"],
    "формул": ["formula", "equation", "check", "GB 50017"],
    "напряж": ["stress", "normal", "shear", "combined", "equivalent"],
    "эквивалент": ["equivalent", "combined", "converted"],
    "приведен": ["equivalent", "slenderness", "converted"],
    "сжато-изгиб": ["beam-column", "in-plane", "out-of-plane", "8-2", "8-3"],
    "внецентрен": ["eccentric", "beam-column", "bracket", "5-4", "8-2"],
    "коэффициент": ["coefficient", "factor", "partial", "stability"],
    "норм": ["code", "standard", "GB", "JGJ", "CECS", "DB"],
    "ферм": ["truss", "chord", "angle"],
    "мер": ["measures", "improve", "effective", "ways"],
    "повыш": ["improve", "increase", "measures", "effective"],
    "улучш": ["improve", "increase", "measures", "effective"],
    "спос": ["measures", "ways", "improve"],
    "провер": ["check", "strength", "calculation", "verify"],
    "расчет": ["calculation", "check", "design", "formula"],
    "прочн": ["strength", "bending", "shear", "check"],
    "связ": ["bracing", "lateral", "unbraced"],
}

STOPWORDS = {
    "the", "and", "for", "with", "that", "this", "from", "what", "how", "why",
    "are", "was", "were", "can", "you", "your", "into", "about", "when", "does",
    "what's", "explain", "solve", "please", "find", "check", "calculate", "give",
    "что", "как", "это", "для", "при", "или", "если", "есть", "надо", "можно",
    "объясни", "реши", "переведи", "скажи", "покажи", "найди", "почему", "какие",
}


class LocalRAG:
    """Thread-safe local SQLite FTS5 + BM25 knowledge store."""

    def __init__(self, db_path: Path | None = None) -> None:
        config.ensure_dirs()
        self.db_path = db_path or config.DB_PATH
        self._write_lock = threading.Lock()
        self._init_db()

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        conn = sqlite3.connect(str(self.db_path), timeout=30.0)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA journal_mode=WAL;")
        conn.execute("PRAGMA synchronous=NORMAL;")
        conn.execute("PRAGMA temp_store=MEMORY;")
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def _init_db(self) -> None:
        with self._write_lock, self._connect() as conn:
            conn.executescript(
                """
                CREATE TABLE IF NOT EXISTS documents (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    path TEXT UNIQUE NOT NULL,
                    name TEXT NOT NULL,
                    source_group TEXT NOT NULL,
                    sha256 TEXT NOT NULL,
                    mtime REAL NOT NULL,
                    size_bytes INTEGER NOT NULL,
                    method TEXT NOT NULL,
                    chunk_count INTEGER NOT NULL DEFAULT 0,
                    indexed_at REAL NOT NULL
                );

                CREATE TABLE IF NOT EXISTS chunks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    doc_id INTEGER NOT NULL,
                    chunk_index INTEGER NOT NULL,
                    heading TEXT NOT NULL DEFAULT '',
                    content TEXT NOT NULL,
                    FOREIGN KEY (doc_id) REFERENCES documents(id) ON DELETE CASCADE
                );

                CREATE VIRTUAL TABLE IF NOT EXISTS chunks_fts USING fts5(
                    heading,
                    content,
                    doc_name,
                    content='chunks',
                    content_rowid='id',
                    tokenize='unicode61 remove_diacritics 2'
                );

                CREATE INDEX IF NOT EXISTS idx_chunks_doc_id ON chunks(doc_id);
                """
            )

    def load_settings(self) -> dict[str, Any]:
        default = {"index_iphone_dirs": True}
        if config.SETTINGS_PATH.exists():
            try:
                data = json.loads(config.SETTINGS_PATH.read_text(encoding="utf-8"))
                if isinstance(data, dict):
                    default.update(data)
            except Exception:
                pass
        return default

    def save_settings(self, settings: dict[str, Any]) -> None:
        config.ensure_dirs()
        config.SETTINGS_PATH.write_text(json.dumps(settings, indent=2), encoding="utf-8")

    def reindex_all(self, force: bool = False) -> dict[str, Any]:
        """Scan bundled knowledge, user uploads, and optional Swipterm iPhone dirs."""
        t0 = time.monotonic()
        settings = self.load_settings()
        candidates: list[tuple[Path, str]] = []

        if config.BUNDLED_KB_DIR.exists():
            for p in sorted(config.BUNDLED_KB_DIR.rglob("*")):
                if p.is_file() and p.suffix.lower() in config.ALL_SUPPORTED_EXTS:
                    candidates.append((p, "bundled"))

        if config.UPLOADS_DIR.exists():
            for p in sorted(config.UPLOADS_DIR.rglob("*")):
                if p.is_file() and p.suffix.lower() in config.ALL_SUPPORTED_EXTS:
                    candidates.append((p, "uploaded"))

        if settings.get("index_iphone_dirs", True):
            for ext_dir in config.IPHONE_EXTRA_DIRS:
                if ext_dir.exists() and ext_dir.is_dir():
                    for p in sorted(ext_dir.rglob("*")):
                        if p.is_file() and p.suffix.lower() in config.ALL_SUPPORTED_EXTS:
                            candidates.append((p, f"iphone:{ext_dir.name}"))

        seen_paths: set[str] = set()
        indexed = 0
        skipped = 0
        errors: list[str] = []

        for path, group in candidates:
            abs_str = str(path.resolve())
            seen_paths.add(abs_str)
            try:
                changed = self.index_file(path, source_group=group, force=force)
                if changed:
                    indexed += 1
                else:
                    skipped += 1
            except Exception as exc:
                errors.append(f"{path.name}: {exc}")

        # Remove documents whose files were deleted or disabled
        removed = self._prune_missing(seen_paths)
        stats = self.get_stats()
        stats.update(
            {
                "indexed_now": indexed,
                "skipped_unchanged": skipped,
                "removed": removed,
                "errors": errors,
                "duration_ms": int((time.monotonic() - t0) * 1000),
            }
        )
        return stats

    def index_file(self, path: Path, source_group: str = "uploaded", force: bool = False) -> bool:
        """Index a single file if new or modified. Returns True if (re)indexed."""
        abs_path = path.resolve()
        if not abs_path.is_file():
            raise FileNotFoundError(f"File not found: {abs_path}")

        stat = abs_path.stat()
        raw_bytes = abs_path.read_bytes()
        sha = hashlib.sha256(raw_bytes).hexdigest()

        if not force:
            with self._connect() as conn:
                row = conn.execute(
                    "SELECT id, sha256 FROM documents WHERE path = ?",
                    (str(abs_path),),
                ).fetchone()
                if row and row["sha256"] == sha:
                    return False

        text, method = self._extract_text(abs_path, raw_bytes)
        chunks = chunk_document(text, default_heading=abs_path.stem)

        with self._write_lock, self._connect() as conn:
            existing = conn.execute(
                "SELECT id FROM documents WHERE path = ?",
                (str(abs_path),),
            ).fetchone()
            if existing:
                old_id = existing["id"]
                self._delete_doc_chunks_locked(conn, old_id)
                conn.execute("DELETE FROM documents WHERE id = ?", (old_id,))

            cur = conn.execute(
                """
                INSERT INTO documents
                    (path, name, source_group, sha256, mtime, size_bytes, method, chunk_count, indexed_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    str(abs_path),
                    abs_path.name,
                    source_group,
                    sha,
                    stat.st_mtime,
                    stat.st_size,
                    method,
                    len(chunks),
                    time.time(),
                ),
            )
            doc_id = cur.lastrowid

            for idx, (heading, body) in enumerate(chunks):
                c_cur = conn.execute(
                    "INSERT INTO chunks (doc_id, chunk_index, heading, content) VALUES (?, ?, ?, ?)",
                    (doc_id, idx, heading, body),
                )
                chunk_id = c_cur.lastrowid
                conn.execute(
                    "INSERT INTO chunks_fts (rowid, heading, content, doc_name) VALUES (?, ?, ?, ?)",
                    (chunk_id, heading, body, abs_path.name),
                )
            conn.commit()
        return True

    def _delete_doc_chunks_locked(self, conn: sqlite3.Connection, doc_id: int) -> None:
        rows = conn.execute(
            "SELECT c.id, c.heading, c.content, d.name FROM chunks c JOIN documents d ON d.id = c.doc_id WHERE c.doc_id = ?",
            (doc_id,),
        ).fetchall()
        for r in rows:
            conn.execute(
                "INSERT INTO chunks_fts(chunks_fts, rowid, heading, content, doc_name) VALUES('delete', ?, ?, ?, ?)",
                (r["id"], r["heading"], r["content"], r["name"]),
            )
        conn.execute("DELETE FROM chunks WHERE doc_id = ?", (doc_id,))

    def _prune_missing(self, valid_paths: set[str]) -> int:
        removed = 0
        with self._write_lock, self._connect() as conn:
            rows = conn.execute("SELECT id, path FROM documents").fetchall()
            for r in rows:
                if r["path"] not in valid_paths:
                    self._delete_doc_chunks_locked(conn, r["id"])
                    conn.execute("DELETE FROM documents WHERE id = ?", (r["id"],))
                    removed += 1
            conn.commit()
        return removed

    def delete_uploaded_doc(self, doc_id: int) -> dict[str, Any]:
        """Delete an uploaded document from both disk and SQLite index."""
        with self._write_lock, self._connect() as conn:
            row = conn.execute(
                "SELECT id, path, name, source_group FROM documents WHERE id = ?",
                (doc_id,),
            ).fetchone()
            if not row:
                return {"ok": False, "error": "Document not found"}
            if row["source_group"] != "uploaded":
                return {"ok": False, "error": "Only user-uploaded documents can be deleted here."}
            file_path = Path(row["path"])
            self._delete_doc_chunks_locked(conn, doc_id)
            conn.execute("DELETE FROM documents WHERE id = ?", (doc_id,))
            conn.commit()
        try:
            if file_path.exists() and config.UPLOADS_DIR.resolve() in file_path.resolve().parents:
                file_path.unlink()
        except OSError:
            pass
        return {"ok": True, "deleted": row["name"]}

    def _extract_text(self, path: Path, raw_bytes: bytes) -> tuple[str, str]:
        ext = path.suffix.lower()
        if ext in config.SUPPORTED_PDF_EXTS:
            return extract_text_from_pdf(path, ocr_lang="eng+rus")
        if ext in config.SUPPORTED_IMAGE_EXTS:
            res = run_ocr_image_bytes(raw_bytes, lang="eng+rus", suffix=ext)
            return res.get("text", ""), f"image-ocr({res.get('lang_used', 'eng')})"
        if ext == ".json":
            try:
                parsed = json.loads(raw_bytes.decode("utf-8", errors="replace"))
                return json.dumps(parsed, ensure_ascii=False, indent=2), "json"
            except Exception:
                return raw_bytes.decode("utf-8", errors="replace"), "text"
        return raw_bytes.decode("utf-8", errors="replace"), "text"

    def search(self, query: str, limit: int = 5) -> list[dict[str, Any]]:
        """Retrieve top matching chunks using FTS5 BM25 + bilingual expansion + exact ID boosts."""
        query = (query or "").strip()
        if not query:
            return []

        results: dict[int, dict[str, Any]] = {}

        # 1. Exact example/code boosts (e.g., "Example 7-2", "5-4", "Q355", "I45a", "HM600")
        special_patterns = re.findall(
            r"\b(?:\d+-\d+|Q\d{3}[A-Z]*|I\d+[a-z]?|HM\d+(?:×\d+)*|M\d{2}|GB\s*50017|8\.8|10\.9)\b",
            query,
            flags=re.IGNORECASE,
        )
        if special_patterns:
            with self._connect() as conn:
                for pat in special_patterns[:4]:
                    like_pat = f"%{pat}%"
                    rows = conn.execute(
                        """
                        SELECT c.id, c.heading, c.content, c.chunk_index, d.name AS doc_name, d.source_group
                        FROM chunks c
                        JOIN documents d ON d.id = c.doc_id
                        WHERE c.heading LIKE ? OR c.content LIKE ?
                        LIMIT ?
                        """,
                        (like_pat, like_pat, max(limit, 6)),
                    ).fetchall()
                    for r in rows:
                        cid = r["id"]
                        heading_hit = pat.lower() in (r["heading"] or "").lower()
                        bonus = 12.0 if heading_hit else 4.5
                        if cid not in results:
                            results[cid] = {
                                "chunk_id": cid,
                                "doc_name": r["doc_name"],
                                "source_group": r["source_group"],
                                "heading": r["heading"],
                                "content": r["content"],
                                "score": bonus,
                            }
                        else:
                            results[cid]["score"] += bonus

        # 2. FTS5 BM25 query with bilingual RU -> EN stem expansion
        fts_query = build_fts_query(query)
        wants_glossary = any(w in query.lower() for w in ("glossary", "словарь", "термин", "translate", "перевод"))
        if fts_query:
            try:
                with self._connect() as conn:
                    rows = conn.execute(
                        """
                        SELECT
                            c.id,
                            c.heading,
                            c.content,
                            d.name AS doc_name,
                            d.source_group,
                            bm25(chunks_fts, 6.0, 1.0, 0.5) AS rank_score
                        FROM chunks_fts
                        JOIN chunks c ON c.id = chunks_fts.rowid
                        JOIN documents d ON d.id = c.doc_id
                        WHERE chunks_fts MATCH ?
                        ORDER BY rank_score ASC
                        LIMIT ?
                        """,
                        (fts_query, max(limit * 4, 16)),
                    ).fetchall()
                    for r in rows:
                        cid = r["id"]
                        # SQLite bm25() returns negative scores (more negative = better match)
                        bm25_positive = max(0.1, -float(r["rank_score"]))
                        # Down-weight bilingual glossary during normal Q&A so real chapters/examples rank first
                        if not wants_glossary and "glossary" in (r["doc_name"] or "").lower():
                            bm25_positive *= 0.25
                        if cid not in results:
                            results[cid] = {
                                "chunk_id": cid,
                                "doc_name": r["doc_name"],
                                "source_group": r["source_group"],
                                "heading": r["heading"],
                                "content": r["content"],
                                "score": bm25_positive,
                            }
                        else:
                            results[cid]["score"] += bm25_positive
            except sqlite3.OperationalError:
                pass

        # 3. Substring fallback if FTS returned nothing (e.g. pure Greek symbols φb, λ0x, σeq)
        if not results:
            tokens = [t for t in re.split(r"\s+", query) if len(t) >= 2][:4]
            if tokens:
                with self._connect() as conn:
                    for tok in tokens:
                        rows = conn.execute(
                            """
                            SELECT c.id, c.heading, c.content, d.name AS doc_name, d.source_group
                            FROM chunks c JOIN documents d ON d.id = c.doc_id
                            WHERE c.content LIKE ? OR c.heading LIKE ?
                            LIMIT ?
                            """,
                            (f"%{tok}%", f"%{tok}%", limit),
                        ).fetchall()
                        for r in rows:
                            cid = r["id"]
                            if cid not in results:
                                results[cid] = {
                                    "chunk_id": cid,
                                    "doc_name": r["doc_name"],
                                    "source_group": r["source_group"],
                                    "heading": r["heading"],
                                    "content": r["content"],
                                    "score": 1.0,
                                }

        ranked = sorted(results.values(), key=lambda x: x["score"], reverse=True)
        return ranked[:limit]

    def search_multiquestion(self, text: str, limit: int = 5) -> list[dict[str, Any]]:
        """
        Smart RAG retrieval for full A4 sheets containing multiple numbered questions.
        Splits by question headers ((1), 1., Q1, Problem 1) and merges top matches across all topics.
        """
        raw = (text or "").strip()
        if not raw:
            return []

        parts = re.split(
            r"(?m)(?=^\s*(?:\(\d+\)|Q\d+[.:)]|\d+[.)]\s|Problem\s+\d+|Example\s+\d+))",
            raw,
        )
        segments = [p.strip() for p in parts if len(p.strip()) >= 18]
        if len(segments) <= 1:
            return self.search(raw, limit=limit)

        merged: dict[int, dict[str, Any]] = {}
        # Always include an overall query plus per-question queries (up to 5 questions)
        queries = [raw[:600]] + [seg[:400] for seg in segments[:5]]
        per_q_limit = max(2, limit // 2)
        for q in queries:
            for hit in self.search(q, limit=per_q_limit):
                cid = hit["chunk_id"]
                if cid not in merged or hit["score"] > merged[cid]["score"]:
                    merged[cid] = hit
        ranked = sorted(merged.values(), key=lambda x: x["score"], reverse=True)
        return ranked[:limit]

    def list_documents(self) -> list[dict[str, Any]]:
        with self._connect() as conn:
            rows = conn.execute(
                """
                SELECT id, name, source_group, size_bytes, method, chunk_count, indexed_at
                FROM documents
                ORDER BY source_group ASC, name ASC
                """
            ).fetchall()
            return [dict(r) for r in rows]

    def get_stats(self) -> dict[str, Any]:
        with self._connect() as conn:
            doc_count = conn.execute("SELECT COUNT(*) FROM documents").fetchone()[0]
            chunk_count = conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
        iphone_dirs = [
            {"path": str(p), "exists": p.exists()} for p in config.IPHONE_EXTRA_DIRS
        ]
        return {
            "documents": doc_count,
            "chunks": chunk_count,
            "index_iphone_dirs": self.load_settings().get("index_iphone_dirs", True),
            "iphone_dirs": iphone_dirs,
        }


def build_fts_query(raw_query: str) -> str:
    """Tokenize query and add Russian -> English Steel Structures synonyms for FTS5."""
    words = re.findall(r"[0-9A-Za-zА-Яа-яЁё]+", raw_query.lower())
    terms: list[str] = []
    expanded: list[str] = []

    for w in words:
        if len(w) < 2 or w in STOPWORDS:
            continue
        terms.append(w)
        # Prefix match Russian engineering stems
        for stem, en_list in RU_EN_EXPANSION.items():
            if w.startswith(stem):
                expanded.extend(en_list)

    all_terms = list(dict.fromkeys(terms + expanded))[:18]
    if not all_terms:
        return ""

    # Quote each token safely for FTS5 and combine with OR so BM25 ranks multi-hit chunks highest
    safe_tokens = []
    for t in all_terms:
        clean = re.sub(r"[^0-9A-Za-zА-Яа-яЁё]", "", t)
        if len(clean) >= 2:
            safe_tokens.append(f'"{clean}"')
    return " OR ".join(dict.fromkeys(safe_tokens))


def chunk_document(text: str, default_heading: str = "", max_chars: int = 1100, overlap: int = 140) -> list[tuple[str, str]]:
    """Split text into heading-aware chunks so worked examples and Q&As stay intact."""
    text = (text or "").strip()
    if not text:
        return []

    sections: list[tuple[str, str]] = []
    current_heading = default_heading
    current_lines: list[str] = []

    for line in text.splitlines():
        m = re.match(r"^(#{1,3})\s+(.+)$", line.strip())
        if m:
            if current_lines:
                body = "\n".join(current_lines).strip()
                if body:
                    sections.append((current_heading, body))
                current_lines = []
            current_heading = m.group(2).strip()
            current_lines.append(line)
        else:
            current_lines.append(line)

    if current_lines:
        body = "\n".join(current_lines).strip()
        if body:
            sections.append((current_heading, body))

    chunks: list[tuple[str, str]] = []
    for heading, body in sections:
        if len(body) <= max_chars:
            chunks.append((heading, body))
            continue

        # Split long sections cleanly on paragraph/line boundaries
        start = 0
        while start < len(body):
            end = min(len(body), start + max_chars)
            if end < len(body):
                split_at = body.rfind("\n\n", start + max_chars // 2, end)
                if split_at == -1:
                    split_at = body.rfind("\n", start + max_chars // 2, end)
                if split_at != -1:
                    end = split_at
            piece = body[start:end].strip()
            if piece:
                chunks.append((heading, piece))
            if end >= len(body):
                break
            start = max(start + 1, end - overlap)

    return chunks

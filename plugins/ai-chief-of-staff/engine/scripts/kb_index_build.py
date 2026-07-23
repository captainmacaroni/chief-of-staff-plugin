#!/usr/bin/env python3
"""
KB Semantic Index Builder — Chief of Staff Advanced Capabilities (Capability 3)

Embeds every knowledge-base file (or just changed files) into a SQLite index for
meaning-based retrieval. Run nightly via your scheduler OR manually.

Anti-deprecation: if no embedding backend is configured, this script stores chunks
WITHOUT embeddings and the system continues to use lexical (grep) retrieval. The
semantic layer is purely additive — it never becomes a single point of failure.

Usage:
  python3 kb_index_build.py --full         # rebuild from scratch
  python3 kb_index_build.py --incremental  # only re-embed changed files (default)
  python3 kb_index_build.py --status       # show index stats

Backend selection (priority order):
  - COS_EMBED_BACKEND env var (explicit): "local" | "openai" | "voyage"
  - Otherwise auto-detect:
    1. OPENAI_API_KEY set -> text-embedding-3-small (1536 dim)
    2. VOYAGE_API_KEY set -> voyage-3 (1024 dim)
    3. sentence-transformers installed -> local on-device (default: all-MiniLM-L6-v2, 384 dim)
    4. Otherwise -> stores chunks without embeddings (no error)

Local backend keeps all embeddings on-device (zero data leaves your machine) — the
right default for a private knowledge base. Quality trade-off vs cloud is small for
similarity over your own writing.

Placement: drop this in `shared/scripts/` of your COS install. KB_ROOT resolves to
the install root (../../ from shared/scripts/).
"""

import argparse
import hashlib
import json
import os
import re
import sqlite3
import sys
import time
from pathlib import Path

KB_ROOT = Path(__file__).resolve().parent.parent.parent  # ../../ from shared/scripts/
DB_PATH = Path(__file__).resolve().parent / "kb_semantic_index.db"

# Directories to index (matches the standard COS structure)
INCLUDE_DIRS = ["workspaces", "shared", "skills"]
INCLUDE_EXTS = {".md"}
# Exclude high-churn daily logs + archives + dependencies from the index
EXCLUDE_PATH_FRAGMENTS = [
    "/archive/",
    "_archive.md",
    "/Dream_Log_",
    "/Session_Handoff_",
    "/Observation_Directives",
    "node_modules",
]

# Chunking config
MAX_CHUNK_TOKENS = 1500   # target chunk size (rough — char count / 4 as token proxy)
CHUNK_OVERLAP = 100       # tokens

SCHEMA = """
CREATE TABLE IF NOT EXISTS files (
    path TEXT PRIMARY KEY,
    mtime REAL NOT NULL,
    size INTEGER NOT NULL,
    hash TEXT NOT NULL,
    last_indexed REAL NOT NULL,
    quality TEXT DEFAULT 'candidate',
    cross_workspace TEXT DEFAULT '',
    citation_count INTEGER DEFAULT 0
);

CREATE TABLE IF NOT EXISTS chunks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    path TEXT NOT NULL,
    chunk_idx INTEGER NOT NULL,
    section_title TEXT,
    content TEXT NOT NULL,
    embedding BLOB,
    embedding_model TEXT,
    embedding_dim INTEGER,
    UNIQUE(path, chunk_idx),
    FOREIGN KEY (path) REFERENCES files(path) ON DELETE CASCADE
);

CREATE INDEX IF NOT EXISTS idx_chunks_path ON chunks(path);

CREATE TABLE IF NOT EXISTS meta (
    key TEXT PRIMARY KEY,
    value TEXT
);
"""

def db_open():
    conn = sqlite3.connect(DB_PATH)
    conn.executescript(SCHEMA)
    return conn

# ============================================================
# Embedding backends (pluggable)
# ============================================================

def embed_openai(texts):
    import urllib.request, urllib.error
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY not set")
    body = json.dumps({"input": texts, "model": "text-embedding-3-small"}).encode()
    req = urllib.request.Request(
        "https://api.openai.com/v1/embeddings",
        data=body,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode())
        return [item["embedding"] for item in data["data"]], "openai/text-embedding-3-small", 1536
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"OpenAI embed failed: {e.code} {e.read().decode()[:300]}")


def embed_voyage(texts):
    import urllib.request, urllib.error
    api_key = os.environ.get("VOYAGE_API_KEY")
    if not api_key:
        raise RuntimeError("VOYAGE_API_KEY not set")
    body = json.dumps({"input": texts, "model": "voyage-3", "input_type": "document"}).encode()
    req = urllib.request.Request(
        "https://api.voyageai.com/v1/embeddings",
        data=body,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            data = json.loads(resp.read().decode())
        return [item["embedding"] for item in data["data"]], "voyage/voyage-3", 1024
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"Voyage embed failed: {e.code} {e.read().decode()[:300]}")


_LOCAL_MODEL = None

def embed_local(texts):
    """Embed locally via sentence-transformers. On-device, zero data exfil.
    Default model: all-MiniLM-L6-v2 (22M params, 384 dim, ~80MB download once).
    Override via COS_LOCAL_EMBED_MODEL (e.g. BAAI/bge-small-en-v1.5 for higher quality).
    """
    global _LOCAL_MODEL
    if _LOCAL_MODEL is None:
        try:
            from sentence_transformers import SentenceTransformer
        except ImportError:
            raise RuntimeError(
                "sentence-transformers not installed. "
                "Run: pip3 install --user sentence-transformers"
            )
        model_id = os.environ.get("COS_LOCAL_EMBED_MODEL", "all-MiniLM-L6-v2")
        _LOCAL_MODEL = SentenceTransformer(model_id)
    model_id = os.environ.get("COS_LOCAL_EMBED_MODEL", "all-MiniLM-L6-v2")
    embeddings = _LOCAL_MODEL.encode(texts, convert_to_numpy=True, show_progress_bar=False)
    dim = int(embeddings.shape[1])
    return [emb.tolist() for emb in embeddings], f"local/{model_id}", dim


def _local_available():
    try:
        import sentence_transformers  # noqa: F401
        return True
    except ImportError:
        return False


def detect_backend():
    explicit = os.environ.get("COS_EMBED_BACKEND", "").lower()
    if explicit == "local":
        return embed_local, "local"
    if explicit == "openai":
        return embed_openai, "openai"
    if explicit == "voyage":
        return embed_voyage, "voyage"
    if os.environ.get("OPENAI_API_KEY"):
        return embed_openai, "openai"
    if os.environ.get("VOYAGE_API_KEY"):
        return embed_voyage, "voyage"
    if _local_available():
        return embed_local, "local"
    return None, "none"

# ============================================================
# File scanning
# ============================================================

def should_include(path):
    p = str(path)
    if path.suffix not in INCLUDE_EXTS:
        return False
    for frag in EXCLUDE_PATH_FRAGMENTS:
        if frag in p:
            return False
    return True


def scan_files():
    for d in INCLUDE_DIRS:
        base = KB_ROOT / d
        if not base.exists():
            continue
        for path in base.rglob("*.md"):
            if should_include(path):
                yield path

# ============================================================
# Chunking
# ============================================================

def file_hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:16]


def chunk_file(text, path):
    """Split a file into chunks on H2/H3 boundaries; further split oversized sections."""
    chunks = []
    section_re = re.compile(r"^(#{2,3})\s+(.+)$", re.MULTILINE)
    splits = []
    for m in section_re.finditer(text):
        splits.append((m.start(), m.group(2).strip()))

    if not splits:
        return _split_by_size(text, str(path), [(None, text)])

    if splits[0][0] > 0:
        prelude = text[:splits[0][0]].strip()
        if prelude:
            chunks.append((None, prelude))

    for i, (start, title) in enumerate(splits):
        end = splits[i+1][0] if i+1 < len(splits) else len(text)
        content = text[start:end].strip()
        if content:
            chunks.append((title, content))

    return _split_by_size(text, str(path), chunks)


def _split_by_size(full_text, path, chunks):
    out = []
    for title, content in chunks:
        if len(content) <= MAX_CHUNK_TOKENS * 4:
            out.append((title, content))
            continue
        paragraphs = content.split("\n\n")
        cur = []
        cur_len = 0
        for p in paragraphs:
            if cur_len + len(p) > MAX_CHUNK_TOKENS * 4 and cur:
                out.append((title, "\n\n".join(cur)))
                if len(cur) > 1:
                    cur = cur[-1:]
                    cur_len = len(cur[0])
                else:
                    cur = []
                    cur_len = 0
            cur.append(p)
            cur_len += len(p) + 2
        if cur:
            out.append((title, "\n\n".join(cur)))
    return out

# ============================================================
# Build / incremental update
# ============================================================

def parse_frontmatter(text):
    """Extract simple YAML frontmatter (quality, cross_workspace, citation_count)."""
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}
    fm_text = text[4:end]
    out = {}
    for line in fm_text.split("\n"):
        if ":" in line and not line.startswith("#"):
            k, _, v = line.partition(":")
            k = k.strip()
            v = v.strip()
            if v.startswith("[") and v.endswith("]"):
                v = [x.strip().strip('"').strip("'") for x in v[1:-1].split(",") if x.strip()]
            else:
                v = v.strip('"').strip("'")
            out[k] = v
    return out


def index_one_file(conn, path, embed_fn, backend_name):
    rel = path.relative_to(KB_ROOT)
    rel_str = str(rel)

    try:
        text = path.read_text(encoding="utf-8")
    except Exception as e:
        return 0, f"read_error: {e}"

    fhash = file_hash(text)
    mtime = path.stat().st_mtime
    size = path.stat().st_size

    cur = conn.execute("SELECT hash FROM files WHERE path = ?", (rel_str,))
    row = cur.fetchone()
    if row and row[0] == fhash:
        return 0, "unchanged"

    fm = parse_frontmatter(text)
    quality = fm.get("quality", "candidate")
    xw = fm.get("cross_workspace", "")
    if isinstance(xw, list):
        xw = ",".join(xw)
    citations = int(fm.get("citation_count", 0)) if fm.get("citation_count") else 0

    chunks = chunk_file(text, rel)
    if not chunks:
        return 0, "empty"

    if embed_fn is None:
        conn.execute(
            "INSERT OR REPLACE INTO files VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (rel_str, mtime, size, fhash, time.time(), quality, xw, citations),
        )
        conn.execute("DELETE FROM chunks WHERE path = ?", (rel_str,))
        for idx, (title, content) in enumerate(chunks):
            conn.execute(
                "INSERT INTO chunks (path, chunk_idx, section_title, content, embedding, embedding_model, embedding_dim) VALUES (?, ?, ?, ?, NULL, NULL, NULL)",
                (rel_str, idx, title, content),
            )
        return len(chunks), "stored_no_embed"

    try:
        texts_to_embed = [c[1] for c in chunks]
        all_embeddings = []
        model_name = ""
        dim = 0
        for i in range(0, len(texts_to_embed), 50):
            batch = texts_to_embed[i:i+50]
            embeddings, model_name, dim = embed_fn(batch)
            all_embeddings.extend(embeddings)
    except Exception as e:
        return 0, f"embed_error: {e}"

    conn.execute(
        "INSERT OR REPLACE INTO files VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
        (rel_str, mtime, size, fhash, time.time(), quality, xw, citations),
    )
    conn.execute("DELETE FROM chunks WHERE path = ?", (rel_str,))
    for idx, ((title, content), emb) in enumerate(zip(chunks, all_embeddings)):
        emb_blob = bytes(__import__("array").array("f", emb))
        conn.execute(
            "INSERT INTO chunks (path, chunk_idx, section_title, content, embedding, embedding_model, embedding_dim) VALUES (?, ?, ?, ?, ?, ?, ?)",
            (rel_str, idx, title, content, emb_blob, model_name, dim),
        )

    return len(chunks), "indexed"


def build(args):
    embed_fn, backend = detect_backend()
    if backend == "none":
        if not args.no_embed_ok:
            print("[kb_index_build] No embedding backend configured (set OPENAI_API_KEY / VOYAGE_API_KEY, or install sentence-transformers).")
            print("[kb_index_build] Will store chunks WITHOUT embeddings — semantic query is a no-op until a backend is configured.")
            print("[kb_index_build] Pass --no-embed-ok to suppress this message.")
            print()

    conn = db_open()

    if args.full:
        print("[kb_index_build] FULL rebuild — clearing existing index")
        conn.execute("DELETE FROM chunks")
        conn.execute("DELETE FROM files")
        conn.commit()

    files = list(scan_files())
    print(f"[kb_index_build] Scanning {len(files)} files (backend: {backend})")

    total_indexed = 0
    total_chunks = 0
    skipped = 0
    errors = []

    for i, path in enumerate(files, 1):
        n, status = index_one_file(conn, path, embed_fn, backend)
        if status == "unchanged":
            skipped += 1
        elif status.startswith("indexed") or status.startswith("stored"):
            total_indexed += 1
            total_chunks += n
        else:
            errors.append((str(path.relative_to(KB_ROOT)), status))
        if i % 50 == 0:
            print(f"  ... {i}/{len(files)} files processed")
            conn.commit()

    conn.commit()
    conn.execute("INSERT OR REPLACE INTO meta VALUES ('last_run', ?)", (str(time.time()),))
    conn.execute("INSERT OR REPLACE INTO meta VALUES ('backend', ?)", (backend,))
    conn.commit()

    print(f"\n[kb_index_build] Done.")
    print(f"  Indexed/updated: {total_indexed} files, {total_chunks} chunks")
    print(f"  Skipped (unchanged): {skipped}")
    print(f"  Errors: {len(errors)}")
    if errors:
        for p, e in errors[:10]:
            print(f"    {p}: {e}")
    conn.close()


def status(args):
    if not DB_PATH.exists():
        print(f"[kb_index_build] No index yet at {DB_PATH}")
        return
    conn = db_open()
    n_files = conn.execute("SELECT COUNT(*) FROM files").fetchone()[0]
    n_chunks = conn.execute("SELECT COUNT(*) FROM chunks").fetchone()[0]
    n_embedded = conn.execute("SELECT COUNT(*) FROM chunks WHERE embedding IS NOT NULL").fetchone()[0]
    by_quality = dict(conn.execute("SELECT quality, COUNT(*) FROM files GROUP BY quality").fetchall())
    last_run = conn.execute("SELECT value FROM meta WHERE key = 'last_run'").fetchone()
    backend = conn.execute("SELECT value FROM meta WHERE key = 'backend'").fetchone()
    print(f"KB Semantic Index Status")
    print(f"  DB: {DB_PATH}")
    print(f"  Files indexed: {n_files}")
    print(f"  Chunks: {n_chunks} ({n_embedded} embedded, {n_chunks - n_embedded} stored without embeddings)")
    print(f"  By quality tier: {by_quality}")
    if backend:
        print(f"  Backend: {backend[0]}")
    if last_run:
        ts = float(last_run[0])
        age_s = time.time() - ts
        print(f"  Last run: {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(ts))} ({age_s/3600:.1f} hours ago)")
    conn.close()


def main():
    parser = argparse.ArgumentParser(description="Build/update KB semantic index")
    parser.add_argument("--full", action="store_true", help="Rebuild from scratch")
    parser.add_argument("--incremental", action="store_true", help="Only re-index changed files (default)")
    parser.add_argument("--status", action="store_true", help="Show index stats and exit")
    parser.add_argument("--no-embed-ok", action="store_true", help="Suppress no-backend warning")
    args = parser.parse_args()

    if args.status:
        status(args)
        return

    build(args)


if __name__ == "__main__":
    main()

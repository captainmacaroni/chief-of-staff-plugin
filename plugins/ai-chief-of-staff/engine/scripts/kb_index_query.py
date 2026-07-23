#!/usr/bin/env python3
"""
KB Semantic Index Query — Chief of Staff Advanced Capabilities (Capability 3)

Returns the top-N most relevant notes for a task description.
Final ranking: cosine_similarity × quality_weight × recency_weight + cross_workspace_bonus.

This re-ranking is the whole point: pure similarity surfaces whatever is textually
closest; the quality + recency weighting makes trustworthy, current notes win.

Usage:
  python3 kb_index_query.py "drafting the Q3 board narrative"
  python3 kb_index_query.py "pricing change" --top 10 --workspace <tag>
  python3 kb_index_query.py "partnership terms" --include-content

Anti-deprecation: if the index is missing or has no embedded chunks, exits with a
helpful message and a non-zero code so the caller falls back to lexical (grep) search.
"""

import argparse
import array
import math
import os
import sqlite3
import sys
import json
import urllib.request
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "kb_semantic_index.db"

QUALITY_WEIGHT = {
    "canonical": 4.0,
    "proven": 2.0,
    "candidate": 1.0,
    "unproven": 0.5,
}


def cosine(a, b):
    dot = sum(x*y for x, y in zip(a, b))
    na = math.sqrt(sum(x*x for x in a))
    nb = math.sqrt(sum(x*x for x in b))
    if na == 0 or nb == 0:
        return 0.0
    return dot / (na * nb)


_LOCAL_MODEL = None


def _local_available():
    try:
        import sentence_transformers  # noqa: F401
        return True
    except ImportError:
        return False


def detect_backend():
    explicit = os.environ.get("COS_EMBED_BACKEND", "").lower()
    if explicit in ("local", "openai", "voyage"):
        return explicit
    if os.environ.get("OPENAI_API_KEY"):
        return "openai"
    if os.environ.get("VOYAGE_API_KEY"):
        return "voyage"
    if _local_available():
        return "local"
    return None


def embed_query_openai(text):
    api_key = os.environ.get("OPENAI_API_KEY")
    body = json.dumps({"input": text, "model": "text-embedding-3-small"}).encode()
    req = urllib.request.Request(
        "https://api.openai.com/v1/embeddings",
        data=body,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())["data"][0]["embedding"]


def embed_query_voyage(text):
    api_key = os.environ.get("VOYAGE_API_KEY")
    body = json.dumps({"input": [text], "model": "voyage-3", "input_type": "query"}).encode()
    req = urllib.request.Request(
        "https://api.voyageai.com/v1/embeddings",
        data=body,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())["data"][0]["embedding"]


def embed_query_local(text):
    global _LOCAL_MODEL
    if _LOCAL_MODEL is None:
        from sentence_transformers import SentenceTransformer
        model_id = os.environ.get("COS_LOCAL_EMBED_MODEL", "all-MiniLM-L6-v2")
        _LOCAL_MODEL = SentenceTransformer(model_id)
    emb = _LOCAL_MODEL.encode([text], convert_to_numpy=True, show_progress_bar=False)[0]
    return emb.tolist()


def query(task, top=10, workspace_filter=None, include_content=False):
    if not DB_PATH.exists():
        print(f"[kb_index_query] No index found at {DB_PATH}")
        print(f"[kb_index_query] Run: python3 kb_index_build.py --full")
        sys.exit(2)

    conn = sqlite3.connect(DB_PATH)

    n_embedded = conn.execute("SELECT COUNT(*) FROM chunks WHERE embedding IS NOT NULL").fetchone()[0]
    if n_embedded == 0:
        print("[kb_index_query] Index has no embedded chunks. Build with a backend configured (local, OPENAI_API_KEY, or VOYAGE_API_KEY).")
        print("[kb_index_query] Falling back: empty result. Caller should fall through to lexical retrieval.")
        sys.exit(2)

    backend = detect_backend()
    if backend is None:
        print("[kb_index_query] No backend available. Install sentence-transformers or set OPENAI_API_KEY / VOYAGE_API_KEY.")
        sys.exit(2)

    if backend == "openai":
        q_emb = embed_query_openai(task)
    elif backend == "voyage":
        q_emb = embed_query_voyage(task)
    elif backend == "local":
        q_emb = embed_query_local(task)
    else:
        print(f"[kb_index_query] Unknown backend: {backend}")
        sys.exit(2)

    # Recency decay half-life by tier (days). canonical = no decay (timeless).
    # weight = 0.5 ** (age_days / half_life). canonical bypasses to 1.0.
    RECENCY_HALF_LIFE = {
        "canonical": None,  # no decay
        "proven": 180.0,    # gentle — proven content has lasting value
        "candidate": 90.0,  # moderate — default content
        "unproven": 30.0,   # steep — drafts/dupes/logs decay fast
    }
    import time as _time
    now = _time.time()

    def recency_weight(quality, mtime):
        half_life = RECENCY_HALF_LIFE.get(quality)
        if half_life is None:
            return 1.0
        age_days = (now - mtime) / 86400.0
        if age_days <= 0:
            return 1.0
        return 0.5 ** (age_days / half_life)

    scores = []
    rows = conn.execute("""
        SELECT c.path, c.chunk_idx, c.section_title, c.content, c.embedding, c.embedding_dim,
               f.quality, f.cross_workspace, f.mtime
        FROM chunks c
        JOIN files f ON c.path = f.path
        WHERE c.embedding IS NOT NULL
    """)
    for path, idx, title, content, emb_blob, dim, quality, xw, mtime in rows:
        if workspace_filter and workspace_filter not in (xw or ""):
            continue
        emb = list(array.array("f", emb_blob))
        sim = cosine(q_emb, emb)
        qw = QUALITY_WEIGHT.get(quality, 1.0)
        rw = recency_weight(quality, mtime or 0)
        xw_bonus = 0.1 if (workspace_filter and workspace_filter in (xw or "")) else 0.0
        score = sim * qw * rw + xw_bonus
        scores.append({
            "path": path,
            "chunk_idx": idx,
            "section": title or "(top)",
            "similarity": sim,
            "quality": quality,
            "recency_weight": round(rw, 3),
            "score": score,
            "content": content if include_content else (content[:200] + "..." if len(content) > 200 else content),
        })

    scores.sort(key=lambda s: -s["score"])
    return scores[:top]


def main():
    parser = argparse.ArgumentParser(description="Query KB semantic index")
    parser.add_argument("task", nargs="+", help="Task description / search query")
    parser.add_argument("--top", type=int, default=10, help="Number of results")
    parser.add_argument("--workspace", default=None, help="Filter to a workspace tag")
    parser.add_argument("--include-content", action="store_true", help="Include full chunk content (not truncated)")
    parser.add_argument("--json", action="store_true", help="Output JSON")
    args = parser.parse_args()

    task_str = " ".join(args.task)
    results = query(task_str, top=args.top, workspace_filter=args.workspace, include_content=args.include_content)

    if args.json:
        print(json.dumps(results, indent=2))
        return

    if not results:
        print("(no results)")
        return

    print(f"Top {len(results)} matches for: {task_str!r}\n")
    for i, r in enumerate(results, 1):
        rw = r.get('recency_weight', 1.0)
        print(f"{i:2d}. [score={r['score']:.3f} sim={r['similarity']:.3f} {r['quality']:9} rw={rw:.2f}] {r['path']}")
        if r['section']:
            print(f"     §  {r['section']}")
        snippet = r['content'].replace("\n", " ")[:180]
        print(f"     >  {snippet}")
        print()


if __name__ == "__main__":
    main()

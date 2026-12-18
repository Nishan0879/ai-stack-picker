"""Search over your own data.

The starter uses simple word matching over text files in data/notes, so it runs with
nothing installed. When you outgrow it, swap `search_notes` for the pgvector version in
the skill's references (search by meaning inside Postgres). The function signature stays
the same, so nothing else in the app has to change.
"""
from pathlib import Path

NOTES_DIR = Path(__file__).resolve().parent.parent / "data" / "notes"


def search_notes(query: str, limit: int = 3) -> list[dict]:
    words = {w.lower().strip(".,!?") for w in query.split() if len(w) > 2}
    scored = []
    for path in sorted(NOTES_DIR.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        score = sum(text.lower().count(w) for w in words)
        if score:
            scored.append((score, path.stem, text))
    scored.sort(key=lambda s: s[0], reverse=True)
    return [{"name": name, "text": text[:1500]} for _, name, text in scored[:limit]]

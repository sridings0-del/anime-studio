"""Offline comparison of authored text across projects. Never open prior jobs."""
import contextlib
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import unicodedata

VERSION = 1
WIDTH = 8
WORD = re.compile(r"[^\W_]+", re.UNICODE)
LINK = re.compile(r"https?://[^\s<>)\]]+", re.I)


# Exact compiler instructions are shared. Never exempt an entire mixed field.
SHARED = {
    "Read 05-Board-Brief.md, 01–04 and 07-Review.md before boarding. Use 06-Evidence.md for verification only.",
    "Use only researched capabilities under the stated conditions. Recheck after costs.",
}


def digest(*parts):
    data = json.dumps(parts, ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(data.encode("utf-8")).hexdigest()


def tokens(text):
    text = unicodedata.normalize("NFKC", text).casefold()
    return WORD.findall("".join(c for c in text if unicodedata.category(c) != "Cf"))


def spans(words, n):
    for i in range(len(words) - n + 1):
        yield " ".join(words[i:i+n])


def fingerprints(value):
    """Keep strong matches even if a long passage is embedded in new writing."""
    text = unicodedata.normalize("NFKC", value).strip()
    marks = {digest("url", s.rstrip(".,!")) for s in LINK.findall(text)}
    prose = LINK.sub(" ", text)
    words = tokens(prose)
    marks.update(digest("phrase", s) for s in spans(words, WIDTH))
    for part in re.split(r"[.!?。！？\n]+", prose):
        ws = tokens(part)
        if (3 <= len(ws) < WIDTH and len(part.strip()) >= 14 and
                re.search(r"\s", part.strip()) and any(w.isalpha() for w in ws)):
            marks.add(digest("sentence", " ".join(ws)))
    return marks, words


def values(obj, path):
    if isinstance(obj, dict):
        for key, value in obj.items():
            yield from values(value, f"{path}.{key}")
    elif isinstance(obj, list):
        for n, value in enumerate(obj):
            yield from values(value, f"{path}[{n}]")
    elif isinstance(obj, str) and obj.strip():
        yield path, obj


def datafile(path, read):
    """Read only the explicit current text file. Never resolve embedded links."""
    ext = path.suffix.lower()
    if ext == ".json":
        yield from values(read(path), path.name)
    elif ext == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as stream:
            for i, row in enumerate(csv.reader(stream, strict=True), 1):
                yield from values(row, f"{path.name}:{i}")
    elif ext in (".txt", ".md"):
        # Preserve wrapped paragraphs, separate headings, bullets and table rows.
        text = path.read_text(encoding="utf-8-sig")
        for i, part in enumerate(re.split(r"\n\s*\n|\n(?=[|#*-])", text), 1):
            yield from values(part, f"{path.name} paragraph {i}")
    else:
        raise ValueError(f"Unsupported text file {path.name}. Export its authored text first.")


def markers(brief, study):
    # Index meaningful names. Do not promote generic schema fields or local counters.
    for label in [brief["project_id"], *brief.get("subjects", [])]:
        ws = tokens(label)
        if 1 <= len(ws) <= WIDTH and len("".join(ws)) >= 4:
            yield ws
        if label != brief["project_id"]:
            for word in ws:
                if len(word) >= 5:
                    yield [word]
    if study:
        for move in study["abilities"]:
            ws = tokens(move["name"])
            if 2 <= len(ws) <= WIDTH:
                yield ws
        for section in ("sources", "abilities", "matchups"):
            for row in study[section]:
                ws = tokens(row["id"])
                if 1 <= len(ws) <= WIDTH and len("".join(ws)) >= 6:
                    yield ws


def database():
    custom = os.getenv("ANIME_STUDIO_INDEX")
    if custom:
        path = Path(custom).expanduser()
        if not path.is_absolute():
            raise ValueError("ANIME_STUDIO_INDEX must be an absolute file path")
    else:
        path = Path.home() / ".local" / "state" / "anime-studio" / "carryover.sqlite3"
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    if not path.exists():
        path.touch(mode=0o600)
    return path


def review_ids(file, identity, read):
    if file is None:
        return set()
    data = read(file)
    if not isinstance(data, dict) or any(data.get(k) != v for k, v in identity.items()):
        raise ValueError("Content review belongs to another input")
    approved = data.get("approved")
    if not isinstance(approved, dict) or not approved or any(
            not re.fullmatch(r"[a-f0-9]{64}", k) or not isinstance(v, str) or not v.strip()
            for k, v in approved.items()):
        raise ValueError("Each approval needs the complete match ID and a review reason")
    return set(approved)


@contextlib.contextmanager
def screen(brief, study, files, review, read):
    """Compare first, then register only after the caller's delivery checks succeed."""
    identity = {k: brief[k] for k in ("project_id", "unit_id", "revision", "source_step")}
    owner = digest("project", identity["project_id"])
    approved = review_ids(review, identity, read)
    fields = list(values(brief, "input"))
    if study is not None:
        fields.extend(values(study, "study"))
    if len({p.name for p in files}) != len(files):
        raise ValueError("Use distinct text file names for an unambiguous review")
    for path in files:
        extra = list(datafile(path, read))
        if not extra:
            raise ValueError(f"No text to check in {path.name}")
        fields.extend(extra)
    index = database()
    with contextlib.closing(sqlite3.connect(index, timeout=10)) as conn, conn:
        conn.execute("BEGIN IMMEDIATE")
        version = conn.execute("PRAGMA user_version").fetchone()[0]
        if version == 0:
            conn.execute("CREATE TABLE marks(owner TEXT, width INTEGER, key TEXT, "
                         "PRIMARY KEY(owner,width,key)) WITHOUT ROWID")
            conn.execute(f"PRAGMA user_version={VERSION}")
        elif version != VERSION:
            raise ValueError("Unknown content index version")
        others = conn.execute("SELECT count(DISTINCT owner) FROM marks WHERE owner != ?", (owner,)).fetchone()[0]
        previous = set()
        widths = set()
        for size, key in conn.execute("SELECT width,key FROM marks WHERE owner != ?", (owner,)):
            previous.add(key)
            if size:
                widths.add(size)
        new = {(len(ws), digest("term", " ".join(ws))) for ws in markers(brief, study)}
        if others and not previous:
            raise ValueError("No readable comparison history")
        matches = {}
        for location, text in fields:
            if text in SHARED:
                continue
            keys, ws = fingerprints(text)
            new.update((0, key) for key in keys)
            if not others:
                continue
            for n in widths:
                keys.update(digest("term", span) for span in spans(ws, n))
            if keys & previous:
                # Bind approval to the exact current field, identity and matching subset.
                uid = digest(identity, location, text, sorted(keys & previous))
                matches[uid] = location
        pending = matches.keys() - approved
        if pending:
            for uid in sorted(pending, key=matches.get):
                print(f"Review {matches[uid]}  {uid}")
            raise ValueError(f"Possible carryover in {len(pending)} field(s). Correct or review each match.")
        if approved - matches.keys():
            raise ValueError("Stale content review. Recheck the listed matches.")
        if not new:
            raise ValueError("No comparable content. Check the project identity and authored text.")
        yield
        conn.executemany("INSERT OR IGNORE INTO marks VALUES(?,?,?)",
                         ((owner, size, key) for size, key in new))
    if others:
        print(f"Content scan compared {others} other project(s). Reviewed exceptions: {len(approved)}.")
    else:
        print("BASELINE only. No other indexed projects. Record comparison coverage as unknown.")

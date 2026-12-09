#!/usr/bin/env python3
"""Store immutable candidates and attributed reviews for one mathematical statement.

`report` prints SETTLED only when the newest candidate has two `supported` reviews of that exact
candidate from distinct reviewers and no defect its author has not withdrawn. A review file must end
with the line END OF REVIEW. `depends` records that this statement uses another archive's statement;
`impact` lists the statements whose support is conditional on this one."""

import argparse
import hashlib
import json
import os
import sqlite3
import sys
from contextlib import closing
from pathlib import Path


APPLICATION_ID = 0x50524631
VERDICTS = ("supported", "defect", "open", "withdrawn")
SENTINEL = "END OF REVIEW"


def document(filename):
    with Path(filename).open(encoding="utf-8-sig") as source:
        body = source.read()
    if not body.strip():
        raise ValueError(f"Empty document: {filename}")
    return body


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def initialize(db, statement):
    application_id = db.execute("PRAGMA application_id").fetchone()[0]
    if application_id == APPLICATION_ID:
        if db.execute("SELECT body FROM target").fetchone()[0] != statement:
            raise ValueError("This archive belongs to a different statement")
        return digest(statement)
    if application_id != 0 or db.execute("SELECT 1 FROM sqlite_master LIMIT 1").fetchone():
        raise ValueError("The destination is already used by another database")
    db.execute(f"PRAGMA application_id = {APPLICATION_ID}")
    db.execute("CREATE TABLE target (body TEXT NOT NULL)")
    db.execute("INSERT INTO target VALUES (?)", (statement,))
    db.execute("CREATE TABLE draft (id TEXT PRIMARY KEY, body TEXT NOT NULL)")
    db.execute("""
        CREATE TABLE review (
            sequence INTEGER PRIMARY KEY,
            draft_id TEXT NOT NULL REFERENCES draft(id),
            reviewer TEXT NOT NULL, verdict TEXT NOT NULL, finding TEXT NOT NULL
        )
    """)
    return digest(statement)


def require_draft(db, revision):
    row = db.execute("SELECT body FROM draft WHERE id = ?", (revision,)).fetchone()
    if row is None:
        raise ValueError("Unknown candidate ID for this statement")
    return row[0]


def complete(finding):
    """A finding counts only when its last non-blank line is the sentinel and some text precedes it."""
    lines = [line.strip() for line in finding.splitlines() if line.strip()]
    return len(lines) >= 2 and lines[-1] == SENTINEL


def add_review(db, args):
    require_draft(db, args.revision)
    reviewer = args.reviewer.strip()
    if not reviewer:
        raise ValueError("A reviewer identifier is required")
    finding = document(args.file)
    if not complete(finding):
        raise ValueError(f"{args.file} does not end with the line {SENTINEL!r} after its text; "
                         "a truncated review is not recorded")
    last = db.execute("""
        SELECT sequence, verdict, finding FROM review
        WHERE draft_id = ? AND reviewer = ? ORDER BY sequence DESC LIMIT 1
    """, (args.revision, reviewer)).fetchone()
    if last and last[1:] == (args.verdict, finding):
        return last[0]
    return db.execute("""
        INSERT INTO review (draft_id, reviewer, verdict, finding)
        VALUES (?, ?, ?, ?)
    """, (args.revision, reviewer, args.verdict, finding)).lastrowid


def verdict(db):
    """Return (SETTLED or OPEN, reason, newest candidate ID) from the newest candidate's reviews."""
    newest = db.execute("SELECT id FROM draft ORDER BY rowid DESC LIMIT 1").fetchone()
    if newest is None:
        return "OPEN", "no candidate submitted", None
    newest = newest[0]
    state = {}  # casefolded reviewer -> [display name, supports, open defect]
    legacy = 0
    for reviewer, kind, finding in db.execute(
            "SELECT reviewer, verdict, finding FROM review WHERE draft_id = ? ORDER BY sequence", (newest,)):
        entry = state.setdefault(reviewer.strip().casefold(), [reviewer.strip(), False, False])
        entry[0] = reviewer.strip()
        if kind == "supported":
            entry[1] = complete(finding)
            legacy += not entry[1]
        elif kind == "defect":
            entry[1:] = [False, True]
        elif kind == "open":
            entry[1] = False
        else:  # withdrawn retracts this reviewer's own earlier entries
            entry[1:] = [False, False]
    short = newest[:12]
    defects = sorted(name for name, _, defect in state.values() if defect)
    if defects:
        return "OPEN", f"unwithdrawn defect from {', '.join(defects)} on newest candidate {short}", newest
    supporters = sorted(name for name, supports, _ in state.values() if supports)
    if len(supporters) < 2:
        reason = (f"{len(supporters)} distinct supporting reviewer(s) of newest candidate {short}; "
                  "two are required")
        if legacy:
            reason += f"; {legacy} supported review(s) without the end sentinel not counted"
        return "OPEN", reason, newest
    return "SETTLED", f"supported by {', '.join(supporters)}; no unwithdrawn defect", newest


def has_dependencies(db):
    return db.execute("SELECT 1 FROM sqlite_master WHERE name = 'dependency'").fetchone() is not None


def dependencies(db):
    if not has_dependencies(db):
        return []
    return db.execute("SELECT digest, statement, location FROM dependency ORDER BY rowid").fetchall()


def open_archive(location, mode="ro"):
    uri = Path(location).resolve().as_uri() + "?mode=" + mode
    db = sqlite3.connect(uri, uri=True, timeout=15)
    if db.execute("PRAGMA application_id").fetchone()[0] != APPLICATION_ID:
        db.close()
        raise ValueError(f"Expected an initialized proof archive: {location}")
    return db


def dependency_status(base, seen):
    """Yield (statement, location, verdict) for every dependency reachable from archive base."""
    with closing(open_archive(base)) as db:
        edges = dependencies(db)
    for key, statement, location in edges:
        if key in seen:
            continue
        seen.add(key)
        path = Path(base).resolve().parent / location
        try:
            with closing(open_archive(path)) as db:
                if digest(db.execute("SELECT body FROM target").fetchone()[0]) != key:
                    raise ValueError("statement changed")
                status = verdict(db)[0]
        except (OSError, ValueError, sqlite3.Error):
            yield statement, location, "UNREACHABLE"
            continue
        yield statement, location, status
        yield from dependency_status(path, seen)


def add_dependency(db, statement, archive, used):
    with closing(open_archive(used)) as other:
        body = other.execute("SELECT body FROM target").fetchone()[0]
    if digest(body) == digest(statement):
        raise ValueError("A statement cannot depend on itself")
    base = Path(archive).resolve().parent
    try:
        location = os.path.relpath(Path(used).resolve(), base)
    except ValueError:  # another drive
        location = str(Path(used).resolve())
    db.execute("""CREATE TABLE IF NOT EXISTS dependency (
        digest TEXT PRIMARY KEY, statement TEXT NOT NULL, location TEXT NOT NULL)""")
    db.execute("INSERT OR REPLACE INTO dependency VALUES (?, ?, ?)", (digest(body), body, location))
    return digest(body)


def impact(statement, status, archives):
    """List the scanned archives whose statement uses this one, directly or through others."""
    users = {}
    for location in archives:
        with closing(open_archive(location)) as db:
            body = db.execute("SELECT body FROM target").fetchone()[0]
            for key, _, _ in dependencies(db):
                users.setdefault(key, []).append((location, body))
    found, queue, seen = [], [(digest(statement), [])], {digest(statement)}
    while queue:
        key, via = queue.pop(0)
        for location, body in users.get(key, []):
            if digest(body) in seen:
                continue
            seen.add(digest(body))
            found.append({"archive": location, "statement": body, "via": via})
            queue.append((digest(body), via + [location]))
    return {"statement": statement, "verdict": status, "dependents": found}


def summarize(db, statement, revision, archive=None):
    if revision is None:
        rows = db.execute("""
            SELECT d.id, COUNT(r.sequence) FROM draft d
            LEFT JOIN review r ON d.id = r.draft_id GROUP BY d.id ORDER BY d.id
        """)
        status, reason, newest = verdict(db)
        uses = [{"statement": body, "archive": location, "verdict": state}
                for body, location, state in dependency_status(archive, {digest(statement)})]
        return {"statement": statement, "verdict": status, "reason": reason, "newest": newest,
                "depends_on": uses,
                "conditional_on": [item["statement"] for item in uses if item["verdict"] != "SETTLED"],
                "candidates": [{"id": key, "review_entries": count} for key, count in rows]}
    body = require_draft(db, revision)
    rows = db.execute("""
        SELECT sequence, reviewer, verdict, finding FROM review
        WHERE draft_id = ? ORDER BY sequence
    """, (revision,))
    history = [dict(zip(("sequence", "reviewer", "verdict", "finding"), row)) for row in rows]
    current = {item["reviewer"]: item["sequence"] for item in history}
    return {"statement": statement, "id": revision, "candidate": body,
            "reviews": history, "latest_by_reviewer": current}


def run(args):
    initial = document(args.file) if args.action == "init" else None
    mode = {"init": "rwc", "report": "ro", "impact": "ro"}.get(args.action, "rw")
    uri = Path(args.archive).resolve().as_uri() + "?mode=" + mode
    with closing(sqlite3.connect(uri, uri=True, timeout=15)) as db, db:
        db.execute("PRAGMA foreign_keys = ON")
        db.execute("BEGIN" if mode == "ro" else "BEGIN IMMEDIATE")
        if args.action == "init":
            return initialize(db, initial)
        if db.execute("PRAGMA application_id").fetchone()[0] != APPLICATION_ID:
            raise ValueError("Expected an initialized proof archive")
        statement = db.execute("SELECT body FROM target").fetchone()[0]
        if args.action == "submit":
            body = document(args.file)
            revision = digest(digest(statement) + digest(body))
            db.execute("INSERT OR IGNORE INTO draft VALUES (?, ?)", (revision, body))
            return revision
        if args.action == "review":
            return add_review(db, args)
        if args.action == "depends":
            return add_dependency(db, statement, args.archive, args.used)
        if args.action == "impact":
            return json.dumps(impact(statement, verdict(db)[0], args.scan), indent=2)
        return json.dumps(summarize(db, statement, args.revision, args.archive), indent=2)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archive", help="SQLite file for one statement")
    commands = parser.add_subparsers(dest="action", required=True)
    for action in ("init", "submit"):
        commands.add_parser(action).add_argument("file", help="UTF-8 mathematical text")
    review = commands.add_parser("review")
    review.add_argument("revision")
    review.add_argument("reviewer")
    review.add_argument("verdict", choices=VERDICTS)
    review.add_argument("file", help="UTF-8 account of the inference or objection")
    commands.add_parser("report").add_argument("revision", nargs="?")
    commands.add_parser("depends").add_argument("used", help="archive of a statement this one uses")
    commands.add_parser("impact").add_argument("scan", nargs="+", help="archives to search for users")
    args = parser.parse_args(argv)
    try:
        print(run(args))
    except (OSError, UnicodeError, ValueError, sqlite3.Error) as error:
        print(f"proof archive: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

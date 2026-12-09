#!/usr/bin/env python3
"""Store immutable candidates and attributed reviews for one mathematical statement."""

import argparse
import hashlib
import json
import sqlite3
import sys
from contextlib import closing
from pathlib import Path


APPLICATION_ID = 0x50524631
VERDICTS = ("supported", "defect", "open", "withdrawn")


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


def add_review(db, args):
    require_draft(db, args.revision)
    reviewer = args.reviewer.strip()
    if not reviewer:
        raise ValueError("A reviewer identifier is required")
    finding = document(args.file)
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


def summarize(db, statement, revision):
    if revision is None:
        rows = db.execute("""
            SELECT d.id, COUNT(r.sequence) FROM draft d
            LEFT JOIN review r ON d.id = r.draft_id GROUP BY d.id ORDER BY d.id
        """)
        return {"statement": statement, "candidates": [
            {"id": key, "review_entries": count} for key, count in rows
        ]}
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
    mode = {"init": "rwc", "report": "ro"}.get(args.action, "rw")
    uri = Path(args.archive).resolve().as_uri() + "?mode=" + mode
    with closing(sqlite3.connect(uri, uri=True, timeout=15)) as db, db:
        db.execute("PRAGMA foreign_keys = ON")
        db.execute("BEGIN" if args.action == "report" else "BEGIN IMMEDIATE")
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
        return json.dumps(summarize(db, statement, args.revision), indent=2)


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
    args = parser.parse_args(argv)
    try:
        print(run(args))
    except (OSError, UnicodeError, ValueError, sqlite3.Error) as error:
        print(f"proof archive: {error}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

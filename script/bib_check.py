#!/usr/bin/env python3
"""Check the entries of a .bib file against Crossref and the arXiv API.

An entry with a DOI is looked up at Crossref, an entry with an arXiv id in the arXiv API, and an entry
with only a title is searched at Crossref. The checker reports identifiers that do not resolve and
mismatches of title, first-author surname and year after normalisation (TeX markup, accents, case and
punctuation removed). Exit status: 0 clean, 1 findings (a failed lookup is a finding), 2 usage error.
A resolved entry shows that the work exists, never that it proves what it is cited for.
"""

import argparse
import html
import json
from pathlib import Path
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET


ATOM = "{http://www.w3.org/2005/Atom}"
NEW_ID = r"\d{4}\.\d{4,5}"
OLD_ID = r"[a-z][a-z\-]*(?:\.[A-Z]{2})?/\d{7}"
ARXIV = re.compile(rf"(?:arxiv:\s*|arxiv\.org/(?:abs|pdf)/)({NEW_ID}|{OLD_ID})(?:v\d+)?", re.IGNORECASE)
BARE = re.compile(rf"^({NEW_ID}|{OLD_ID})(?:v\d+)?$")
SKIPPED = {"comment", "preamble"}


class LookupFailed(Exception):
    pass


# ---------------------------------------------------------------- .bib parsing

def parse_bib(text):
    """Return [{"type", "key", "fields"}] with lowercase field names and @string macros expanded."""
    macros, entries, position = {}, [], 0
    while (start := text.find("@", position)) >= 0:
        match = re.compile(r"@\s*([A-Za-z]+)\s*([{(])").match(text, start)
        if not match:
            position = start + 1
            continue
        kind, opener = match[1].lower(), match[2]
        closer = "}" if opener == "{" else ")"
        body_start = match.end()
        end = closing(text, body_start, opener, closer)
        body = text[body_start:end]
        position = end + 1
        if kind in SKIPPED:
            continue
        if kind == "string":
            macros.update(fields(body, macros))
            continue
        key, comma, rest = body.partition(",")
        if not comma or not key.strip():
            raise ValueError(f"Entry without a key near character {start}")
        entries.append({"type": kind, "key": key.strip(), "fields": fields(rest, macros)})
    return entries


def closing(text, index, opener, closer):
    depth = 1
    for position in range(index, len(text)):
        char = text[position]
        if char == "{" or (char == opener and opener != "{"):
            depth += 1
        elif char == "}" or (char == closer and closer != "}"):
            depth -= 1
            if depth == 0:
                return position
    raise ValueError(f"Unbalanced entry starting near character {index}")


def fields(body, macros):
    result, position = {}, 0
    assignment = re.compile(r"\s*,?\s*([A-Za-z][\w\-:.]*)\s*=\s*")
    while position < len(body.rstrip(", \n\t\r")):
        match = assignment.match(body, position)
        if not match:
            raise ValueError(f"Cannot read a field near: {body[position:position + 40]!r}")
        value, position = values(body, match.end(), macros)
        result[match[1].lower()] = value
    return result


def values(body, position, macros):
    parts = []
    while True:
        while position < len(body) and body[position].isspace():
            position += 1
        if position >= len(body):
            raise ValueError("Missing field value")
        char = body[position]
        if char == "{":
            end = closing(body, position + 1, "{", "}")
            parts.append(body[position + 1:end])
            position = end + 1
        elif char == '"':
            depth, end = 0, position + 1
            while end < len(body) and (body[end] != '"' or depth):
                depth += {"{": 1, "}": -1}.get(body[end], 0)
                end += 1
            if end >= len(body):
                raise ValueError("Unterminated quoted value")
            parts.append(body[position + 1:end])
            position = end + 1
        else:
            word = re.compile(r"[^\s,#]+").match(body, position)
            parts.append(macros.get(word[0].lower(), word[0]))
            position = word.end()
        while position < len(body) and body[position].isspace():
            position += 1
        if position < len(body) and body[position] == "#":
            position += 1
            continue
        return "".join(parts), position


# ---------------------------------------------------------------- normalisation

def normalize(text):
    """Lowercase ASCII words of a title or name, without TeX, HTML/MathML tags, accents or punctuation."""
    text = re.sub(r"<[^>]+>", " ", html.unescape(text))
    text = re.sub(r"\\[A-Za-z]+|\\[^A-Za-z\s]", "", text)
    text = text.replace("{", "").replace("}", "")  # {F}ermat is one word
    text = "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))
    return " ".join(re.sub(r"[^0-9a-z]+", " ", text.lower()).split())


def words(text):
    """Split at top-level whitespace, keeping brace groups intact."""
    found, current, depth = [], "", 0
    for char in text:
        depth += {"{": 1, "}": -1}.get(char, 0)
        if char.isspace() and depth == 0:
            if current:
                found.append(current)
            current = ""
        else:
            current += char
    return found + ([current] if current else [])


def surname(authors):
    """Normalised surname of the first author of a BibTeX name list."""
    names = words(authors)
    first = names[:names.index("and")] if "and" in names else names
    joined = " ".join(first)
    depth, cut = 0, None
    for index, char in enumerate(joined):
        depth += {"{": 1, "}": -1}.get(char, 0)
        if char == "," and depth == 0:
            cut = index
            break
    return normalize(joined[:cut] if cut is not None else (first[-1] if first else ""))


def same_person(bib, remote):
    remote = normalize(remote)
    if not bib or not remote:
        return True
    return (bib == remote or remote.endswith(" " + bib) or bib.endswith(" " + remote)
            or bib.split()[-1] == remote.split()[-1])


def year_of(fields_):
    found = re.search(r"\d{4}", fields_.get("year") or fields_.get("date") or "")
    return int(found[0]) if found else None


def doi_of(fields_):
    for value in (fields_.get("doi", ""), fields_.get("url", "")):
        found = re.search(r"(10\.\d{4,9}/\S+)", value.strip())
        if found:
            return found[1].rstrip(".")
    return None


def arxiv_id(fields_):
    prefix = (fields_.get("archiveprefix") or fields_.get("eprinttype") or "arxiv").lower()
    for value in (fields_.get("eprint", "") if prefix == "arxiv" else "", fields_.get("arxiv", "")):
        found = BARE.match(value.strip().removeprefix("arXiv:").strip())
        if found:
            return found[1]
    for name in ("note", "url", "howpublished", "journal", "volume"):
        found = ARXIV.search(fields_.get(name, ""))
        if found:
            return found[1]
    return None


# ---------------------------------------------------------------- remote records

def crossref_record(message):
    title = " ".join(message.get("title") or [])
    titles = {normalize(title)} | {normalize(f"{title} {sub}") for sub in message.get("subtitle") or []}
    authors = message.get("author") or []
    first = next((a for a in authors if a.get("sequence") == "first"), authors[0] if authors else {})
    years = set()
    for key in ("issued", "published-print", "published-online", "published"):
        parts = (message.get(key) or {}).get("date-parts") or [[None]]
        if parts[0] and parts[0][0]:
            years.add(int(parts[0][0]))
    return {"source": "Crossref", "title": title, "titles": titles,
            "name": first.get("family") or first.get("name") or "", "years": years}


def parse_arxiv(feed):
    """Map base arXiv id -> record. A year between the first and the latest version is accepted."""
    records = {}
    for entry in ET.fromstring(feed).iter(ATOM + "entry"):
        ident = re.sub(r"v\d+$", "", (entry.findtext(ATOM + "id") or "").split("/abs/")[-1].strip())
        title = " ".join((entry.findtext(ATOM + "title") or "").split())
        first, last = ((entry.findtext(ATOM + tag) or "0000")[:4] for tag in ("published", "updated"))
        author = entry.find(ATOM + "author")
        records[ident] = {"source": "arXiv", "title": title, "titles": {normalize(title)},
                          "name": author.findtext(ATOM + "name", "") if author is not None else "",
                          "years": set(range(int(first), int(last) + 1))}
    return records


class Online:
    def __init__(self, mailto=None, delay=1.0):
        self.mailto, self.delay, self.last = mailto, delay, 0.0

    def get(self, url):
        time.sleep(max(0.0, self.last + self.delay - time.monotonic()))
        agent = "mathskill-bib-check/1.0" + (f" (mailto:{self.mailto})" if self.mailto else "")
        request = urllib.request.Request(url, headers={"User-Agent": agent})
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                return response.read().decode("utf-8")
        except urllib.error.HTTPError as error:
            if error.code == 404:
                return None
            raise LookupFailed(f"HTTP {error.code} from {url}") from error
        except (OSError, UnicodeError) as error:
            raise LookupFailed(f"{error} for {url}") from error
        finally:
            self.last = time.monotonic()

    def crossref(self, doi):
        body = self.get("https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="/"))
        return None if body is None else json.loads(body)["message"]

    def search(self, title):
        query = urllib.parse.urlencode({"query.bibliographic": title, "rows": 5})
        body = self.get("https://api.crossref.org/works?" + query) or "{}"
        return json.loads(body).get("message", {}).get("items", [])

    def arxiv(self, ids):
        found = {}
        for start in range(0, len(ids), 100):
            chunk = ids[start:start + 100]
            query = urllib.parse.urlencode({"id_list": ",".join(chunk), "max_results": len(chunk)})
            try:
                records = parse_arxiv(self.get("https://export.arxiv.org/api/query?" + query) or "<feed/>")
            except (LookupFailed, ET.ParseError):
                continue  # ids left out are reported as failed lookups
            found.update({ident: records.get(ident) for ident in chunk})
        return found


class Offline:
    """Canned raw responses: {"crossref": {doi: JSON or null}, "arxiv": {id: Atom}, "search": {title: JSON}}."""

    def __init__(self, path):
        self.data = json.loads(Path(path).read_text(encoding="utf-8"))
        if not isinstance(self.data, dict):
            raise ValueError("The offline file must hold a JSON object")

    def canned(self, group, key):
        table = self.data.get(group, {})
        if key not in table:
            raise LookupFailed(f"no canned {group} response for {key}")
        return table[key]

    def crossref(self, doi):
        body = self.canned("crossref", doi.lower())
        return None if body is None else body["message"]

    def search(self, title):
        return self.canned("search", normalize(title)).get("message", {}).get("items", [])

    def arxiv(self, ids):
        found = {}
        for ident in ids:
            if ident in self.data.get("arxiv", {}):
                found[ident] = parse_arxiv(self.data["arxiv"][ident]).get(ident)
        return found


# ---------------------------------------------------------------- comparison

def check_entry(entry, source, arxiv_found):
    data, findings, records = entry["fields"], [], []
    doi, ident, title = doi_of(data), arxiv_id(data), data.get("title", "")
    if doi:
        try:
            message = source.crossref(doi)
        except LookupFailed as error:
            findings.append(("LOOKUP FAILED", str(error)))
        else:
            if message is None:
                findings.append(("UNRESOLVED", f"DOI {doi} not found at Crossref"))
            else:
                records.append(crossref_record(message))
    if ident:
        if ident not in arxiv_found:
            findings.append(("LOOKUP FAILED", f"no arXiv API answer for {ident}"))
        elif arxiv_found[ident] is None:
            findings.append(("UNRESOLVED", f"arXiv id {ident} not in the arXiv API"))
        else:
            records.append(arxiv_found[ident])
    if not doi and not ident:
        if not title:
            return [("UNCHECKED", "no DOI, arXiv id or title")]
        try:
            items = source.search(title)
        except LookupFailed as error:
            return [("LOOKUP FAILED", str(error))]
        matches = [r for r in map(crossref_record, items) if normalize(title) in r["titles"]]
        if not matches:
            return [("UNRESOLVED", f"no Crossref work with the title {' '.join(title.split())!r}")]
        records.append(matches[0])
    bib_name, bib_year = surname(data.get("author", "")), year_of(data)
    for record in records:
        if title and normalize(title) not in record["titles"]:
            findings.append(("TITLE", f"bib {' '.join(title.split())!r}, {record['source']} {record['title']!r}"))
        if data.get("author") and not same_person(bib_name, record["name"]):
            findings.append(("AUTHOR", f"bib first author {bib_name!r}, {record['source']} {record['name']!r}"))
    if bib_year and records and not any(bib_year in record["years"] for record in records):
        found = "; ".join(f"{r['source']} {min(r['years'])}" + (f"-{max(r['years'])}" if len(r["years"]) > 1 else "")
                          for r in records if r["years"])
        findings.append(("YEAR", f"bib {bib_year}, {found}"))
    return findings


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("bib", type=Path, help="BibTeX file")
    parser.add_argument("--offline", type=Path, help="JSON file of canned responses (no network)")
    parser.add_argument("--mailto", help="contact address sent to Crossref (polite pool)")
    parser.add_argument("--delay", type=float, default=3.0, help="seconds between requests (default 3)")
    args = parser.parse_args(argv)
    try:
        entries = parse_bib(args.bib.read_text(encoding="utf-8-sig"))
        source = Offline(args.offline) if args.offline else Online(args.mailto, args.delay)
    except (OSError, UnicodeError, ValueError) as error:
        print(f"bib check: {error}", file=sys.stderr)
        return 2
    ids = sorted({ident for entry in entries if (ident := arxiv_id(entry["fields"]))})
    arxiv_found = source.arxiv(ids) if ids else {}
    total = 0
    for entry in entries:
        for kind, detail in check_entry(entry, source, arxiv_found):
            total += 1
            print(f"{entry['key']}: {kind} {detail}")
    print(f"{len(entries)} entries checked, {total} findings")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())

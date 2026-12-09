#!/usr/bin/env python3
"""Validate a mathematical dependency map and optionally write an offline viewer."""

import argparse
import html
import json
import re
import sys
from graphlib import CycleError, TopologicalSorter
from pathlib import Path


def unique_fields(pairs):
    fields = {}
    for key, value in pairs:
        if key in fields:
            raise ValueError(f"duplicate key: {key}")
        fields[key] = value
    return fields


def has_text(value):
    return isinstance(value, str) and bool(value.strip())


def check(data):
    if not isinstance(data, dict) or set(data) != {"target", "claims"}:
        raise ValueError("the map needs exactly target and claims")
    target, claims = data["target"], data["claims"]
    if not isinstance(claims, dict) or not isinstance(target, str) or target not in claims:
        raise ValueError("target must name an entry in claims")
    graph = {}
    for key, claim in claims.items():
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_-]*", key):
            raise ValueError(f"invalid claim ID: {key!r}")
        if not isinstance(claim, dict) or set(claim) - {"statement", "status", "needs"}:
            raise ValueError(f"{key}: expected a claim with statement, status and optional needs")
        status = claim.get("status")
        if status not in ("premise", "lemma", "gap") or not has_text(claim.get("statement")):
            raise ValueError(f"{key}: missing statement or invalid status")
        needs = claim.get("needs", {})
        if not isinstance(needs, dict) or (status == "premise" and needs):
            raise ValueError(f"{key}: needs must be an object and premises cannot depend on other entries")
        for parent, reason in needs.items():
            if parent not in claims or not has_text(reason):
                raise ValueError(f"{key}: {parent!r} must name a claim and have a reason")
        graph[key] = tuple(needs)
    try:
        order = list(TopologicalSorter(graph).static_order())
    except CycleError as error:
        raise ValueError("dependency cycle: " + " -> ".join(error.args[1])) from error
    relevant = {target}
    for key in reversed(order):
        if key in relevant:
            relevant.update(graph[key])
    return {
        "order": [key for key in order if key in relevant],
        "gaps": [key for key in order if key in relevant and claims[key]["status"] == "gap"],
        "outside_target": sorted(set(claims) - relevant),
    }


def render(data, result):
    esc = html.escape
    claims = data["claims"]
    users = {key: {} for key in claims}
    for child, claim in claims.items():
        for parent, reason in claim.get("needs", {}).items():
            users[parent][child] = reason

    def links(entries):
        return "<ul>" + "".join(
            f'<li><a href="#claim-{esc(key)}">{esc(key)}</a> — {esc(reason)}</li>'
            for key, reason in entries.items()
        ) + "</ul>"

    target = data["target"]
    page = [
        '<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Mathematical dependencies</title>',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        '<style>body{max-width:48rem;margin:auto;padding:1rem;font:1rem/1.5 system-ui}'
        'article{padding:.5rem}article:target{outline:2px solid currentColor}</style></head><body>',
        f'<main><h1>Dependencies of <a href="#claim-{esc(target)}">{esc(target)}</a></h1>',
    ]
    for key in result["order"] + result["outside_target"]:
        claim = claims[key]
        page.append(f'<article id="claim-{esc(key)}"><h2>{esc(key)} ({esc(claim["status"])})</h2>'
                    f'<p>{esc(claim["statement"])}</p>')
        if claim.get("needs"):
            page.append("<h3>Uses</h3>" + links(claim["needs"]))
        if users[key]:
            page.append("<h3>Used by</h3>" + links(users[key]))
        page.append("</article>")
    return "\n".join(page + ["</main></body></html>"]) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("map", type=Path)
    parser.add_argument("--html", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.map.read_text(encoding="utf-8-sig"), object_pairs_hook=unique_fields)
        result = check(data)
        if args.html:
            if args.html.exists() and args.html.samefile(args.map):
                raise ValueError("the viewer needs a different file from the source map")
            args.html.write_text(render(data, result), encoding="utf-8")
        print(json.dumps(result, indent=2))
    except (OSError, UnicodeError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

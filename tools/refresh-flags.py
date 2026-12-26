#!/usr/bin/env python3
"""Refresh conjecture claim flags from the live Anthropic catalogue.

Anthropic marks an entry with is_work_active once it has selected an
application for that conjecture or has begun testing it itself. From that
point the site stops accepting new applications for the entry, so a match
we recommend is dead. The flags move, and faster than you would expect:
18 of 270 entries were closed on 17 December 2026 and 29 were closed nine
days later.

This script rewrites two things in place and reports what changed:

  data/conjectures.json   the per-row "bt" field, read by the catalogue table
  conjectures.html        the CLAIMED array and the "claim status checked" line

Run it from the repository root, then commit whatever it changed:

    python3 tools/refresh-flags.py
    git add data/conjectures.json conjectures.html
    git commit -m "Refresh conjecture claim flags"

It touches nothing else, and it exits non-zero without writing if the live
catalogue cannot be read or looks malformed, so a failed run leaves the
repository exactly as it was.
"""

import datetime
import json
import pathlib
import re
import sys
import urllib.request

INDEX_URL = "https://conjectures.claude.com/data/index.json"
ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "conjectures.json"
PAGE = ROOT / "conjectures.html"


def die(msg):
    print(f"refresh-flags: {msg}", file=sys.stderr)
    sys.exit(1)


def fetch_active():
    """Return the sorted set of entry numbers Anthropic has marked active."""
    try:
        req = urllib.request.Request(
            INDEX_URL, headers={"User-Agent": "nyu-micro-grants/refresh-flags"}
        )
        with urllib.request.urlopen(req, timeout=60) as r:
            payload = json.load(r)
    except Exception as exc:
        die(f"could not read {INDEX_URL} ({exc})")

    entries = payload.get("conjectures")
    if not isinstance(entries, list) or not entries:
        die("live index has no 'conjectures' list; the format may have changed")
    if len(entries) < 200:
        die(f"live index returned only {len(entries)} entries, which looks wrong")

    active = sorted(int(e["id"]) for e in entries if e.get("is_work_active"))
    return active, len(entries)


def main():
    if not DATA.exists() or not PAGE.exists():
        die("run this from the repository root")

    active, total = fetch_active()
    aset = set(active)
    today = datetime.date.today().strftime("%-d %B %Y")

    rows = json.loads(DATA.read_text(encoding="utf8"))
    before = sorted(r["n"] for r in rows if r.get("bt"))
    for r in rows:
        r["bt"] = r["n"] in aset
    DATA.write_text(
        json.dumps(rows, ensure_ascii=False, separators=(",", ":")), encoding="utf8"
    )

    page = PAGE.read_text(encoding="utf8")
    n_sub = 0
    page, k = re.subn(
        r"var CLAIMED = \[[^\]]*\];", "var CLAIMED = " + json.dumps(active) + ";", page
    )
    n_sub += k
    page, k = re.subn(
        r"Claim status checked [^,]+, when \d+ of the \d+ entries were closed\.",
        f"Claim status checked {today}, when {len(active)} of the {total} entries were closed.",
        page,
    )
    n_sub += k
    page, k = re.subn(
        r"(work under way, as of )[^.]+\.", r"\g<1>" + today + ".", page, count=1
    )
    n_sub += k
    if n_sub < 3:
        die(
            f"only {n_sub} of 3 markers found in conjectures.html; "
            "data file was updated but the page was not rewritten"
        )
    PAGE.write_text(page, encoding="utf8")

    added = sorted(aset - set(before))
    removed = sorted(set(before) - aset)
    print(f"checked {total} entries, {len(active)} now closed (was {len(before)})")
    print(f"  newly closed: {added if added else 'none'}")
    if removed:
        print(f"  reopened:     {removed}")
    if added or removed:
        print("\nReview the per-faculty matches: a newly closed entry that someone")
        print("was pointed at now needs a replacement, not just a strikethrough.")


if __name__ == "__main__":
    main()

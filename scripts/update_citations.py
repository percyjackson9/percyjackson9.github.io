#!/usr/bin/env python3
"""Refresh _data/citations.yml with my current citation numbers.

Runs weekly from .github/workflows/citations.yml. It tries Google Scholar
first (via the `scholarly` library, which reads the public profile page,
since Scholar has no official API). Google often blocks automated visits
from cloud machines, so if that fails it falls back to OpenAlex, which has
an official API (set the OPENALEX_API_KEY repository secret to use a free
key). If both fail, the file is left untouched and the site keeps showing
the last good numbers.
"""

import datetime as dt
import os
import signal
import sys
from pathlib import Path

import requests
import yaml

SCHOLAR_ID = "niXpFmgAAAAJ"
ORCID = "0000-0001-7924-2990"
DATA_FILE = Path(__file__).resolve().parent.parent / "_data" / "citations.yml"
SCHOLAR_TIMEOUT = 120  # seconds; scholarly can hang on a CAPTCHA page
# If Scholar is blocked, keep Scholar numbers younger than this rather than
# switching to OpenAlex (whose counts are lower), so the figures do not bounce.
KEEP_SCHOLAR_DAYS = 60
MAX_PAPERS = 25  # papers kept for the h-index staircase chart


class Timeout(Exception):
    pass


def _alarm(signum, frame):
    raise Timeout()


def from_scholar():
    from scholarly import scholarly

    signal.signal(signal.SIGALRM, _alarm)
    signal.alarm(SCHOLAR_TIMEOUT)
    try:
        author = scholarly.search_author_id(SCHOLAR_ID)
        author = scholarly.fill(
            author,
            sections=["indices", "counts", "publications"],
            sortby="citedby",
            publication_limit=MAX_PAPERS,
        )
    finally:
        signal.alarm(0)
    papers = []
    for p in author.get("publications", [])[:MAX_PAPERS]:
        bib = p.get("bib", {})
        pid = p.get("author_pub_id", "")
        papers.append({
            "title": str(bib.get("title", "")).strip(),
            "year": _int_or_none(bib.get("pub_year")),
            "citations": int(p.get("num_citations", 0)),
            "url": (
                "https://scholar.google.com/citations?view_op=view_citation"
                f"&citation_for_view={pid}" if pid else None
            ),
        })
    return {
        "citations": int(author.get("citedby", 0)),
        "citations_5y": _int_or_none(author.get("citedby5y")),
        "h_index": int(author.get("hindex", 0)),
        "h_index_5y": _int_or_none(author.get("hindex5y")),
        "i10_index": int(author.get("i10index", 0)),
        "i10_index_5y": _int_or_none(author.get("i10index5y")),
        "per_year": _per_year(author.get("cites_per_year", {})),
        "papers": sorted([p for p in papers if p["title"]], key=lambda p: -p["citations"]),
        "source": "Google Scholar",
        "source_url": f"https://scholar.google.com/citations?user={SCHOLAR_ID}",
    }


def _int_or_none(v):
    try:
        return int(v)
    except (TypeError, ValueError):
        return None


def _per_year(d):
    """{year: count} -> [{'year': y, 'count': c}, ...] sorted, gaps filled with 0."""
    d = {int(y): int(c) for y, c in d.items()}
    if not d:
        return []
    return [{"year": y, "count": d.get(y, 0)} for y in range(min(d), max(d) + 1)]


def from_openalex():
    params = {}
    key = os.environ.get("OPENALEX_API_KEY", "").strip()
    if key:
        params["api_key"] = key
    r = requests.get(
        f"https://api.openalex.org/authors/orcid:{ORCID}", params=params, timeout=30
    )
    r.raise_for_status()
    a = r.json()
    stats = a.get("summary_stats") or {}
    author_id = str(a.get("id", "")).rsplit("/", 1)[-1]
    papers = []
    if author_id:
        try:
            w = requests.get(
                "https://api.openalex.org/works",
                params={**params, "filter": f"author.id:{author_id}",
                        "sort": "cited_by_count:desc", "per_page": MAX_PAPERS},
                timeout=30,
            )
            w.raise_for_status()
            for p in w.json().get("results", []):
                papers.append({
                    "title": str(p.get("display_name") or "").strip(),
                    "year": _int_or_none(p.get("publication_year")),
                    "citations": int(p.get("cited_by_count", 0)),
                    "url": p.get("doi") or p.get("id"),
                })
        except Exception as e:
            print(f"OpenAlex: could not list top papers ({type(e).__name__}: {e})")
    return {
        "citations": int(a.get("cited_by_count", 0)),
        "citations_5y": None,
        "h_index": int(stats.get("h_index", 0)),
        "h_index_5y": None,
        "i10_index": int(stats.get("i10_index", 0)),
        "i10_index_5y": None,
        "per_year": _per_year({c["year"]: c.get("cited_by_count", 0)
                               for c in a.get("counts_by_year", [])}),
        "papers": sorted([p for p in papers if p["title"]], key=lambda p: -p["citations"]),
        "source": "OpenAlex",
        "source_url": a.get("id", f"https://openalex.org/authors/orcid:{ORCID}"),
    }


def looks_valid(new, old):
    """Reject obviously broken results (e.g. a half-parsed page)."""
    if new["citations"] <= 0 or new["h_index"] <= 0:
        return False, "zero citations or h-index"
    if new["h_index"] > new["citations"]:
        return False, "h-index larger than citation count"
    # Citations almost never fall; a big drop from the same source means a bad read.
    if old and old.get("source") == new["source"]:
        if new["citations"] < 0.8 * int(old.get("citations", 0)):
            return False, f"citations fell from {old['citations']} to {new['citations']}"
    return True, ""


def scholar_is_recent(old):
    if not old or old.get("source") != "Google Scholar":
        return False
    try:
        age = dt.date.today() - dt.date.fromisoformat(str(old.get("updated")))
    except ValueError:
        return False
    return age.days < KEEP_SCHOLAR_DAYS


def main():
    old = yaml.safe_load(DATA_FILE.read_text()) if DATA_FILE.exists() else None

    for name, fetch in (("Google Scholar", from_scholar), ("OpenAlex", from_openalex)):
        if name == "OpenAlex" and scholar_is_recent(old):
            print("Keeping the recent Google Scholar numbers instead of using OpenAlex.")
            return 0
        try:
            new = fetch()
        except Exception as e:  # network error, CAPTCHA, timeout, parse error
            print(f"{name}: failed ({type(e).__name__}: {e})")
            print(f"::warning::{name} fetch failed: {type(e).__name__}")
            continue
        ok, why = looks_valid(new, old)
        if not ok:
            print(f"{name}: ignored result {new} ({why})")
            print(f"::warning::{name} result ignored: {why}")
            continue
        new["updated"] = dt.date.today().isoformat()
        DATA_FILE.write_text(
            "# Written by scripts/update_citations.py (weekly GitHub Action).\n"
            + yaml.safe_dump(new, sort_keys=False)
        )
        print(f"{name}: wrote {new}")
        return 0

    print("No source worked this time; keeping the existing numbers.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

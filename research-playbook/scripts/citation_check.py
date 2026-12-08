#!/usr/bin/env python3
"""Citation recall, precision, and critical-claim checks from a claim-to-source ledger.

Usage:
  citation_check.py example            Print a JSON ledger template.
  citation_check.py LEDGER.json        Print a report.
    --json                             Print the report as JSON.
    --strict                           Exit 1 if any critical claim FAILS.

Ledger format (JSON):
  sources: {id: {title, type: primary|secondary|tertiary, origin, lateral_read: true|false}}
  claims:  [{id, text, critical: bool, verified_original: bool,
             citations: [{source, status, quote}]}]
  status:  supports | partial | topic_only | contradicts | unchecked

Definitions (from the ALCE study, as used in the article this skill follows):
  Citation recall     how comprehensively the claims are supported by the cited sources.
  Citation precision  how relevant and necessary each citation is to its claim.
Here both are computed from the ratings you enter: this script does not read sources.

Critical-claim checks:
  FAIL  no citation rated supports; any citation rated contradicts; not verified against the original
  WARN  supports rest on a single origin; no primary source among the supports;
        a supporting source has no lateral read

Standard library only.
"""

import argparse
import json
import sys

STATUSES = ("supports", "partial", "topic_only", "contradicts", "unchecked")

EXAMPLE = {
    "sources": {
        "S1": {"title": "Industry report A", "type": "secondary", "origin": "O1", "lateral_read": True},
        "S2": {"title": "News article quoting report A", "type": "tertiary", "origin": "O1", "lateral_read": False},
        "S3": {"title": "Original survey dataset", "type": "primary", "origin": "O1", "lateral_read": True},
        "S4": {"title": "Academic study, different data", "type": "primary", "origin": "O2", "lateral_read": True},
        "S5": {"title": "Overview of the market", "type": "tertiary", "origin": "O3", "lateral_read": True},
    },
    "claims": [
        {
            "id": "C1",
            "text": "Churn doubled after the price change.",
            "critical": True,
            "verified_original": True,
            "citations": [
                {"source": "S1", "status": "supports", "quote": "p.12: churn rose from 3% to 6.1%"},
                {"source": "S2", "status": "supports", "quote": "repeats the report figure"},
                {"source": "S3", "status": "supports", "quote": "table 4"},
            ],
        },
        {
            "id": "C2",
            "text": "Churn rose because of the price change, not seasonality.",
            "critical": True,
            "verified_original": False,
            "citations": [
                {"source": "S5", "status": "topic_only", "quote": "discusses churn in general"},
            ],
        },
        {
            "id": "C3",
            "text": "The market is growing.",
            "critical": False,
            "verified_original": False,
            "citations": [],
        },
        {
            "id": "C4",
            "text": "Price sensitivity is higher in small accounts.",
            "critical": True,
            "verified_original": True,
            "citations": [
                {"source": "S4", "status": "supports", "quote": "section 5.2"},
                {"source": "S1", "status": "partial", "quote": "only for one region"},
            ],
        },
    ],
}


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as e:
        sys.exit(f"error: cannot read ledger: {e}")
    if not isinstance(data, dict) or not isinstance(data.get("claims"), list):
        sys.exit("error: ledger needs a 'claims' list")
    data.setdefault("sources", {})
    return data


def validate(data):
    problems = []
    seen = set()
    for c in data["claims"]:
        cid = c.get("id", "?")
        if cid in seen:
            problems.append(f"duplicate claim id {cid}")
        seen.add(cid)
        for cit in c.get("citations", []):
            if cit.get("status") not in STATUSES:
                problems.append(f"{cid}: status '{cit.get('status')}' is not one of {', '.join(STATUSES)}")
            if cit.get("source") not in data["sources"]:
                problems.append(f"{cid}: source '{cit.get('source')}' is not in sources")
    return problems


def pct(n, d):
    return None if d == 0 else round(100.0 * n / d, 1)


def analyze(data):
    sources = data["sources"]
    claims = data["claims"]
    all_cits = [(c, cit) for c in claims for cit in c.get("citations", [])]
    checked = [(c, cit) for c, cit in all_cits if cit["status"] != "unchecked"]

    def has(c, *st):
        return any(cit["status"] in st for cit in c.get("citations", []))

    recall_full = sum(1 for c in claims if has(c, "supports"))
    recall_any = sum(1 for c in claims if has(c, "supports", "partial"))
    prec_full = sum(1 for _, cit in checked if cit["status"] == "supports")
    prec_any = sum(1 for _, cit in checked if cit["status"] in ("supports", "partial"))

    critical = []
    for c in claims:
        if not c.get("critical"):
            continue
        sup = [cit for cit in c.get("citations", []) if cit["status"] == "supports"]
        sup_src = [sources.get(cit["source"], {}) for cit in sup]
        origins = {s.get("origin") or f"src:{cit['source']}" for s, cit in zip(sup_src, sup)}
        fails, warns = [], []
        if not sup:
            fails.append("no citation rated supports")
        if has(c, "contradicts"):
            fails.append("a citation contradicts the claim")
        if not c.get("verified_original"):
            fails.append("not verified against the original data")
        if sup and len(origins) < 2:
            warns.append(f"supports rest on a single origin ({len(sup)} source(s))")
        if sup and not any(s.get("type") == "primary" for s in sup_src):
            warns.append("no primary source among the supports")
        no_lat = [cit["source"] for s, cit in zip(sup_src, sup) if not s.get("lateral_read")]
        if no_lat:
            warns.append("no lateral read for " + ", ".join(sorted(set(no_lat))))
        critical.append({
            "id": c["id"], "text": c.get("text", ""),
            "result": "FAIL" if fails else ("WARN" if warns else "OK"),
            "fails": fails, "warns": warns, "origins": len(origins),
        })

    return {
        "claims": len(claims),
        "citations": len(all_cits),
        "citations_checked": len(checked),
        "recall_supports_pct": pct(recall_full, len(claims)),
        "recall_supports_or_partial_pct": pct(recall_any, len(claims)),
        "precision_supports_pct": pct(prec_full, len(checked)),
        "precision_supports_or_partial_pct": pct(prec_any, len(checked)),
        "uncited_claims": [c["id"] for c in claims if not c.get("citations")],
        "topic_only": [f"{c['id']}:{cit['source']}" for c, cit in all_cits if cit["status"] == "topic_only"],
        "contradicts": [f"{c['id']}:{cit['source']}" for c, cit in all_cits if cit["status"] == "contradicts"],
        "unchecked": [f"{c['id']}:{cit['source']}" for c, cit in all_cits if cit["status"] == "unchecked"],
        "critical": critical,
    }


def fmt(x):
    return "n/a" if x is None else f"{x}%"


def report(r):
    out = []
    out.append(f"Claims: {r['claims']}   Citations: {r['citations']} ({r['citations_checked']} checked)")
    out.append("")
    out.append(f"Citation recall     {fmt(r['recall_supports_pct'])} of claims have a supporting citation "
               f"({fmt(r['recall_supports_or_partial_pct'])} counting partial)")
    out.append(f"Citation precision  {fmt(r['precision_supports_pct'])} of checked citations support their claim "
               f"({fmt(r['precision_supports_or_partial_pct'])} counting partial)")
    out.append("")
    for label, key in (("Uncited claims", "uncited_claims"), ("Topic-only citations (claim:source)", "topic_only"),
                       ("Contradicting citations", "contradicts"), ("Unchecked citations", "unchecked")):
        out.append(f"{label}: {', '.join(r[key]) if r[key] else 'none'}")
    out.append("")
    out.append("Critical claims")
    if not r["critical"]:
        out.append("  none marked critical")
    for c in r["critical"]:
        out.append(f"  {c['result']:<4} {c['id']}  {c['text']}  [origins among supports: {c['origins']}]")
        for f in c["fails"]:
            out.append(f"         FAIL: {f}")
        for w in c["warns"]:
            out.append(f"         warn: {w}")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser(description="Citation recall/precision and critical-claim checks.")
    ap.add_argument("ledger", help="ledger JSON path, or 'example' to print a template")
    ap.add_argument("--json", action="store_true", help="print the report as JSON")
    ap.add_argument("--strict", action="store_true", help="exit 1 if any critical claim fails")
    a = ap.parse_args()

    if a.ledger == "example":
        print(json.dumps(EXAMPLE, indent=2))
        return 0
    data = load(a.ledger)
    problems = validate(data)
    if problems:
        sys.exit("error: invalid ledger:\n  " + "\n  ".join(problems))
    r = analyze(data)
    print(json.dumps(r, indent=2) if a.json else report(r))
    if a.strict and any(c["result"] == "FAIL" for c in r["critical"]):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

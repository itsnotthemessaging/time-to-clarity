#!/usr/bin/env python3
"""credibility_eval.py v0.3 — Credibility Index scored from a claim ledger.

v0.2 scored signals its detectors found in page text. Those detectors were tuned
to security-vendor pages and missed or miscounted signals on other sites, so
every report needed hand corrections. v0.3 moves the judgment into a ledger: a
JSON file listing every claim and signal, where it appears, and whether it was
verified. The scorer is pure arithmetic over that ledger, so two people with the
same ledger get the same score, and every point traces to a row.

    python3 credibility_eval.py LEDGER.json [LEDGER2.json ...] [--md out.md] [--json out.json]

Components (weights sum to 100)
-------------------------------
Proof         35  Tiered claim points with diminishing returns (no hard cap):
                    third_party (independently verifiable, verified)        3.0
                    outcome attributed to a named customer or person        1.5
                    outcome unattributed or attributed to a role only       0.5
                    voice with name, role and company (qualitative)         0.5
                    voice with role and company, no name                    0.25
                    voice with role only                                    0
                  score/10 = 10 * (1 - exp(-raw / 6))
Consistency   10  Starts at 10. Deductions:
                    contradiction with an outside source                  -4 each
                    figure misrendered for crawlers (e.g. "0%")           -3 each, max -6
                    figure split from its label across elements           -1.5 each, max -3
                    promise the page doesn't keep (label vs destination)  -2 each
                    stale claim                                            -2 each
Candor        15  Visible scope limit or specific objection answer 2.5 each,
                  behind a click 1.25, cap 7.5; unflattering result or
                  disclosed sponsorship +2.5. Out of 10.
Transparency  15  Four slots, 2.5 each (partial = 1.25). Sales-led equivalents count:
                    price    published price, or a price range / rate
                    docs     product docs, published methodology, or an ungated sample report
                    access   trial / self-serve, or published engagement scope and terms
                    external review sites linked, or a trust center (SOC 2, pentest reports)
Specificity   15  Concrete specifics per 1,000 words (numbers with units, named
                  mechanisms, stated scope; named integrations count, max 3).
                  score/10 = min(10, density / 1.2)
Restraint     10  10 - 2 x unsupported vendor claims per 1,000 words - 3 x fear appeals.
                  Customer quotes are not vendor claims.

Per-1,000-word rates divide by max(words, 1000), so a short page isn't punished
for being short.

Two views
---------
surfaced   what a buyer meets on the scored page: visible = 1, behind a click = 0.5,
           off the page = 0.
available  everything the company has published or earned anywhere, all at full weight.
The gap between them is reported as the evidence gap.
"""
import argparse, json, math, sys

VERSION = "0.3.0"
WEIGHTS = {"proof": 35, "consistency": 10, "candor": 15, "transparency": 15, "specificity": 15, "restraint": 10}
VIS = {"surfaced": {"visible": 1.0, "click": 0.5, "offsite": 0.0},
       "available": {"visible": 1.0, "click": 1.0, "offsite": 1.0}}


def proof_points(c):
    t, a = c["type"], c.get("attribution", "none")
    if t == "third_party":
        return 3.0 if c.get("verified") is True else 0.0     # unverified or contradicted: no credit
    if t == "outcome":
        return 1.5 if a in ("named", "company") else 0.5
    if t == "voice":
        return {"named": 0.5, "company": 0.25}.get(a, 0.0)
    raise ValueError(f"unknown proof type {t!r}")


def score_view(L, view):
    w = VIS[view]
    words = max(L["words"], 1000)
    out = {}

    # Proof
    rows = [(c, proof_points(c) * w[c["where"]]) for c in L["proof"]]
    raw = sum(p for _, p in rows)
    out["proof"] = dict(raw=round(raw, 2), score=10 * (1 - math.exp(-raw / 6)),
                        rows=[dict(claim=c["claim"], points=round(p, 2)) for c, p in rows if p])

    # Consistency (applies to the page as published; same in both views)
    ded = {"contradiction": 0, "misrender": 0, "split": 0, "promise": 0, "stale": 0}
    for i in L.get("consistency", []):
        ded[i["kind"]] += {"contradiction": 4, "misrender": 3, "split": 1.5, "promise": 2, "stale": 2}[i["kind"]]
    ded["misrender"] = min(ded["misrender"], 6)
    ded["split"] = min(ded["split"], 3)
    out["consistency"] = dict(score=max(0.0, 10 - sum(ded.values())), deductions=ded)

    # Candor
    pts = 0.0
    bonus = 0.0
    for s in L.get("candor", []):
        m = w[s["where"]]
        if s["kind"] == "unflattering":
            bonus += 2.5 * m
        else:
            pts += 2.5 * m                     # visible 2.5, behind a click 1.25 (surfaced view)
    out["candor"] = dict(score=min(10.0, min(7.5, pts) + bonus))

    # Transparency
    tpts = 0.0
    for slot in ("price", "docs", "access", "external"):
        e = L["transparency"].get(slot, {"level": "none"})
        lvl = {"full": 2.5, "partial": 1.25, "none": 0}[e["level"]]
        if view == "surfaced" and e.get("where") == "offsite":
            lvl = 0
        if view == "available" and "available_level" in e:
            lvl = {"full": 2.5, "partial": 1.25, "none": 0}[e["available_level"]]
        tpts += lvl
    out["transparency"] = dict(score=tpts)

    # Specificity
    n_int = 0
    n = 0.0
    for s in L.get("specifics", []):
        m = w[s["where"]]
        if not m:
            continue
        if s["kind"] == "integration":
            if n_int >= 3:
                continue
            n_int += 1
        n += m
    dens = n / words * 1000
    out["specificity"] = dict(count=n, per_1k=round(dens, 1), score=min(10.0, dens / 1.2))

    # Restraint (scored page only)
    r = L.get("restraint", {})
    uns = len(r.get("unsupported", []))
    fear = len(r.get("fear", []))
    out["restraint"] = dict(unsupported=uns, per_1k=round(uns / words * 1000, 2),
                            score=max(0.0, 10 - 2 * uns / words * 1000 - 3 * fear))

    total = sum(out[k]["score"] / 10 * WEIGHTS[k] for k in WEIGHTS)
    out["total"] = round(total, 1)
    for k in WEIGHTS:
        out[k]["points"] = round(out[k]["score"] / 10 * WEIGHTS[k], 1)
        out[k]["score"] = round(out[k]["score"], 2)
    return out


def run(L):
    s, a = score_view(L, "surfaced"), score_view(L, "available")
    return dict(vendor=L["vendor"], url=L["url"], as_of=L["as_of"], version=VERSION,
                surfaced=s, available=a, evidence_gap=round(a["total"] - s["total"], 1),
                v02=L.get("v02_total"))


def md(results):
    names = {"proof": "Proof", "consistency": "Consistency", "candor": "Candor",
             "transparency": "Transparency", "specificity": "Specificity", "restraint": "Restraint"}
    L = ["# Credibility Index v0.3", ""]
    L += ["| Vendor | Homepage (surfaced) | All checked evidence | Evidence gap |", "| --- | --- | --- | --- |"]
    for r in results:
        L.append(f"| {r['vendor']} | {r['surfaced']['total']} | "
                 f"{r['available']['total']} | {r['evidence_gap']} |")
    for r in results:
        L += ["", f"## {r['vendor']}", "", "| Component | Weight | Homepage (0–10) | Points: homepage | Points: all checked evidence |",
              "| --- | --- | --- | --- | --- |"]
        for k in WEIGHTS:
            L.append(f"| {names[k]} | {WEIGHTS[k]} | {r['surfaced'][k]['score']} | {r['surfaced'][k]['points']} | "
                     f"{r['available'][k]['points']} |")
        L.append(f"| **Total** | 100 | | **{r['surfaced']['total']}** | **{r['available']['total']}** |")
    return "\n".join(L) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("ledgers", nargs="+")
    ap.add_argument("--md")
    ap.add_argument("--json")
    a = ap.parse_args()
    results = [run(json.load(open(p))) for p in a.ledgers]
    for r in results:
        print(f"{r['vendor']:<16} homepage {r['surfaced']['total']:>5}  "
              f"all checked evidence {r['available']['total']:>5}  gap {r['evidence_gap']:>5}")
    if a.md:
        open(a.md, "w").write(md(results))
    if a.json:
        json.dump(results, open(a.json, "w"), indent=2)


if __name__ == "__main__":
    sys.exit(main())

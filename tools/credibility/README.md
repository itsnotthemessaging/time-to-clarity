# Credibility Index v0.3

Scores a vendor's credibility from a **claim ledger**: a JSON file listing every proof claim and signal, where it appears and whether it was verified. The scorer is arithmetic over the ledger. The judgment (what counts as a claim, which tier, visible or not) lives in the ledger, where anyone can read and challenge it.

```
python3 credibility_eval.py ../../examples/example_ledger.json --md results.md --json results.json
```

## What changed from v0.2

| v0.2 problem | v0.3 change |
| --- | --- |
| Unattributed numbers earned the same as attributed ones | Proof is tiered: unattributed outcome 0.5, named-customer outcome 1.5, verified third-party result 3 |
| Hard caps hid differences (a misrendered "0%" barely moved the score) | Diminishing returns: proof = 10 × (1 − e^(−raw/6)); a new Consistency component deducts for misrendered figures |
| No penalty for claims that contradict outside sources | Consistency (10): −4 per contradiction, −3 per misrendered figure (max −6), −1.5 per split figure (max −3), −2 per broken promise or stale claim |
| Transparency credited only self-serve SaaS signals | Four slots with sales-led equivalents: price or range; docs, methodology or ungated sample; trial or published engagement terms; review sites or trust center |
| Expertise rewarded jargon and needed a vocabulary list per site | Specificity counts concrete specifics (numbers with units, mechanisms, stated scope; integrations max 3) per 1,000 words |
| Per-1,000-word rates punished short pages | Rates divide by max(words, 1000) |
| Customer quotes counted as vendor superlatives | Restraint counts vendor claims only |
| Detectors missed signals and needed hand fixes | Every signal is a ledger row; the score traces to rows |
| Evidence off the homepage was invisible | Two views: **surfaced** (visible 1, behind a click 0.5, off the page 0) and **all checked evidence** (every source that was opened and verified, at full weight; list the sources in the report); the difference is the **evidence gap** |

Weights: Proof 35, Consistency 10, Candor 15, Transparency 15, Specificity 15, Restraint 10.

## Ledger format

```json
{
  "vendor": "Name", "url": "https://…", "as_of": "YYYY-MM-DD", "words": 1505,
  "proof": [
    {"claim": "…", "type": "outcome | voice | third_party",
     "attribution": "none | role | company | named",
     "where": "visible | click | offsite", "verified": true, "source": "https://…"}
  ],
  "consistency": [{"issue": "…", "kind": "contradiction | misrender | split | promise | stale"}],
  "candor": [{"statement": "…", "kind": "limit | objection | unflattering", "where": "visible | click | offsite"}],
  "transparency": {
    "price":    {"level": "full | partial | none", "where": "visible | offsite", "available_level": "…", "note": "…"},
    "docs": {}, "access": {}, "external": {}
  },
  "specifics": [{"item": "…", "kind": "number | mechanism | integration", "where": "visible | click | offsite"}],
  "restraint": {"unsupported": ["…"], "fear": ["…"]}
}
```

Rules for filling it in:

- **Outcome** = a number tied to a result. Market statistics are specifics, not outcomes.
- **Attribution** `company` = a named customer organization; `named` = a named person with role and company; `role` = a job title only.
- **third_party** counts only when `verified` is true, meaning you opened the outside source and it matches. A third-party claim that doesn't match goes in as `verified: false` (no credit) *and* as a `contradiction` under consistency.
- **where** describes the scored page: `click` = in an accordion, tab or carousel slide that needs an action; `offsite` = on another page or domain.
- **Unsupported** = a vendor's superlative or absolute claim with no figure or source beside it.
- Leave out anything you couldn't open and check. ChatGPT-reported evidence goes in only after you've verified it.

## Not done yet

- Ledgers are built by hand. A helper that proposes candidate rows from page text (numbers with units, quotes with titles, accordion text) would speed it up without moving the judgment back into regexes.
- Calibration against buyers: the weights are still a starting point.
- The 1.2 specifics-per-1,000-words divisor and the e^(−raw/6) proof curve were set from a small number of vendors.

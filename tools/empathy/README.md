# Empathy score (v2.0.2)

`empathy_eval.py` scores a vendor website on practitioner empathy: does the messaging reflect the buyer's working reality, or is it checking marketing boxes? Standard library only.

```
python3 empathy_eval.py https://vendor.com
python3 empathy_eval.py https://vendor.com --max-pages 12 --explain
python3 empathy_eval.py --file page.html --profile devtools
python3 empathy_eval.py https://vendor.com --json report.json --markdown report.md
python3 empathy_eval.py --list-profiles
python3 empathy_eval.py --self-test
```

Five criteria, weighted to 100: practitioner language (23), validates the frustration (18), respects their intelligence (18), organizational context (18), proof over claims (23).

Profiles (`profiles.py`): `security` (the original), `devtools`, `engineering`. Lexicons are plain lists at the top of each file; edit them to tune the scorer to a market.

The scorer reads page text, so it can miss quotes or figures a page renders in unusual markup. Check its "proof" findings against the page before reporting them.

`fixtures/` holds synthetic test pages for a fictional company.

## Browser port

`empathy_core.js` is a JavaScript port of empathy_eval.py v2.0.2's five registered criteria, its text extraction and its crawler. It exists so the empathy score can run in a browser, on the same pass over the pages as Time to Clarity and Credibility. That matters wherever a script can't reach the site.

**Nothing in the port is retyped.** The lexicons and the inline lists inside the scoring functions are read out of empathy_eval.py and profiles.py at build time:

```
python3 dump_lexicons.py     # every lexicon, from empathy_eval.py and profiles.py
python3 dump_inline.py       # the lists written inside the scoring functions (AST, not regex)
python3 build.py             # -> empathy_bundle.js
python3 parity_test.py       # Python vs JS on the fixture sets x 3 profiles; must print all identical (needs Node)
```

`parity_test.py` compares the total, the grade, page word counts and titles, every criterion score, every finding's label, detail and evidence, and the ranked priority fixes. Rerun it after any edit to empathy_eval.py or profiles.py. A port that isn't rebuilt and rechecked is a drift-log entry waiting to happen.

`empathy_browser.js` is the bundle loaded into the browser: security profile only, comments stripped. Before it runs, the browser computes a SHA-256 of the code it received and compares it with the hash computed locally.

Known differences, none of which changed a result in testing:

- Python's `\w` and `\b` are Unicode-aware; JavaScript's are ASCII. This only matters for accented letters right next to a matched term.
- In the browser, entities are decoded by the page's own HTML parser. That is the full HTML5 table, as Python's `html.unescape` uses. In Node a short table is used, which covers the test pages.
- The crawler runs from the browser, so it uses the browser's user agent and follows redirects the way the browser does.

## 2.0.2 (18 November 2026)

`find_terms` / `findTerms` now treat spelling variants as one term. Terms share a key when they match after lowercasing and removing spaces and hyphens ("point-in-time" / "point in time", "on-call" / "oncall", "trade-off" / "tradeoff"). A hit matched by more than one variant counts once. Under 2.0.1, "point-in-time" on a page matched both list entries and scored two distinct signals.

Parity: identical on every fixture set and profile. Browser module SHA-256 (\u escapes decoded): 5635b44049a2d698dbd9a3a72feb7fbe316c48f91cab739e60a721fbd812195c.

Not fixed: singular and plural forms ("spreadsheet" / "spreadsheets") are still separate terms.

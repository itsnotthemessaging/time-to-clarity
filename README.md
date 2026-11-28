# Time to Clarity

How long does a buyer have to read before they can answer five questions about a company?

1. What is it?
2. What problem does it solve?
3. Who is it for?
4. Why this vendor?
5. Why believe it?

Buyers now meet a company in two places: an AI assistant's answer and the company's own website. Time to Clarity asks the five questions of both, times the answers, and adds two lenses on the company's own copy: a **Credibility Index** (how much of what the site claims is backed by proof) and an **Empathy score** (how well the copy reflects the buyer's working reality rather than the vendor's pitch).

The result is a standalone report for one company: what a buyer learns quickly, what they have to wait for or guess at, and what would need to change.

## What's measured

| Measure | What it asks |
| --- | --- |
| **10-second gate** | Do the first ~40 words say what the company is and what problem it solves? |
| **30-second hold** | Do the first ~120 words add who it's for and why this vendor (a reason that says what's different)? |
| **Full clarity** | How long until all five questions are answered, including proof? |
| **Inference window** | How long does a reader guess at an answer before the page states it? |
| **AI discovery** | Do ChatGPT and Claude name the company when a buyer asks about its category? If not, why not? |
| **Reader test** | What do six first-time readers understand, guess and object to from the opening screen? |
| **Credibility Index** | Proof, consistency, candor, transparency, specificity and restraint, scored from a claim ledger, on the homepage and across all checked evidence |
| **Empathy** | Practitioner language, validating the frustration, respecting intelligence, organizational context, proof over claims |

Only answers a source **states** count toward the timings. Answers a reader has to **infer** are reported separately, so a company can see what its silence implies.

Reading time is a proxy, not a timed test: words before the answer ÷ 238 words per minute, plus 8 seconds per click.

The full method is in [METHOD.md](METHOD.md).

## What's in this repository

```
METHOD.md                       the method: questions, timing, thresholds, inference window, AI and reader tests
templates/report_structure.md   the structure every report follows
prompts/ai_questions.md         by-name, category and follow-up questions for ChatGPT and Claude
prompts/reader_test.md          the first-screen reader test prompt and how to run it
tools/timing/word_position.py   word positions, reading times and inference windows
tools/credibility/              Credibility Index v0.3: scorer and ledger format
tools/empathy/                  Empathy score v2.0.2: scorer, profiles and a JavaScript port for the browser
examples/                       a fictional company: page text, claim ledger and Credibility output
```

## Quick start

Python 3.9 or later, standard library only. Node is needed only for the Empathy browser port's parity test.

```
# Where each answer appears, and an inference window
python3 tools/timing/word_position.py examples/example_page.txt \
  "see every vendor your company depends on" "Built for security and procurement teams" \
  --window "see every vendor" "No agents"

# Credibility Index from a claim ledger
python3 tools/credibility/credibility_eval.py examples/example_ledger.json --md credibility.md

# Empathy score for a live site or saved pages
python3 tools/empathy/empathy_eval.py https://example.com
python3 tools/empathy/empathy_eval.py --file tools/empathy/fixtures/a_home.html
```

## Running an analysis

1. **Copy the homepage text** in reading order into a text file. Note which text sits behind a click (accordions, tabs, carousels).
2. **Time the homepage** with `word_position.py`: the word where each of the five questions is first stated, the gate, the hold, full clarity and any inference windows.
3. **Ask the AI assistants** the questions in `prompts/ai_questions.md`. Time the by-name answers the same way. Ask why whenever a category answer leaves the company out.
4. **Run the reader test** in `prompts/reader_test.md`.
5. **Build the claim ledger** and score it with `credibility_eval.py`. Open and check every outside source you count.
6. **Run the Empathy score.**
7. **Write the report** using `templates/report_structure.md`.

## Limits

- Reading time is a proxy. People skim, and they don't all read top to bottom.
- AI answers vary between sessions; treat them as a sample, not a ranking.
- Reader-test readers are AI sessions. They infer more than people do, so the test is better at finding misreads than at confirming understanding.
- Credibility ledgers are built by hand. The score is arithmetic, but deciding what counts as a claim is judgment, which is why it lives in a file anyone can read and challenge.
- The Empathy lexicons were tuned on security vendors; the devtools and engineering profiles are newer.

## License

MIT. See [LICENSE](LICENSE).

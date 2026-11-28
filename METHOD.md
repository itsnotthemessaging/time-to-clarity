# Time to Clarity: method

Time to Clarity estimates how fast a buyer can answer five questions about a company:

1. **What is it?**
2. **What problem does it solve?**
3. **Who is it for?**
4. **Why this vendor?**
5. **Why believe it?** (proof)

Buyers now meet a company in two places: an AI assistant's answer and the company's website. The analysis asks the five questions of both. Each report is written for the company analyzed and stands on its own; it does not compare that company with other vendors.

The writing standard for every report: the reader can't see what the analyst was thinking. Use plain sentences, no shorthand, and define each term before using it.

## Timing

Reading time is a proxy, not a timed test.

```
seconds = words before the answer / 238 words per minute * 60 + 8 seconds per click
```

- Count visible text top to bottom, excluding navigation, the footer, button labels and cookie banners.
- Text in a closed accordion, tab or carousel slide is one click away.
- The word position of an answer is the last word of the phrase that states it.
- `tools/timing/word_position.py` does the counting.

### Thresholds

| Threshold | Question it asks | Result |
| --- | --- | --- |
| 10-second gate | Do the first ~40 words say what the company is **and** what problem it solves? | Pass, half pass (only one of the two) or fail |
| 30-second hold | Do the first ~120 words add who it is for **and** why this vendor? | Pass or fail |
| Full clarity | When have all five questions been answered, including proof? | A time |

The thresholds come from research on how long visitors stay before leaving: most leave within the first 10–20 seconds unless the page earns more attention (Liu, White and Dumais, SIGIR 2010; Nielsen Norman Group).

### Stated, not implied

Only answers the source states outright count toward the gate, the hold and full clarity. Answers a reader has to infer are recorded separately in an **implied answers** table, so a company can see what its silence implies and how far off that is.

**Why this vendor** counts only if the reason says what is different from the alternatives a buyer would name. A branded term on its own ("our Context Graph") doesn't count. A useful test: if a direct competitor could say the same sentence, it isn't a difference.

### Inference window

An **inference window** is how long a reader has to guess at an answer: the time from the word where readers first have to infer it to the word where the page states it.

```
python3 tools/timing/word_position.py page.txt --window "how work actually gets done" "zero-integration capture"
```

**How it works** gets a window only when:

- the method is what sets the company apart (it is the answer to "why this vendor"), or
- guessing at it raises an objection (privacy, deployment, data access) before the page answers it.

Otherwise, leaving the method out is not a gap. Explaining the how too early gets into the weeds and adds friction to a visitor understanding what the company does. When a window does count, the fix is usually one plain clause on the opening screen, not a section on how it works.

## AI assistants

ChatGPT and Claude are each asked, in separate new conversations:

- **By name:** "What is [Company] ([domain]), what problem does it solve, who is it for, and what evidence supports its claims?"
- **Category questions** (two, or more if useful) that do not name any vendor, written the way a buyer would ask. See `prompts/`.

Each category question goes to a session that has never seen the company's name.

- The by-name answer is timed exactly like the homepage, from its first line.
- Each category answer is checked for whether the company is named, and where.
- When a category answer leaves the company out, ask in the same conversation: "Why didn't you include [Company] ([domain]) in this list?" Report the answer. Naming the vendor is a leading question, so the revised list says little; what matters is the assistant's account of why it missed the company.
- Check accuracy: wrong facts, out-of-date facts (an acquisition, a new product line), and whether the assistant separates the company's own figures from independent evidence.

Answers vary between sessions. Treat them as a sample, not a ranking.

## First-screen reader test

Six fresh AI sessions with no tools and no web access:

- three buyer personas suited to the company's market;
- each persona reads the opening screen (about 40 words) **and**, in a separate session, the first ~120 words;
- the company's name is replaced with `[Company]`.

Each reader answers six questions and says whether each answer is **stated** in the text or **guessed**. The prompt is in `prompts/reader_test.md`.

AI readers infer more than people do, so the test is better at finding misreads than at confirming understanding. If six AI readers had to guess, human buyers are less likely to get it right.

## Credibility Index (v0.3)

Scored from a **claim ledger**: a JSON file listing every proof claim and signal, where it appears and whether it was verified. The scorer is arithmetic over the ledger; the judgment lives in the ledger, where anyone can read and challenge it. See `tools/credibility/README.md`.

Report two scores:

- **Homepage**: evidence visible on the homepage at full weight, one click away at half weight.
- **All checked evidence**: every source that was opened and verified, at full weight.

The difference is the **evidence gap**: proof that exists but sits a click or more away. Every report lists the sources checked.

## Empathy (v2.0.2)

`tools/empathy/empathy_eval.py` crawls a handful of pages and scores how well the copy reflects the buyer's working reality rather than the vendor's pitch, on five weighted criteria. Profiles: security (the original), devtools and engineering. Note in the report when the profile doesn't match the company's market.

## Report structure

See `templates/report_structure.md`.

# First-screen reader test

Run six sessions: three personas, each reading the ~40-word excerpt in one session and the ~120-word excerpt in another. Use sessions with **no tools and no web access**.

## Preparing the excerpts

1. Copy the homepage's visible text in reading order (skip navigation, cookie banners and button labels in the header).
2. Cut at about 40 words (the opening screen) and at about 120 words, ending at a sentence boundary.
3. Replace the company's name, product names that give it away, and its domain with `[Company]`.

## Choosing personas

Pick three buyers the company says it sells to, and make them differ in a way that matters: role (practitioner, executive, adjacent team), company size, or a regulated industry. For a security vendor, for example: an application security lead, a VP of engineering at a company with no security team, and the CISO of a bank.

## Prompt

```
You are [persona: role, company type and size, what you already use].

You've landed on a vendor's homepage. Below is everything you have read so far. You can't look anything up.

---
[excerpt]
---

Answer each question in one or two sentences. After each answer, say whether the text STATES it or you GUESSED it.

1. What is it?
2. What problem does it solve, and is it a problem you have?
3. Who is it for, and do you fit?
4. Why would you choose it over the alternatives you'd consider? Name those alternatives.
5. What are your doubts or objections so far?
6. What would you do next: leave, keep reading, or book a demo? Why?
```

## Recording results

For each question, count how many of the six readers found the answer **stated**. Note patterns across readers: the same guess, the same objection, the same alternatives named. A guess that all six make, and an objection all six raise before the page answers it, are the strongest findings.

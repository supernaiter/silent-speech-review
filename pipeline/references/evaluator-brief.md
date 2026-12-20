# Brief for the independent evaluation pass

You did not write this review. Trust nothing in it.
Default evaluator: ChatGPT chat (instruction block below), given the compact review plus the claim table. Fallback when Chrome is unreachable: one sonnet pass with no tools over the claim table and the review's positions (section at the end); it does not re-read sources.
The review follows `wiki-context/review-format.md`: English only, no paper summary, no process disclaimers, a clear position, and two differences per component (usual approach, state of the art).
The field comparison (usual approach, counts) comes from the wiki ledger tallies (slot-filled / pattern match, unique studies); the candidate papers were not read one by one, and only the target and the papers the review names were read in full. Do not ask for candidate-by-candidate audits, confirmed counts or recall estimates; check the claims that are made.

Check, in this order (at most 25 claims):
1. **Target paper (6–8 claims).** Each statement about the target in the Verdict and in "Where the claims outrun the evidence": does the claim-table quote and location support it? Internal inconsistencies in the target and caveats the authors state themselves that the review missed.
2. **Usual approach and state of the art (per component section).** Is the stated usual approach plausibly the typical design for this task? Is the stated state of the art really the best work today, including later work, with the year, metric and value its source reports? Name any better or more recent work you know of.
3. **Comparators (8–12 claims).** All comparators that carry the central claim: is the number in the quoted passage, with the condition the review attaches to it?
4. **Central claim and position.** Name the strongest confound (different starting point, baseline strength, task, absolute vs relative change) and say whether the review handled it. Is every position backed by a citation, a location in the paper or an Appendix number? Flag any position stronger than that evidence, and any hedged wording where the evidence allows a plain statement.
5. **Fairness.** Is any work the authors could not have read (within 6 months of the target, or later) treated as prior work or as a missed citation? Does the review present as its own finding something the authors report themselves?
6. **Absence and novelty claims.** For each "none of the N ledger papers" or "first / only" sentence: does it name the deciding prior works, and do you know of an earlier work with the same design? Report it with year and locator.
0. **Standing.** Does the first Verdict sentence say where the headline result stood at publication against the best prior comparable result, and today? Is that prior really the best earlier one on a matched condition? If the paper was the best of its time, is at least one component `ahead`? Flag an all-`standard` verdict on such a paper as a required fix.
7. **Verdicts.** For each slot verdict that is not `standard`: does it follow the verdict rules in SKILL.md (for `ahead`: against prior work only; by design with the Appendix count and deciding priors named, by result on a matched condition with both numbers, or as a first demonstration; for `behind` on M12: the conclusion it undoes is named)?

Before you call a claim wrong (2026-11-23: 81 of 971 earlier fixes were wrong):
- Read the quoted table's column header and row label, and the condition, before saying the review misread it (27 wrong fixes).
- If a quote looks too thin, say "insufficient quote", not "wrong"; the source may hold it (28).
- Questions for the authors and the Appendix are part of the text you were given; claims may point there (13).
- The reviewer's own arithmetic is marked with `<!--calc-->` (invisible when published); do not ask to remove or to source it, check the arithmetic (8).
- Appendix ledger counts are exact tallies; equal counts across slots are not by themselves an error (5).
- Outside knowledge that you cannot locate (year, venue, value) is "unverified", not a required fix (11).

Output (English): a table (claim, where checked, correct / wrong / insufficient evidence, note), then a list of required fixes ordered by impact, then two scores out of 10 (procedure, final text). No praise section longer than five lines.

## ChatGPT chat instruction block (step 9; send exactly, replacing the target line)

```
You are a detail checker. Below is an expert review (in English) of <title, authors, arXiv/DOI, year of the target paper>, with a compact reference list and a claim table (each number or citation in the review, the source quote and its location). Do not judge the prose; find errors of detail. Check the original sources on the web where needed.

Please check:
1. Bibliographic errors in the reference list (authors, title, venue, year, volume and pages, DOI, arXiv id). Check as many as possible.
2. Whether numbers in the text (error rates, accuracy, sensor counts, ratios, counts) match what the cited papers report, especially for the target paper and the main comparators. Use the claim table's quote and location as the starting point.
3. Whether each citation number [n] points to a work that actually supports the claim.
4. Calculation errors (relative change etc.) and internal contradictions (the same quantity given different values in different places).
5. Chronology: is any work published after the target treated as prior work? Is each [concurrent] / [later] label right?
0. Where did the paper's headline result stand at publication against the best earlier comparable result, and does the review's first Verdict sentence state that correctly?
6. For each "Usual approach" and "State of the art" line: is that really the usual design for this task, and is there better or more recent work than the stated state of the art? Give the work, its year, metric and value.
7. Any judgment in the review that its cited evidence does not support.

Answer in English. Output format: a table (No. | Location (section and first words of the sentence) | Type (bibliographic / number / citation / calculation / contradiction / chronology / state of the art / judgment) | What is wrong | Value you believe correct | Evidence (URL or location in the source) | Confidence (high / medium / low)). At the end, list the items you could not check. Mark inference as inference.
```
ChatGPT cannot see the wiki; counts derived from the wiki (scan totals, tiers) are outside its check. Its answer and the triage log (`<slug>.triage.md`, verdicts applied / rejected / unverified) stay in English; neither is published as review text.

## Fallback (sonnet, no tools, one pass)

Input: the filled claim table (`claims.md`), and the Verdict and component sections of the review. Nothing else; do not search or open sources.
For each claim-table row: does the quote (and its location) support the claim as written, including number, unit and condition? Answer match / mismatch / no quote. Then, for each position in the Verdict and each component verdict: does the cited evidence carry it, or does the position go beyond it? Output the same table format as above, then the required fixes ordered by impact. Save as `<slug>.eval.md` with the date and "fallback evaluator (sonnet, claim table only)".

# Published review format (Naoki, 2026-11-14) — supersedes the Japanese section list

Principles (Naoki's words in brackets):
1. English only ["日本語いらない"].
2. Only what this review adds. Anything a reader gets by reading the paper or giving it to an LLM does not appear: no paper summary, no method walkthrough, no restated results table, no list of what the paper did ["本文読めば・本文LLMに入れれば解決する情報をここに出す必要ないの"]. What stays is what needs the rest of the field: how each component compares with the whole literature, prior/concurrent/later work, confounds and missing controls established by other papers, claims that exceed the evidence, internal inconsistencies, and questions for the authors.
3. No excuses about our own process anywhere: no status line, no versions-read / wiki-scope / recall / "not checked" / "could not verify" / "cannot be judged here" sentences ["言い訳やめなさい"]. Gaps in the PAPER are findings and stay.

4. Take a position ["ポジションを取った評価をしっかりやる"]. State judgments plainly: what is strong, what is weak, whether the paper's main claim holds, and what the field needs next. No both-sides summaries, no "it may be", no neutral restatement. Each judgment rests on cited evidence from the field or a location in the paper; the verdict rules still decide ahead / standard / behind, but the prose says clearly what that means and why it matters.

5. The core is two differences, for each component that matters ["普通この課題ならこうアプローチしてきた や 最先端はこうなってる との差分が重要"]:
   - vs the usual approach: how the field normally tackles this task at this component (the default design, with counts and typical works), and how the paper departs from it;
   - vs the state of the art: where the best work stands now (today, including later work), and how far the paper is from it or ahead of it at the time and today.
   Each component section opens with these two differences; everything else in it supports them.

Structure of review.md:
- `# <Title>` then one line: authors, venue, year, DOI/arXiv links. Nothing else before the first heading.
- `## Verdict` (≤6 sentences): which components the paper changed and how each compares with the field (ahead / standard / behind), the strongest confound or overreach, and what remains unsupported, stated as the reviewer's position. Numbers only when they carry a comparison.
- `## Against the field, component by component`: one `###` per changed or incidental component, opening with two bolded lines — **Usual approach:** the field's default for this task and how the paper differs; **State of the art:** the best work now (with year) and the gap — then the evidence with [n] citations and ledger counts (slot-filled / pattern match) and the named works read in full (prior / concurrent / later), the verdict and the reason. Inherited components: one sentence each at most, or only in the table.
- `## The 13 components` table: Component | This paper | Usual approach (count) | State of the art | Verdict.
- `## Where the claims outrun the evidence`: confounds, missing controls, internal inconsistencies, wording stronger than the data, each backed by a citation or a location in the paper.
- `## What the field needs next`: 2–4 concrete next experiments or designs this paper makes necessary, each tied to a component.
- `## Questions for the authors`.
- `## Appendix: literature search`: per topic, inclusion rule, ledger counts (slot-filled / pattern match, unique studies), the usual design with its count, the papers read in full with [n], known-item recall when computed — plain data, no apologetic wording.
- `## References` (numbered by first citation; [concurrent] / [later] labels; [review] links; refs.bib).

Dropped compared with the old format: What the paper did, State of the art before (merged into the component sections), Practical value, Axes moved/unresolved/regressed (fold any non-obvious point into Verdict), Scope of the claims (fold into "claims outrun"), Appendix B and inline provenance tags.
Length: about 4,000–7,000 characters before the appendix.
Labels: prior / [concurrent] (within ±6 months of first public) / [later]; verdicts ahead / standard / behind / not reported / not applicable.

## Retrospective of 327 published reviews (2026-12-09): rules added
6. Standing first: the first Verdict sentence says where the headline result stood at publication against the best prior comparable result, and where it stands today, with numbers. `verdict.json` carries `standing`. (Before: 206 of 327 reviews had no slot other than standard / not reported / not applicable, including Willett 2023, Card 2024, AV-HuBERT and LipNet.)
7. `ahead` is judged against prior work only and can be earned by design, by result on a matched condition, or by a first demonstration. `standard` is not a default.
8. No pipeline vocabulary before the Appendix (slot-filled, pattern match, keyword match, ledger, wiki, "(inference)"). Counts in plain words; own arithmetic marked with the invisible `<!--calc-->`.
9. The one-line summary (`short`) has no slot codes and is readable by someone who has never seen M01–M13.
10. M12 ("no seeds") is raised only when it undoes a named conclusion (82 of 102 `behind` verdicts were M12; 232 of 327 reviews mention seeds).
11. Length 2,500–7,000; the cap is not a target (every published body was 6,800–7,600 characters).

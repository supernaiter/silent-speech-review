Evaluator: a language model separate from the writer

# Evaluation: Scalable Frameworks for Real-World Audio-Visual Speech Recognition (arxiv-2512.14083)

Checked: review .md, verdict.json, slots.json, <slug>.json, row.json, refs, M03/M06/M07 audits, notes.json, plan.json, linkedin.txt; the target text (arXiv v1, 16 Dec 2025; Tables 3.1, 5.5, 6.1-6.3, Sec. 5.7, Sec. 6.2); CAV2vec, MoHAVE, UADF, AV-data2vec texts in the wiki; Crossref for all six DOIs; the DualHyp review work dir (two-heads-are-better-than-one-...).

Confirmed correct: standing 4.9% vs 5.1% N-WER (Table 6.1; CAV2vec Table 1(a) gives 5.1); MoHAVE-Large 4.5% is audio-noise only with clean video (MoHAVE paper has no occlusion protocol), so the review is right not to use it as the prior best; Table 6.2/6.3 values (13.6/9.0/7.9; 4.0/3.7/3.4; 13.2, 10.5); 12% <!--calc--> and 2.6x checks; 681M vs 152M; Table 6.1 column directions (speech 3.1 to 3.3, clean 1.4 to 1.5); Table 5.5 Llama-3.2 12.3; Sec. 5.7 limitations quoted correctly; all six DOIs match title, venue, year and pages; arXiv ids match titles. Prior/[concurrent] labels are right on the dates: DualHyp v1 15 Oct 2025 is two months before 16 Dec 2025 ([concurrent]); Llama-SMoP v1 20 May 2025 is just outside the window (prior); CAV2vec and MoHAVE are prior. Labels are symmetric with the DualHyp review, which marks this dissertation [concurrent]; the 245/242/3 and 237/234/3 population figures of the two reviews are mutually consistent (later target date, more priors). Body 6,981 characters before the Appendix; no banned words before the Appendix; `short` has no slot codes.

## Findings

1. **Major. M07 usual approach misdescribes UADF and omits the closest prior family (combining separate recognisers).**
   Text at fault: "UADF, LipGER and AVGER let an LLM correct the N-best list of one recogniser [[8]], [[9]], [[10]]. None of the 245 composes lists from separate recognisers (Appendix)."
   Evidence: the review's own M07 audit quotes UADF Sec. 5: "we perform late fusion on AV-HuBERT baseline (Shi et al., 2022b) and a pre-trained lip-reading model", i.e. UADF's AVSR experiment combines two separate recognisers (with MSRL as a two-model baseline, UADF Table 6). The inclusion rule lists a label "decision-level fusion of separate recognisers", but neither the text nor the Appendix gives its count. The DualHyp review, for the same design and the same population, states this explicitly ("token-level late fusion (UADF, whose AVSR experiment late-fuses a separate lip-reading model)"; "separate recognisers were combined below the text level, e.g. by a decision fusion net"). The `ahead` still stands (no prior combines separate lists as text in an LLM), but the counterexample hunt is not shown and the two reviews describe the same prior differently.
   Fix: "UADF, LipGER and AVGER let an LLM correct one recogniser's N-best list; UADF's AVSR experiment also late-fuses a separate lip-reading model at the token level [[8]], and separate recognisers were otherwise combined below the text level. None of the 245 gives an LLM the text hypotheses of separate recognisers." Add the count of the decision-level-fusion label (n of 245) to the M07 Appendix line, or drop that label from the inclusion rule.

2. **Major. The LLM of the DualHyp + CAV-MoHAVE rows is stated as fact but the dissertation does not give it.**
   Text at fault: M07 State of the art "CAV-MoHAVE and BRAVEn heads with Llama-3.2-3B (Tables 6.2, 6.3)"; claims bullet "CAV-MoHAVE rows (Llama-3.2-3B, Sec. 6.2.2); the drop from 13.2% to 7.9% mixes a new head with a larger LLM"; audit and plan metric "Llama-3.2-3B".
   Evidence: Sec. 6.2.2 names the LLM only in the GER bullet ("fed into an LLM (we use Llama-3.2-3B in this case)"); the DualHyp-integration bullet names CAV-MoHAVE and BRAVEn-large and no LLM. notes.json itself records Llama-3.2-3B as the "GER component". The confound bullet rests on this unstated item. (The DualHyp review repeats the same attribution.)
   Fix: "with Llama-3.2-3B named for the one-list row and no LLM named for the two-list row (Sec. 6.2.2)"; reword the bullet to "if the two-list row also uses Llama-3.2-3B, as the one-list row does, the drop from 13.2% to 7.9% mixes a new head with a larger LLM, which alone gives 12.3% (Table 5.5)", and add a question: "Which LLM produced the DualHyp rows of Tables 6.2 and 6.3?"

3. **Minor. M07 `ahead` does not say in its own section that the design is Chapter 5 = DualHyp, two months earlier.**
   Text at fault: M07 section ends "Ahead by design." without naming that the composition design first appeared in DualHyp (arXiv v1 15 Oct 2025), while M03/M06 are `standard` "because both appeared months earlier".
   Evidence: the asymmetry is correct under the ±6-month rule and does not contradict the DualHyp review (which also gives M07 `ahead` and labels this dissertation [concurrent]), but a reader of the M07 section alone would credit the dissertation with a design its author published two months earlier.
   Fix: add to M07: "The design is Chapter 5, the DualHyp paper, first public two months earlier and inside the [concurrent] window, so the credit is shared with it [[4]]; the dissertation's own addition is the robust end-to-end head, on which the second list adds 9.0% to 7.9%."

4. **Minor. Table denominators read as 242 instead of 245.**
   Text at fault: "LLM correction of one list in 3 (242)", "audio-visual in 1 (242)", "routed experts in 3 (242)".
   Evidence: slots.json has n=245, matched=242; the rendered "(242)" after the minority design reads as its denominator. Prose and Appendix say "of 245".
   Fix: put the denominator in the `field` string ("…in 3 of 245") or render as "242 of 245".

5. **Minor. Duplicate label in reference 4.**
   Text at fault: "[concurrent]; Chapter 5 of the target. [concurrent] [wiki: …]".
   Fix: keep one "[concurrent]".

6. **Minor. Process notes in JSON `verification_status`.**
   Text at fault: "Population dating re-binned from arXiv-id months and venue dates…", "matched by title and authors", "Standing values traced to…".
   Evidence: writer lessons ban process notes in JSON fields.
   Fix: state results only, e.g. "Population dated by first-public month; five 2026 records without month are date unresolved."

7. **Minor. linkedin.txt overstates the decoder-size point and omits DualHyp's priority.**
   Text at fault: "rests on 0.1 to 0.2 points from one run each, with a larger decoder"; "What is new against the field: letting an LLM compose hypotheses from separate recognisers."
   Evidence: against MoHAVE (the 0.1-point comparison) the decoder is the same 681M (Table 6.1); only against CAV2vec is it larger. The composition design was published by the same author in DualHyp (Oct 2025), which the review itself notes in the Verdict.
   Fix: "…from one run each; against CAV2vec it also uses a 681M decoder in place of a 152M one." and "…separate recognisers, first published in the author's DualHyp paper (Oct 2025), Chapter 5 here." Otherwise the LinkedIn numbers match the review and the paper.

8. **Minor. First-public dates in refs.json for two priors.**
   Text at fault: CAV2vec "first_public": "2025-01"; LipGER "first_public": "2024-09".
   Evidence: LipGER was on arXiv in June 2024 (2406.04432); CAV2vec was public on OpenReview for ICLR 2025 before its April 2025 arXiv post. Neither changes a prior/concurrent label.
   Fix: use the earliest public version's month.

8 findings (2 major, 6 minor).

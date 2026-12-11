Evaluator: a language model separate from the writer

# Evaluation: Confidence-Ordering Reversal under Contextual Priors in Neural Decoding (arXiv:2610.08229)

Version check: both wiki folders (arxiv-2610-08229-priors, arxiv-2610.08229) hold the same PDF (sha256 434cac2b…f1490), arXiv v1, first public 2026-10-06 (arXiv API). The source text is the target article.

## Findings

1. **major. Standing compared against a non-matched anchor; the matched same-pool result is missed.**
   Text at fault (Verdict sentence 1; also `standing`, `short`, `expert_take_*`, the M06 table cell, linkedin.txt bullet 1): "the local decoder reaches 44.42% top-1 among 1,464 candidates (Table 1), level with the best earlier context-free result of 41.3% among 1,363 segments; on MOUS it is below that reference (21.72% among 825 versus 36.8% among 1,270), and these earlier figures remain the matched reference today"; and "The 58.82% after fusion rests on a within-sentence history prior that the earlier result did not use, so it is not a matched gain."
   Evidence: Défossez et al. 2023 (Table 1 and A.1) use a different test pool (1,363 Gwilliams / 1,270 Schoffelen segments) and a different split, so it is not the same condition. The same group's earlier preprint [3] (arXiv 2605.24524 v1, 23 May 2026) reports on exactly the target's pools and stimulus-identity zero-shot split, its Table 3: Gwilliams N=1,464, Dense-TCNN local R@1 44.4 ± 0.3, with GCB 52.1 ± 0.6; MOUS N=825, local 21.7 ± 0.4, with GCB 28.6 ± 0.6. The target's local figures (44.42, 21.72) reproduce these, so its local decoder is the group's earlier decoder, not a new result to rank against Défossez. A matched contextual-prior result does exist: the target's history prior gives 58.82 vs 52.1 on MEG-MASC (+6.7 points<!--calc-->) and 29.98 vs 28.6 on MOUS (+1.4<!--calc-->). The claim that no earlier result used such a prior is wrong for [3]. A concurrent paper by another group (Semenkov et al., arXiv 2608.01481) already cites [3] as reporting 39.6–41.9% top-1 among 1,464 candidates. That confirms [3] as the reference result for this pool.
   Fix: Rewrite the standing so it is anchored on [3], with the same pool, split and metric. The local decoder equals the group's earlier 44.4% / 21.7%. The history prior reaches 58.82% / 29.98% against GCB's 52.1% / 28.6% under the same condition. Mention Défossez only as a different-pool reference. Change the M06 state-of-the-art cell to "44.4% top-1, 1,464 candidates [3] (2026, concurrent, same group)" or "–". Update `standing.prior_best`, `today`, `basis`, `short` and the linkedin bullet. Drop the question about the 15.1-point MOUS gap (see 3).

2. **major. The selective-output gain is attributed to the wrong source.**
   Text at fault: Verdict "Most of that gain comes from the local scores, not the prior (Table 2b)." M08 section: "The closing claim of the abstract holds, but its weight rests on the local evidence." slots.json M08 note: "local scores carry most". `short`: "most of its gain comes from pre-fusion scores". linkedin.txt: "Most of that gain comes from the pre-fusion local scores (72.5% on their own)."
   Evidence: Table 19 defines "Decoder scores" as 2 local plus 6 fused features. Table 25 gives emission at 92.24% coverage of 56.7 (fused margin), 66.6 (six fused), 51.9 (**local scores alone**), 61.5 (prior features alone), 72.5 (decoder scores) and 74.5 (full). Of the 17.8-point gain, richer fused-score features give 9.9, the local features 5.9 and the prior features 2.0<!--calc-->. Alone, the local scores fall below the fused margin, and the prior features alone beat the local scores by 9.6 points<!--calc-->. The fused features already include the prior. The authors' own wording (Sec. 1) is "local features improve selective output beyond richer fused-score features, with further gains from prior features". That wording is correct. The review's version is not.
   Fix: Replace it with: "Most of the 17.8-point gain comes from reading six fused-score features instead of one margin (+9.9). The local features add 5.9 and the prior features 2.0, though alone the local scores emit less than the fused margin (51.9% vs 56.7%, Table 25)." Correct the slots note, `short`, expert_take_long and linkedin.txt. In linkedin.txt, "72.5% on their own" is false.

3. **minor. MOUS comparison and Question 4 are not like-for-like.**
   Text: "on MOUS it is below that reference (21.72% among 825 versus 36.8% among 1,270)". Question: "Why is the MOUS local decoder 15.1 points below the earlier 36.8%?"
   Evidence: the pools differ (825 vs 1,270), and so do the split rules (stimulus-identity split with every occurrence in one split, Appendix B, vs Défossez's segment split). [3] gives 21.7% on the identical MOUS setting.
   Fix: drop "below that reference" and the question, or rephrase it as a pool and split difference.

4. **minor. M07 equates the history prior with [3]'s context bias.**
   Text: "the history prior is the same group's [concurrent] sentence-context bias [3]"; "State of the art: the same group's [concurrent] context bias (2026) raises R@1 from 44% to 52% … here the history prior gives 44.42% to 58.82%".
   Evidence: the two use the same local scores and pool, yet the target's prior adds 14.4 points against GCB's 7.7. The construction differs as well: an η=0.1 update with up to four active buckets and α=2.7 (Sec. 3.3, Eq. 5).
   Fix: say that the target's history prior is a re-tuned variant of [3]'s bias and beats it by 6.7 points on the same pool<!--calc-->. Keep the verdict standard if the design is judged the same, and say so explicitly.

5. **minor. Wrong location for the seed repetition.**
   Text: "repeated across three local decoders with five estimator seeds each (Sec. 3.4)".
   Evidence: the five estimator seeds are stated in Appendix D ("learned estimators first average their five training seeds within a decoder"). Sec. 3.4 states only the three local decoders.
   Fix: cite "(Sec. 3.4; Appendix D)".

6. **minor. Paraphrase presented as the authors' statement; inference stated as fact.**
   Text: "The authors state that the bound is sufficient, not necessary (Appendix F.3)"; "confirms the bound rather than a property of the neural data".
   Evidence: the paper says "the bound alone does not imply the reversal" (Sec. 4.2) and calls Eq. 11 a "sufficient condition" (Appendix A.1). F.3 reports that the range bound certifies only 16 of 21 negative cells under history aggregation and 1 of 29 under the word-level prior. So the bound does not fully account for the observed ordering, and the word-level sweep result (ordering keeps moving after the gain peaks) is not arithmetic alone.
   Fix: quote Sec. 4.2 with its location. Word the "confirms the arithmetic" claim as an inference limited to the history-aggregation sweep, and add the 16/21 and 1/29 figures.

7. **minor. The `ahead` denominator hides one unclassified direct prior.**
   Text: Verdict "ahead of the three earlier confidence-gated neural decoders"; M08 "in 2 of 3 earlier studies".
   Evidence: the Appendix lists 4 prior studies, and one is unclassified: Kim et al. 2026, "Confidence-aware neural decoding of overt speech from EEG", cited by the target (Sec. 2) as "selective EEG output". That is the closest prior on selective output for speech decoding.
   Fix: state "3 of 4 earlier studies classified; the fourth, Kim et al. 2026 (selective EEG output, cited in the target's Sec. 2), is not classified". Bound "no earlier work reports emission at fixed coverage" accordingly.

8. **minor. Body length over the cap.**
   Evidence: text before "## Appendix" is 7,048 characters without the calc comments (7,103 with them). The cap is 7,000.
   Fix: trimming the replaced sentences in findings 1–2 should bring it under the cap.

9. **minor. Process note in the published JSON.**
   Text: `verification_status.open_items[0]`: "has no source text in the collection and is not classified"; item [1] explains the review's own standing choice.
   Evidence: lessons ban process notes in JSON values. Item [1] also becomes wrong once finding 1 is applied.
   Fix: rewrite item [0] as "Kim et al. 2026 … is not classified in the M08 design count". Replace item [1] with the matched-pool statement.

10. **minor. Target labelled [concurrent] in its own reference entry.**
   Text: reference 2 "Target. arXiv v1, 6 Oct 2026. [concurrent]".
   Fix: remove the label from the target entry.

Checked and correct: 44.42/58.82/21.72/29.98, 1,464/825, 123 sentences (Table 1, App. B); 74.5/56.7/66.6/72.5 and 92.24% (Table 2b, Sec. 4.4); 36.4→50.8 coverage at ranks 21–50; R90 3.0→9.3 (Sec. 4.3, Tables 9–10); free-running prior selected α=0.15, gain 1.25, no positive group (Table 13, G.4); 95.7% wrong-sentence errors ([3] abstract); Défossez 41.3/36.8 (Table A.1). DOIs for refs 1, 3, 4, 5, 7 and the arXiv ids for refs 2, 3, 6 and 8 match their titles, venues and years. The co-control preprint was posted 2026-04-06, exactly 6 months before the target, so the [concurrent] label holds.

linkedin.txt: the bullet "Most of that gain comes from the pre-fusion local scores (72.5% on their own)" is factually wrong (finding 2). The first bullet repeats the non-matched standing (finding 1). All other figures in it are correct.

Count: 10 findings (2 major, 8 minor).

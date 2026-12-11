Evaluator: a language model separate from the writer

# Evaluation: What Are We Actually Decoding? (arxiv-2605.24524)

Source checked: wiki papers/arxiv-2605.24524/source/sc_text.txt (arXiv v1, PDF sha256 42b2c64d..., same PDF as the -srcattr folder). Comparators checked in source: Défossez et al. 2023 (Table 1, Table A.1), Klein et al. 2025 (Sec. 5.1), Zhang & Liu 2026 (arXiv:2610.08229 v1, 6 Oct 2026, Table 1 and Sec. 3), Jayalath & Parker Jones 2026 (arXiv:2609.40359 v1, 30 Sep 2026), d'Ascoli et al. 2025 (Results), Auster et al. (arXiv:2511.04691 v1, 28 Oct 2025, correctly prior). Most numbers in the review match the paper: 44.4/52.1, 21.7/28.6, 1,464/825/388, 66.3/1.53, 0.079/0.068, 42.3, 8.0/43.8, 0.59, 0.72, the Table 11 intervals, and the quotes from Sec. 1, App. B.1 and App. C.1.

## Findings

1. **major. MOUS is wrongly called an "evidence-limited" control. The authors' own MOUS alignment caveat is not credited.**
   Text: Verdict: "The evidence-limited reading of the EEG and MOUS controls fails: their local decoders sit far below published results on the same recordings (Table 24)." The linkedin.txt line "The EEG and MOUS 'evidence-limited' controls ..." repeats the error.
   Evidence: the paper calls only Brennan EEG evidence-limited (Sec. 4.1: "MOUS tests whether the same attribution procedure transfers ... Brennan EEG serves as an evidence-limited negative control"; Sec. 4.3; App. E.8). The App. B.1 sentence about "neural evidence quality rather than architecture selection" is under "EEG instantiation" and covers EEG only. Table 24 is Brennan only. For MOUS the authors themselves say Whisper-derived word timings "slightly degrade absolute MOUS retrieval performance" (App. A.5).
   Fix: limit the "evidence-limited" criticism to Brennan EEG (0.72% among 388 against 5.2% among 190 [2]). State the MOUS gap (21.7% vs 36.8%) separately as a below-prior baseline. Credit the authors' App. A.5 alignment caveat, then say that it does not explain a 15-point gap. Make the same change in the "claims outrun" bullet and in linkedin.txt.

2. **major. The length test changes more than input length, and the "near chance" claim for fixed-length noise is not tested.**
   Text: "The length test names the cue: the same noise falls from 66.3% to 1.53% once lengths are fixed (Sec. 4.2)". Verdict: "The duration result holds".
   Evidence: the abstract and the Sec. 1 contribution bullet credit the collapse to "fixed-duration windows and stimulus-identity splits". Fig. 2a labels the variable-length real-MEG arm "Subject Iso." and the fixed arm "Actual model", so split and length change together. Real MEG also falls, from 90.6% to 5.10% (Sec. 4.2), which the review never reports. Fixed-length noise at 1.53% is about 31 times the 0.05% fixed-length random baseline. Fig. 2a nevertheless labels it "Noise≈Random".
   Fix: say that the two arms differ in both length and split, so the drop cannot be attributed to duration alone. Report the 90.6% to 5.10% real-MEG drop. Add a "claims outrun" bullet: 1.53% is about 31 times chance<!--calc-->, not chance. Soften "the duration result holds" to match.

3. **major. The M07 count treats unlike designs as the same design.**
   Text: Verdict: "17 of 34 already use at test the fact that windows share a sentence, which is what the group context bias adds (Appendix)". The table cell "Each window decoded on its own; of 34 (17)" and the slots note "17 of 34 use sentence membership at test" give the same figure 17 for opposite designs.
   Evidence: in the M07 audit (prior_time_tally), 14 of those 17 feed a whole variable-length sentence or passage as one input. That is the protocol the paper shows leaks duration. Only 3 of 34 combine per-window outputs across a sentence at test (d'Ascoli 2025, Jayalath 2025, and arxiv-2309.07701 with language-model beam search), which is the design GCB shares. The other 17 decode each window on its own.
   Fix: use 3 of 34 as the precedent count for pooling window-level outputs across a sentence, name [8] and [9], and keep "standard" on that basis. Leave 14 of 34 as a separate design: a whole sentence as one input. Correct the slots note so that it no longer reuses the "on its own" count.

4. **major. The standing omits a direct prior that the target itself cites.**
   Text: standing.prior_best "41.3% ... [Défossez]; 41.94% ... [Klein]", with at_publication "level with the best".
   Evidence: MEGformer (Boyko et al., MICCAI 2024, LNCS 15002; target ref [25]) does zero-shot MEG-to-audio segment matching in the Défossez framework on public MEG datasets. Its abstract reports accuracy rising "from the current 69% to 83%" on one dataset (the second figure is 67% to 70%). That reads as top-10 against Défossez's 69-70%, which would exceed the target's R@10 of 73.6%. The Appendix lists it only as "not classified (no source text)", and it was not checked for standing. The paper's PDF could not be fetched during evaluation (the MICCAI page sits behind a verification wall), so the metric, dataset and segment length are unconfirmed. The abstract says the largest gains are on longer fragments.
   Fix: obtain MEGformer (MICCAI 2024 open-access PDF; code at github.com/maryjis/MEGformer) and compare its top-1/top-10 on Gwilliams under 3 s segments and the Défossez split. If it is matched and higher, change at_publication to "below the best" and rewrite the first Verdict sentence and the linkedin line. If it is not matched, state why in the standing basis.

5. **minor. The standing basis does not explain why the result is only "level".**
   Text: basis "3.1 points above the best earlier top-1 on a pool 7% larger ... so it is level rather than a matched new best".
   Evidence: the target's own reimplementation of the Défossez encoder reaches 41.9 ± 0.9 under identical conditions, against 44.4 ± 0.3 for Dense-TCNN (Table 3). That margin is beyond the seed spread, and the pool is larger. The arXiv v1 of Défossez reported about 44% top-1, which supports "level". The basis gives neither point.
   Fix: give the reason in one clause, for example the different split and the MOUS counter-result (Dense-TCNN 21.7 vs 36.8 published). Alternatively, judge M06 under rule (b) and explain why it is not `ahead`.

6. **minor. The M06 state-of-the-art cell is not the best result under the same condition.**
   Text: "41.94% top-1 among 1,363, other pool [3] (2025)".
   Evidence: the cell itself says "other pool". The value is also below the target's own 44.4%, so it cannot be the state of the art. The format rule allows a state-of-the-art cell only for the same task and condition, otherwise "–".
   Fix: put "–", or a same-pool local-decoder value (the local 44.42% in [4] equals the target's own result).

7. **minor. The state of the art for M07 is given without its deciding condition.**
   Text: "on the same pools the [concurrent] history prior of the same group reaches 58.82% and 29.98% top-1 (2026) [4]".
   Evidence: [4] Sec. 3 says "stimulus timing identifies query sentence presentations", so it uses the same oracle grouping, but it pools only preceding windows (causal), with α = 2.7 chosen on validation.
   Fix: add "with the same stimulus-timed sentence grouping, using only preceding windows".

8. **minor. The "One gain, four sizes" bullet names three sizes and mixes runs.**
   Text: "One gain, four sizes: 7.7 ± 0.9 points in Table 3, 8.0 in App. E.3, 8.6 in Sec. 4.3, while ...".
   Evidence: only three sizes are listed. App. E.3 uses a different run with a 44.1% base (Table 4). The 8.6 is the clean-MEG point of the attenuation sweep (Sec. 4.3). The real inconsistency stands: the Dense-TCNN Table 11 per-seed intervals [10.0, 11.6], [8.7, 10.4] and [8.6, 10.4] all lie above the Table 3 mean of 7.7. The Exp-dilated rows show the same pattern (8.7 against intervals of 9.7-12.3).
   Fix: say "three sizes". Note that 8.0 comes from a run with a 44.1% base. Add the Exp-dilated case as a second instance.

9. **minor. The session-isolation figure is given without its conditions.**
   Text: Verdict: "... needs stimulus-side sentence boundaries (Sec. 3.4) and falls to 0.59 points under session isolation (Table 17)."
   Evidence: in Table 17 the pool is N = 7,011 (4.8 times larger) and the base R@1 is 17.0%. The authors attribute the contraction to weaker local logits and larger competition (App. E). The sentence as written implies a link to the grouping.
   Fix: "falls to 0.59 points when sessions are held out and the pool grows to 7,011 (Table 17)".

10. **minor. The Appendix population arithmetic is unclear.**
    Text: "5 studies of the earlier screen are [concurrent]".
    Evidence: the screen's concurrent list holds 8 works (5 from the earlier screen, plus [4], [7] and the MEG-MASC paper).
    Fix: "8 [concurrent] studies (5 from the earlier screen) excluded from the count".

11. **minor. A citation venue is wrong.**
    Text: ref [3] "*arXiv preprint*, 2025".
    Evidence: the source record gives NeurIPS 2025 FMBB Workshop.
    Fix: "NeurIPS 2025 Workshop (FMBB); arXiv:2510.08059". The other DOIs and arXiv ids match their titles. [5]'s arXiv:2405.06459 is the earlier version of the Sci. Rep. paper.

12. **minor. The body sits at the length cap.**
    Text: the body before the Appendix is 6,977 characters, against a 7,000 maximum.
    Evidence: rule 11 says the cap is not a target. The fixes above add text.
    Fix: trim restatement (for example, the M12 paragraph restates Table 6 and Sec. 4.2 at length) to make room for findings 1-3 and 9.

13. **minor. linkedin.txt needs the same corrections as the review.**
    Text: "The EEG and MOUS 'evidence-limited' controls ..."; "Noise inputs score 66.3% with variable-length inputs and 1.53% with fixed windows"; "which a real decoder would have to estimate".
    Evidence: the first is finding 1. The 66.3% is next-token ranking from a separate Whisper-based model, not retrieval, and the fixed arm also changes the split (finding 2). The need to estimate groups is the authors' own concession (App. E.1: "A less structured implementation would need to estimate ... candidate groups"). The review URL is not yet on origin/main.
    Fix: limit "evidence-limited" to the EEG claim. Say "next-token ranking" and mention the split change. Credit the authors with the App. E.1 concession. Post only after publication.

No problems found on these points: English only; no banned words or pipeline vocabulary before the Appendix (the JSON keeps matched_tier labels only); `short` has no slot codes; the M12 section is justified because M12 is a changed component; prior/[concurrent] labels are correct (Klein Oct 2025 is prior; [4] and [7] are within ±6 months after 23 May 2026); the d'Ascoli "50% boost" quote and the App. E.1 concession are correctly located.

Count: 13 findings (4 major, 9 minor).

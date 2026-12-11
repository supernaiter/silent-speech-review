Evaluator: a language model separate from the writer

# Evaluation: LinProVSR review (aaai-38133-linprovsr)

Version check: the source is the AAAI-26 proceedings PDF (DOI 10.1609/aaai.v40i14.38133, pp. 11505-11513, published 14 March 2026), which is the target article. Gates rerun: check_review.py 0 FAIL / 0 WARN, body 6,873 characters.

## Findings

1. **Major: SIFLip's CMLR result is on the target's own test split, not "another division".**
   Text at fault: "SIFLip's 20.55% CER on seen CMLR speakers and 0.79% on GRID (2025), on divisions other than the target's" (M02 State of the art); table cell "[[4]] 20.55% seen-speaker CMLR CER, other division"; verdict.json `prior_best` "GRID 0.79% CER on another division"; M02 audit `state_of_the_art.metric` "LipFormer division (not the official split)".
   Evidence: SIFLip Sec. 4.1.1 says "For both unseen and seen speakers, we follow the division method in [43]", and [43] is LipFormer. LipFormer Table II gives the overlap (seen) division as 11 speakers, 71,452 train and 20,418 test. Its text says that for overlap speakers it follows [11], the CSSMCM official split. The target's Table 2 has the same 20,418 test clips (71,448 train). SIFLip's Table 1 also lists the same baseline values as the target's Table 3: CSSMCM 32.48, LIBS 31.27, CALLip 31.18, LCSNet 30.03, LipFormer 27.79. SIFLip's 20.55% (arXiv v1, 9 June 2025, prior) is therefore the closest like-for-like earlier result: same group, same test set, same baseline table, no external language model. It is 2.79 points better than LinProVSR's 23.34%. Its GRID seen column (CALLip 2.48, LCSNet 2.3, LipFormer 1.45) also matches the target's GRID column, so 0.79 vs 0.99 is probably like-for-like too. SIFLip does use audio-derived word boundaries (MFA) in training (Sec. 4.1.3).
   Fix: Lead the standing with SIFLip: "23.34% against 20.55% for the same group's SIFLip on the same CMLR test, without a language model, but with audio-aligned word boundaries in training." Keep Ma et al. 10.7% as the best result with an external-text language model. Change the M02 State-of-the-art line, the table cell, verdict.json (`prior_best`, `basis`) and the audit's `state_of_the_art` to say "same split". In the M12 section, the "Outperforming all baselines" claim then fails most directly against SIFLip, the authors' own earlier paper.

2. **Major: the LRS2 standing is not like-for-like on training data.**
   Text at fault: verdict.json `basis` "Same test sets and training data on both sides for CMLR and LRS2"; Verdict "its 35.36% LRS2 WER is 1.96 points above that paper's LRS2-only video model (33.4%)"; `short` "LRS2 (35.36% vs 33.4%)".
   Evidence: Ma et al.'s "LRS2" condition is 223 h: the 195 h pre-training set plus the 28 h training set (Sec. 3.1; Table 1, "Ours - LRS2 223"). The target's Table 2 lists only 45,839 training utterances, which is exactly the 28 h training split. Ma et al. also decode with an English language model trained on 166 million characters of external text (Sec. S5). The target trained on about one eighth of the LRS2 video, so the 1.96-point gap does not show it is behind on matched conditions. (Table 4 tags TDNN and SwinLip as "LRS2" without hours, so the target's own LRS2 comparison is also unclear on this.)
   Fix: Say the LRS2 comparison is unmatched: "33.4% with 223 h of LRS2 (pre-training plus training sets) and an external-text language model, against the target's 28 h training split". Remove "training data on both sides" from `basis`. Rewrite `short` to put the matched CMLR comparison (finding 1) first. List the missing hours and language-model statement among the paper's gaps (M07/M12).

3. **Major: the M02 "ahead by design" call rests on an untested delta, and the boundary leaves out a cross-signal precedent without justifying that.**
   Text at fault: "Verdict: ahead by design." and "none of 11 earlier lip-reading decoders with a contrastive or metric objective builds negatives from viseme-confusable text (Appendix)".
   Evidence: (a) The part of M02 that Table 5 tests is text-side contrastive negatives against a base without them. SIFLip already had this, so it is prior work. The new part, choosing negatives that are viseme-confusable, has no matched test, which the review itself says. (b) BPO-AVSR (Wu et al., arXiv 2412.19005, Dec 2024; AAAI 2025) builds rejected transcripts by homophone substitution as hard negatives for an audio-visual recognizer ("we prompt ChatGPT to replace the word with their homophone", Sec. 3.1). Its Table 2 also runs the control LinProVSR lacks: homophone-based negatives 9.5% WER against rule-based replacement 10.4% on How2. The M02 inclusion rule leaves out "audio-visual recognizers tested with audio" but never says why a lip-reading-only boundary is right for a novelty claim. The rules count precedents from any signal unless a narrower boundary is justified. (c) SIFLip contrasts video and text frame by frame, using per-frame labels from word boundaries. LinProVSR contrasts one mean-pooled vector per utterance (Eq. 10). So the target's alignment is coarser than its own prior's, which weakens the "phoneme-level" claim further. (d) The audit's full-text pattern ("hard negative|negative samples") misses "rejected", "preference", "distractor" and "negative pair". Known-item recall is 0.33, and the two missed seeds fall outside the rule. The absence claim is bounded weakly.
   Fix: Either (preferred) change M02 to `standard`, with the note "new selection rule (viseme-confusable vs SIFLip's random substitution); its effect is untested, and confusable-text negatives exist across signals [BPO-AVSR]". Or keep `ahead`, but justify the lip-reading boundary in the Appendix and name BPO-AVSR in the text as the cross-signal precedent and as the template for the missing control. In both cases, add BPO-AVSR to the M02 population note and to "What the field needs next", and add the frame-level vs utterance-level contrast.

4. **Minor: the Prajwal et al. numbers are mislabelled.**
   Text at fault: "reach 30.9% before and 28.9% after language-model rescoring with 698 h".
   Evidence: Prajwal Table 2 gives "+ VTP 30.9", "+ Beam LM rescoring 29.8", "+ Test-time augmentation 28.9".
   Fix: "30.9% without and 29.8% with language-model rescoring (28.9% with test-time augmentation), using 698 h".

5. **Minor: the M12 State-of-the-art cell uses a condition the target excludes.**
   Text at fault: table cell "[[2]] 9.1% CMLR CER, ten runs, with LM"; M12 State of the art "Ma et al.'s 9.1% CER ... audio-feature auxiliary targets".
   Evidence: The 9.1% model is trained to predict audio features, which the target's exclusion rule ("methods that leverage additional audio information") rules out. 10.7% (Table S6) is the video-only number.
   Fix: Use 10.7% (video only, external-text language model) in the cell, and add SIFLip 20.55% (same split, no language model) per finding 1.

6. **Minor: there is an earlier CMLR result below the target's that neither the target nor the review names.**
   Evidence: Ma et al.'s Table 3 lists "CTCH [9] - CMLR 61 - 22.0" CER (2020, prior). The M12 audit counts CTCH-LipNet among the five priors with no source text, but the review never says that a 2020 CMLR-only system already scored below 23.34%.
   Fix: One clause in M12: "even CTCH (2020) reported 22.0% on CMLR [via 2]", labelled as reported in Ma et al.

7. **Minor: the AWER priority claim needs one nuance.**
   Text at fault: "SyncVSR scored F1 over word pairs by grapheme edit distance [[6]]".
   Evidence: Kim et al. (AAAI 2022) is a true precedent: homophene pairs from a viseme-to-phoneme table, with per-word accuracy (Table 6). SyncVSR's binning is by grapheme (spelling) edit distance, so it measures orthographic closeness, not phonetic or viseme confusability. It is a weaker precedent.
   Fix: Keep Kim et al. as the deciding prior and present SyncVSR as "a related confusable-pair evaluation by spelling distance".

8. **Minor: the timing of NestLipGNN is wrong.**
   Text at fault: "NestLipGNN's homophene hard negatives came a month later [[10]]".
   Evidence: The CMC article reads "Received: 23 December 2025; Accepted: 25 March 2026; Published: 08 May 2026". The target appeared on 14 March 2026, so the gap is about two months. The [concurrent] label is right.
   Fix: "came two months later".

9. **Minor: the table repeats its counts.**
   Text at fault: "Audio-visual pairing; of 11 prior (4) (4)" and "One error per system, no spread; of 10 prior CMLR decoders (9) (9)".
   Evidence: The slots.json `field` already contains "(4)" / "of 10 ... (9)", and the renderer appends the count again.
   Fix: Remove the count from `field` (for example "Audio-visual pairing; of 11 prior") so that it appears once.

10. **Minor: the first-public date is inconsistent across files.**
    Text at fault: M12 audit candidate record for aaai-38133-linprovsr: "concurrent; first public 2026-01", and population record `first_public` "2026-01".
    Evidence: The review and the M02 audit use 2026-03 (Crossref published 2026-03-14).
    Fix: Set the target's record to 2026-03, under a slug-suffixed key if the published key cannot change.

11. **Minor: a process note in the JSON.**
    Text at fault: verification_status.open "CFLip (2025, same group) has no source text in the collection ..." and "CALLip (2021) unclassified for lack of source text".
    Evidence: These describe the pipeline's own coverage ("in the collection"), not gaps in the paper.
    Fix: Recast as plain facts ("CFLip values as reported in the target's Table 3") or drop them.

Checked and correct: 12.64 and 1.96-point gaps; 9.9% and 17.8% relative reductions; Table 5 values; base 25.90 vs CFLip 26.20; LIBS in Tables 3 and 4 against the distillation exclusion; the "primary mechanism" / "secondary system" attribution; the SIFLip lexicon-substitution quote and its five shared authors; Eq. 16 normalisation; the 4.41/5.32 top-5 values. All 12 reference DOIs and arXiv ids match their titles, venues and years (Crossref; arXiv first pages).

Count: 11 findings (3 major, 8 minor).

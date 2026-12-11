Evaluator: a language model separate from the writer

# Evaluation: CMTD review (doi-10.21203-rs.3.rs-10510743-v1)

Sources checked: the target's Research Square text (wiki papers/doi-10.21203-rs.3.rs-10510743-v1/source/sc_text.txt), Ma et al. 2022 (arxiv-2202.13084 text, Table 3 and Table S6), SIFLip (arxiv-2506.07572 Table 1), MA-LipNet (arxiv-2601.20881 Table 2), JEP-KD (arxiv-2403.18843 Table I), SBL (arxiv-2005.03846), published MA-LipNet / VALLR-Pin / LinProVSR / cascade-free reviews (origin/main), Crossref for the target, journal version, LinProVSR and Ma et al., arXiv API for refs 3, 4, 5, 7, 8, and web search for multi-token heads in speech recognition.

Checks that pass: all arithmetic (12.09, 2.24, 1.30, 14.90, 0.55, 0.90, 3.41, 4.29) is correct and marked; every quote matches the target (§1, §4.4, §5); Table 2, 3, 4 and §4.8.1 values are right; prior/concurrent labels are right (target posted 2026-09-02; MA-LipNet 2026-01-27 and VALLR-Pin v2 2025-12-29 prior; LinProVSR 2026-03-14, cascade-free 2026-03-23 and DLLM-VSR 2026-05-27 concurrent); all DOIs, arXiv ids, authors and venues match (journal version Multimedia Systems 32(12) 730, posted 2026-11-22). SIFLip's 20.55% is its seen-speaker CMLR column, and the target's Table 1 baselines (CSSMCM 32.48, LCSNet 30.03, LipFormer 27.79) are the same seen-speaker values, so SIFLip is a matched comparator; Ma et al.'s 10.7% is Table S6's VSR model without auxiliary tasks, on the official 20,418-clip test set with a Mandarin LM, as the review states. The standing direction ("below the best") holds.

## Findings

1. **Major. M06 "ahead by design" rests on a boundary that excludes the design's own precedents, and the target's Table 3 shows a prior design gives most of the gain.**
   Text: "The cascaded future-token decoder (M06) is ahead by design: none of the 12 classified earlier CMLR decoders, nor any other lip reader in the collection, trains heads that predict tokens beyond the next one" (Verdict; verdict.json position; <slug>.json expert_take_long) and "Shown on two corpora, this earns ahead."
   Evidence: future-token heads are a published decoder design before the target: parallel MTP heads (Gloeckle et al. 2024, target ref [24]), cascaded MTP (DeepSeek-V3 2024, ref [15]), Medusa heads (ref [25]), and in speech recognition Whisper-Medusa (arXiv:2409.15869, Sep 2024) and multi-token prediction for Speech-LLaMA ASR (arXiv:2409.08148, Sep 2024). The authors themselves frame their contribution as "an early attempt to apply a cascaded multi-token prediction mechanism to visual-ambiguity disambiguation in lip reading" (§1, contribution 1). More importantly, Table 3 implements the prior parallel MTP design in the same VSR model: its main head reaches 24.46% against the 27.08% baseline, so 2.62 of the 3.41 points the review credits to the heads come from the 2024 parallel design, and the cascade's own main-head edge over it is 0.79 points from one run each. The far-head figures the review quotes (25.04% vs 63.08% / 82.22%) do not enter decoding in the no-FTAI rows. Also "The nearest idea ... is the [concurrent] DLLM-VSR" is wrong: Synchronous Bidirectional Learning for Multilingual Lip Reading (Luo et al. 2020, arxiv-2005.03846, in the collection) already trains a lip-reading decoder on right-to-left future context ("the bidirectional context including both the previous and future time steps"), and SyncVSR (target ref [18]) predicts future-aligned audio tokens.
   Fix: recast M06 as "ahead as the first demonstration in lip reading of a language-model and speech-recognition design (Gloeckle et al.; DeepSeek-V3; Whisper-Medusa)", say that prior parallel heads already give 2.62 of the 3.41 points in the target's own Table 3 and the cascade adds 0.79 points in one run<!--calc-->, or downgrade to standard if the setting definition is the decoder design across speech recognizers. Name SBL (2020) as the earlier lip reader using future context in decoder training, keeping DLLM-VSR as concurrent. Bound the Appendix absence statement to lip readers and name the speech-recognition precedents there.

2. **Major. The second reason the review gives for undoing the "state-of-the-art" claim is unsound, so the M12 argument in the Verdict does not stand as written.**
   Text: "the 0.55-point lead over the [concurrent] LinProVSR [6] is smaller than the 0.90-point spread across path budgets reported on the same test set" (Verdict) and "CER moves 0.90 points across budgets, more than the 0.55-point lead over LinProVSR, and no result has a run spread, whereas Ma et al.'s ten-run standard deviation was 0.05 points" (claims section).
   Evidence: the 0.90 points is a hyperparameter sweep (Table 4: 22.79-23.69), not run-to-run noise. Four of the six budgets (Top-5 to Top-50: 23.53, 22.98, 22.79, 23.00) still beat LinProVSR's 23.34, and Top-100 (23.35) ties it; the review's own run-spread reference (0.05 points in Ma et al.) argues that the lead is larger than typical run noise, not smaller. That Table 4 is on the test set is an inference from 22.79 equalling Table 1 (the target does not name the set). The real issue is test-set selection: the default budget is the best of six on the reported set. The "state-of-the-art" claim is already undone by comparison coverage (Ma et al. 10.7%, SIFLip 20.55% and others omitted), which is a valid M12 point; the spread argument adds nothing to that and is aimed at a concurrent work.
   Fix: drop "smaller than the 0.90-point spread" from the Verdict and verdict.json/<slug>.json; in the claims section say "the default path budget is the lowest of six budgets on what appears, from the matching 22.79%, to be the test set (Table 4); four of the six still beat LinProVSR". Keep the coverage reason as the one that undoes §5.

3. **Minor. "Four lower earlier results" undercounts, and the Appendix list of lower earlier results is incomplete.**
   Text: "Table 1 omits four lower earlier results" (Verdict) and Appendix "Earlier CMLR results below the target's 22.79%: Ma et al. 9.1 and 10.7, VALLR-Pin 7.89, SIFLip 20.55, MA-LipNet 21.49, and CTCH 22.0".
   Evidence: the review's own list contains five systems (CTCH 22.0% is also below 22.79%). JEP-KD (arXiv:2403.18843, March 2024, in the classified population) reports 14.26% and 19.92% on CMLR (Table I), and lists CT-MIR-Net at 21.45%; both are below the target and missing. JEP-KD uses a WeNetSpeech-trained ASR teacher, so it is not a matched comparator, but it belongs in the "below the target" list.
   Fix: "Table 1 omits at least seven lower earlier results"; add JEP-KD 14.26 / 19.92 (external ASR teacher) and CT-MIR-Net 21.45 (as reported by JEP-KD) to the Appendix list.

4. **Minor. The 3.41-of-4.29 attribution bundles the decayed loss weights and states an inference as fact.**
   Text: "The MTP rows of Table 2 decode from the main head alone, so 3.41 of the 4.29 points between baseline and full model come from the extra heads as a training signal".
   Evidence: arithmetic is right (27.08-23.67, 27.08-22.79), but 23.67 is the MTP + loss-attenuation row; heads alone give 2.86 points (27.08-24.22). That the no-FTAI rows decode from the main head is not stated in the target; it is inferred from Table 3's main-head 23.67 equalling Table 2's MTP + Loss row. The authors themselves say MTP "provides effective supplementary supervision for the decoder" (§4.5), so the training-signal reading should be credited to them.
   Fix: "Table 3's main-head 23.67% equals Table 2's MTP + loss row, so those rows appear to decode from the main head alone: 3.41 of the 4.29 points (2.86 from the heads, 0.55 from their decayed weights) come from training<!--calc-->, as the authors' own 'supplementary supervision' (§4.5) implies."

5. **Minor. Internal inconsistency on what was tuned.**
   Text: "Path budget, head count and threshold come from tables whose default rows equal the Table 1 test value (22.79% in Table 4; 23.67% in §4.8.1)."
   Evidence: no table or figure varies the 0.3 threshold (the review itself says "no threshold sweep" under M07), and 23.67% equals Table 2/Table 3 values, not Table 1.
   Fix: "Path budget and head count come from sweeps whose defaults equal the reported test values (22.79% in Table 4, Table 1; 23.67% in §4.8.1, Table 2); the threshold and α are not swept."

6. **Minor. GRID standing omitted.**
   Text: verdict.json standing "paper": "... 1.00% WER GRID ..." with no GRID prior; body mentions only LinProVSR's 0.99%.
   Evidence: the same group's SIFLip reports 0.79% on GRID seen speakers (SIFLip Table 1), prior to the target and below its 1.00%; the target's "competitive results on GRID" (§5) omits it as well.
   Fix: add "On GRID, 1.00% is above SIFLip's 0.79% (seen speakers), which Table 1 also omits" to the claims section and to standing.prior_best.

7. **Minor. MA-LipNet is a weak standing anchor.**
   Text: "2.24 and 1.30 points above SIFLip (20.55%) [3] and MA-LipNet (21.49%) [4]".
   Evidence: MA-LipNet's 21.49% equals SIFLip's ablation rows "Base w/ IDCFL" and "w/o L_ED" (21.49 / 33.13), it states no test split, and the published MA-LipNet review records that its reference list does not match its text. It is prior and lower, so it can stay in the omitted list, but the Verdict's comparison sentence is stronger with SIFLip and Ma et al. alone.
   Fix: keep MA-LipNet in the omitted-results list and drop it from the first Verdict sentence (also saves characters).

8. **Minor. Banned wording in the Appendix.**
   Text: "12 classified from their source text".
   Evidence: "classified from" is on the banned list for published text.
   Fix: "12 with source text, each classified".

8 findings: 2 major, 6 minor.

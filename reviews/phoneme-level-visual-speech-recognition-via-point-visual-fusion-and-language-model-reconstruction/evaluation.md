# Evaluator: a language model separate from the writer

Date: 2026-12-10. Review evaluated: `phoneme-level-visual-speech-recognition-via-point-visual-fusion-and-language-model-reconstruction.md` and its JSON files, claims.md, notes.json and the five audits. The evaluator checked sources directly: the target v2 text, the target v1 PDF and text, arXiv 2606.00751 (v1 and v2), arXiv 2609.20839, arXiv 2602.19316, Liu et al. 2020, Fenghour et al. 2021 (Sensors), and the DOI records.

Counts: 2 high, 10 medium, 9 low.

## Confirmed (no action)

- **DOIs.** All eight DOIs resolve to the stated works with matching authors and pages. This includes the target's DOI, 10.1109/ICASSP55912.2026.11462334: ICASSP 2026, pp. 10477-10481, Teng, Zhang and Saitoh.
- **Dates and labels.**
  - Target v1: arXiv:2507.18863v1, 25 Jul 2025, so it was first public in 2025-07.
  - VALLR: 2503.21408, 2025-03, labelled [concurrent].
  - USR 2.0: 2602.19316v1, 22 Feb 2026, labelled [later].
  - arXiv 2606.00751: v1 30 May 2026, labelled [later].
  - arXiv 2609.20839: v1 30 Jul 2026, labelled [later].
  - Li et al. 2024 (2411.10657) is prior.
  - All labels are correct.
- **Exact quotes.**
  - "using only LRS3 data" and "surpasses the majority of recent works" (target Sec. 4).
  - "after observing the percentages that can achieve better WER" (v1 Sec. 5.3.2).
  - "rather than the teacher-forced decoding protocol reported in the original work" (2606.00751, p. 15).
  - The later paper's reference [38] is the target: ICASSP 2026, pp. 10477-10481.
- **Numbers.**
  - Target v2 Table 1: 17.1/16.0 and 17.3/20.3.
  - Target v2 Table 2: 24.93, 16.03, 25.59, 18.21 and 17.29.
  - Target v1 Table 2: 17.7/17.4.
  - 2606.00751 Table 3: 35.2/26.9 and 41.2/38.7.
  - 2609.20839 Table 2: 26.67/26.55 and 35.45/36.68.
  - USR 2.0 Table 8: 12.6% with 656 labelled and 2,649 unlabelled hours, no language model.
  - Ma et al. 2022: 27.6 ± 0.2 at 818 h.
- **Calculations.** 6.4%, 17.3%, 36% and 1.0 point are correct as arithmetic.
- **PECT Table 2 typo reasoning (the 24.91 cell).** The reasoning is sound and can be settled: 2606.00751 Table 4 gives V-ASR [38] Stage 2 LRS2 WER 34.91, and PV-ASR 26.55, which equals the S23→St PV-ASR cell. The 24.91 is therefore 34.91. See finding 10.
- **Form.**
  - Body length: 6,733 characters.
  - check_review.py: 0 FAIL, 1 WARN (read budget).
  - Three uses of `<!--calc-->`, placed correctly.
  - No Japanese, no model names, no "single run".
  - `matched` is null for every slot without its own audit.
  - `short` has no slot codes.
  - The "inherited" class in plan.json is allowed.

## Findings

### 1. High: the "same labels" comparison in the Verdict and standing is unsupported, and the authors' own label-matched baseline is ignored

**Location:**
- Verdict, sentence 1: "1.0 point better than Auto-AVSR on the same LRW, LRS2 and LRS3 labels".
- verdict.json `standing.prior_best` and `standing.basis`.
- verdict.json `position`.
- extra.json `standing.prior_same_labels`.

**Evidence:**
- The target never states which Auto-AVSR checkpoint it used. Sec. 3 says only "pretrained on a 5000-English word vocabulary class from LRW, LRS2, and LRS3". The review itself asks "Which Auto-AVSR checkpoint initializes the front end?", and verification_status says it "is not stated".
- The authors' later papers say: "Our methods are initialized from Auto-AVSR pretrained weights trained on 3,448 hours of large-scale audio-visual data". See 2606.00751 Table 3 caption (v1 and v2) and 2609.20839 Table 1 caption. Both tables mark Auto-AVSR 818 h as "Extra Data ✓" and PV-ASR as "–".
- The authors give the label-matched comparator, "Auto-AVSR Finetuned Baseline … initialized from the same pretrained weights and fine-tuned only on the target datasets":
  - 2606.00751 Table 3: 33.0% on LRS2 and 29.8% on LRS3.
  - 2609.20839 Table 1: 30.7% on LRS3.
- Against that baseline, free-running PV-ASR is 6.1 points better on LRS2 (26.9 against 33.0) and 8.9 points worse on LRS3 (38.7 against 29.8).
- Even inside the 818 h class, the best prior is Ma et al. 2022 [11] at 818 h: 27.6 ± 0.2 mean and 27.3 best. The margin is therefore 0.7 points or less, not 1.0.
- The standing is internally inconsistent. It is labelled `below the best`, yet `basis` calls 26.9 against 27.9 the like-for-like comparison, which would make it level or better.

**Fix:**
- Keep "below the best" (17.4 against 14.6, which is also the likely shared-initialization class).
- Replace the "1.0 point better … same labels" clause with the authors' matched baseline: "26.9% against 33.0% for Auto-AVSR fine-tuned from the same weights on LRS2, but 38.7% against 29.8% on LRS3 [4, Sec. 4.7, Table 3]".
- Update `standing.prior_best`, `standing.basis`, `position` and the extra.json key to match.

### 2. High: "the 818 hours behind its 27.9%" states a checkpoint the paper does not give

**Location:** "Where the claims outrun the evidence", bullet 1.

**Evidence:**
- The paper does not state the checkpoint (see finding 1).
- The same authors' later work initializes from the 3,448 h model, which adds automatically labelled VoxCeleb2 and AVSpeech.
- The bullet also contradicts the review's own question to the authors.

**Fix:** Write: "…come from Auto-AVSR weights trained on LRW, LRS2 and LRS3 (Sec. 3); the checkpoint is not named, and the authors' later systems start from the 3,448-hour model [4]". The overreach point stands either way.

### 3. Medium: the standing covers only LRS2, which hides the LRS3 result

**Location:** Verdict, sentence 1; `short`; `standing`.

**Evidence:**
- On LRS3, the free-running re-score is 38.7%. That is behind Auto-AVSR 818 h (33.0%, target Table 1) and the matched baseline (29.8%), both in 2606.00751 Table 3.
- Even the teacher-forced 20.3% is behind the 19.1% at 3,448 h.
- The Verdict's only quantitative comparison after re-scoring is a favourable LRS2 margin.

**Fix:** Add the LRS3 figures to the standing sentence or to `basis`.

### 4. Medium: wrong section for the teacher-forcing statement, and the body gives no location

**Location:** notes.json h1 and h2 (`"Sec. 5, p. 15"`); extra.json `verification_status.teacher_forcing` ("Sec. 5"); claims.md rows 27 and 29; Verdict and M12 citations of [4].

**Evidence:**
- In both 2606.00751 v1 and v2, the passage is in Sec. 4.7, "Comparison with State-of-the-Art Methods", p. 15 (v1 p. 14-15).
- The re-scored values are in Table 3.
- Sec. 5 is "Limitations and Future Work".

**Fix:**
- Correct the location to Sec. 4.7 and Table 3 in notes.json and verification_status.
- Add "(Sec. 4.7, Table 3)" after [4] in the M12 section or the Verdict.

### 5. Medium: M06 omits the closest prior, which the target itself cites

**Location:** M06 section, evidence paragraph.

**Evidence:**
- Sheng et al. 2021, ASSTGCN (IEEE Trans. Multimedia 24:3545-3557, target ref. [15]), is a sentence-level LRS2/LRS3 system. Its graph convolution over landmarks is fused with video: target Table 1 lists it as "Video+38-Points", LRS2 55.7 and LRS3 62.7.
- The review names only:
  - LipFormer: GRID and CMLR, no graph.
  - Liu et al. 2020: word-level LRW, audio-visual.
- The Appendix mentions ASSTGCN only as "not in the collection".
- The rules require naming target-cited priors that are missing from the collection.

**Fix:** Add one sentence: "the target's own Table 1 lists an earlier graph-over-landmarks plus video system on LRS2 and LRS3 (Sheng et al. 2021, 55.7% / 62.7%)". Label it as described through the target's citation, but without that phrase in the text. Add the reference.

### 6. Medium: Liu et al. 2020 is counted as sentence-level, but it is word-level LRW audio-visual work

**Location:**
- Appendix, M06 landmark topic: "Sentence-level landmark-video fusion read: [5], [8]".
- Appendix: "landmark graph 5 (designs: Liu et al. 2020, a point-cloud graph …)".
- M06 body sentence on [8].

**Evidence:**
- Liu et al. 2020 Sec. 3.1: "our experiments are conducted on … Lip Reading in the Wild (LRW)", which is a 500-word classification task.
- Pouthier et al. 2023, the point-cloud graph, is also word-level.
- The same Appendix excludes "the word-level LRW benchmark" from the sentence-level population, so the population rule is applied inconsistently.

**Fix:**
- Label [8] "word-level (LRW), audio-visual".
- Remove it from the "sentence-level … read" list.
- Either drop the word-level studies from the 5 landmark-graph designs or state the boundary.

### 7. Medium: the "date unresolved" bin includes studies whose position in the window is known

**Location:** Appendix population line: "date unresolved (2025 without month, or no year): 101". Also the LRS2 subset's "date unresolved 13", extra.json `setting`, and the audits' `dated_pattern_counts`.

**Evidence:**
- The stated concurrent window is 2025-01 to 2026-01. Every study dated 2025 is therefore [concurrent] whatever its month. That covers 75 of the 101.
- Most of the 26 no-year studies carry their year in the id, and most of those are earlier than 2025-01, so they are prior. Examples: isca-abdelaziz13, -14, -17b; isca-heckmann00 and -01; isca-lan09_avsp, which is a landmark-stream match; isca-kandala19; isca-koumparoulis19; isca-potamianos01; isca-li23k; isca-ma19b; isca-ochiai19.
- The writer lessons require checking the real year of empty-year candidates.
- The undated bin holds 12 landmark-stream, 2 landmark-graph and 32 pixel-front-end matches, so the prior denominators (414; 78 for LRS2) and counts shift.

**Fix:**
- Move the 2025 studies to [concurrent].
- Resolve the no-year studies from their ids or venues.
- Recompute the prior counts, or state the shift.

### 8. Medium: the M03 absence claim misses a close prior, and the required recall sample is empty

**Location:** M03 "Usual approach": "no earlier study among 5,462 in all signal types trains on random phoneme insertions, deletions and substitutions (Appendix)". Also the M03 audit `recall_sample: []`.

**Evidence:**
- Fenghour et al. 2021, "An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading" (Sensors, doi:10.3390/s21237890), is in the population and in the unit-to-word list. Its Sec. 3.4, "Data Noisification", applies "random deletion, insertion, substitution, and swapping" to viseme strings for an LRS2 viseme-to-word converter.
- Its text presents this mainly "for the purpose of evaluating how robust the viseme-to-word classifier is". Whether it also trains on the noised strings should be checked. Confidence that it is training-time augmentation: medium-low.
- The corruption pattern requires "phoneme", so it cannot match "viseme". The audit records that corruption terms alone recall 1 of 3 known items.
- SKILL.md requires the full-text step with a read recall sample for any absence claim.

**Fix:**
- Name Fenghour et al. 2021 as the deciding prior in the M03 section, for example "the same corruption operations were applied to viseme strings to test a converter's robustness".
- Bound the claim to training-time use.
- Add viseme synonyms to the pattern and run and read the recall sample.

### 9. Medium: M12's spread argument does not undo the conclusion it names

**Location:** M12 section: "One named configuration moved from 17.4% (v1) to 16.03% (v2, Table 2), more than the 1.05-point landmark gain, with no spread to tell recipe from noise". Also "Verdict: behind; … 22 earlier LRS2 studies name a spread".

**Evidence:**
- v1 and v2 are not one configuration:
  - v1 Sec. 5.3.1: "All the models have the same amount of training data, which is 661 hours, derived from the combination of the LRS2 and LRS3 datasets".
  - v2 Table 1 lists 223 h for LRS2, with dataset-specific fine-tuning (Sec. 3).
  - So the 1.37-point shift is a recipe change, not evidence of run noise.
- The review's own yardstick, Ma et al. 2022 [11], shows LRS2 run standard deviations of 0.2-0.5, which is below the 1.05-point gain.
- What does undo the headline and the Table 2 conclusions is the undisclosed decoding protocol and noise-level selection on test results. Those are already in the section.
- "22 earlier LRS2 studies name a spread" is an upper bound from keyword matches (the Appendix says "upper bounds"), yet the body states it as fact.

**Fix:**
- Base the `behind` verdict on test-time decoding not being stated and on selection on test data, naming the conclusions they undo: the headline 16.0/20.3 and the Table 2 noise-level choice.
- Drop or rephrase the v1→v2 sentence as an undisclosed recipe change between versions.
- Write "up to 22".

### 10. Medium: M03 attributes "no gain" to the authors, who do not say it

**Location:** M03 section: "With free-running Stage 1 decoding the authors find no gain"; slots.json M03 note "No gain free-running"; Verdict and `position`: "the error-training gain vanishes".

**Evidence:**
- 2609.20839 presents S23→St only as a baseline row in Table 2. The authors do not state that synthetic-error training gives no gain.
- The row values:
  - PV-ASR, LRS2: 26.67 → 26.55.
  - PV-ASR, LRS3: 35.45 → 36.68.
  - Across the other Stage 1 models, LRS2 changes by at most 1.3 points (Base 34.58 → 33.30), leaving aside the 24.91 typo cell.
  - LRS3 results are mixed.
- "No gain" is therefore the review's reading, not the authors' finding.

**Fix:**
- Write "the authors' later Table 2 shows little or no gain: …".
- Cite 2606.00751 Table 4 (V-ASR 34.91) for the typo cell in verification_status instead of "out of line with its neighbours".

### 11. Medium: State of the art cells do not match their task and condition

**Location:** The 13-components table, rows M12, M07 and M06.

**Evidence:**
- **M12** reads "[3] 12.6% LRS2 [later]". That is not a result on the evaluation step, and it contradicts the M12 section's state of the art: Ma et al. 2022, 27.6 ± 0.2 over ten runs.
- **M06 and M07** cite USR 2.0, which was trained on 656 labelled and 2,649 unlabelled hours with no landmark stream and no phoneme-to-text stage. That is a different data and design condition from the target's 223 h or 438 h fine-tuning.
- SKILL.md requires a result on the same task and condition, or "–".

**Fix:**
- M12 → "[11] 27.6 ± 0.2% LRS2, ten runs, 818 h".
- M06 and M07: either state the data condition in the cell or use "–".

### 12. Medium: the LRS3 overreach bullet does not credit the authors' concessions and argues the weaker point

**Location:** "Where the claims outrun the evidence", bullet 2.

**Evidence:**
- The authors themselves say landmarks "may slightly degrade performance on LRS3" (Sec. 4) and that the method "shows a slightly higher WER" on LRS3 (Sec. 6).
- "Surpasses the majority of recent works" is literally true by row count. In target Table 1, 20.3% beats 6 of the 9 other rows.
- Comparing V-ASR with PV-ASR does not bear on that sentence.
- The stronger and fair point: free-running, LRS3 is 38.7% [4], which beats only 3 of the 9 rows (62.7, 43.3 and 40.6).

**Fix:** Credit the concessions to the authors and restate the point with the free-running LRS3 value.

### 13. Low: `short` states teacher forcing as fact

**Location:** verdict.json `short`, and the row's `en.summary`.

**Evidence:** The target never states its decoding protocol. The teacher-forcing statement comes from the authors' later paper.

**Fix:** Write "…the 16.0% camera-ready figure was, per the authors' later paper, teacher-forced; free-running it is 26.9%". Keep it under 200 characters.

### 14. Low: "does not hold" is slightly stronger than the source, and the v1 figure has the same exposure

**Location:** Verdict, sentence 1.

**Evidence:**
- The later paper says teacher-forced evaluation "may therefore overestimate real-world recognition performance".
- The v1 17.4% used as the release headline presumably came from the same protocol, but the sentence treats it as valid.

**Fix:** Write "the camera-ready 16.0% is a teacher-forced figure (the same likely holds for v1's 17.4%); the authors' own free-running re-score is 26.9%".

### 15. Low: "noise level picked on test results" is an inference presented as a quote-backed fact

**Location:** Verdict, sentence 3; M12 section.

**Evidence:**
- v1 Sec. 5.3.2 says only "after observing the percentages that can achieve better WER". The observed WERs are the test-set values of v1 Table 5, and no validation set is reported.
- v2 Sec. 4 likewise tests 0, 10, 20 and 30% only on test.

**Fix:** Write "chosen after observing WER, and the only WERs reported are test-set WERs", with `<!--calc-->`.

### 16. Low: "Size matters" overstates what M07's comparison isolates

**Location:** M07 section: "Size matters: LRS2 error falls from 25.59% (Flan-T5) to 18.21% (BART) …".

**Evidence:**
- Flan-T5 → BART → NLLB changes both the model family and its pretraining.
- Only NLLB-600M → 1.3B isolates size: 17.29 → 16.03, 1.26 points, under the teacher-forced protocol.

**Fix:** Write "model choice matters; within NLLB, 600M → 1.3B gives 17.29% → 16.03%".

### 17. Low: the Verdict and the M03 section give different reasons for M03 being "standard"

**Location:** Verdict, sentence 2 (M03's design "came earlier" via [7]), against M03 section ("the variant is new, its benefit is not shown").

**Evidence:**
- Li et al. [7] trains on recognizer outputs, not synthetic errors.
- Under SKILL.md, a design absent from every prior study meets rule (a) for `ahead`. Calling it `standard` rests on "difference not supported well enough to call", which is the writer lesson "a novel component shown once is standard". That basis is acceptable, but the Verdict misstates it.

**Fix:** In the Verdict, say that M03 is standard because its gain is not shown free-running, not because it came earlier.

### 18. Low: the Appendix names fewer unit-to-word decoders than the M03 count

**Location:** Appendix, M06 sequence-objective: "unit-to-word stage 13 (decoders: [9], [6], two Fenghour et al. papers, a viseme-to-text model for silent speech)".

**Evidence:**
- The list names 5 decoders, but the audit and the M03 table cell count 6. The missing one is Fenghour et al. 2021 (Sensors), a third Fenghour paper.

**Fix:** Name all three Fenghour papers, or say "6 decoders".

### 19. Low: process wording in the Appendix and plan.json

**Location:**
- Appendix, M12 recall: "missed: Zhang et al. 2019, whose index record names no LRS2 WER".
- plan.json `population`: "ledger names lip reading …".

**Evidence:** "index record" and "ledger" are pipeline vocabulary.

**Fix:** Write "missed: Zhang et al. 2019". Write "study record" in plan.json.

### 20. Low: the authors' own matched baseline differs between their later papers

**Location:** Questions for the authors (missing item).

**Evidence:**
- The Auto-AVSR fine-tuned baseline on LRS3 is 29.8% in 2606.00751 Table 3 and 30.7% in 2609.20839 Table 1.
- The PV-ASR LRS3 Stage 2 WER is 38.7 in 2606.00751 Table 3 but 35.96 in its Table 4.

**Fix:** Optionally add a question asking which free-running LRS3 value is final.

### 21. Low: the M03 state of the art is not on a matched Stage 1

**Location:** M03 "State of the art" line and table cell: "22.2% on LRS2 with greedy decoding".

**Evidence:**
- The 22.2% uses a different Stage 1 (HP-VSR-FiLMFuse L4, 2609.20839 Table 1) and a pseudo-label curriculum.
- On the target's own PV-ASR Stage 1, the best curriculum row (S23→P23→Pt) is 24.35%.

**Fix:** Name the Stage 1, or quote the PV-ASR column value, 24.35%.

## Required fixes by impact

1. Findings 1 and 2: replace the "same labels / 818 h" comparison with the authors' matched baseline (33.0 / 29.8), and state that the checkpoint is not named.
2. Finding 3: add LRS3 to the standing.
3. Finding 4: correct the location of the teacher-forcing statement to Sec. 4.7, Table 3.
4. Findings 5 and 8: name ASSTGCN for M06 and Fenghour et al. 2021 for M03; bound the M03 absence claim and run the recall sample.
5. Findings 9 and 10: rebase M12 on decoding and test-set selection, and attribute the free-running reading to the review.
6. Findings 6, 7 and 11: fix the population boundary, the date bins and the State of the art cells.
7. The remaining low findings.

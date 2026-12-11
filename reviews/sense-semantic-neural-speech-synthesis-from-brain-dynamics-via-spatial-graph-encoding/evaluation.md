Evaluator: a language model separate from the writer

Evaluation of the SENSE review (arXiv:2609.37601v1), 2026-12-11. Checked against the paper's text (Tables 1-5, A.2, A.5-A.8, Sec. 4, App. A.5, A.9), FE-Phoneme Table II (arXiv:2501.04844), the Kapoor thesis Table 7.2 (UEF, May 2026), the Ben Ticha ECoG paper (arXiv:2512.04618, Sec. 2), notes.json, both audits, the slots, verdict.json and linkedin.txt. Mechanical gate: check_review.py 0 FAIL, 0 WARN, body 6,819 characters.

## Findings

1. **major. Standing "level with the best" should be "below the best".**
Text: verdict.json `"at_publication": "level with the best"`; Verdict sentence 1 "level with the best prior result"; `short` "Level with the best N400 EEG-to-speech result (10.44 vs 10.18 dB MCD)"; linkedin.txt "SENSE is level with the best earlier result".
Evidence: FE-Phoneme CB-0 reports 10.18 ± 0.11 / 9.58 ± 0.16 / 10.29 ± 0.35 dB MCD (unseen speech / subject / both, 95% CI, Table II). SENSE reports 10.44 ± 0.01 / 9.928 ± 0.03 / 10.44 ± 0.10 (Table 1). SENSE is worse on MCD on all three splits. On two of them the gap is larger than FE-Phoneme's own interval (0.26 against ±0.11; 0.35 against ±0.16). MCD is the metric the review uses for every state-of-the-art line. Mel-Corr goes the other way, but SENSE leads beyond the interval on only one split: 28.50 against 27.10 ± 1.05. On the subject split it is a tie (32.07 against 32.03 ± 1.48), and on the both split it is inside the interval (31.18 against 28.34 ± 3.17). A paper that is worse beyond the spread on the headline distortion metric, and level or slightly ahead on the correlation metric, sits below the best. It is not level with it. Scorer parity also favours SENSE in this comparison (finding 2), which makes "level" more generous still.
Fix: set `at_publication` to "below the best". Verdict sentence 1: "...against 10.18 dB and 27.10 published for FE-Phoneme [2], below the best prior result on MCD on all three splits (by 0.26, 0.35 and 0.15 dB<!--calc-->) and level on Mel-Corr...". Change `short` and linkedin.txt to match, e.g. "Below the best earlier N400 EEG-to-speech result on MCD (10.44 vs 10.18 dB)...".

2. **major. The cross-paper comparison assumes the same scorer, and SENSE's own reruns of FESDE argue against it.**
Text: Verdict "on the same split"; standing `basis` "Same corpus, test design and metrics".
Evidence: SENSE rescores FESDE above FESDE's own published numbers. Mel-Corr is 19.14 / 18.70 / 19.87 in SENSE Table 1, against 13.97 / 13.65 / 13.05 in FE-Phoneme Table II, about 5-7 points higher on every split. MCD is also slightly better on two splits (11.71 vs 11.84, 11.73 vs 11.76). The FE-Phoneme rerun goes the other way and comes out worse than its published numbers. SENSE defines MCD with 25 coefficients and DTW, and Mel-Corr with length truncation (App. A.6). FE-Phoneme gives only the MCD formula. A difference in scorer or rerun protocol is therefore at least as likely as "weaker reruns". The review does not mention this asymmetry, and it leaves the matched-scorer condition unstated.
Fix: add one sentence to "Where the claims outrun the evidence": SENSE's rerun of FESDE scores 5-7 Mel-Corr points above FESDE's published values while its rerun of FE-Phoneme scores below them (Table 1 vs [2] Table II), so the two papers' evaluators are not shown to agree. Name the scorer difference in `standing.basis`. Add a question asking the authors to score FE-Phoneme's released checkpoint with their evaluator.

3. **major. "Weaker reruns" is false for FESDE (short, linkedin.txt).**
Text: `short` "its lead over earlier methods rests on weaker reruns"; linkedin.txt "rests on reruns of the baselines that score below their published numbers".
Evidence: as in finding 2, the FESDE rerun scores above FESDE's published values on Mel-Corr for every split and on MCD for two of the three. Only the FE-Phoneme rerun scores below its published values.
Fix: "its lead over earlier methods holds only against its own rerun of FE-Phoneme, which scores below FE-Phoneme's published numbers". Use the same wording in linkedin.txt.

4. **major. The M02 gain is measured from a baseline that is below its published level, and the review does not draw that conclusion.**
Text: "it improves FESDE and FE-Phoneme by 0.80 and 0.61 dB (Table 3)"; Verdict "improves three encoders by 0.41 to 0.80 dB".
Evidence: on the subject split, FE-Phoneme + ESC reaches 10.04 dB (Table 3). That is still 0.46 dB worse than FE-Phoneme's own published 9.58 dB without ESC (Table II)<!--calc-->. SENSE with ESC, at 9.928, is also worse than that published value. The 0.61 dB gain is measured from a rerun at 10.65. Nothing shows that ESC adds anything to an encoder trained to its published level. A regularizer can make up for an undertrained baseline. This is the strongest counterexample to the size of the "ahead" gain. The design verdict (0 of 19) still stands, because it is a design verdict.
Fix: keep M02 `ahead` by design (rule a: 0 of 19 prior, deciding priors [2] and [5] read, repeated on three encoders with a shuffled-target control). Add to the M02 section: "Each gain starts from the authors' reruns. FE-Phoneme with the loss (10.04 dB) does not reach FE-Phoneme's published 9.58 dB without it [2], so the loss has not been shown to help a baseline trained to its published level." In the Verdict, change "(Tables 2-3)" to "(Tables 1-3)", because the no-ESC baselines are in Table 1.

5. **major. "The gain is not semantic" quotes only the smallest of three inconsistent BERTScore deltas.**
Text: Verdict "its gain is acoustic, 2.38 Mel-Corr against 0.004 BERTScore (Table A.7)"; M02 "The gain is not semantic: the EEG condition adds 0.002 BERTScore over a null condition"; linkedin.txt "BERTScore moves by 0.004".
Evidence: Table 2 gives BERTScore 0.1088 with ESC and 0.0763 without, +0.0325 (about 43% relative)<!--calc-->, and WER 0.9948 against 1.0323. Table A.8 gives 0.096 against 0.090 for the same pair of rows. Table A.7 gives +0.004, but under null conditioning. So the paper's own estimate of ESC's semantic gain ranges from 0.004 to 0.0325, depending on the table. The review points out the A.8 vs Table 2 difference for the full model only, and then uses the smallest figure as if it settled the question. The position "no recovered meaning" is still well supported, because BERTScore stays near 0.1 and WER near 1, and the authors concede it in App. A.9.3. The specific claim that the gain is "acoustic, not semantic" is not settled by the paper's tables.
Fix: "its semantic effect is small and inconsistent across the paper's own tables: +0.033 BERTScore in Table 2, +0.006 in Table A.8, +0.004 under null conditioning in Table A.7, with BERTScore near 0.1 and WER near 1 in every case." Make the same change in linkedin.txt and `short` ("improves acoustics, not meaning" can stay if it is backed by the near-floor absolute values rather than by the 0.004 figure).

6. **major. The checkpoint-selection claim leaves out the paper's own statement, and the Verdict links it to a conclusion it does not affect.**
Text: Verdict "With word error rates near 1 for every system and checkpoints chosen on the test lists in the released code, no recovered meaning is shown."; claims bullet "Training runs 'until validation performance plateaus' (Sec. 4), but the released config validates on the three test lists and train.py keeps the checkpoint with the lowest mel loss on them"; M12 cell "Baseline reruns; selection data not stated", verdict `not_reported`.
Evidence: App. A.5 says "We save a checkpoint every 5,000 steps and evaluate the checkpoint at step 200,000, where validation performance plateaus." The paper therefore states a fixed-step selection. What it does not say is which data showed the plateau. The review does not report this statement (fairness rule: report what the authors say before criticising it). The released code keeping a best-on-test checkpoint does not show that Table 1 used that checkpoint. Test-list selection would also make SENSE's numbers look better, not worse. It cannot undo "no recovered meaning", which rests on WER and BERTScore. The conclusion it could affect is SENSE's lead over the reruns, but those margins are 0.29-0.72 dB MCD, and the review does not argue that selection could close them. Under rule 10, M12 belongs in the Verdict or gets `behind` only when it undoes a named conclusion. The review names none, so `not_reported` is the correct verdict and `behind` is not justified. The cell text, however, is wrong: the selection step is stated.
Fix: Verdict sentence 5 becomes "With word error rates near 1 for every system, no recovered meaning is shown." Rewrite the claims bullet: "App. A.5 evaluates the step-200,000 checkpoint 'where validation performance plateaus' but names no validation split; the released config uses the three test lists as validation loaders and train.py saves the best checkpoint on them (configs/sense.json)." Change the M12 cell to "Fixed step 200k; plateau split unnamed; released code validates on test lists" and keep `not_reported`. Keep the matching question to the authors.

7. **minor. The seed statement presents a README fact as a fact about Table 1.**
Text: "the released README reports five inference seeds of one checkpoint: the ± values in Table 1 are sampling noise."
Evidence: the paper says "All models are trained with five random seeds" (App. A.5). The README describes the released protocol. That Table 1 was produced the same way is an inference.
Fix: "...of one checkpoint; if Table 1 follows the released protocol, its ± values measure sampling noise, not training variance."

8. **minor. The M06 evidence leaves out the in-paper ablation.**
Text: "The decisive comparison is Table 3 ... SENSE 9.93 dB against FE-Phoneme's 10.04 dB".
Evidence: Table 2 "w/o GNN" (GNN and CNN skip removed, ESC kept) gives 10.11 dB, 0.18 dB worse than the full model. This is a same-training-length comparison and it supports the review's "small" judgement better than the cross-schedule Table 3 row.
Fix: add "removing the graph and its skip path costs 0.18 dB at equal training (Table 2)<!--calc-->". The verdict stays `standard`.

9. **minor. The state-of-the-art cells for M02 and M06 do not name the condition that makes Kapoor different.**
Text: table cells "Kapoor 2026, 9.87 dB, held-out sentences".
Evidence: Kapoor fine-tunes LaBraM, which was pretrained on outside EEG (Table 7.2). That is extra data, a different condition. Its Mel-Corr of 51.89, almost twice FE-Phoneme's 27.10, also suggests a different scorer.
Fix: write "Kapoor 2026 [concurrent], 9.87 dB, held-out sentences, outside EEG pretraining", or use "–" if the cell must have the same condition.

10. **minor. The M11 slot note is cut off.**
Text: slots.json M11 note "Semantic metrics on congruent trials onl".
Fix: "...congruent trials only."

11. **minor. The M02 audit has no tally.**
Evidence: `M02-semantic-embedding-alignment-in-neural-speech-synthesis.audit.json` has `"tally": null`, while M06 has one. The Appendix counts for M02 (slot-filled 31, keyword matches 116) therefore cannot be traced to a stored tally.
Fix: run `audit_tally.py --write` on the M02 audit.

## Checks that passed
- Every Table 1, 2, 3, 4, A.2, A.5, A.6, A.7 and A.8 number in the body matches the paper. FE-Phoneme Table II values and Kapoor Table 7.2 values match. The arithmetic checks out: 0.41, 0.61, 0.80, 2.64, 0.11, 0.31, 0.55 and 0.57.
- Quotes "do not establish reliable recovery of sentence meaning in the generated speech" (App. A.9.3), "retrained using their official implementations" (Sec. 4) and "an open challenge" (Sec. 4.1) are accurate.
- Chronology: SENSE v1 2026-09-29. FE-Phoneme v1 2025-01-08 and FESDE v1 2024-06-12 are prior. Ben Ticha v1 2025-12-04 is prior. The Kapoor thesis (May 2026) is correctly labelled [concurrent]. Feng et al. is prior via bioRxiv (Nov 2023).
- DOIs and arXiv ids match their titles: 10.1109/ICASSP49660.2025.10887915 (pp. 1-5), 10.21437/Interspeech.2024-223 (pp. 1500-1504), 10.34133/cbsystems.0257 (vol. 6), and arXiv 2609.37601, 2512.04618, 2501.04844 and 2406.08644.
- [5] correctly described: its CLIP-style loss contrasts the ECoG encoder output with acoustic feature vectors, not text.
- M02 `ahead` meets rule (a): 0 of 19 prior, deciding priors read, repeated on three encoders, shuffled-target control 10.38 vs 10.34 dB. M06 `standard` is justified. No other `ahead` or `behind` verdict exists to test.
- Search for M02 counterexamples: the arXiv-id part of the collection was scanned, main text only, for neural recording + speech synthesis + text or sentence embedding terms. Hits before 2026-03 are EEG-to-text alignment papers (e.g. arXiv:2506.00854, and arXiv:2603.17109, a different "SENSE" that does EEG-to-text retrieval), not speech synthesizers. No counterexample found.
- Format: English only. No banned or pipeline words before the Appendix or in verdict.json. `short` contains no slot codes. No M12 section. Body is 6,819 characters.

Count: 11 findings (6 major, 5 minor).

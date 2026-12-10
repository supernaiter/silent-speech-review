# Triage of the evaluation (2026-12-10)

Backup of the pre-triage files: work-aux/<slug>/pre-triage-2026-12-11/ (aux count outputs in its aux/ folder).

| # | Severity | Decision | Reason |
|---|---|---|---|
| 1 | High | Accepted | The checkpoint is not stated and the authors' later papers start from 3,448 h; the "same labels" margin is replaced by the authors' matched baseline (2606.00751 Table 3: 33.0 / 29.8), and `prior_best`, `basis`, `position` and extra.json now agree with "below the best". |
| 2 | High | Accepted | The overreach bullet no longer asserts the 818 h checkpoint; it says the checkpoint is not named and the later systems start from 3,448 h. |
| 3 | Medium | Accepted | LRS3 (21.0 / 20.3 / 38.7 against 29.8 matched and 19.1 at 3,448 h) is added to the Verdict and `basis`. |
| 4 | Medium | Accepted | Checked in the source: the passage is in Sec. 4.7, p. 15; notes h1/h2, the question answer and verification_status are corrected, and "Sec. 4.7, Table 3" is given inline. |
| 5 | Medium | Accepted | ASSTGCN (target ref. 15; Table 1 55.7 / 62.7) is named in M06 with a Crossref-checked reference (doi 10.1109/TMM.2021.3102433). |
| 6 | Medium | Accepted | Liu et al. 2020 is labelled word-level LRW audio-visual (source: 500 word classes) and removed from the sentence-level read list; the Appendix states that the landmark-graph matches include word-level designs. |
| 7 | Medium | Accepted | Dating fixed: 2025 without a month is now [concurrent], ISCA ids give the year, and ISCA records of the same paper are merged. All population and LRS2 counts were recomputed; 36 remain unresolved (34 dated 2026 without a month, 2 without a year). |
| 8 | Medium | Accepted | Fenghour et al. 2021 was read: its random deletion/insertion/substitution/swap is applied to visemes only at evaluation, after training, and training-time augmentation is named as future work. It is named as the closest prior, and the claim is bounded to training-time use. The search now includes viseme terms, and the recall sample (full-text-only matches, seed 1) was read and recorded in the M03 audit. |
| 9 | Medium | Accepted | The v1-to-v2 sentence is reworded as a recipe change (661 h to 223 h) that is not disclosed as such. `behind` now rests on the unstated test-time decoding and the test-set noise choice, and names the conclusions these undo. The spread count is given as "up to". |
| 10 | Medium | Accepted | "The authors find no gain" becomes the review's reading of PECT Table 2 ("little or no gain"). The 24.91 cell is explained via 2606.00751 Table 4 (34.91). |
| 11 | Medium | Accepted | The M12 cell now gives Ma et al. 2022 at 27.6 ± 0.2 over ten runs at 818 h. The M06 and M07 cells state USR 2.0's data condition. |
| 12 | Medium | Accepted | The bullet credits the authors' LRS3 concessions (Sec. 4, Sec. 6) and argues from the free-running 38.7%, which beats 3 of the 9 other Table 1 rows. |
| 13 | Low | Accepted | `short` attributes teacher forcing to the authors' later paper (under 200 characters). |
| 14 | Low | Accepted | "does not hold" becomes "is a teacher-forced figure"; the v1 17.4% is noted as likely sharing the protocol. |
| 15 | Low | Accepted | The text now says the noise level was chosen after observing WER, and that the only WERs reported are test-set WERs (marked as the review's inference). |
| 16 | Low | Accepted | "Size matters" becomes "model choice matters"; within NLLB, 600M to 1.3B gives 17.29 to 16.03. |
| 17 | Low | Accepted | The Verdict now gives the M03 reason as "gain not shown free-running". |
| 18 | Low | Accepted | All three Fenghour et al. papers are named in the unit-to-word list (6 decoders). |
| 19 | Low | Accepted | "index record" is removed from the Appendix; plan.json says "study record". |
| 20 | Low | Accepted | A question was added on which free-running LRS3 value is final (38.7 against 35.96; baseline 29.8 against 30.7). This is also recorded in verification_status. |
| 21 | Low | Accepted | The M03 state of the art names its Stage 1 (HP-VSR-FiLMFuse) and gives the PV-ASR Stage 1 best curriculum value of 24.35%. |

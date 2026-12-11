# Triage: visual-speech-recognition-for-languages-with-limited-labeled-data-using-automatic-labels-from-whisper

Evaluation: <slug>.eval.md (12 findings, all minor). Result: 11 accepted, 1 accepted in part, 0 rejected.

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Zinonos et al., arXiv 2303.09455 v1 2023-03-14 (arXiv listing); Table 1 "Multilingual RE 32.8 35.1 38.7 43.3"; target Table 4 CER 25.90 / 29.83 / 37.85 / 29.74 | Verdict first sentence; standing.prior_best; reference added; audit read_fulltext and sota_candidates |
| 2 | accepted | Target first public 2023-09-15; MuAViC 2023-03-01, MixSpeech 2023-03-09, NPU-ASLP MISP 2022 2023-03-11, Zinonos 2023-03-14 (arXiv listings), all with human labels. Window now applied by day. MixSpeech and NPU-ASLP also move to prior, beyond the two named | Audit cutoff 2023-03-15; population 24 -> 27 with finding 12; Verdict, M02, Appendix, slots.json, extra.json |
| 3 | accepted | arXiv 2405.12983 v1 2024-03-14, within 6 months | refs.json first_public; [concurrent] label in References and Appendix; audit timing |
| 4 | accepted in part | Hearing Lips (Mandarin CMLR, distillation, human labels) confirmed in its source. CNVSRC 2023 Sec. 2.3 confirmed (Paraformer text, manual check CER < 2%), but its first public date is arXiv 2406.10313 v1, 2024-06-14, so it is [later], not [concurrent] | M02 sentence naming both; references added; audit later_named |
| 5 | accepted | Target Sec. 1, contribution 1 (notes t1) | Verdict sentence 2 credits the authors' claim |
| 6 | accepted | Ma et al. Tables S12-S13 give mean +/- SD over ten runs (Es 0.3, It 0.7) | M02 ("standard deviation over ten runs"); claims item on the 0.63-point Portuguese gain, worded as comparable and marked as own estimate |
| 7 | accepted | Kim et al. Table 17: 93 h, 59.45%; target Table 5: 82 h, 59.45% | M02 "label-matched on WER ... hours stated differently"; question to the authors |
| 8 | accepted | Sec. 2.3 does not list the pooled languages; Table 2 lists four | Claims item reworded as an inference |
| 9 | accepted | Target Table 4 lists 1,459 h pre-training for all Ma rows; Ma Table S13 Italian row pre-trained on LRW+LRS2+LRS3+AVSpeech | M02 sentence on Ma et al. |
| 10 | accepted | Kim, Yeo et al. 2024 Table 7: pre-training 5,512 h against 3,448 h | Verdict, M02 state-of-the-art line, standing.today, slots M02 sota cell |
| 11 | accepted | verification_status held process notes | extra.json verification_status replaced with factual lines; JSON rebuilt |
| 12 | accepted | CI-AVSR is fixed in-car command recognition, which the inclusion rule excludes; isca-su18b title from its first page | CI-AVSR excluded, named in the inclusion rule; su18b title set; denominator 27 |

Gates after triage: check_review 0 FAIL, 0 WARN (body 6,964 characters); verify_quotes 62 found, 0 missing; audit_tally passes. Standing unchanged (new best at publication).

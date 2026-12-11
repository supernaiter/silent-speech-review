# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Whisper-Flamingo is arXiv 2406.10082 (June 2024), Interspeech 2024; prior to the target (2026-07). | Verdict first sentence; verdict.json standing prior_best and today; short |
| 2 | accept | isca-wu21e-cocktail and isca-wu21e_interspeech have the same title and authors; the second was classified separately. | Merged in the audit; population 271 (230 prior); counts in Verdict, M06, table, Appendix |
| 3 | accept | Liu et al. 2020, Sec. 2.3: audio queries visual keys and values, the second step is the reverse; Table 3 compares AV-A2V 91.18, AV-V2A 91.75, AV-Bi 92.73 at -5 dB babble on LRW. A synonym pass over the excluded prior studies also found arxiv-2408.16564 (visual cues query speech features). Rose et al. 2021 attends over several faces' mouth tracks and stays excluded. | Audit decisions, synonym pass and recall sample; 26 of 230 uses, 6 both directions, 204 without; Liu 2020 cited in M06 and in the next-step item |
| 4 | accept | 181 of the non-users carry only a keyword-absence reason. | Usual approach reworded to "show no cross-modal attention fusion in their main text"; Ma et al. given as the example |
| 5 | accept in part | LipFormer Table V: 9.64% GRID unseen speakers on its own split (its LipNet row 17.5%). Conclusion unchanged. | LipNet labelled as cited by the paper; LipFormer added with its split noted (Verdict, standing) |
| 6 | accept | Against concatenation: 16.3% at 10 dB, 15.8% at 5 dB; against audio-only 27.0%, 28.7% (Table 3, own calculation). | Relative gains bullet |
| 7 | accept | Sec. 5 "randomly split" vs Table 2 speaker-independent; the visual-only row admits more than two explanations. | Verdict wording "inconsistent with the stated protocol"; visual-only bullet; unnamed-test-set bullet; first question |
| 8 | reject | Optional; the noise type of the target is unknown, so a range from other noise types does not bracket its condition, as the evaluator also notes. | – |
| 9 | accept in part | The gate needs a DOI link on the bibliographic line; the check is dated instead. | Title line |

# Triage: independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Tatulli 2017 Sec. 2.3: per-modality features are taken "at the output of the last fully connected layer, before the fusion layer", so its fusion comes after the fully connected layers. Target Sec. 2.1: "Inspired by CNN-based image fusion framework [48]". No earlier study fuses at image level. | Verdict sentence 2; M06 evidence paragraph; M06 slot note; M06 audit note |
| 2 | accept | Table 6 control group: all TaL80 speakers are in training, 56.76%. Ribeiro 2021 Table 1 gives 39.79% for TaL80 modal; Beeson 2023 Table 2 gives 26.87% voiced. | M06 State of the art line; standing.basis |
| 3 | accept | None of the 19 earlier recognizers uses self-supervised pre-training, by our own design labels. | slots.json M03: field "No self-supervised pre-training", n=19, matched=19 |
| 4 | accept | 10.13/sqrt(5) is about 4.5. The TaL bigram was trained on all prompts (TaL Sec. 3.1). The speaking mode is unstated (notes t20). | Verdict sentence 1; standing.basis |
| 5 | accept | The TaL speaker-independent condition uses training speakers 11-81 with TaL1 prompts removed (TaL Sec. 3.1). The target holds out 16 random speakers. | Verdict last sentence |
| 6 | accept | Sec. 3.1 describes the pre-training pool only, not how folds are handled. | M03 paragraph, now worded as an implication |
| 7 | accept in part | Wang, Roussel and Denby 2021 learn representations from unlabelled tongue images and have no fine-tuning stage. They are recorded as an exclusion in the M03 audit and named in the Appendix. The Appendix rule now says "masked prediction or masked reconstruction". The topic pattern was not re-run; the study was added by hand. | M03 audit candidates and note; Appendix; refs |
| 8 | accept | Yu et al. 2023 (Sensors 23:2071) is a same-group study that fuses audio and lips and has no tongue input. | Appendix (M06) as an excluded same-group prior; M06 audit candidate; refs |
| 9 | accept | Four earlier works score on a fixed partition: Ji 2018, Kimura 2020, SSR7000 and Beeson 2023. SSR7000 is the closest data match to the target's SSR7000 rows. | M12 verdict sentence |
| 10 | accept | The authors' sentence concerns the advantage over the baseline (Sec. 3.2). | M06 paragraph |

Counts: 9 accepted, 1 accepted in part, 0 rejected.

To stay within 7,000 characters, these items were shortened: the held-out-speaker bullet in "claims outrun", the "silent" bullet (moved into the M04 next step), and the M03 sentence about HoG targets.

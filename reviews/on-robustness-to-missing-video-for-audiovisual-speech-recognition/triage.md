# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target Table 1 lists Shi et al. (2022): 1.3 WER for the audio-visual model tested without video, against 1.5 for audio-only. Table 3 marks Dropout Utt robust on Conformer CAT. Makino is the failing endpoint case, not the closest prior. | Verdict sentence 1 now names both endpoint priors. The "first" claim is limited to ordered suites, encoders and noise levels. `standing` prior_best and basis are rewritten. |
| 2 | accept | arxiv-2403.04245 Table 3: the re-implemented cascade scores 22.54 to 28.15% CER. Sec. 7.2: A0 is 25.13%. Sec. 7.3: the cascade keeps relative robustness but performs poorly in absolute terms. | `standing.today`, Verdict sentence 1, the M03 State of the art line, the M03 table cell and the "Robustness without benefit" bullet. Audit: the Dai paper is relabelled as a missing-video training design, a [later] count is added, and Dai is the slug state of the art. |
| 3 | accept | arxiv-2302.10915 Sec. 5: the LP Conformer is "robust to all the missing video test suites" with 50% video dropout; it reaches 0.9% on TED-LRS3. | M03 section; LRS3 bullet. |
| 4 | accept | The TMLR list gives August 2022. The verification_status sentence was a process note with a wrong consequence. | extra.json verification_status now states only the date. |
| 5 | accept in part | The values do appear in Sec. 1.1 ("on a noisy 0db AO test set"), so that location is correct. The 0 dB condition was missing. | Added "At 0 dB". |
| 6 | accept | Table 3: Conformer CAT Dropout Utt and AV Dropout Utt are robust at 0 dB. | Verdict: "outlasts" replaced by "which are also robust on that architecture". |
| 7 | accept | Sec. 5 includes a Vanilla (25L) model. | Depth bullet credits the control and restricts the point to the 17-layer audio-only and dropout models. |
| 8 | accept | The goal of never being worse than audio alone predates the paper in noise-robust fusion. | Verdict now says "end-to-end recogniser ... across ordered missing-video suites". |
| 9 | accept | The M12 cell compared clean LRS3, a different condition. | M12 sota is "–"; M03 sota is Dai et al. 2024. |
| 10 | accept in part | The gate counted 6,941 characters before triage, so the body was not over the cap. After the additions it was trimmed to 6,970. | Body trimmed. |

Counts: 8 accepted, 2 accepted in part, 0 rejected.

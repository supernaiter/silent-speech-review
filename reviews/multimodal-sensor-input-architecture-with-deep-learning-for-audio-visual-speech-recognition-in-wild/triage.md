# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Pan et al. 2022 (arXiv:2203.07996, 2022-03, prior): "achieves a WER of 2.6%" without an external LM, LRS2 audio-visual (Sec. 4; Table 3 lists Ma 2021 at 3.7); DOI 10.18653/v1/2022.acl-long.308 checked | Verdict sentence 1; standing.prior_best and basis; short; refs (new entry; Ma 2021 note); audit read list; Appendix |
| 2 | applied | No run spread is cited; greedy audio-only gaps are 5.4 and 5.9 (Tables 2-3); noisy audio-visual rises 4.2 on both corpora | M12 section rewritten on the audio-visual rows and the absence of a visual path, cause marked as own inference; "about 4 points" threshold removed; Verdict now "not an effect of the generated video" |
| 3 | applied | 1.3/7.1, 4.2/23.7, 1.3/11.3, 4.2/27.7 give 11.5-18.3% | M03: "12% to 18% relative" |
| 4 | applied | The paper never states a run count | M12 table cell and text: "no repeated runs or spread reported" |
| 5 | applied | Target training clutter 5 dB, p = 0.25, 20 LRS2 samples (Sec. 3) matches Pan 2022 Sec. 4.2; Afouras used 0 dB | Verdict last sentence |
| 6 | applied | Baseline noisy AV 27.7 (LRS3) equals Afouras 0 dB 27.7; LRS2 23.7 vs 23.6 | New bullet in claims section; question on retraining and test SNR |
| 7 | applied | SynthVSR Sec. 1: 16.9% with 2,630 h pseudo-labelled public video | M03 State of the art line and table cell |
| 8 | applied | Ma 2021 is the best, not the usual design | M06 usual cell reworded |

Counts: 8 applied, 0 in part, 0 rejected.

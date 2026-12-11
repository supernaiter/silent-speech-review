# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | arXiv 2206.02284 (Sec. 3: "leave-one-out evaluation is used in a subject-independent manner"), 2302.07203 (Sec. 3) and 2309.14586 (Sec. 3) are tagged-MRI-to-spectrogram systems tested on held-out subjects; 2509.14479 benchmarks synthesis on one rtMRI speaker. Tagged MRI is dynamic vocal-tract MRI, inside the inclusion rule. | M12 audit population (4 records added), Verdict, M12 Usual approach and State of the art, Appendix, slots M12 (n=14, matched=8), extra.json |
| 2 | accept | Target Sec. 1: "F0 can be obtained from rtMRI videos in a speaker-dependent manner [15, 16]". Otani 2025 is now per-speaker; 2 remain unclassified; process wording removed. | M12 audit, Appendix, notes t47 |
| 3 | accept | MRI2Speech Sec. IV-A gives the ten-fold mean 17.06%; Sec. IV-B: Table IV synthesized speech comes from "the model trained on noisy audio-text pairs from both datasets" (per-speaker 90/10 split). | Verdict, M12 State of the art, verdict.json prior_best, notes p2, p27 |
| 4 | accept | V2SFlow Sec. II-B: "To train this speaker encoder, we apply a cosine similarity loss"; Table III "w/o cs 3.722 28.7 0.587". | M03 section, Verdict, Appendix (papers read), M03 audit read entry, notes p20-p21 |
| 5 | accept in part | Authors' within-gender caveat (Sec. 5) is now credited in the Verdict. The evaluator's cross-gender margin of 0.02-0.08 is wrong: the diagonal minus cross-gender cells in Table 4 gives 0.02-0.07 (largest 0.95-0.88 in the sub20 row). | Verdict (0.02-0.07, marked as own arithmetic), notes t48 |
| 6 | accept | arXiv 2611.33786 (v1 2026-11, within six months): leave-one-subject-out folds with MRI-free controls, no WER; standing unchanged. | M12 audit ([concurrent], held-out), Appendix, What the field needs next |
| 7 | accept | Rule (c) does not apply: audio was decoded for held-out MRI subjects before (tagged-MRI 2023) and MRI2Speech produced speech for unseen speakers through text. | M12 verdict sentence |
| 8 | accept | arXiv 2308.15256 (v1 2023-08) injects "speaker identity to the conformer encoder through an embedding table". | M03 audit (speaker label 3, 22 classified), Appendix, slots M03 n=22 |
| 9 | accept | Process wording in reference 1 and Appendix. | refs.json note; Appendix ("from the target's reference list and arXiv") |

Counts: 8 accepted, 1 accepted in part, 0 rejected. Standing unchanged (no shared measure).

# Triage: inner-speech-classification-based-on-electroencephalography-eeg-signals-and-support-vector-machine-s

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 (major) | accepted | Table 5 is computed "using selected data and individual scheme"; its linear column equals Table 3 (91.55 ... 98.41, average 93.12), so it is undecomposed data. Linear 93.12 to 4th-order polynomial 97.90 (Table 5); IMF1-3 with the 4th-order kernel 99.24 (Table 6): at most 1.34 points from EMD. IMF sets were searched with the linear kernel only (Table 4). | Verdict sentence 2; M06 body rewritten around the kernel-versus-EMD contrast (calc-marked); "raw-signal" removed; slots M06 note |
| 2 | accepted | Crossref: Dash, Tripathy, Panda, Pachori, IEEE Sensors Letters 6(2), doi:10.1109/LSENS.2022.3142349, created 2022-01-13 (prior). Classified from its abstract, recorded in verification_status. | M06 Usual approach, Appendix, refs.json, M06 audit study note |
| 3 | accepted | Karakas 2026 (sc_text): "the LASSO feature selection process was performed independently within each training fold", "group-level mean accuracy of 54.13%". Abdalla v3 Evaluation methodology states 80/20 folds and a validation split but no fold-internal fitting of PCA or CSP. | Verdict sentence 1, M06 State of the art, standing.today, M06 sota cell; notes k1, k2, d4; refs |
| 4 | accepted | Table 4 ranking is monotone and large; selection does not explain it. The band claim is now tied to the fixed IMF-to-band mapping (Fig. 7); the superiority claim is worded as not comparable rather than undone. | Verdict sentence 3; claims-outrun band item; M12 slot note |
| 5 | accepted | The sentence is an inference, not arithmetic. | Verdict sentence 4: marker removed, wording kept as the reviewer's inference |
| 6 | accepted | Metrics section: "The optimized solution of the training stage is discriminated and selecte d using the eval-uation metric." | M12 body credits the passage; notes t24 |
| 7 | accepted | The usual-approach cell described the population; the target's condition is unknown, so no same-condition state of the art. | slots M12 field and sota ("–") |
| 8 | accepted in part | The paper's abstract (VU research portal) gives eight subjects; the target's Table 1 lists ten. Stated both. | Verdict sentence 1, standing.prior_best, refs note; recorded in verification_status |

Counts: 7 accepted, 1 accepted in part, 0 rejected.

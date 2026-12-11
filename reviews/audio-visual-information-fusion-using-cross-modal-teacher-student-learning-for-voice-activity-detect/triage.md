# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Sec. 2.2 reads "the structure of audio stream initially copies from the teacher model"; weight transfer is not stated. | M02 section rewritten as a conditional with the full clause; M03 cell "audio-stream structure"; linkedin.txt. |
| 2 | accept in part | The 9 decision-level designs date 2007-2016; both deep detectors (Tao and Busso 2017, 2018) concatenate (Tao 2018 Sec. 4.1). The population stays the 13 examined detectors; the bilinear-pooling absence holds. Detectors outside the collection and not cited by the target are named in the Appendix as not counted rather than added, since they were not examined. | M06 usual approach and table cell (concatenation, 5 of 13; both deep detectors); "examined" in Verdict, M06 and linkedin.txt; Appendix and M06 audit note. |
| 3 | accept | Abstract: 24.15% is "from A-VAD"; 8.66% = (18.71-17.09)/18.71 is against Concat. TS [28] enters neither. | Verdict last sentence; linkedin.txt. |
| 4 | accept | Table 3: Concat insertions 1.52%; Concat to TS-FBP deletions 8.83 to 7.30 (1.53 of 1.62 points). | Claims bullet on CER rewritten; "non-target sound" wording removed. |
| 5 | accept | Sec. 3.2: A-VAD is trained on external audio plus the AV corpus audio; it is not stated to be the frozen teacher. | "its own teacher" replaced by "the audio-only detector" in M02 and claims bullet. |
| 6 | accept | Sec. 3.2 gives the authors' explanation (KL only, no CE); Eq. 6 with lambda = 0 is KL-only and Sec. 3.1 sweeps lambda from 0. | Verdict judgment removed; M02 credits the authors first; new question for the authors. |
| 7 | accept | Afouras et al. Sec. 3.3 combine CTC with frame-wise KD under two balancing weights. | "same form" wording in Verdict and M02. |
| 8 | accept in part | arXiv:1603.08907 title confirmed ("Cross-modal Supervision for Learning Active Speaker Detection in Video", 2016-03); not in the collection, so named only in the Appendix and audit note as the nearest design within detection. Verdict unchanged (standard). | Appendix M02 entry; M02 audit note. |
| 9 | accept | Eq. 6: lambda = 0.7 on CE, 0.3 on KL. | M02 table cell. |
| 10 | accept | The omission is label provenance and speaker split, not the test set. | M11 cell text; verdict kept not_reported with the omission named in the cell. |
| 11 | accept | Body was 6,936 characters by the gate count. | Shortened to 6,892 while adding the corrections. |

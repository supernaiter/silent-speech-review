# Triage of the 2026-12-11 evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Journal accepted author version (PolyU repository, sha256 453920f9...cce2) checked: two annotators with manual review (Sec. III-A), Table IX architecture ablation, Wilcoxon tests with Holm correction (Sec. IV-B), 181 ± 5 FPS full pipeline (Sec. IV-A), wUNet baseline. Accuracy numbers match v1, so the standing is unchanged. | Notes j1-j6; Verdict; M06/M13 and M11/M12 sections; needs-next M06; questions; extra.json fixed_version and journal_version |
| 2 | accept | v1 Sec. 3.1 gives no count of annotators; the journal version says two. | short; M11 slot choice |
| 3 | accept | Wrench and Balch-Tomes 2022 Table 4: 0.93 mm is ResNet50 (157 fps, Table 2); MobileNetV2 runs at 287 fps with 1.06 mm. | M06/M13 State of the art line; notes w8, w9 |
| 4 | accept | The M06, M11 and M13 state-of-the-art cells were results on other data or hardware. | slots.json sota set to "–"; DeepLabCut kept in prose |
| 5 | accept | DUALCO-TRAIN bands use other images and annotators; the quote described its own model. | Verdict M11 sentence now rests on the 3 priors; ranking undone with Table 1 spread; later band given as context only; quote dropped |
| 6 | accept in part | Added the 19-study base (CNN 8, measured rate 8: DAFT-Net 29 fps and Xu et al. 2016 about 5 Hz as the target reports them; the evaluator's count of 7 omitted Xu 2016). The M11 and M12 counts stay on 12, because the target does not report the reference or test design of the 7 trackers outside the collection. | M06 Usual approach; Appendix; M06 audit key base_with_reference_list_<slug> |
| 7 | accept | v1 Sec. 3.1.3: six datasets of 100-120 images; the seventh is the other source corpus. | M12 paragraph |
| 8 | accept | v1 Sec. 4.2 and Sec. 5.2 claims quoted; authors' own concession on FCN credited; "without spread" dropped; superlative tied to the Appendix. | Verdict; M11/M12 section |
| 9 | accept | UltraSuite 121 fps (Wrench and Balch-Tomes Sec. 3.1.1); journal 181 ± 5 FPS end to end. | M06/M13 section; notes w10, j5 |
| 10 | accept | Yardstick named: behind the best comparable work, typical of half the field. | Verdict; M11 paragraph |
| 11 | accept | Journal Sec. IV-B: "primary advantage over UNet remains its 2.78× inference speed improvement (250 FPS) at comparable segmentation accuracy". | Verdict M06 sentence |
| 12 | accept | arXiv listing title "Dual Co-Train: ...". | refs.json, .bib |

Totals: 11 accepted, 1 accepted in part, 0 rejected.

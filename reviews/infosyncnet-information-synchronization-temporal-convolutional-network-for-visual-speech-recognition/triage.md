# Triage of the independent evaluation (InfoSyncNet, arxiv-2508.02460)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | LiRA Sec. 3.4 "6 blocks for LRW" conformer encoder and Sec. 3.5 "add a MS-TCN ... on top of the encoder": six self-attention blocks before a TCN on LRW words. Koumparoulis 2022 is closed access and no readable source states the order of its Transformer and TCN. | LiRA relabelled in the M06 audit (2 of 126 with self-attention combined with a TCN on the visual stream, 122 none); LiRA cited and read as the precedent; Koumparoulis described as "combined", order unstated; Verdict, M06 section, Appendix, slots.json |
| 2 | accept in part | Target Table 3: 59.54% without the layers already exceeds 58.17%. An M03 `ahead` would need its own audit; the alternative fix (keep M06 `ahead` but state the shared credit and the unrepeated increment) was applied. | Verdict sentence 2, M06 section, slots.json note |
| 3 | accept | SwinLip Table 9 "ResNet18 + DC-TCN + WB + CRO-TSM [59] 92.4"; LipGen Table I "ResNet-18+DC-TCN+cro-TSM [31] 92.4%"; recipe-study Table 2: 92.8% is a self-distilled student. CRO-TSM DOI checked. | Verdict standing sentence, State of the art line, M06 section ("0.1 below 92.1%, 0.4 below 92.4%"), new reference, verdict.json prior_best |
| 4 | accept | SyncVSR Table 1 has a separate WB column only for LRW; 58.2 > 58.17. | Verdict first sentence names both anchors; short now "beat the best earlier 58.2%"; verdict.json basis; Appendix standing line |
| 5 | accept | Target Sec. II: "Koumparoulis et al. [14] adopted the EfficientNetV2 network [29] to further reduce the front-end's complexity." | M06 section ("Sec. II discusses only its front end") |
| 6 | accept in part | The population admits sentence-level and audio-visual studies that name LRW; recounting a word-level subset was not needed for the position. | Population relabelled in the body ("lip-reading studies that name LRW or LRW-1000"), Appendix and the audit inclusion rule |
| 7 | accept | TD3Net and SyncVSR report LRW spreads of about 0.1 over three runs; the recipe study, Sec. 3, says "We also use the variable-length augmentation [3] for all experiments"; target Sec. IV-A does not list it. | Claims bullet on the baseline |
| 8 | accept | Target Sec. IV-C claims the strategies keep "computational efficiency" and gives no cost figure; SwinLip Table 7 and TD3Net Table 4 report FLOPs or parameters. | Claims bullet; M13 row field |
| 9 | accept | SwinLip DOI 10.1016/j.neucom.2025.130289 (Neurocomputing 639, 130289); Chen et al. Interspeech 2021, DOI 10.21437/Interspeech.2021-723, pp. 3001-3005. | refs.json |

Counts: 7 accepted, 2 accepted in part, 0 rejected. Gates after the changes: check_review 0 FAIL, 1 WARN (read budget, 9 papers besides the target after adding LiRA); verify_quotes 50 found, 0 missing; audit_tally passes.

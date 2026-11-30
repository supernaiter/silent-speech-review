# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Panagos et al. 2025 Table 1: own ResNet-18 + TCN baseline 31.2 GFLOPs; Table 4 copies 10.31 G from the target. FLOPs counts differ, so no FLOPs ratio. | M06 State of the art (parameters 14.0 M vs 9.3 M, convention clause); M06 table cell; audit M06 state_of_the_art |
| 2 | applied | Target Table 3 (three-branch MS-TCN vs DS-MS-TCN, 88x88; 84.4/84.4 without KD, 85.5/85.3 with); Table 4 (single-branch TCN vs DS-TCN, 112x112; 40.7/39.1 without, 41.4/40.4 with). | Verdict; M06 body; verdict.json position |
| 3 | applied | Read the 16 [later] device-timing snippets: 3 time a lip reader, 1 on a named board (Talaat and Hassan 2025: Jetson Xavier NX, over 40 FPS, under 500 MB); arxiv-2502.04834 has no timing. | M13 State of the art; table cell; Appendix; audit M13 |
| 4 | applied | MobiVSR Interspeech Table 1: MobiVSR-1 70.1%, 4.4 M, 10.75 GFLOPs; arXiv: 72.2%, 11.0. | M06 State of the art |
| 5 | applied | MTLAM Table 2: 91.7% LRW, 54.3% LRW-1000; audio recalled from visual features at inference. | Verdict boundary wording; M12 State of the art |
| 6 | applied | SyncVSR Sec. 3: "average of three random seeds"; Table 1 93.2 ± 0.1. | M12 State of the art; table cell; Appendix read list; audit M12 |
| 7 | applied | Audit M13: parameters in 25 of 156 (mentions). | M13 Usual approach; table cell |
| 8 | applied | Target §3: "same training parameters as [21]"; LRW teacher reproduces 85.3. | Outrun bullet 1 ("retraining the teacher"); M02 repetition sentence; Verdict |
| 9 | applied | Ma et al. 2022 §4: "probably due to the much better teacher model". | M02 body |
| 10 | applied | Afouras et al. 2020 §1.1 names Wei Li et al.; Crossref 10.1109/ICASSP.2019.8682868. | M02 Usual approach; Appendix |
| 11 | applied | MobiLipNet: depthwise kernels span frames in the 3D front end; QuartzNet Crossref 10.1109/ICASSP40776.2020.9053889 (arXiv 2019-10). | M06 body |
| 12 | applied | Target §1 cites [14, 15]; §2 cites [14, 15, 22]; §1 credits [19] for the sequential pairs. | M02 body ("two works the authors credit (§1, §2)"); audit M02 outside-wiki list |
| 13 | applied | Pattern count of 18 includes citing mentions; "(published table, appended)" removed. | Appendix |
| 14 | applied | MTLAM Table 2 lists DC-TCN 88.4% LRW; DC-TCN arXiv 2009.14233 (2020-09, [concurrent]). | M02 State of the art |
| 15 | applied | Crossref: Suzuki pp. 461-465; MobiLipNet pp. 2763-2767 from the target's reference [11]. | References |
| 16 | applied | Reader/model sentence and the FLOPs open item removed from verification_status. | extra.json, row JSON |

16 applied, 0 rejected, 0 unverified. No verdict changed (M02 ahead, M06 standard, M13 standard, M12 standard).

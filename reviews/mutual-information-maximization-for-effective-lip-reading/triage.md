# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | The target limits its comparison to no extra data or pre-trained models (§I); Weng and Kitani use optical flow and ImageNet/Kinetics pre-training. The 84.33% of Stafylakis et al. (2018) uses neither, and §II-A describes that paper only by its word-boundary variant. | M12 paragraph rewritten; Weng removed from the omission sentence and from Question 4; reference note revised. |
| 2 | applied | Chung et al. (2017): "The attention vectors are used to select the appropriate period of the input visual and audio sequences" (Fig. 1 caption), evaluated on LRW; the target credits it (§II-A). | M06 usual approach now 13 of 17 (used 4); M06 paragraph credits the target's own acknowledgement; table and Appendix updated. |
| 3 | applied | LRW-1000 (Yang et al. 2019), Wang (2019) and Xiao (2018) are same-group or same-institute priors; Luo et al. (2020) is same-group [concurrent] work. | Appendix same-group line; Xiao (2018) named among the M06 users; Luo et al. added to the [concurrent] list. |
| 4 | applied | Zhang et al. report 83.30% (LRW) and 38.64% (LRW-1000) for the 88x88 mouth crop (Tables I-II). | M12 now gives the mouth-crop values; the face/Cutout values stay in the reference note. |
| 5 | applied | SyncVSR Table 1 gives 58.2% on CAS-VSR-W1K, boundaries not stated; SwinLip Table 3 gives 59.41% with word boundaries. | M12 state-of-the-art line and table row. |
| 6 | applied | The rule-based reason is now stated: label MI is a prior criterion (5 of 193), the local form comes from the cited source, and the two-dataset gains have no spread. | M02 closing sentence. |
| 7 | applied | Deep InfoMax Sec. 3.2 maximizes "the average MI between the high-level representation and local patches"; it uses a 1x1 concatenate-and-convolve discriminator (App., Table 7) and a Jensen-Shannon estimator after Nowozin et al. (Sec. 3.1). The target presents per-patch MI as a departure from "most existing work" (§III-B). | Verdict and M02 paragraph rewritten; estimator attributed to the cited source and f-GAN. |
| 8 | applied | A full-text step over the whole wiki (7,388 unique studies, all signal types) found 31 prior or date-unresolved hits; all were read and classified; 0 train a neural MI estimator against a class label. | M02 audit (fulltext pattern and classified sample); Appendix M02. |
| 9 | applied | Full sentence quoted from §III-B; the point is now framed as wording that conflicts with the method in the same section. | Claims-outrun bullet 2. |
| 10 | applied | §IV-F (fewer useless frames on LRW-1000) and §IV-E ("for the sake of fairness") are now reported before the criticism. | M06 paragraph. |
| 11 | applied | Population is 610 everywhere. | Plan and M02 audit inclusion rules. |
| 12 | applied | The published `tally` of the reused LRW topic table is restored exactly; this review's tally is kept under a slug-suffixed key; other published keys unchanged, read entries and users appended only. | M12 topic audit. |
| 13 | applied | The appended 83.0% read entry now uses the merged identifier of the 2017 ResNet-LSTM paper; [7] is listed among the M12 papers read. | M12 audit; Appendix M12. |
| 14 | applied | The target states only "cropped or resized to 88×88" (§IV-B). | M05 row and summary sensor field; colour handling added to Question 4. |
| 15 | applied | SyncVSR uses audio-token targets in training and reports the mean of three seeds. | Verdict, last sentence. |
| 16 | applied | Zhu et al. (2018; the target's ref. [27]) and f-GAN (ref. [14]) are named through the target's citations. | Appendix M02; References. |
| 17 | applied | ResNet-34 on 112x112 crops in Stafylakis and Tzimiropoulos (2017) against ResNet-18 on 88x88 in the target; Crossref pages 3657-3661 (Thangthai and Harvey), 6548-6552 (Petridis et al.), volume 639, article 130289 (SwinLip). | M12 paragraph; References. |
| 18 | applied | Open items replaced by facts or settled: version stated as a fact, the Deep InfoMax item settled by reading Sec. 3, the code item dropped because no code-derived condition is used. | Review metadata. |

Applied 18, rejected 0.

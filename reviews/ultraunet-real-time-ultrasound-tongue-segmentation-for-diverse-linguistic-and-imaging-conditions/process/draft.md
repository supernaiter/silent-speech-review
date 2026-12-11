# UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions

Alisher Myrgyyassov, Zhen Song, Yu Sun, Bruce Xiao Wang, Min Ney Wong, Yongping Zheng · IEEE Journal of Biomedical and Health Informatics · 2026 (arXiv 2025) · [doi:10.1109/JBHI.2026.3691369](https://doi.org/10.1109/JBHI.2026.3691369) · [arXiv:2509.23225](https://arxiv.org/abs/2509.23225)

## Verdict

The headline (Dice 0.855, MSD 0.993 px on the authors' own MTID and UXTD splits) has no shared measure with earlier trackers and is level with the authors' U-Net (0.853, 1.010 px) and SE U-Net (0.852, 0.994 px) inside a 0.008 Dice spread [[1]](#ref-1); the closest earlier comparable, DeepLabCut keypoints, had already matched two human labellers (0.93 against 0.96 mm) on unseen speakers from the same UltraSuite and TaL corpora [[2]](#ref-2), and no later paper uses this protocol. The changed component, the segmentation network (M06), is standard: squeeze-and-excitation inside a U-Net predates it [[3]](#ref-3), and its gain is compute, not accuracy. Speed (M13) is standard: 250 fps on a desktop GPU follows 287 fps on a laptop GPU in 2022 [[2]](#ref-2), a study the paper never cites. The reference (M11) is behind: one annotation pass with no agreement measure, while the group's own later inter-rater MSD on MTID, 1.802 to 2.225 px [[4]](#ref-4), is over 100 times the 0.017 px lead over U-Net<!--calc-->. The cross-corpus test (M12) is the widest one-source test in this line of work, but its ranking rests on three-run means without spread.

## Against the field, component by component

### M06 and M13 Processing and speed: segmentation network

**Usual approach:** At the paper's date, 7 of 12 earlier ultrasound tongue trackers were CNNs, 4 predicting a mask and 3 keypoints (Appendix): Dense U-Net [[5]](#ref-5), BowNet [[6]](#ref-6), IrisNet [[7]](#ref-7), TongueNet [[8]](#ref-8); UltraUNet keeps the U-Net mask. 6 of 12 measured an analysis rate, 5 of them at 27 fps or more on a GPU.

**State of the art:** DeepLabCut keypoints (2022) reach 0.93 mm MSD on 25 unseen speakers, against 0.96 mm between two labellers, and run at 287 fps on a laptop RTX 2060 Max-Q at 320×240 input [[2]](#ref-2). UltraUNet reports pixels on 224×224 resizes of its own splits (§3.2) and times one image on an RTX 3060 (§3.4), so neither gap can be stated on matched terms.

The authors cite SE-in-U-Net variants (§2.2); USE-Net [[3]](#ref-3) is a baseline in Table 1: 0.852 Dice and 0.994 px against 0.855 and 0.993 px, inside the spread. The real change is efficiency: 250 against 90 fps and 4.454M against 31.036M parameters for the reimplemented U-Net (Table 2). No ablation isolates SE, Group Normalization or summation skips, and the authors concede that "further investigation is needed to confirm these findings with additional references and benchmarks" (§5.1). Their IrisNet copy has 59.090M parameters (Table 2) against the 5.93m IrisNet reports [[7]](#ref-7), as the authors flag (§5.1). Both rates exceed the 30–100 fps of ultrasound recordings [[9]](#ref-9): headroom, not a new capability. Verdict: M06 standard; M13 standard.

### M11 and M12 Evaluation: reference and cross-corpus protocol

**Usual approach:** 6 of 12 earlier trackers score against one manual tracing with no agreement measure (Appendix), as this paper does (§3.1); 6 of 12 test on a corpus or device absent from training, at most 4 unseen datasets [[7]](#ref-7).

**State of the art:** Two labellers differ by 0.96 mm (2022) [[2]](#ref-2) and three annotators by about 0.7 mm (2.79 px) [[5]](#ref-5). For transfer, the group's [later] dual co-training (2026) averages 2.412 px MSD and 0.760 Dice over 12 source-to-target pairs from 5 labelled source images on a re-annotated benchmark [[4]](#ref-4), another protocol.

M11 is behind: three earlier studies measure human agreement [[9]](#ref-9), [[5]](#ref-5), [[2]](#ref-2), and the best, Wrench and Balch-Tomes, reports tracker error against it. This undoes the Table 1 ranking: the later inter-rater MSD is 1.802 to 2.225 px on MTID and 1.966 to 2.149 px on UXTD [[4]](#ref-4), while the ten models differ by hundredths of a pixel; that paper warns a segmenter "may have learned a contour preference" of the dominant annotator. M12 earns credit for breadth: 7 unseen corpora of 100–120 images in three languages (§3.1.3). Yet DeepLabCut was already tested on unseen speakers from the UltraSuite clinical subsets and TaL plus one unseen scanner [[2]](#ref-2), and results are mixed: in Experiment 1 ResNet-50 FCN has the better average MSD (2.729 against 3.380 px, Table 3). Verdict: M11 behind; M12 standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt speech tasks | Overt speech recorded | – | standard |
| M02 Training-only supervision | Manual pixel masks | Manual tracings | – | standard |
| M03 Training and adaptation | Per-corpus training, augmentation, histogram matching | Supervised training on one corpus | – | standard |
| M04 Use-time action | Overt speech, adults and children | Overt speech | – | standard |
| M05 Sensors | Midsagittal B-mode, 8 corpora | Midsagittal B-mode ultrasound | – | standard |
| M06 Processing and decoding | Lightweight SE U-Net mask | CNN tracker (7) | [[2]](#ref-2) (2022): 0.93 mm MSD, unseen speakers | standard |
| M07 Lexicon and LM | None | – | – | not applicable |
| M08 Output | Mask skeletonized to contour | Contour or keypoints | – | standard |
| M09 Confirmation | None | – | – | not applicable |
| M10 Correction | None | – | – | not applicable |
| M11 Reference construction | One manual annotation | Single manual reference (6) | [[2]](#ref-2) (2022): 0.96 mm between two labellers | behind |
| M12 Evaluation | 1 source, 7 unseen corpora | Cross-corpus test (6) | – | standard |
| M13 Device and cost | 250 fps, RTX 3060 | Measured analysis rate (6) | [[2]](#ref-2) (2022): 287 fps, laptop GPU | standard |

## Where the claims outrun the evidence

- "Superior" single-dataset metrics (Abstract) rest on 0.855 against 0.853 Dice, with a spread pooling two datasets and three runs (Table 1).
- Histogram matching "significantly improved the generalizability of all models" (§5.2): no table compares with and without it, and the reference histogram is not stated (§3.2).
- The denoiser behind the augmentation saw more than 40,000 unannotated MTID and UXTD images (§3.2), each the test set when the other is the source (§4.2).
- "Regardless of imaging conditions, the language background of the subject, and noise levels" (§5.2) meets 0.529 Dice on TaL1 (Table 4).
- §4.3 swaps datasets: "2.68" for UXTD is Table 7's MTID test (2.682).
- The 80/10/10 split (§4.1) does not say whether the 13 MTID speakers (§3.1.1) are held out.

## What the field needs next

- M11: a second annotator per test set, with model error against the inter-rater band in millimetres, as in [[2]](#ref-2).
- M06: an ablation of SE, Group Normalization and summation skips on speaker-disjoint splits, with run spread.
- M12: a public cross-corpus benchmark run with and without histogram matching, with DeepLabCut and DAFT-Net [[10]](#ref-10) as baselines.

## Questions for the authors

- Is the 80/10/10 split made by speaker or by frame?
- Which histogram is the matching reference for each unseen dataset?
- How many people annotated, and how closely do they agree?
- What is the per-dataset spread over the three runs in Tables 3–6?

## Appendix: literature search

- M06, ultrasound-tongue-contour-extraction (topic table, appended). Inclusion rule: methods or tool evaluations that extract or track the tongue surface from ultrasound images; phonetic studies using traced contours, decoders that consume contours or images, reviews, datasets, MRI or camera segmentation and contour prediction from non-ultrasound inputs excluded; versions once by title. Counts: 7,345 unique studies slot-filled for M06; 48 unique studies by keyword matches, screened together with 14 further keyword matches in the main text (all excluded: decoders, a dataset, misalignment and age studies, MRI and camera segmentation) to 12 prior studies, 0 [concurrent] and 1 [later] besides the target. Designs among the 12 prior: CNN 7 (encoder–decoder mask 4, keypoints 3, all since 2019), classical or shallow-learning trackers 5 (keyword matches, screened). Trackers from the target's reference list outside the collection: DAFT-Net 2024 (U-Net with dual attention), Karimi et al. 2019, Laporte and Ménard 2018, Xu et al. 2016 (two papers), Li et al. 2005, Akgul et al. 1998. Read: [[2]](#ref-2), [[7]](#ref-7), [[6]](#ref-6), [[5]](#ref-5), [[8]](#ref-8). Known-item recall 1.0 (4 in-collection trackers cited by the target).
- M11, ultrasound-tongue-tracker-reference-agreement (new). Inclusion rule: the same 12 prior studies, classified by the reference the extracted surface is scored against. Counts: 234 unique studies slot-filled for M11; 48 unique studies by keyword matches. Single manual reference 6, human agreement measured 3, no quantitative error 2, external sensor (EMA) 1 (keyword matches, screened). Read: [[9]](#ref-9), [[5]](#ref-5), [[2]](#ref-2), [[4]](#ref-4). Known-item recall 1.0.
- M12, ultrasound-tongue-tracker-cross-corpus-test (new). Inclusion rule: the same 12 prior studies, classified by whether test data come from a corpus or device absent from training. Counts: 6,960 unique studies slot-filled for M12; 48 unique studies by keyword matches. Cross-corpus or cross-device test 6, unseen speakers within one corpus 1, speaker-dependent or no held-out corpus 4, evaluation without training 1 (keyword matches, screened). Read: [[6]](#ref-6), [[5]](#ref-5), [[7]](#ref-7), [[2]](#ref-2), [[4]](#ref-4). Known-item recall 1.0.
- M13, ultrasound-tongue-tracker-runtime (new). Inclusion rule: the same 12 prior studies, classified by whether an analysis rate is measured. Counts: 6,075 unique studies slot-filled for M13; 48 unique studies by keyword matches. Measured rate 6 (5 at 27 fps or more on GPU, 1 at 1.2 s per frame), real time claimed without a rate 2, not stated 4 (keyword matches, screened). Read: [[6]](#ref-6), [[5]](#ref-5), [[8]](#ref-8), [[2]](#ref-2). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [ultraunet-real-time-ultrasound-tongue-segmentation-for-diverse-linguistic-and-imaging-conditions.bib](ultraunet-real-time-ultrasound-tongue-segmentation-for-diverse-linguistic-and-imaging-conditions.bib).

1. <a id="ref-1"></a>Myrgyyassov, A., Song, Z., Sun, Y., Wang, B. X., Wong, M. N., Zheng, Y. “UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions.” *IEEE Journal of Biomedical and Health Informatics*, 2026, 1-14. doi:[10.1109/JBHI.2026.3691369](https://doi.org/10.1109/JBHI.2026.3691369). arXiv:[2509.23225](https://arxiv.org/abs/2509.23225). Target; reviewed version arXiv v1. [wiki: arxiv-2509.23225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.23225/article.md)
2. <a id="ref-2"></a>Wrench, A., Balch-Tomes, J. “Beyond the Edge: Markerless Pose Estimation of Speech Articulators from Ultrasound and Camera Images Using DeepLabCut.” *Sensors*, 2022, 22, 1133. doi:[10.3390/s22031133](https://doi.org/10.3390/s22031133). [wiki: doi-10.3390-s22031133](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22031133/article.md)
3. <a id="ref-3"></a>Rundo, L., Han, C., Nagano, Y., Zhang, J., Hataya, R., Militello, C., et al. “USE-Net: Incorporating Squeeze-and-Excitation blocks into U-Net for prostate zonal segmentation of multi-institutional MRI datasets.” *Neurocomputing*, 2019, 365, 31-43. doi:[10.1016/j.neucom.2019.07.006](https://doi.org/10.1016/j.neucom.2019.07.006).
4. <a id="ref-4"></a>Myrgyyassov, A., Song, Z., Wang, B. X., Sun, Y., Wong, M. N., Zhou, Y., et al. “DUALCO-TRAIN: Cross-Dataset Ultrasound Tongue Segmentation under Extreme Data Scarcity.” *arXiv preprint*, 2026. arXiv:[2608.17983](https://arxiv.org/abs/2608.17983). Same group. [later] [wiki: arxiv-2608.17983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.17983/article.md)
5. <a id="ref-5"></a>Zhu, J., Styler, W., Calloway, I. “A CNN-based tool for automatic tongue contour tracking in ultrasound images.” *arXiv preprint*, 2019. arXiv:[1907.10210](https://arxiv.org/abs/1907.10210). [wiki: arxiv-1907.10210](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1907.10210/article.md)
6. <a id="ref-6"></a>Mozaffari, M. H., Lee, W. “BowNet: Dilated Convolution Neural Network for Ultrasound Tongue Contour Extraction.” *arXiv preprint*, 2019. arXiv:[1906.04232](https://arxiv.org/abs/1906.04232). [wiki: arxiv-1906.04232](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.04232/article.md)
7. <a id="ref-7"></a>Mozaffari, M. H., Ratul, M. A. R., Lee, W. “IrisNet: Deep Learning for Automatic and Real-time Tongue Contour Tracking in Ultrasound Video Data using Peripheral Vision.” *arXiv preprint*, 2019. arXiv:[1911.03972](https://arxiv.org/abs/1911.03972). [wiki: arxiv-1911.03972](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.03972/article.md)
8. <a id="ref-8"></a>Mozaffari, M. H., Lee, W. “Deep Learning for Automatic Tracking of Tongue Surface in Real-time Ultrasound Videos, Landmarks instead of Contours.” *arXiv preprint*, 2020. arXiv:[2003.08808](https://arxiv.org/abs/2003.08808). [wiki: arxiv-2003.08808](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.08808/article.md)
9. <a id="ref-9"></a>Csapó, T. G., Lulich, S. M. “Error analysis of extracted tongue contours from 2D ultrasound images.” *Proc. Interspeech 2015*, 2015, 2157-2161. doi:[10.21437/Interspeech.2015-486](https://doi.org/10.21437/Interspeech.2015-486). [wiki: isca-csapo15b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo15b_interspeech/article.md)
10. <a id="ref-10"></a>Wang, X., Lu, W., Liu, H., Zhang, W., Li, Q. “DAFT-Net: Dual Attention and Fast Tongue Contour Extraction Using Enhanced U-Net Architecture.” *Entropy*, 2024, 26, 482. doi:[10.3390/e26060482](https://doi.org/10.3390/e26060482).

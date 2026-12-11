# UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions

Alisher Myrgyyassov, Zhen Song, Yu Sun, Bruce Xiao Wang, Min Ney Wong, Yongping Zheng · IEEE Journal of Biomedical and Health Informatics · 2026 (arXiv 2025) · [doi:10.1109/JBHI.2026.3691369](https://doi.org/10.1109/JBHI.2026.3691369) · [arXiv:2509.23225](https://arxiv.org/abs/2509.23225)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt speech tasks | Overt speech recorded |  | ● Standard (Vowels, words, CVC.) |
| M02 Teacher signal | Manual pixel masks | Manual tracings |  | ● Standard (Sonographer-supervised.) |
| M03 Train / calibrate | Per-corpus training, augmentation, histogram matching | Supervised training on one corpus |  | ● Standard (Denoiser saw both source corpora.) |
| M04 Use-time act | Overt speech, adults and children | Overt speech |  | ● Standard (Healthy and clinical.) |
| M05 Sensing | Midsagittal B-mode, 8 corpora | Midsagittal B-mode ultrasound |  | ● Standard (Six public, two in-house.) |
| M06 Decoding | Lightweight SE U-Net mask | CNN tracker | 7 of 12 | ● Standard (SE U-Net predates it; ablation in journal version.) |
| M07 Runtime aids | None | – |  | – Not applicable (No lexicon.) |
| M08 Output | Mask skeletonized to contour | Contour or keypoints |  | ● Standard (Largest component only.) |
| M09 Confirmation | None | – |  | – Not applicable (Offline tool.) |
| M10 Correction | None | – |  | – Not applicable (No correction.) |
| M11 Eval reference | Two annotators, no agreement measure | Single manual reference | 6 of 12 | ▼ Behind (Behind best comparable; typical of half the field.) |
| M12 Evaluation | 1 source, 7 unseen corpora | Cross-corpus test | 6 of 12 | ● Standard (Widest one-source test; ranking mixed.) |
| M13 Hardware & limits | 250 fps, RTX 3060 | Measured analysis rate | 6 of 12 | ● Standard (250 fps model, 181 fps pipeline.) |

</details>

## Verdict

The headline (Dice 0.855, MSD 0.993 px on the authors' own MTID and UXTD splits, the same in arXiv v1 and the journal) has no shared measure with earlier trackers and is level with the authors' U-Net (0.853, 1.010 px) and SE U-Net (0.852, 0.994 px), whose MSD spreads of 0.039 to 0.053 px exceed the 0.017 px lead [[1]](#ref-1); the closest earlier comparable, DeepLabCut, had already matched two human labellers (0.93 against 0.96 mm) on unseen speakers from the same UltraSuite and TaL corpora [[2]](#ref-2), and no later paper uses this protocol. The changed component, the segmentation network (M06), is standard: squeeze-and-excitation inside a U-Net predates it [[3]](#ref-3), and the authors themselves put its main advantage over U-Net in speed "at comparable segmentation accuracy" (journal §IV-B). Speed (M13) is standard: 250 fps follows DeepLabCut's 287 fps on a laptop GPU in 2022 [[2]](#ref-2), a study the paper never cites. The reference (M11) is behind the best comparable work: two annotators label the data (journal §III-A) but their agreement is never measured, while three earlier tracker studies measured it [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2). The cross-corpus test (M12) is the widest one-source test among the 12 earlier trackers (Appendix), but it contradicts the paper's own summary that UltraUNet "consistently outperforms or matches" established models (§5.2).

## Against the field, component by component

### M06 and M13 Processing and speed: segmentation network

**Usual approach:** All 8 trackers since 2019 in the collection and the target's reference list are CNNs, 7 of 12 in the collection (4 masks, 3 keypoint models; Appendix): Dense U-Net [[5]](#ref-5), BowNet [[6]](#ref-6), IrisNet [[7]](#ref-7), TongueNet [[8]](#ref-8), DAFT-Net [[9]](#ref-9); 6 of 12 measured an analysis rate, 5 at 27 fps or more on a GPU. UltraUNet keeps the U-Net mask.

**State of the art:** DeepLabCut (2022): ResNet-50 keypoints reach 0.93 mm MSD on 25 unseen speakers at 157 fps; the MobileNetV2 variant runs at 287 fps with 1.06 mm, both on a laptop RTX 2060 Max-Q at 320×240 [[2]](#ref-2). UltraUNet reports pixels on 224×224 resizes (§3.2) and times one image on an RTX 3060 (§3.4), so neither gap can be stated on matched terms.

The authors cite SE-in-U-Net variants (§2.2); USE-Net [[3]](#ref-3) is a baseline in Table 1 at 0.852 Dice and 0.994 px. The journal version adds an ablation (Table IX): removing SE raises MSD from 2.682 to 3.688 px on MTID and from 4.911 to 6.661 px on UXTD, and concatenation skips cut speed to 220 fps. It runs without histogram matching and states no repeated runs. The efficiency gain is real: 250 against 90 fps and 4.454M against 31.036M parameters for the reimplemented U-Net (Table 2); the full pipeline with histogram matching runs at 181 ± 5 fps (journal §IV-A). Both rates exceed the 30–100 fps of typical recordings [[4]](#ref-4) and the 121 fps of UltraSuite [[2]](#ref-2). Verdict: M06 standard; M13 standard.

### M11 and M12 Evaluation: reference and cross-corpus protocol

**Usual approach:** 6 of 12 earlier trackers score against one manual reference with no agreement measure (Appendix), as this paper does; 6 of 12 test on a corpus or device absent from training, at most 4 unseen datasets [[7]](#ref-7).

**State of the art:** Two labellers differ by 0.96 mm (2022) and DeepLabCut's error is reported against that band [[2]](#ref-2); three annotators differ by about 0.7 mm (2.79 px) [[5]](#ref-5).

M11 is behind the best comparable work, though typical of half the field: three earlier studies measure human agreement [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2), and Wrench and Balch-Tomes judge their tracker against it. Without that band, a 0.017 px lead in Table 1 cannot be read as a better contour; as [later] context, the same group's new annotations of these corpora differ by 1.802 to 2.225 px on MTID [[10]](#ref-10), on other images. M12 earns credit for breadth: 7 unseen corpora (six of 100–120 images plus the other source corpus, §3.1.3) in three languages; DeepLabCut was tested on unseen speakers from the UltraSuite clinical subsets and TaL plus one unseen scanner [[2]](#ref-2). The authors concede that ResNet-50 FCN has the better average MSD in Experiment 1 (2.729 against 3.380 px, §4.2), yet §4.2 also calls UltraUNet superior "in terms of contour precision (MSD)". The journal's Wilcoxon tests report significant gains over FCN, but label Experiment 1 as "train: UXTD" against its own definition (journal §IV-B). Verdict: M11 behind; M12 standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt speech tasks | Overt speech recorded | – | standard |
| M02 Training-only supervision | Manual pixel masks | Manual tracings | – | standard |
| M03 Training and adaptation | Per-corpus training, augmentation, histogram matching | Supervised training on one corpus | – | standard |
| M04 Use-time action | Overt speech, adults and children | Overt speech | – | standard |
| M05 Sensors | Midsagittal B-mode, 8 corpora | Midsagittal B-mode ultrasound | – | standard |
| M06 Processing and decoding | Lightweight SE U-Net mask | CNN tracker (7) | – | standard |
| M07 Lexicon and LM | None | – | – | not applicable |
| M08 Output | Mask skeletonized to contour | Contour or keypoints | – | standard |
| M09 Confirmation | None | – | – | not applicable |
| M10 Correction | None | – | – | not applicable |
| M11 Reference construction | Two annotators, no agreement measure | Single manual reference (6) | – | behind |
| M12 Evaluation | 1 source, 7 unseen corpora | Cross-corpus test (6) | – | standard |
| M13 Device and cost | 250 fps, RTX 3060 | Measured analysis rate (6) | – | standard |

## Where the claims outrun the evidence

- "Superior" single-dataset metrics (Abstract) rest on 0.855 against 0.853 Dice (Table 1).
- Histogram matching "significantly improved the generalizability of all models" (§5.2): no table compares with and without it, and the reference histogram is not stated (§3.2).
- The augmentation denoiser saw more than 40,000 unannotated MTID and UXTD images (§3.2), each the test set when the other is the source (§4.2).
- "Regardless of imaging conditions, the language background of the subject, and noise levels" (§5.2) meets 0.529 Dice on TaL1 (Table 4).
- §4.3 swaps datasets: "2.68" for UXTD is Table 7's MTID test (2.682).

## What the field needs next

- M11: annotator agreement per test set, with model error against that band in millimetres, as in [[2]](#ref-2).
- M06: the Table IX ablation repeated with histogram matching, speaker-disjoint splits and run spread.
- M12: a public cross-corpus benchmark run with and without histogram matching, with DeepLabCut and DAFT-Net as baselines.

## Questions for the authors

- Is the 80/10/10 split made by speaker or by frame?
- Which histogram is the matching reference for each unseen dataset?
- How closely do the two annotators agree?
- Which training corpus does the journal's "Experiment 1" Wilcoxon test refer to?

## Appendix: literature search

- M06, ultrasound-tongue-contour-extraction (topic table, appended). Inclusion rule: methods or tool evaluations that extract or track the tongue surface from ultrasound images; phonetic studies using traced contours, decoders that consume contours or images, reviews, datasets, MRI or camera segmentation and contour prediction from non-ultrasound inputs excluded; versions once by title. Counts: 7,345 unique studies slot-filled for M06; 48 unique studies by keyword matches, screened together with 14 further keyword matches in the main text (all excluded: decoders, a dataset, misalignment and age studies, MRI and camera segmentation) to 12 prior studies, 0 [concurrent] and 1 [later] besides the target. Designs among the 12 prior: CNN 7 (encoder–decoder mask 4, keypoints 3, all since 2019), classical or shallow-learning trackers 5 (keyword matches, screened). With the 7 trackers from the target's reference list outside the collection, the base is 19: CNN 8 (all since 2019, adding DAFT-Net), measured analysis rate 8 (adding DAFT-Net at 29 fps and Xu et al. 2016 at about 5 Hz, as the target reports them). The M11 and M12 counts stay on the 12 in-collection studies, since the reference and test design of the 7 outside it are not reported in the target. Trackers from the target's reference list outside the collection: DAFT-Net 2024 (U-Net with dual attention), Karimi et al. 2019, Laporte and Ménard 2018, Xu et al. 2016 (two papers), Li et al. 2005, Akgul et al. 1998. Read: [[2]](#ref-2), [[7]](#ref-7), [[6]](#ref-6), [[5]](#ref-5), [[8]](#ref-8). Known-item recall 1.0 (4 in-collection trackers cited by the target).
- M11, ultrasound-tongue-tracker-reference-agreement (new). Inclusion rule: the same 12 prior studies, classified by the reference the extracted surface is scored against. Counts: 234 unique studies slot-filled for M11; 48 unique studies by keyword matches. Single manual reference 6, human agreement measured 3, no quantitative error 2, external sensor (EMA) 1 (keyword matches, screened). Read: [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2), [[10]](#ref-10). Known-item recall 1.0.
- M12, ultrasound-tongue-tracker-cross-corpus-test (new). Inclusion rule: the same 12 prior studies, classified by whether test data come from a corpus or device absent from training. Counts: 6,960 unique studies slot-filled for M12; 48 unique studies by keyword matches. Cross-corpus or cross-device test 6, unseen speakers within one corpus 1, speaker-dependent or no held-out corpus 4, evaluation without training 1 (keyword matches, screened). Read: [[6]](#ref-6), [[5]](#ref-5), [[7]](#ref-7), [[2]](#ref-2), [[10]](#ref-10). Known-item recall 1.0.
- M13, ultrasound-tongue-tracker-runtime (new). Inclusion rule: the same 12 prior studies, classified by whether an analysis rate is measured. Counts: 6,075 unique studies slot-filled for M13; 48 unique studies by keyword matches. Measured rate 6 (5 at 27 fps or more on GPU, 1 at 1.2 s per frame), real time claimed without a rate 2, not stated 4 (keyword matches, screened). Read: [[6]](#ref-6), [[5]](#ref-5), [[8]](#ref-8), [[2]](#ref-2). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Myrgyyassov, A., Song, Z., Sun, Y., Wang, B. X., Wong, M. N., Zheng, Y. “UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions.” *IEEE Journal of Biomedical and Health Informatics*, 2026, 1-14. doi:[10.1109/JBHI.2026.3691369](https://doi.org/10.1109/JBHI.2026.3691369). arXiv:[2509.23225](https://arxiv.org/abs/2509.23225). Target; reviewed as the IEEE JBHI accepted author version, checked against arXiv v1. [wiki: arxiv-2509.23225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.23225/article.md)
2. <a id="ref-2"></a>Wrench, A., Balch-Tomes, J. “Beyond the Edge: Markerless Pose Estimation of Speech Articulators from Ultrasound and Camera Images Using DeepLabCut.” *Sensors*, 2022, 22, 1133. doi:[10.3390/s22031133](https://doi.org/10.3390/s22031133). [wiki: doi-10.3390-s22031133](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22031133/article.md)
3. <a id="ref-3"></a>Rundo, L., Han, C., Nagano, Y., Zhang, J., Hataya, R., Militello, C., et al. “USE-Net: Incorporating Squeeze-and-Excitation blocks into U-Net for prostate zonal segmentation of multi-institutional MRI datasets.” *Neurocomputing*, 2019, 365, 31-43. doi:[10.1016/j.neucom.2019.07.006](https://doi.org/10.1016/j.neucom.2019.07.006).
4. <a id="ref-4"></a>Csapó, T. G., Lulich, S. M. “Error analysis of extracted tongue contours from 2D ultrasound images.” *Proc. Interspeech 2015*, 2015, 2157-2161. doi:[10.21437/Interspeech.2015-486](https://doi.org/10.21437/Interspeech.2015-486). [wiki: isca-csapo15b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo15b_interspeech/article.md)
5. <a id="ref-5"></a>Zhu, J., Styler, W., Calloway, I. “A CNN-based tool for automatic tongue contour tracking in ultrasound images.” *arXiv preprint*, 2019. arXiv:[1907.10210](https://arxiv.org/abs/1907.10210). [wiki: arxiv-1907.10210](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1907.10210/article.md)
6. <a id="ref-6"></a>Mozaffari, M. H., Lee, W. “BowNet: Dilated Convolution Neural Network for Ultrasound Tongue Contour Extraction.” *arXiv preprint*, 2019. arXiv:[1906.04232](https://arxiv.org/abs/1906.04232). [wiki: arxiv-1906.04232](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.04232/article.md)
7. <a id="ref-7"></a>Mozaffari, M. H., Ratul, M. A. R., Lee, W. “IrisNet: Deep Learning for Automatic and Real-time Tongue Contour Tracking in Ultrasound Video Data using Peripheral Vision.” *arXiv preprint*, 2019. arXiv:[1911.03972](https://arxiv.org/abs/1911.03972). [wiki: arxiv-1911.03972](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.03972/article.md)
8. <a id="ref-8"></a>Mozaffari, M. H., Lee, W. “Deep Learning for Automatic Tracking of Tongue Surface in Real-time Ultrasound Videos, Landmarks instead of Contours.” *arXiv preprint*, 2020. arXiv:[2003.08808](https://arxiv.org/abs/2003.08808). [wiki: arxiv-2003.08808](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.08808/article.md)
9. <a id="ref-9"></a>Wang, X., Lu, W., Liu, H., Zhang, W., Li, Q. “DAFT-Net: Dual Attention and Fast Tongue Contour Extraction Using Enhanced U-Net Architecture.” *Entropy*, 2024, 26, 482. doi:[10.3390/e26060482](https://doi.org/10.3390/e26060482).
10. <a id="ref-10"></a>Myrgyyassov, A., Song, Z., Wang, B. X., Sun, Y., Wong, M. N., Zhou, Y., et al. “Dual Co-Train: Cross-Dataset Ultrasound Tongue Segmentation Under Extreme Data Scarcity.” *arXiv preprint*, 2026. arXiv:[2608.17983](https://arxiv.org/abs/2608.17983). Same group. [later] [wiki: arxiv-2608.17983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.17983/article.md)

## Materials

Data behind this review. Full texts of the papers are not included.

- [`review.md`](review.md): the review text (source)
- [`refs.bib`](refs.bib): references (BibTeX)
- [`slots.json`](slots.json): for each of the 13 components: this paper's choice, field practice, number of matching papers, verdict
- [`figures.json`](figures.json): figure definitions
- [`evaluation.md`](evaluation.md): independent evaluation by a second reviewer
- [`triage.md`](triage.md): how each evaluation finding was checked against the sources and resolved
- [`process/log.json`](process/log.json): process record: each step, who did it (reader, script, writer, evaluator), when, the checks run and the input versions
- [`process/notes.json`](process/notes.json): reading notes on the target and comparator papers: claims, numbers, conditions and what is not stated, with locations
- [`process/plan.json`](process/plan.json): plan: which components the paper changes and the topics it is compared on
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/ultrasound-tongue-contour-extraction.csv`](../../components/M06/ultrasound-tongue-contour-extraction.csv): M06 topic "ultrasound-tongue-contour-extraction", every candidate paper with its decision (7345 slot-filled, 48 pattern match, usual design in 1, 3 read in full)
- [`components/M11/ultrasound-tongue-tracker-reference-agreement.csv`](../../components/M11/ultrasound-tongue-tracker-reference-agreement.csv): M11 topic "ultrasound-tongue-tracker-reference-agreement", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/ultrasound-tongue-tracker-cross-corpus-test.csv`](../../components/M12/ultrasound-tongue-tracker-cross-corpus-test.csv): M12 topic "ultrasound-tongue-tracker-cross-corpus-test", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M13/ultrasound-tongue-tracker-runtime.csv`](../../components/M13/ultrasound-tongue-tracker-runtime.csv): M13 topic "ultrasound-tongue-tracker-runtime", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Other sensors

- [An in-sensor communication electronic textile for imperceptible and ultrarobust silent speech](../an-in-sensor-communication-electronic-textile-for-imperceptible-and-ultrarobust-silent-speech/) (2026). No shared benchmark with earlier neck-worn or radio-frequency speech sensors (98.7% on five phrases); its surface-wave textile is new, but no aphasic user was tested.
- [Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces](../metric-based-few-shot-learning-framework-for-user-defined-vocabulary-registration-in-electromyograph/) (2026). First EMG-speech result for enrolling unseen silent words from one example (82.85%, 20 words); the scheme existed on lip video since 2017, and the best setup still trains on each new user.
- [Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication](../optimal-sensor-set-for-meg-based-spontaneous-and-intended-speech-decoding-toward-practical-commu/) (2026). Below the best matched result on its own data (64.9% vs 67.19%, uncued intended yes/no). The 7-8-sensor gain is a selection-curve peak with no independent held-out score; no movement control.
- [Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control](../personalizing-myoelectric-silent-speech-interfaces-via-cross-speaker-training-and-voice-timbre-contr/) (2026). First causal silent-EMG voice synthesis with a selectable voice (32 ms, 17 speakers); silent-speech error rates stay at 60.1-68.6% and the cross-speaker gain is set against from-scratch models.
- [Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data](../speaker-independent-speech-synthesis-from-real-time-mri-articulatory-data/) (2026). No earlier match: speech decoded from the MRI of four held-out speakers reaches 4.5-11.1% dWER on read speech, but the speaker path is never ablated and voice similarity barely separates gender.
- [Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers](../tongue2speech-real-time-speech-synthesis-from-tongue-ultrasound-videos-via-spatiotemporal-transformers/) (2026). Lowest reported tongue-only error on the TaL speaker (15.93% vs 27.9% earlier), but scored by another recognizer without a natural-speech reference, and three of six baselines failed.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

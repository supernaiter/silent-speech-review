# Lip Reading Using Committee Networks With Two Different Types of Concatenated Frame Images

Dong-Won Jang, Hong-In Kim, Changsoo Je, Rae-Hong Park, Hyung-Min Park. IEEE Access 7, 90125-90131, 2019. [doi:10.1109/ACCESS.2019.2927166](https://doi.org/10.1109/ACCESS.2019.2927166)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Phrases spoken aloud, recorded corpus | Voiced speech of a recorded corpus |  | ● Standard |
| M02 Teacher signal | Phrase labels from the corpus prompts | Prompt labels |  | ● Standard |
| M03 Train / calibrate | Temporal crops resampled to 20 frames; slim VGG-m from scratch | Trained on the OuluVS2 training speakers only | 8 of 9 | ● Standard (8 of 9 earlier OuluVS2 phrase decoders use no external data) |
| M04 Use-time act | Ten everyday English phrases, speaker independent | Small closed set of phrases or words |  | ● Standard |
| M05 Sensing | OuluVS2 video; camera view not stated | Frontal view named |  | ✕ Not reported (comparison rows are frontal-view figures) |
| M06 Decoding | Whole-mouth and landmark-patch tiled images; eight CNNs averaged | Whole-mouth crop pixels, one representation, one network | 8 of 9 | ● Standard (closest prior fuses whole-mouth and grid-patch features (2008)) |
| M07 Runtime aids | None (closed-set classifier) | None |  | – Not applicable |
| M08 Output | One of ten phrase labels | Closed-set label |  | ● Standard |
| M09 Confirmation | None (offline evaluation) | None |  | – Not applicable |
| M10 Correction | None (offline evaluation) | None |  | – Not applicable |
| M11 Eval reference | Prompted phrase identity | Prompted labels |  | ● Standard |
| M12 Evaluation | No validation split; landmark subset and committee size set on reported test accuracies | Validation inside the training speakers | 4 of 6 | ▼ Behind (4 of 6 earlier decoders in the collection hold out validation speakers (three from one group)) |
| M13 Hardware & limits | About 1.1 GFLOPs, 32 MB (eight members) | Rarely reported |  | ● Standard |

</details>

## Verdict

On the OuluVS2 ten-phrase task (12 unseen test speakers, no external data) the committee's 90.9% [[1]](#ref-1) was not above the best earlier comparable result, 91.8% mean of 10 runs on the frontal view [[2]](#ref-2), 0.9 points higher and within that model's 1.1-point run spread <!--calc-->; a [concurrent] model reaches 93.6% [[3]](#ref-3). Its state-of-the-art claim holds against its Table 6 rows, not that uncited prior. The changed front end, two tiled-frame images (whole mouth; patches around 16 lip landmarks) whose CNN posteriors are averaged, is standard: fusing whole-mouth and patch features already beat either alone in 2008 [[4]](#ref-4), and landmark-patch appearance was already a lip-reading feature [[5]](#ref-5). Evaluation is behind: with no validation split named, the landmark subset and committee size were evidently chosen on reported test accuracies, and the patch image beats the whole-mouth image only for the chosen subset. The camera view is not stated (M05).

## Against the field, component by component

### M06 Processing: two tiled-frame images and a committee

**Usual approach:** 8 of the 9 earlier OuluVS2 phrase decoders feed whole-mouth crop pixels alone to one network, as in the tiled-frame CNN the first image type follows [[6]](#ref-6); across corpora, one of 6 earlier patch decoders fuses patches with whole-mouth features (Appendix). The paper adds 39 x 39 patches centred on 16 landmarks and averages eight CNNs.

**State of the art:** the [concurrent] raw-plus-difference-image model (2019) reaches 93.6% mean of 10 runs, frontal and OuluVS2 only [[3]](#ref-3), 2.7 points above the paper <!--calc-->.

Neither half is new. The closest prior fused holistic and grid-patch features in a two-stream HMM, 26.76% against 27.66% WER for holistic alone on frontal connected digits [[4]](#ref-4); its patches are a grid, not landmark-centred. Patch active appearance models on 17 x 17 pixel neighbourhoods of the landmarks were lip-reading features in 2017; they fitted better than holistic models but recognised no better than holistic SIFT, at about 25% and below DCT [[5]](#ref-5). On OuluVS2, raw and difference images fused by a BLSTM gave 84.5% [[7]](#ref-7) (Sec. I calls it data-hungry; it used only OuluVS2). The gain is small: at eight members the mixed committee reaches about 90.9% against about 90.1% for patch networks alone (Fig. 5), while single patch networks range from 87.2% to 90.6% across ten initialisations (Table 5). The authors concede the patch image needs near-frontal faces (Sec. III-C). Verdict: standard.

### M03 Training: temporal crops and a slim network

**Usual approach:** 8 of the 9 earlier OuluVS2 phrase decoders use no external data (Appendix); the exception, pre-trained on BBC data, reaches 93.2% frontal [[8]](#ref-8). The paper adds temporal crops resampled to 20 frames and a VGG-m cut from 64 to 24 first-layer kernels.

**State of the art:** the [concurrent] small-data model (2019) reaches 93.6% without external data; a multitask model trained on all five views reaches 95.0% maximum (Han et al. 2017, as tabulated there) [[3]](#ref-3).

No ablation removes the augmentation. Eight members cost about 1.1 GFLOPs and 32 MB against 1.684 GFLOPs and 377 MB for one VGG-m (Table 3). Verdict: standard.

### M12 Evaluation: no validation split

**Usual approach:** 4 of the 6 earlier OuluVS2 phrase decoders in the collection hold out validation speakers or cross-validate inside the 40 training speakers, three of them from one group (Appendix), for example a 35/5 split [[9]](#ref-9). The paper mentions no validation data (Sec. II-III).

**State of the art:** the best prior frontal result (2017), 91.8% mean of 10 runs, reports its spread and validates inside the training speakers [[2]](#ref-2).

With only training and test speakers named, two conclusions rest on choices justified by the reported test accuracies. The patch image beats the whole-mouth image (Sec. I) after the corner landmarks were dropped for scoring best (Table 4): with all 18 landmarks it scores 83.9% against 86.9% for the whole-mouth image, with 16 it scores 89.1% (Tables 2 and 4). The committee size of eight was set where accuracy saturated (Fig. 5). Verdict: behind, against the best comparable work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Phrases spoken aloud, recorded corpus | Voiced speech of a recorded corpus | – | standard |
| M02 Training-only supervision | Phrase labels from the corpus prompts | Prompt labels | – | standard |
| M03 Training and adaptation | Temporal crops resampled to 20 frames; slim VGG-m from scratch | Trained on the OuluVS2 training speakers only (8) | – | standard |
| M04 Use-time action | Ten everyday English phrases, speaker independent | Small closed set of phrases or words | – | standard |
| M05 Sensors | OuluVS2 video; camera view not stated | Frontal view named | – | not reported |
| M06 Processing and decoding | Whole-mouth and landmark-patch tiled images; eight CNNs averaged | Whole-mouth crop pixels, one representation, one network (8) | 93.6%, frontal, OuluVS2 only [[3]](#ref-3) [concurrent] | standard |
| M07 Lexicon and LM | None (closed-set classifier) | None | – | not applicable |
| M08 Output | One of ten phrase labels | Closed-set label | – | standard |
| M09 Confirmation | None (offline evaluation) | None | – | not applicable |
| M10 Correction | None (offline evaluation) | None | – | not applicable |
| M11 Reference construction | Prompted phrase identity | Prompted labels | – | standard |
| M12 Evaluation | No validation split; landmark subset and committee size set on reported test accuracies | Validation inside the training speakers (4) | 91.8%, frontal, validated [[2]](#ref-2) | behind |
| M13 Device and cost | About 1.1 GFLOPs, 32 MB (eight members) | Rarely reported | – | standard |

## Where the claims outrun the evidence

- "Outperformed the state-of-the-art methods without pre-training" (Abstract): a frontal, OuluVS2-only 91.8% mean (94.7% maximum) from 2017 is missing from Table 6 [[2]](#ref-2).
- The same single patch network scores 83.9% in Table 2 and 88.9% in Table 5; the 83.9% equals the 18-landmark row of Table 4, which suggests Table 2 used the unselected landmarks <!--calc-->.
- The ±0.7 in Table 6 is undefined; committee draws from one pool of ten networks would understate retraining spread.
- The complementarity claim (Sec. III-B) rests on Fig. 6, where 5 of the 12 test speakers score below the better single network, two by about 2 points.

## What the field needs next

- M06: averaging versus learned fusion of the same two images under one protocol, against the raw-plus-difference baseline [[7]](#ref-7).
- M12: landmark subset and committee size chosen on validation speakers, one test report with retraining spread.
- M05: all five OuluVS2 views, since patches depend on landmark detection.

## Questions for the authors

- Which OuluVS2 camera view was used?
- Which landmark set does Table 2 use, and why does it differ from Table 5?
- What does the ±0.7 in Table 6 measure?

## Appendix: literature search

- Slot and topic: M06, OuluVS2 phrase front-end representation, the matched benchmark for the standing and the M03 and M12 counts; the representation design is judged on the cross-corpus topic below.
- Inclusion rule: lip-reading decoders reporting their own speaker-independent OuluVS2 ten-phrase accuracy (40 training / 12 test speakers), from every record naming OuluVS2, versions merged by title, plus the three OuluVS2 phrase decoders the target cites from outside the collection (Saitoh et al. 2016, Lee et al. 2016, Fung and Mak 2018, frontal accuracies as the target and Petridis et al. 2019 give them); Han et al. 2017 (all-view training) excluded; labels: input representation, combination of networks, external pre-training, held-out validation. Excluded: speech reconstruction, OuluVS2 digits or sentences, the 20-class task, viseme error rates, frontalization-only uses, corpora and surveys. Prior before 2019-01; [concurrent] 2019-01 to 2020-01; [later] after 2020-01.
- Counts: slot filled, 7,345 unique studies with a recorded processing component; 27 unique studies name OuluVS2 in their indexed records and 95 more records by keyword matches in the main text; 125 candidate records, 112 excluded. Prior included: 9 unique decoders (6 in the collection, 3 cited from outside); [concurrent] 2; [later] 1.
- Prior design labels (confirmed, unique studies): whole-mouth crop pixels as the only representation 8 of 9 (7 of them without external data); two representations combined 1 of 9 [[7]](#ref-7); landmark patches 0 of 9; averaging of separately trained networks 0 of 9; external pre-training 1 of 9 [[8]](#ref-8); validation speakers or cross-validation 4 of the 6 in the collection (three from one group), 2 not classified; the 3 decoders outside the collection unclassified.
- Slot and topic: M06, lip-landmark-geometric-stream (this review's keys). Inclusion rule: lip-reading decoders whose main text names patch-based appearance, first public before 2019-01, plus one patch decoder tabulated by read priors; labelled by how patches enter the recognizer. Topic population: 1116 unique lip-reading studies. Keyword matches: 28 records, 6 prior unique studies in the collection; 6 prior decoders included: whole-mouth fused with grid patches 1 [[4]](#ref-4), grid patches alone 1, patches around landmarks 1 [[5]](#ref-5), patches only as transform or filter support 2, no patch decoder 1; whole-mouth and landmark-patch streams combined 0.
- Papers read in full: [[2]](#ref-2), [[7]](#ref-7), [[9]](#ref-9), [[10]](#ref-10), [[8]](#ref-8), [[5]](#ref-5), [[4]](#ref-4) (prior); [[3]](#ref-3) (state of the art, [concurrent]).
- Known-item recall: 2 of 2 OuluVS2 phrase decoders that the target cites and the collection holds were found (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jang, D., Kim, H., Je, C., Park, R., Park, H. “Lip Reading Using Committee Networks With Two Different Types of Concatenated Frame Images.” *IEEE Access*, 2019, 90125-90131. doi:[10.1109/ACCESS.2019.2927166](https://doi.org/10.1109/ACCESS.2019.2927166). Target; IEEE Access 7, published 8 July 2019. [wiki: doi-10.1109-access.2019.2927166](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2019.2927166/article.md)
2. <a id="ref-2"></a>Petridis, S., Wang, Y., Li, Z., Pantic, M. “End-to-End Multi-View Lipreading.” *British Machine Vision Conference (BMVC 2017)*, 2017. arXiv:[1709.00443](https://arxiv.org/abs/1709.00443). Prior; Tables 2-3 (frontal single view, mean and maximum of 10 runs). [wiki: arxiv-1709.00443](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.00443/article.md)
3. <a id="ref-3"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *arXiv preprint*, 2019. arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). Table 1 (raw + difference images, mean of 10 runs; Han et al. 2017 row). [concurrent] [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
4. <a id="ref-4"></a>Lucey, P., Potamianos, G., Sridharan, S. “Patch-Based Analysis of Visual Speech from Multiple Views.” *International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008. <https://www.isca-archive.org/avsp_2008/lucey08_avsp.html> Prior; holistic and grid-patch features fused by a two-stream HMM (Sec. 3-4). [wiki: isca-lucey08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_avsp/article.md)
5. <a id="ref-5"></a>Sterpu, G., Harte, N. “Towards Lipreading Sentences with Active Appearance Models.” *International Conference on Auditory-Visual Speech Processing (AVSP 2017)*, 2017. doi:[10.21437/AVSP.2017-14](https://doi.org/10.21437/AVSP.2017-14). Prior; patch active appearance models (Fig. 1, Sec. 3-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-lipreading-sentences-with-active-appearance-models) [wiki: isca-sterpu17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sterpu17_avsp/article.md) [wiki: arxiv-1805.11688](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.11688/article.md)
6. <a id="ref-6"></a>Saitoh, T., Zhou, Z., Zhao, G., Pietikainen, M. “Concatenated Frame Image Based CNN for Visual Speech Recognition.” *Asian Conference on Computer Vision Workshops (ACCV 2016)*, 2016, 277-289. doi:[10.1007/978-3-319-54427-4_21](https://doi.org/10.1007/978-3-319-54427-4_21). Prior; target ref. 8; frontal OuluVS2 result as tabulated by the target and by Petridis et al. 2017.
7. <a id="ref-7"></a>Petridis, S., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition with LSTMs.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2017)*, 2017. arXiv:[1701.05847](https://arxiv.org/abs/1701.05847). Prior; target ref. 10; Table 1 (raw, difference and two-stream results). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-visual-speech-recognition-with-lstms) [wiki: arxiv-1701.05847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.05847/article.md)
8. <a id="ref-8"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Asian Conference on Computer Vision (ACCV 2016)*, 2016. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). Prior; target ref. 7; Table 4 (OuluVS2 frontal phrases after external pre-training). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-in-the-wild) [wiki: w2594690981-lrw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md) [wiki: doi-10.1007-978-3-319-54184-6_6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-319-54184-6_6/article.md)
9. <a id="ref-9"></a>Petridis, S., Wang, Y., Li, Z., Pantic, M. “End-to-End Audiovisual Fusion with LSTMs.” *International Conference on Auditory-Visual Speech Processing (AVSP 2017)*, 2017. doi:[10.21437/AVSP.2017-8](https://doi.org/10.21437/AVSP.2017-8). Prior; Sec. 4 (training/validation split). [wiki: isca-petridis17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-petridis17_avsp/article.md) [wiki: arxiv-1709.04343](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.04343/article.md)
10. <a id="ref-10"></a>Zimmermann, M., Mehdipour Ghazi, M., Ekenel, H. K., Thiran, J. “Visual Speech Recognition Using PCA Networks and LSTMs in a Tandem GMM-HMM System.” *Asian Conference on Computer Vision Workshops (ACCV 2016)*, 2016. arXiv:[1710.07161](https://arxiv.org/abs/1710.07161). Prior; frontal-view cross-validation and test results. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-using-pca-networks-and-lstms-in-a-tandem-gmm-hmm-system) [wiki: arxiv-1710.07161](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.07161/article.md)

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
- [`components/M06/lip-landmark-geometric-stream.csv`](../../components/M06/lip-landmark-geometric-stream.csv): M06 topic "lip-landmark-geometric-stream", every candidate paper with its decision (7345 slot-filled, 1116 pattern match, usual design in 368, 5 read in full)
- [`components/M06/ouluvs2-phrase-front-end-representation.csv`](../../components/M06/ouluvs2-phrase-front-end-representation.csv): M06 topic "ouluvs2-phrase-front-end-representation", every candidate paper with its decision (7345 slot-filled, 27 pattern match, usual design in 7, 8 read in full)


## More reviews in Lip & face video

- [A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading](../a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading/) (2019). Explicit tone stage is new in Mandarin lip reading but standard: no repeated runs, and its 1.59-point CER margin bundles tone with video attention; tone without video is worse (42.23%).
- [Alternative Visual Units for an Optimized Phoneme-Based Lipreading System](../alternative-visual-units-for-an-optimized-phoneme-based-lipreading-system/) (2019). Level with the best only by repeating the authors' 2016 result (0.09-0.10 word correctness, 12 RMAV speakers); its larger phoneme-network gain mixes phoneme and word scores.
- [Automatic Detection of the Temporal Segmentation of Hand Movements in British English Cued Speech](../automatic-detection-of-the-temporal-segmentation-of-hand-movements-in-british-english-cued-speech/) (2019). First British English cued speech hand-position result (65.38%, four positions, one cuer); the diphthong timing adds about 2 points, with constants apparently fitted on the full dataset.
- [Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory](../automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho/) (2019). No shared measure: 88.2% on a private six-speaker digit set split at random by clip. Attention over frames had a 2016 precedent, and its 3.3-point lead rests on one run.
- [Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition](../investigating-the-lombard-effect-influence-on-end-to-end-audio-visual-speech-recognition/) (2019). First speaker-independent lip-reading results on Lombard speech (25.0% vs 27.8% word error with Lombard training); it misstates the sign of the plain-trained Lombard result.
- [Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading](../learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading/) (2019). Deep 3D and flow each had priors, only their pairing was new; Kinetics pre-training is new and carries the gain, unrepeated; the margin over the published 83.0% is 1.07.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

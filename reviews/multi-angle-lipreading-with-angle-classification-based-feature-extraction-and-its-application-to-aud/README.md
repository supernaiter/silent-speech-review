# Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition

Shinnosuke Isobe, Satoshi Tamura, Satoru Hayamizu, Yuuto Gotoh, Masaki Nose. Future Internet 13(7):182, 2021. [doi:10.3390/fi13070182](https://doi.org/10.3390/fi13070182)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Ten read phrases spoken aloud (OuluVS2) | Read or prompted speech in a recording booth |  | ● Standard (–) |
| M02 Teacher signal | Phrase class labels only | Class labels of the utterances |  | ● Standard (–) |
| M03 Train / calibrate | 31 3D-CNNs on angle subsets plus digit sequences; noise-augmented audio model; fixed fusion weight 0.5 | One model per angle trained on that angle only |  | ● Standard (Training data exceed those of the compared baselines.) |
| M04 Use-time act | Audible speech; one camera at one of five fixed angles at test | Audible speech, frontal camera |  | ● Standard (–) |
| M05 Sensing | One of five fixed cameras (0-90 degrees) plus microphone | One frontal camera view |  | ● Standard (–) |
| M06 Decoding | Angle classifier selects three of 31 angle-subset 3D-CNN extractors; concatenation; equal-weight audio-visual decision fusion | One model per angle, trained on that angle only; count of 7 classified earlier studies | 4 of 7 | ● Standard (All-angle training and angle classification both earlier.) |
| M07 Runtime aids | Closed set of 10 phrases, no language model | Closed-set classification |  | ● Standard (–) |
| M08 Output | One of 10 phrase classes | Class label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Corpus phrase labels | Corpus labels |  | ● Standard (–) |
| M12 Evaluation | Standard 12-speaker test; mean of three runs, no spread | Standard 40/12-speaker split; one value per system |  | ● Standard (–) |
| M13 Hardware & limits | Offline, one desktop GPU | Offline laboratory evaluation |  | ● Standard (–) |

</details>

## Verdict

On OuluVS2 ten-phrase recognition with one camera view at test, the system's three-run mean of 91.18% over the 0-60° views [[1]](#ref-1) (90.95% in its March 2021 conference version, as tabulated in 2022 [[2]](#ref-2)) was below the 92.60% reported for one network trained on all views with the view as a second target [[3]](#ref-3); a [later] system reports 97.55%, though under an undefined "Top 10 Accuracy" [[2]](#ref-2). The changed component, an angle classifier picking three of 31 extractors trained on angle subsets (M06), is standard: one model per angle was usual (4 of 7 classified earlier studies), all-angle training existed [[4]](#ref-4), [[3]](#ref-3), and View2View already put an angle classifier in front [[5]](#ref-5). The 1.55-point lead over per-angle BLSTMs (90.65% against 89.1%) [[6]](#ref-6) is not matched for training data: the extractors see all five angles plus digit sequences, the baseline one angle's phrases<!--calc-->. Table 4 undercuts the credit given to angle classification: at 45° only 242 of 360 test clips are routed correctly, yet accuracy beats the true-angle run. Fixed-weight fusion adds 2.87 points at 0 dB<!--calc-->, but car-interior noise leaves audio-only accuracy at 95.83% or more, with car noise also in its audio training data (Table 2), whereas 0 dB babble drops a clean-trained audio model on the same corpus to 28.4% [[7]](#ref-7).

## Against the field, component by component

### M06 Processing: angle handling for single-view multi-angle lip reading

**Usual approach:** Of 10 earlier OuluVS2 studies that report phrase accuracy at non-frontal angles with one view at test, the 7 whose design is stated split into one model per angle trained on that angle only (4, for example [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9), [[7]](#ref-7)), all-angle pretraining with per-angle fine-tuning (1: [[4]](#ref-4)), one model trained on all angles (1: [[3]](#ref-3)) and an angle classifier followed by mapping to the frontal view (1: [[5]](#ref-5)) (Appendix). The paper instead lets a per-frame angle classifier choose three of 31 angle-subset 3D-CNNs and concatenates their features (Sec. 3.1.2).

**State of the art:** Jeon and Kim 2022 [[2]](#ref-2) report a 97.55% mean at 0-60° on these phrases, but under an undefined "Top 10 Accuracy", CTC decoding and overlapping printed speaker lists (Table 2, Sec. 3.1): not a matched result. The best prior on the paper's protocol is Han et al. 2017 [[3]](#ref-3), one reported value per angle of 95.00/93.10/91.70/90.60% (mean 92.60%; another Han configuration 88.55%) as tabulated in 2022 [[2]](#ref-2), ahead of the paper's three-run means by 1.72 points at 30° and 0.51 at 60°, behind by 0.51 at 45°<!--calc-->. At 0° a frontal-only model averages 93.6% over ten runs [[10]](#ref-10), 2.58 points above the paper<!--calc-->.

The diagonal-view gain is real: 4.08, 3.41 and 3.69 points over the per-angle BLSTM means at 30-60°<!--calc-->, beyond that baseline's 0.6-1.6-point standard deviations over 10 runs [[6]](#ref-6); the authors concede it loses at frontal and profile views (Sec. 4.4.2). The gain comes from training data, not the classifier: the authors credit 45° data in neighbouring models (Sec. 4.4.2), while each baseline saw 1050 utterances of one view [[6]](#ref-6). The closest earlier design, Han et al., one network on all views with phrase and view as joint targets [[10]](#ref-10), is not cited. Lipper, a speech-reconstruction system, classified the same five angles at 96.7% [[11]](#ref-11) (91.39% here, Sec. 4.4.1), on its own split.

Equal-weight decision fusion (Sec. 3.3) is the simplest late fusion, and the earlier OuluVS2 audio-visual system used other noise [[7]](#ref-7). Verdict: standard; both ingredients precede the paper (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Ten read phrases spoken aloud (OuluVS2) | Read or prompted speech in a recording booth | – | standard |
| M02 Training-only supervision | Phrase class labels only | Class labels of the utterances | – | standard |
| M03 Training and adaptation | 31 3D-CNNs on angle subsets plus digit sequences; noise-augmented audio model; fixed fusion weight 0.5 | One model per angle trained on that angle only | – | standard |
| M04 Use-time action | Audible speech; one camera at one of five fixed angles at test | Audible speech, frontal camera | – | standard |
| M05 Sensors | One of five fixed cameras (0-90 degrees) plus microphone | One frontal camera view | – | standard |
| M06 Processing and decoding | Angle classifier selects three of 31 angle-subset 3D-CNN extractors; concatenation; equal-weight audio-visual decision fusion | One model per angle, trained on that angle only; count of 7 classified earlier studies (4) | Jeon and Kim 2022 [[2]](#ref-2): 97.55% mean at 0-60 degrees, undefined metric; matched prior Han et al. 2017 [[3]](#ref-3), 92.60% | standard |
| M07 Lexicon and LM | Closed set of 10 phrases, no language model | Closed-set classification | – | standard |
| M08 Output | One of 10 phrase classes | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Corpus phrase labels | Corpus labels | – | standard |
| M12 Evaluation | Standard 12-speaker test; mean of three runs, no spread | Standard 40/12-speaker split; one value per system | – | standard |
| M13 Device and cost | Offline, one desktop GPU | Offline laboratory evaluation | – | standard |

## Where the claims outrun the evidence

- "Our proposed method achieved the highest accuracy" (Sec. 4.4.2) holds only against the five systems in Table 4; Han et al. [[3]](#ref-3) is absent.
- "...we clarified the effectiveness of view classification" (Sec. 5) is unsupported: with the classifier, accuracy at 30-60° exceeds the true-angle run (Table 4), the means differ by 0.32 points<!--calc--> with no spread over three runs (Sec. 4.2), and the all-angle model appears only on validation data (Table 1).
- Table 3 is inconsistent: its columns each sum to 360 but its rows, labelled as true angles, sum to 278 at 45° and 459 at 60°<!--calc-->; read by columns, 118 of 360 clips at 45° are misrouted, 100 to 60°<!--calc-->.
- The per-angle BLSTM row of Table 4 is attributed to an ICASSP 2018 entry with another author list (References, item 11); the values are those of [[6]](#ref-6).
- "...achieve significant AVSR accuracy in noisy environments" (Sec. 1) rests on car-interior noise (Sec. 4.1.3); the authors note that a 10-class task keeps noisy accuracy high (Sec. 4.4.3).

## What the field needs next

- M06: test the all-angle model and a fixed extractor concatenation against angle selection and multitask view training [[3]](#ref-3), with run spreads.
- M05: evaluate on unrecorded angles or continuous head rotation.
- M12: test audio-visual fusion under noise that defeats audio, such as 0 dB babble [[7]](#ref-7), held out of audio training.

## Questions for the authors

- Which angles feed the visual stream in Table 5, over how many test utterances?
- Are the axes of Table 3 swapped, given that only its columns sum to 360?
- What does the all-angle model score on the test speakers, with and without digit sequences?

## Appendix: literature search

**M06, single-view-multi-angle-lipreading-view-handling.** Inclusion rule: lip-reading or audio-visual recognisers that report 10-phrase classification accuracy on OuluVS2 under the 40/12-speaker protocol at one or more non-frontal camera angles with one view at test, each labelled by how training handles the angle (one model per angle; all-angle pretraining with per-angle fine-tuning; one model trained on all angles; angle classifier then frontal mapping; angle classifier selecting angle-specific models). Frontal-only results, multi-view input at test, OuluVS2 digits or sentences, word error rate protocols and speech reconstruction are excluded; versions count once. Dated against 2021-03 (conference version): prior before 2020-09, [concurrent] 2020-09 to 2021-09, [later] after.

- Counts: 7345 unique studies with the processing slot filled; 52 unique studies keyword matches on the OuluVS2 and multi-view terms; 147 further records matched in the main text only; 209 candidate records, every one decided, 8 included records (5 studies after merging versions).
- Prior population: 10 studies, 4 in the collection and 6 cited by the target or by read papers (Anina et al. 2015, Saitoh et al. 2016, Lee et al. 2016, Han et al. 2017, Chung and Zisserman 2017 [[12]](#ref-12), Koumparoulis and Potamianos 2018). Design labels (confirmed): one model per angle 4 of 7 classified; all-angle pretraining then per-angle fine-tuning 1; one model trained on all angles 1; angle classifier then frontal mapping 1; angle classifier selecting angle-subset models 0; 3 unclassified (Anina, Saitoh, Chung). [concurrent] 0; [later] 1 (Jeon and Kim 2022, design not classified). The target's reference 13 (viseme error rate only) is excluded.
- Read in full at the passages used: [[6]](#ref-6), [[10]](#ref-10), [[7]](#ref-7), [[11]](#ref-11), [[2]](#ref-2).
- Known-item recall 1.0 (6 of 6 seeds); 30 keyword matches read at the matching passage, no same-design study added.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Isobe, S., Tamura, S., Hayamizu, S., Gotoh, Y., Nose, M. “Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition.” *Future Internet*, 2021, 13(7), 182. doi:[10.3390/fi13070182](https://doi.org/10.3390/fi13070182). Target. Published 15 July 2021; extended version of the ICCSPA conference paper of March 2021. [wiki: mdpi-fi13070182](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-fi13070182/article.md)
2. <a id="ref-2"></a>Jeon, S., Kim, M. S. “End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention Module Integrated Multiple CNNs and Cascaded Local Self-Attention-CTC.” *Sensors*, 2022, 22(9), 3597. doi:[10.3390/s22093597](https://doi.org/10.3390/s22093597). Later; Table 3 tabulates earlier OuluVS2 per-angle phrase results. [later] [wiki: pmc-9099765-mvlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9099765-mvlip/article.md) [wiki: doi-10.3390-s22093597](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22093597/article.md)
3. <a id="ref-3"></a>Han, H., Kang, S., Yoo, C. D. “Multi-view visual speech recognition based on multi task learning.” *Proc. IEEE International Conference on Image Processing (ICIP)*, 2017, 3983-3987. doi:[10.1109/ICIP.2017.8297030](https://doi.org/10.1109/ICIP.2017.8297030). Prior; one network trained on all OuluVS2 views with phrase and view targets; values as tabulated by Jeon and Kim 2022 and Petridis et al. 2020.
4. <a id="ref-4"></a>Lee, D., Lee, J., Kim, K. “Multi-view Automatic Lip-Reading Using Neural Network.” *Computer Vision - ACCV 2016 Workshops, LNCS 10117*, 2017. doi:[10.1007/978-3-319-54427-4_22](https://doi.org/10.1007/978-3-319-54427-4_22). Prior; cross-view training on all OuluVS2 views.
5. <a id="ref-5"></a>Koumparoulis, A., Potamianos, G. “Deep View2View Mapping for View-Invariant Lipreading.” *Proc. IEEE Spoken Language Technology Workshop (SLT)*, 2018, 588-594. doi:[10.1109/SLT.2018.8639698](https://doi.org/10.1109/SLT.2018.8639698). Prior; view classifier and mapping of non-frontal mouth images to the frontal view.
6. <a id="ref-6"></a>Petridis, S., Wang, Y., Li, Z., Pantic, M. “End-to-End Multi-View Lipreading.” *Proc. British Machine Vision Conference (BMVC)*, 2017. arXiv:[1709.00443](https://arxiv.org/abs/1709.00443). Prior; one model per view, 10 runs. [wiki: arxiv-1709.00443](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.00443/article.md)
7. <a id="ref-7"></a>Petridis, S., Wang, Y., Li, Z., Pantic, M. “End-to-End Audiovisual Fusion with LSTMs.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP)*, 2017. doi:[10.21437/AVSP.2017-8](https://doi.org/10.21437/AVSP.2017-8). arXiv:[1709.04343](https://arxiv.org/abs/1709.04343). Prior; audio-visual BLSTM fusion per OuluVS2 view under babble noise. [wiki: arxiv-1709.04343](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.04343/article.md) [wiki: isca-petridis17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-petridis17_avsp/article.md)
8. <a id="ref-8"></a>Zimmermann, M., Mehdipour Ghazi, M., Ekenel, H. K., Thiran, J. “Visual Speech Recognition Using PCA Networks and LSTMs in a Tandem GMM-HMM System.” *Computer Vision - ACCV 2016 Workshops, LNCS 10117*, 2017. doi:[10.1007/978-3-319-54427-4_20](https://doi.org/10.1007/978-3-319-54427-4_20). arXiv:[1710.07161](https://arxiv.org/abs/1710.07161). Prior; single-view experiments per angle. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-using-pca-networks-and-lstms-in-a-tandem-gmm-hmm-system) [wiki: arxiv-1710.07161](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.07161/article.md)
9. <a id="ref-9"></a>Zimmermann, M., Mehdipour Ghazi, M., Ekenel, H. K., Thiran, J. “Combining Multiple Views for Visual Speech Recognition.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP)*, 2017. arXiv:[1710.07168](https://arxiv.org/abs/1710.07168). Prior; per-view systems combined. [wiki: arxiv-1710.07168](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.07168/article.md) [wiki: isca-zimmermann17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zimmermann17_avsp/article.md)
10. <a id="ref-10"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). Prior; frontal OuluVS2; describes Han et al. 2017. [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
11. <a id="ref-11"></a>Kumar, Y., Jain, R., Salik, K. M., Shah, R. R., Yin, Y., Zimmermann, R. “Lipper: Synthesizing Thy Speech using Multi-View Lipreading.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2019, 33(01), 2588-2595. doi:[10.1609/aaai.v33i01.33012588](https://doi.org/10.1609/aaai.v33i01.33012588). arXiv:[1907.01367](https://arxiv.org/abs/1907.01367). Prior; speech reconstruction with an OuluVS2 view classifier. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipper-synthesizing-thy-speech-using-multi-view-lipreading) [wiki: arxiv-1907.01367](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1907.01367/article.md)
12. <a id="ref-12"></a>Chung, J. S., Zisserman, A. “Lip Reading in Profile.” *Proc. British Machine Vision Conference (BMVC)*, 2017. doi:[10.5244/C.31.155](https://doi.org/10.5244/C.31.155). Prior; per-angle OuluVS2 values as tabulated by Jeon and Kim 2022.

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
- [`components/M06/single-view-multi-angle-lipreading-view-handling.csv`](../../components/M06/single-view-multi-angle-lipreading-view-handling.csv): M06 topic "single-view-multi-angle-lipreading-view-handling", every candidate paper with its decision (7345 slot-filled, 52 pattern match, usual design in 4, 6 read in full)


## More reviews in Lip & face video

- [An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech](../an-attention-self-supervised-contrastive-learning-based-three-stage-model-for-hand-shape-feature-rep/) (2021). No shared measure: 20.37% French phoneme error vs 29.12% before, both on undocumented random splits; contrastive hand-encoder pretraining helps single frames, barely whole sentences.
- [Analysis of Visual Features for Continuous Lipreading in Spanish](../analysis-of-visual-features-for-continuous-lipreading-in-spanish/) (2021). No shared measure: 23.7% WER on Spanish TV video, but with a language model built from the 120 test sentences; open decoding exceeded 90%. The feature ranking is within the error bars.
- [Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments](../audio-visual-information-fusion-using-cross-modal-teacher-student-learning-for-voice-activity-detect/) (2021). No shared benchmark: 95.73% frame accuracy on a private car test set, 0.99 points over its own audio-only detector. Bilinear fusion and teacher-student training each add under a point.
- [Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party](../audio-visual-multi-talker-speech-recognition-in-a-cocktail-party/) (2021). With a same-conference rival, first to transcribe two overlapping talkers from every face in one encoder: 9.10% WER, half its audio-only baseline. No matched earlier result or face-order control.
- [Audio-Visual Speech Recognition is Worth 32x32x8 Voxels](../audio-visual-speech-recognition-is-worth-32x32x8-voxels/) (2021). Tubelet-transformer lip-reading front end with no prior match (decoding, Appendix), but standard: 5.3x baseline parameters, no spread; video-only gain on two test sets, AV gain absent.
- [Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries](../lip-reading-with-hierarchical-pyramidal-convolution-and-self-attention/) (2021). New LRW best over prior work in 2020 (86.83% vs 85.3%), already behind concurrent systems; the multi-scale front end carries the gain, while the attention pooling repeats earlier frame weighting.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

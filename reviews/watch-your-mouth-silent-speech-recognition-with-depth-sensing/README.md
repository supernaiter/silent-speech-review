# Watch Your Mouth: Silent Speech Recognition with Depth Sensing

Wang, Su, Rekimoto, Zhang. CHI 2024, pp. 1-15. [doi:10.1145/3613904.3642092](https://doi.org/10.1145/3613904.3642092)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Own 40-word GRID-style corpus, 10 participants | Small own corpus |  | ● Standard (Speaking mode not stated.) |
| M02 Teacher signal | Character transcripts | Text labels |  | ● Standard (No frame alignment.) |
| M03 Train / calibrate | CTC from scratch | CTC or HMM training |  | ● Standard (Same recipe for both arms.) |
| M04 Use-time act | Not stated ("speak naturally") | Stated speaking mode |  | ✕ Not reported (Silent or voiced unknown.) |
| M05 Sensing | TrueDepth depth only, three placements | Depth beside colour or audio | 8 of 9 | ▲ Ahead (Depth alone first works at sentence scale.) |
| M06 Decoding | Point-cloud sequence network | Hand-crafted depth features | 6 of 9 | ▲ Ahead (Ahead for depth-sensor point clouds; no depth-image arm.) |
| M07 Runtime aids | Greedy CTC, spelling correction | No language model |  | ● Standard (Rates after correction.) |
| M08 Output | Characters; 30 commands | Text |  | ● Standard (Commands by string matching.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Prompted text | Prompted text |  | ● Standard (–) |
| M12 Evaluation | 5-fold within and cross-user | Held-out speakers |  | ✕ Not reported (Epoch choice not stated.) |
| M13 Hardware & limits | iPhone 12 mini; 20M parameters | Desktop sensor |  | ● Standard (Power extrapolated.) |

</details>

## Verdict

On word-sequence recognition from depth alone the paper set a new best: 8.06% word error rate (WER) within-user and 29.14% across users on its own 40-word, GRID-style corpus [[1]](#ref-1)<!--calc-->, against 20.72% word accuracy (about 79% WER) for the only earlier depth-only sequence result, a Kinect depth stream on connected digits [[2]](#ref-2)<!--calc-->; no later study reports a depth-only sentence result (Appendix). The sensor setup (M05) is ahead because depth alone first works at this scale, repeated over ten participants and five folds, and the point-cloud model (M06) is ahead by design for point clouds measured by a depth sensor. The priority claim is wrong as worded: depth-only recognition [[2]](#ref-2), depth-only silent recognition [[3]](#ref-3) and depth point clouds with PointNet [[4]](#ref-4) came first, and none of the 9 earlier depth-input systems is cited (Appendix). The RGB comparison changes sensor and model at once against an untuned baseline, so the 4.96-point WER lead does not isolate depth, and Section 5.3.1 does not state whether the speech was silent.

## Against the field, component by component

### M05 Sensors: depth as the only input

**Usual approach:** 8 of the 9 earlier depth-input recognisers use depth as an extra stream beside colour, grey-level or audio (Appendix), e.g. Kinect depth in multi-stream HMMs [[2]](#ref-2), [[5]](#ref-5) or Azure Kinect depth added to RGB and audio [[6]](#ref-6); the paper uses the TrueDepth stream alone.

**State of the art:** This paper's 8.06% within-user WER (2024) is the best depth-only word-sequence result in the population (Appendix), far ahead of 20.72% word accuracy on digits [[2]](#ref-2); closed-set depth-only results are 92.0% on seven consonant classes from one speaker [[4]](#ref-4) and, [concurrent], 92.34% on 80 isolated words [[7]](#ref-7).

Earlier depth-only results were weak: 70.6% word error on ten silently spoken digits [[3]](#ref-3), and in audio-visual recognition adding depth to RGB moved Mandarin character error only from 8.96% to 8.78% [[6]](#ref-6). Sub-10% sentence WER across ten participants is the first time depth alone works at this scale among the systems in the Appendix, so ahead. Limits: 40 words in fixed order (Table 1)<!--calc-->, one camera (conceded, Sec. 8), and folds that mix placements (Sec. 6.2.1). The held-out handheld placement (Sec. 7.2; 7.25% WER within-user, 28.00% cross-user) supports transfer, but it is one participant, 50 sentences and no RGB arm.

### M06 Processing: point-cloud sequence network

**Usual approach:** 6 of the 9 earlier systems use hand-crafted depth or 3D lip features with HMMs or classical classifiers, 2 learn features from depth frames as images [[5]](#ref-5), [[6]](#ref-6), and 1 classifies single-frame point clouds with PointNet [[4]](#ref-4) (Appendix); the paper models point-cloud sequences with TNet alignment, then the point 4D convolution and transformer of Fan et al. (Sec. 4.3.3), BiGRU and CTC.

**State of the art:** No step-level result is comparable. The closest earlier sequence model uses point clouds of 478 landmarks detected on RGB video, reaching 62.7% on LRW words in 2023 [[8]](#ref-8); a [later] study applies the same point-cloud video network to depth recordings of Japanese lip shapes in 2024 [[9]](#ref-9).

Ahead by design only for point clouds measured by a depth sensor; sequence modelling of facial point clouds came first from landmarks [[8]](#ref-8). Sections 6 and 7 never measure the advantage over depth frames as images. The ablation (Table 3; 90.49% WER without TNet, 24.43% without point convolution) uses 2 of 5 folds (Sec. 7.1) against a full-model row from all five, and has no depth-image arm.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Own 40-word GRID-style corpus, 10 participants | Small own corpus | – | standard |
| M02 Training-only supervision | Character transcripts | Text labels | – | standard |
| M03 Training and adaptation | CTC from scratch | CTC or HMM training | – | standard |
| M04 Use-time action | Not stated ("speak naturally") | Stated speaking mode | – | not reported |
| M05 Sensors | TrueDepth depth only, three placements | Depth beside colour or audio (8) | 8.06% WER, depth-only word sequences [[1]](#ref-1) | ahead |
| M06 Processing and decoding | Point-cloud sequence network | Hand-crafted depth features (6) | – | ahead |
| M07 Lexicon and LM | Greedy CTC, spelling correction | No language model | – | standard |
| M08 Output | Characters; 30 commands | Text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted text | Prompted text | – | standard |
| M12 Evaluation | 5-fold within and cross-user | Held-out speakers | – | not reported |
| M13 Device and cost | iPhone 12 mini; 20M parameters | Desktop sensor | – | standard |

## Where the claims outrun the evidence

- **Priority.** Section 9 claims the first "silent speech recognition approach using depth as the sole source of information"; [[3]](#ref-3), [[2]](#ref-2) and [[4]](#ref-4) came first, and Section 2.2 names an RGB system as the closest prior.
- **Silent speech.** The speaking mode is not stated; participants were "allowed to speak naturally" at 2.2 words/s (Sec. 5.3.1).
- **Depth over RGB.** The baseline is the LRS3 Conformer of [[10]](#ref-10) without its attention loss (Sec. 6.2), with no statement of LRS3 initialisation. The authors concede it "might not constitute a fair comparison" (Sec. 7.4), and the trimmed 20M version is worse (36.62% WER, Table 4), so neither RGB arm was tuned for small data.
- **Reported epoch.** Not stated in Sec. 6.2.1. The released script evaluates the test file each epoch and keeps separate minima for raw and corrected CER and WER (lines 172 and 186), runs 300 epochs by default against 250 in the paper, and adds the corpus word "upcoming" to the spelling dictionary (line 27). The 8.06% headline may thus be a test-set minimum, and VideoVSR's selection is unknown, so the 4.96-point lead is not secured.
- **Light and skin tone.** Argued (Sec. 1) and shown only in demonstrations (Fig. 8), with no measurement. Rates follow spelling correction (Sec. 6.1); the raw within-user error types sum to about 11.6%<!--calc--> in Section 6.2.3.

## What the field needs next

- M04, M05: mouthed and voiced speech in one session, controlled light against RGB, held-out placements for all participants with the RGB baseline.
- M06: depth frames as images and an RGB-D model on the same folds.
- M12: validation-based epoch choice, uncorrected rates, per-participant tests.

## Questions for the authors

1. Were the utterances mouthed, whispered or voiced?
2. Did VideoVSR start from LRS3 weights?
3. Are the reported rates minima over epochs on the test folds, and from one epoch for CER and WER?
4. What are the cross-user and VideoVSR WERs before spelling correction?

## Appendix: literature search

**Population (both topics).** Automatic recognisers of speech content (phonemes or visemes, isolated words, digit strings, phrases or sentences) whose input includes per-frame depth or 3D facial surface data from an active depth sensor or stereo reconstruction, first public before 2023-11: 266 candidates (keyword matches in 43 unique studies, main text, plus 216 further entries naming depth sensing in the main text), each given an include or exclude decision<!--calc-->; 9 unique prior systems included (13 entries counting versions). Excluded: corpora whose recognisers do not take depth, depth cameras used only for landmark or skeleton tracking, speaker or emotion recognition, clinical kinematics, synthesis, perception and neural studies, surveys. First public within six months of 2024-05 is concurrent: 2 systems (one cited here, [[7]](#ref-7)); 1 later system. The target's reference list (its Sec. 2.2) contains no depth-input speech recogniser. The population covers the searched collection; three further earlier fused RGB-D or Kinect 3D-lip systems lie outside it [[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13) and would raise the fused count to 11 of 12 without changing a verdict<!--calc-->.

**M05 / depth-sensing-speech-recognition.** Inclusion rule: the 9 prior systems, classified by how depth enters the recogniser. Counts: slot-filled 7,329 unique studies; keyword matches 43 unique studies (main text). Usual design (confirmed): depth fused with colour, grey-level or audio streams, 8 of 9; depth as the sole input, 1 of 9 (seven consonant classes, one speaker); depth as the sole input for sentences, 0 of 9; depth stream also reported alone, 2; silent articulation, 1. Read: [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5), [[14]](#ref-14), [[4]](#ref-4), [[6]](#ref-6). Known-item recall 1.0 (7 known items).

**M06 / depth-speech-representation.** Inclusion rule: the same 9 prior systems, classified by representation and model. Counts: slot-filled 7,345 unique studies; keyword matches 43 unique studies (main text). Usual design (confirmed): hand-crafted depth or 3D lip features with a statistical recogniser, 6 of 9; learned features from depth images, 2; per-frame point-set network, 1; spatio-temporal point-cloud sequence network on depth-sensor data, 0. Boundary: sequence models on landmark point clouds from RGB video are excluded from the population; the closest is [[8]](#ref-8). Read: as for M05, plus [[8]](#ref-8). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, X., Su, Z., Rekimoto, J., Zhang, Y. “Watch Your Mouth: Silent Speech Recognition with Depth Sensing.” *Proceedings of the CHI Conference on Human Factors in Computing Systems (CHI 2024)*, 2024, 1-15. doi:[10.1145/3613904.3642092](https://doi.org/10.1145/3613904.3642092). [wiki: doi-10.1145-3613904.3642092](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3613904.3642092/article.md)
2. <a id="ref-2"></a>Galatas, G., Potamianos, G., Makedon, F. “Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect.” *Proceedings of the 20th European Signal Processing Conference (EUSIPCO 2012)*, 2012, 2714-2717. doi:[10.5281/zenodo.43183](https://doi.org/10.5281/zenodo.43183). [wiki: doi-10.5281-zenodo.43183](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5281-zenodo.43183/article.md)
3. <a id="ref-3"></a>Freitas, J., Ferreira, A., Figueiredo, M., Teixeira, A., Dias, M. S. “Enhancing Multimodal Silent Speech Interfaces with Feature Selection.” *Interspeech 2014*, 2014. doi:[10.21437/Interspeech.2014-297](https://doi.org/10.21437/Interspeech.2014-297). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/enhancing-multimodal-silent-speech-interfaces-with-feature-selection) [wiki: isca-freitas14-featselect](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-freitas14-featselect/article.md) [wiki: isca-freitas14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-freitas14_interspeech/article.md)
4. <a id="ref-4"></a>Hsieh, H., Zheng, W., Chen, K., Lai, Y. “Consonant Classification in Mandarin Based on the Depth Image Feature: A Pilot Study.” *Interspeech 2019*, 2019, 2300-2304. doi:[10.21437/Interspeech.2019-1893](https://doi.org/10.21437/Interspeech.2019-1893). [wiki: isca-hsieh19_depthcons](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hsieh19_depthcons/article.md)
5. <a id="ref-5"></a>Tamura, S., Miyazaki, K., Hayamizu, S. “Lipreading using deep bottleneck features for optical and depth images.” *Auditory-Visual Speech Processing (AVSP 2017)*, 2017. <https://www.isca-archive.org/avsp_2017/tamura17_avsp.html> [wiki: isca-tamura17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tamura17_avsp/article.md)
6. <a id="ref-6"></a>Wang, J., Huo, Y., Liu, L., Xu, T., Li, Q., Li, S. “MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information.” *Interspeech 2023*, 2023, 2113-2117. doi:[10.21437/Interspeech.2023-823](https://doi.org/10.21437/Interspeech.2023-823). arXiv:[2306.02263](https://arxiv.org/abs/2306.02263). [wiki: isca-wang23o_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang23o_interspeech/article.md) [wiki: isca-wang23o-mavd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang23o-mavd/article.md) [wiki: arxiv-2306.02263](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.02263/article.md)
7. <a id="ref-7"></a>Lee, K. “Improving the Performance of Automatic Lip-Reading Using Image Conversion Techniques.” *Electronics*, 2024, 13(6), 1032. doi:[10.3390/electronics13061032](https://doi.org/10.3390/electronics13061032). [concurrent] [wiki: mdpi-e13061032_lipconv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-e13061032_lipconv/article.md) [wiki: doi-10.3390-electronics13061032](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-electronics13061032/article.md)
8. <a id="ref-8"></a>Pouthier, B., Pilati, L., Valenti, G., Bouveyron, C., Precioso, F. “Another Point of View on Visual Speech Recognition.” *Interspeech 2023*, 2023, 4089-4093. doi:[10.21437/Interspeech.2023-969](https://doi.org/10.21437/Interspeech.2023-969). [wiki: interspeech-2023-969-pov](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/interspeech-2023-969-pov/article.md) [wiki: isca-pouthier23-povvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-pouthier23-povvsr/article.md) [wiki: isca-pouthier23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-pouthier23_interspeech/article.md)
9. <a id="ref-9"></a>Shimizu, S., Sato, R., Nakamura, K., Taguchi, A., Bao, Y. “Identification of Lip Shape during Japanese Pronunciation Using Deep Learning in Point Cloud Video.” *The International Archives of the Photogrammetry, Remote Sensing and Spatial Information Sciences*, 2024, XLVIII-2/W8-2024, 419-424. doi:[10.5194/isprs-archives-XLVIII-2-W8-2024-419-2024](https://doi.org/10.5194/isprs-archives-XLVIII-2-W8-2024-419-2024). [later]
10. <a id="ref-10"></a>Ma, P., Petridis, S., Pantic, M. “End-To-End Audio-Visual Speech Recognition with Conformers.” *ICASSP 2021*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
11. <a id="ref-11"></a>Rekik, A., Ben-Hamadou, A., Mahdi, W. “A New Visual Speech Recognition Approach for RGB-D Cameras.” *Image Analysis and Recognition (ICIAR 2014), Lecture Notes in Computer Science*, 2014, 21-28. doi:[10.1007/978-3-319-11755-3_3](https://doi.org/10.1007/978-3-319-11755-3_3).
12. <a id="ref-12"></a>Rekik, A., Ben-Hamadou, A., Mahdi, W. “An adaptive approach for lip-reading using image and depth data.” *Multimedia Tools and Applications*, 2016, 75(14), 8609-8636. doi:[10.1007/s11042-015-2774-3](https://doi.org/10.1007/s11042-015-2774-3).
13. <a id="ref-13"></a>Wang, J., Zhang, J., Honda, K., Wei, J., Dang, J. “Audio-visual speech recognition integrating 3D lip information obtained from the Kinect.” *Multimedia Systems*, 2016, 22, 315-323. doi:[10.1007/s00530-015-0499-9](https://doi.org/10.1007/s00530-015-0499-9).
14. <a id="ref-14"></a>Sui, C., Togneri, R., Bennamoun, M. “A Cascade Gray-Stereo Visual Feature Extraction Method for Visual and Audio-Visual Speech Recognition.” *Speech Communication*, 2017, 90, 26-38. doi:[10.1016/j.specom.2017.01.005](https://doi.org/10.1016/j.specom.2017.01.005). [wiki: doi-10.1016-j.specom.2017.01.005](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2017.01.005/article.md)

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
- [`components/M05/depth-sensing-speech-recognition.csv`](../../components/M05/depth-sensing-speech-recognition.csv): M05 topic "depth-sensing-speech-recognition", every candidate paper with its decision (7329 slot-filled, 43 pattern match, usual design in 8, 7 read in full)
- [`components/M06/depth-speech-representation.csv`](../../components/M06/depth-speech-representation.csv): M06 topic "depth-speech-representation", every candidate paper with its decision (7345 slot-filled, 43 pattern match, usual design in 6, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

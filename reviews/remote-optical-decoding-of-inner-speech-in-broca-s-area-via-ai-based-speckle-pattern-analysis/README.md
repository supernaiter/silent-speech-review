# Remote optical decoding of inner speech in Broca's area via AI-based speckle pattern analysis

Natalya Segal, Moshe Bar, Daniel Rubinstein, Sergey Agdarov, Yafim Beiderman, Yevgeny Beiderman, Zeev Zalevsky. Journal of Physics: Photonics 8, 035025, 2026. [doi:10.1088/2515-7647/ae869f](https://doi.org/10.1088/2515-7647/ae869f)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent repetition of one answer per 20 s recording | Cued covert trials |  | ● Standard (One word per recording.) |
| M02 Teacher signal | Class labels; unlabelled pretraining | Class labels |  | ● Standard (No training-only signal.) |
| M03 Train / calibrate | Pretraining on nine others; per-participant calibration | Per-participant training |  | ● Standard (Calibration size stated two ways.) |
| M04 Use-time act | Inner speech of yes or no | Covert yes or no answers |  | ● Standard (–) |
| M05 Sensing | 532 nm laser speckle, camera about 20 cm away | Contact sensors (mostly EEG) | 76 of 118 | ▲ Ahead (Group sensing, new task; source unshown.) |
| M06 Decoding | Self-supervised video encoder, boosted trees | Hand-crafted features, shallow classifier | 3 of 3 | ● Standard (No supervised baseline on the same split.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed binary choice.) |
| M08 Output | Binary yes or no label | Class label |  | ● Standard (–) |
| M09 Confirmation | Offline | Offline or online |  | – Not applicable (No user loop.) |
| M10 Correction | Offline | Offline or online |  | – Not applicable (No user loop.) |
| M11 Eval reference | Instructed word of each recording | Cue identity |  | ● Standard (Compliance not checked.) |
| M12 Evaluation | One answer per recording; same-session test; forehead control | Interleaved answers; later-session test | 3 of 3 | ▼ Behind (Forehead AUC 0.00-0.10 in 6 of 10.) |
| M13 Hardware & limits | Laboratory, head support, eye protection | Laboratory |  | ● Standard (Lighting and head movement untested.) |

</details>

## Verdict

This is the first inner-speech decoder that senses at a distance from the head (Appendix), and its 95.7% on 40 ms inputs (98.18% after 1 s) for silent "yes" against "no" [[1]](#ref-1) sits well above earlier yes/no decoders, about 76% from fNIRS [[2]](#ref-2), [[3]](#ref-3) and 69.3% online from EEG [[4]](#ref-4), both reported in [[5]](#ref-5); no later work outside the same group has repeated it (Appendix). The figures are not like-for-like: the earlier EEG studies interleave answers; here each 20 s recording holds one answer. Applying the group's speckle sensing to inner speech (M05) is ahead as a first demonstration; the self-supervised encoder (M06) is standard, its effect unmeasured (Tables 2 and 4). The evaluation (M12) is behind and undoes the paper's reading of its main control: the forehead scores rank yes- and no-recordings in reverse order in 6 of 10 participants (area under the curve 0.00 to 0.10, Table 1), which the paper calls near chance<!--calc-->. The paper shows that yes- and no-recordings differ, not that the difference is inner speech in Broca's area.

## Against the field, component by component

### M05 Sensors: remote laser speckle over the language cortex

**Usual approach:** contact sensors on scalp or skin (mostly EEG) in 76 of 118 earlier inner-speech decoders, implanted electrodes in 24, fMRI or MEG in 18 (Appendix). The paper uses a 532 nm laser spot and a defocused camera about 20 cm from the head at 1000 fps.

**State of the art:** for yes/no, about 76% from fNIRS (2014, 2016) [[2]](#ref-2), [[3]](#ref-3); the group's [concurrent] and [later] speckle work decodes shapes and heard speech [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8).

None of the 118 earlier inner-speech decoders senses at a distance (Appendix). The sensing arrangement itself is the group's own: earlier speckle recordings over the cortex detected sensory stimulation with concurrent EEG [[9]](#ref-9) (§ 4.2) and separated comprehensible from incomprehensible heard speech [[10]](#ref-10) (§ 1). What is new is inner speech as the decoded content, so M05 is ahead as a first demonstration. Its source is not shown: a blood-flow route is proposed (§ 3), but no brain signal is recorded alongside.

### M06 Decoder: self-supervised video encoder and boosted trees

**Usual approach:** hand-crafted channel features with a shallow per-participant classifier (regularised neural network, support vector machine or regularised LDA) in 3 of 3 earlier yes/no studies with available text, all from one group [[5]](#ref-5), [[11]](#ref-11). The paper pretrains a masked video autoencoder on nine others and fits boosted trees.

**State of the art:** 69.3% online EEG (2017) [[4]](#ref-4); no earlier yes/no decoder uses a pretrained representation (Appendix).

No supervised model is trained on the same split (Tables 2 and 4), so the encoder's share of 95.7% is unmeasured. A 50-epoch rerun is reported for subject 10 alone after its test result (69.81% to 88.13%, § 2.1); the headline keeps the 30-epoch value (69.80%, Table 2). M06 is standard.

### M12 Evaluation: one answer per recording, and the forehead control

**Usual approach:** 3 of 3 earlier yes/no studies with available text interleave the answers in pseudorandom order, two testing in later sessions [[5]](#ref-5), [[11]](#ref-11); a retracted 2017 fNIRS study [[12]](#ref-12) is not counted (Appendix). Here each 20 s recording repeats one answer (§ 4.3), and the order of yes- and no-recordings is not reported.

**State of the art:** 69.3% online, interleaved, later session (2017) [[4]](#ref-4).

One class per block is a known confound: for five imagined words Alsaleh obtained 71.65% within one block per word against 62.94% with two blocks mixed, attributing it to temporal correlation [[13]](#ref-13). The paper's morning-to-midday test after repositioning (§ 3, Table 1) and one-month retest (Abstract) also use one answer per recording. Table 1 gives forehead values of 0.00 for subjects 6, 7 and 10, 0.08 to 0.10 for subjects 1, 2 and 9 and 1.00 for subject 3, from 1 to 5 recordings per class<!--calc-->; the authors call the forehead near chance for 8 of 10 subjects (AUC < 0.54, § 2.4). A value near 0 means whole yes- and no-recordings sit at reversed levels: a recording-level difference outside Broca's area<!--calc-->. The 40 ms argument (§ 3) fits a recording-level difference better than a blood-flow response<!--calc-->. M12 is behind three earlier studies by one group (best comparable work [[4]](#ref-4)), and this undoes the cortical-origin conclusion.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent repetition of one answer per 20 s recording | Cued covert trials | – | standard |
| M02 Training-only supervision | Class labels; unlabelled pretraining | Class labels | – | standard |
| M03 Training and adaptation | Pretraining on nine others; per-participant calibration | Per-participant training | – | standard |
| M04 Use-time action | Inner speech of yes or no | Covert yes or no answers | – | standard |
| M05 Sensors | 532 nm laser speckle, camera about 20 cm away | Contact sensors (mostly EEG) (76) | [[4]](#ref-4) (2017): 69.3%, yes vs no, EEG, online | ahead |
| M06 Processing and decoding | Self-supervised video encoder, boosted trees | Hand-crafted features, shallow classifier (3) | [[4]](#ref-4) (2017): 69.3%, yes vs no, EEG, online | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Binary yes or no label | Class label | – | standard |
| M09 Confirmation | Offline | Offline or online | – | not applicable |
| M10 Correction | Offline | Offline or online | – | not applicable |
| M11 Reference construction | Instructed word of each recording | Cue identity | – | standard |
| M12 Evaluation | One answer per recording; same-session test; forehead control | Interleaved answers; later-session test (3) | [[4]](#ref-4) (2017): 69.3%, yes vs no, EEG, online, interleaved | behind |
| M13 Device and cost | Laboratory, head support, eye protection | Laboratory | – | standard |

## Where the claims outrun the evidence

- The abstract's cortical-origin claim rests on forehead recordings ranked in reverse (Table 1); with self-reported tongue movement the forehead matched Broca's area (0.990, 95.50%, § 2.4).
- Calibration is 1 min per class in § 2.1 and § 4.4 but 1 min in total in § 4.5; 8 500 test chunks per subject from 5 000 per class (§ 4.3) fits 1 500 removed in total<!--calc-->.
- Table 2's "Mean s1-10" row (94.80%, 97.54%) is the mean over all 11 splits, while § 2.1 gives 95.68% and 98.18% for subjects 1-10<!--calc-->.
- No earlier yes/no decoder is compared or cited (§ 1, References).

## What the field needs next

- M12: yes and no cued in random order within each recording, tested on another day.
- M05: sign-free controls at rest and off-language sites, with concurrent EEG.
- M06: a supervised model on the same calibration split.

## Questions for the authors

- In what order were yes- and no-recordings made in each session?
- What accuracy does a reversed decision rule give on the forehead data?
- Is calibration 1 min per class or in total?

## Appendix: literature search

- **M05 / inner-speech-decoder-sensor-type.** Inclusion rule: decoders or decoding analyses of inner, imagined or covert speech from any sensor, first public in 2024 or earlier (prior); 2025 entries counted separately (month unresolved against the ±6-month window); versions once; retracted articles, reviews, theory papers, behavioural studies, decoders of overt or silent articulation (including remote speckle sensing of speech vibrations [[14]](#ref-14) and contactless lip reading) and studies without a decoding result excluded; MEG decoding of the pre-onset period of spoken answers counts as intended, not inner, speech; the target excluded. Collection counts: 7,329 studies with the slot filled; 369 unique studies from the record keyword pattern, 16 further entries from a main-text keyword search for laser or secondary speckle, 2 known items added; every candidate decided. Prior population: 118 unique studies; sensor labels: contact sensors on scalp or skin 76, implanted electrodes 24, fMRI or MEG 18, remote sensing 0. 2025, month unresolved: 59 unique studies (73 entries), remote sensing 0, so the count holds on either side of 2025-07-30. 2026: 80 studies, remote sensing 0 outside the same group. The 16 speckle keyword matches were read at the matching passage; none is an inner-speech decoder except the target versions, and two are same-group heard-speech decoders [[7]](#ref-7), [[8]](#ref-8). Same-group remote speckle work outside the collection: [[9]](#ref-9), [[10]](#ref-10) (prior), [[6]](#ref-6) ([concurrent]). Known-item recall 0.33 (1 of 3; one fNIRS decoder added and merged with its thesis chapter, one added and excluded as retracted). Read: [[5]](#ref-5), [[11]](#ref-11).
- **M06 / inner-speech-yes-no-decoder-features.** Inclusion rule: the M12 population. Design counts (confirmed, 3 studies with available text): hand-crafted features with a shallow classifier 3 of 3; representation pretrained without labels on other participants 0 of 3. Known-item recall 1.0 (3 seeds).
- **M12 / inner-speech-yes-no-class-order-and-control-site.** Inclusion rule: decoders whose classes are the answers yes and no (thought, covertly rehearsed or repeated), any sensor, first public before 2025-07 (prior); versions once (a thesis chapter counts with its article); retracted articles, studies that only mention an earlier yes/no study, reviews, motor or spatial imagery used as a yes/no code, and datasets without a decoder excluded. Collection counts: 6,960 studies with the slot filled; 7 unique studies from the record keyword pattern and 19 further entries from a main-text keyword search, each decided. Prior population: 5 studies; 3 with available text, all one group (offline EEG, online EEG, online fNIRS and hybrid; thesis chapters 3 to 6 [[5]](#ref-5), the fNIRS chapter also [[11]](#ref-11)); 2 unclassified [[2]](#ref-2), [[3]](#ref-3); excluded as retracted [[12]](#ref-12). Design counts (confirmed): classes interleaved within each run 3 of 3; one class per recording 0 of 3; test on later sessions 2 of 3; EMG and motor-region removal 1 of 3. Deciding prior outside the population: Alsaleh 2019 on block order [[13]](#ref-13). Known-item recall 1.0 (3 seeds). Read: [[5]](#ref-5), [[11]](#ref-11), [[13]](#ref-13).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Segal, N., Bar, M., Rubinstein, D., Agdarov, S., Beiderman, Y., Beiderman, Y., et al. “Remote optical decoding of inner speech in Broca's area via AI-based speckle pattern analysis.” *Journal of Physics: Photonics*, 2026, 8, 035025. doi:[10.1088/2515-7647/ae869f](https://doi.org/10.1088/2515-7647/ae869f). Target; Research Square preprint doi:10.21203/rs.3.rs-8703722/v1 posted 2026-01-30; received 2026-02-13, published 2026-07-27 [wiki: doi-10.1088-2515-7647.ae869f](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-2515-7647.ae869f/article.md) [wiki: preprint-rs-8703722](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/preprint-rs-8703722/article.md) [wiki: doi-10.21203-rs.3.rs-8703722-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-8703722-v1/article.md)
2. <a id="ref-2"></a>Gallegos-Ayala, G., Furdea, A., Takano, K., Ruf, C. A., Flor, H., Birbaumer, N. “Brain communication in a completely locked-in patient using bedside near-infrared spectroscopy.” *Neurology*, 2014, 82, 1930–1932. doi:[10.1212/WNL.0000000000000449](https://doi.org/10.1212/WNL.0000000000000449).
3. <a id="ref-3"></a>Hwang, H., Choi, H., Kim, J., Chang, W., Kim, D., Kim, K., et al. “Toward more intuitive brain-computer interfacing: classification of binary covert intentions using functional near-infrared spectroscopy.” *Journal of Biomedical Optics*, 2016, 21(9), 091303. doi:[10.1117/1.JBO.21.9.091303](https://doi.org/10.1117/1.JBO.21.9.091303).
4. <a id="ref-4"></a>Rezazadeh Sereshkeh, A., Trott, R., Bricout, A., Chau, T. “Online EEG Classification of Covert Speech for Brain-Computer Interfacing.” *International Journal of Neural Systems*, 2017, 27(8), 1750033. doi:[10.1142/S0129065717500332](https://doi.org/10.1142/S0129065717500332). Reproduced as Chapter 4 of the 2018 thesis
5. <a id="ref-5"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Chapters 3-6 reproduce the 2017 IEEE/ACM TASLP, 2017 Int. J. Neural Syst., 2019 J. Neural Eng. and 2019 Brain-Computer Interfaces articles [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
6. <a id="ref-6"></a>Kalyuzhner, Z., Agdarov, S., Beiderman, Y., Beiderman, Y., Zalevsky, Z. “Visual cortex speckle imaging for shape recognition.” *Scientific Reports*, 2025, 15, 42690. doi:[10.1038/s41598-025-26723-5](https://doi.org/10.1038/s41598-025-26723-5). Same group; cited by the target as [36] [concurrent]
7. <a id="ref-7"></a>Segal, N., Bar, M., Rubinstein, D., Krapovnytskyi, Y., Agdarov, S., Beiderman, Y., et al. “Contactless optical decoding of cortical language responses via region-transferable speckle dynamics.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-9141990/v1](https://doi.org/10.21203/rs.3.rs-9141990/v1). [concurrent] [wiki: doi-10.21203-rs.3.rs-9141990-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9141990-v1/article.md)
8. <a id="ref-8"></a>Segal, N., Rubinstein, D., Bar, M., Krapovnytskyi, Y., Agdarov, S., Beiderman, Y., et al. “Non-contact optical decoding of multiple cortical language and auditory response states in Wernicke's area.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-10789510/v1](https://doi.org/10.21203/rs.3.rs-10789510/v1). [later] [wiki: doi-10.21203-rs.3.rs-10789510-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-10789510-v1/article.md)
9. <a id="ref-9"></a>Kalyuzhner, Z., Agdarov, S., Orr, I., Beiderman, Y., Bennett, A., Zalevsky, Z. “Remote photonic detection of human senses using secondary speckle patterns.” *Scientific Reports*, 2022, 12, 519. doi:[10.1038/s41598-021-04558-0](https://doi.org/10.1038/s41598-021-04558-0). Prior, same group; Research Square preprint 2021-08; cited by the target as [20]
10. <a id="ref-10"></a>Segal, N., Kalyuzhner, Z., Agdarov, S., Beiderman, Y., Beiderman, Y., Zalevsky, Z. “AI-powered remote monitoring of brain responses to clear and incomprehensible speech via speckle pattern analysis.” *Journal of Biomedical Optics*, 2025, 30(6), 067001. doi:[10.1117/1.JBO.30.6.067001](https://doi.org/10.1117/1.JBO.30.6.067001). Prior, same group; cited by the target as [21]
11. <a id="ref-11"></a>Rezazadeh Sereshkeh, A., Yousefi, R., Wong, A. T., Chau, T. “Online classification of imagined speech using functional near-infrared spectroscopy signals.” *Journal of Neural Engineering*, 2019, 16, 016005. doi:[10.1088/1741-2552/aae4b9](https://doi.org/10.1088/1741-2552/aae4b9). arXiv:[1809.00395](https://arxiv.org/abs/1809.00395). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/online-classification-of-imagined-speech-using-functional-near-infrared-spectroscopy-signals) [wiki: arxiv-1809.00395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.00395/article.md)
12. <a id="ref-12"></a>Chaudhary, U., Xia, B., Silvoni, S., Cohen, L. G., Birbaumer, N. “Brain-Computer Interface-Based Communication in the Completely Locked-In State.” *PLoS Biology*, 2017, 15(1), e1002593. doi:[10.1371/journal.pbio.1002593](https://doi.org/10.1371/journal.pbio.1002593). Retracted 2019 (PLOS Biology 17(12): e3000607, doi:10.1371/journal.pbio.3000607) [wiki: pmc-5283652-clisfnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5283652-clisfnirs/article.md)
13. <a id="ref-13"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *PhD thesis, University of Sheffield*, 2019. <https://etheses.whiterose.ac.uk/24588/> [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)
14. <a id="ref-14"></a>Zalevsky, Z., Beiderman, Y., Margalit, I., Gingold, S., Teicher, M., Mico, V., et al. “Simultaneous remote extraction of multiple speech sources and heart beats from secondary speckles pattern.” *Optics Express*, 2009, 17(24), 21566–21580. doi:[10.1364/OE.17.021566](https://doi.org/10.1364/OE.17.021566).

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
- [`components/M05/inner-speech-decoder-sensor-type.csv`](../../components/M05/inner-speech-decoder-sensor-type.csv): M05 topic "inner-speech-decoder-sensor-type", every candidate paper with its decision (7329 slot-filled, 369 pattern match, usual design in 76, 2 read in full)
- [`components/M06/inner-speech-yes-no-decoder-features.csv`](../../components/M06/inner-speech-yes-no-decoder-features.csv): M06 topic "inner-speech-yes-no-decoder-features", every candidate paper with its decision (6960 slot-filled, 7 pattern match, usual design in 3, 2 read in full)
- [`components/M12/inner-speech-yes-no-class-order-and-control-site.csv`](../../components/M12/inner-speech-yes-no-class-order-and-control-site.csv): M12 topic "inner-speech-yes-no-class-order-and-control-site", every candidate paper with its decision (6960 slot-filled, 7 pattern match, usual design in 3, 3 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

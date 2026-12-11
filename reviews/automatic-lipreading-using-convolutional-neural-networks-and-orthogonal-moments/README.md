# Automatic lipreading using convolutional neural networks and orthogonal moments

Y. Ait Khayi, O. El Ogri, J. El-Mekkaoui, M. Benslimane, A. Hjouji. Mathematical Modeling and Computing 12(1), 90-100, 2025. [doi:10.23939/mmc2025.01.090](https://doi.org/10.23939/mmc2025.01.090)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | AVLetters2 voiced letters | Corpus recordings [@cox2008challenge] |  | ● Standard (Corpus used as released.) |
| M02 Teacher signal | Letter labels only | Utterance class labels |  | ● Standard (No auxiliary targets.) |
| M03 Train / calibrate | From scratch; settings not stated | From-scratch supervised training |  | ✕ Not reported (Absent from Secs. 4-5.) |
| M04 Use-time act | Voiced letters, video only at test | Video of voiced speech |  | ● Standard (Audio unused.) |
| M05 Sensing | RGB video; crop not stated | Mouth-region video crops |  | ● Standard (Colour used.) |
| M06 Decoding | GWO-tuned quaternion Meixner moments, then a four-layer CNN | Prior AVLetters2 recognizers (11): hand-engineered features with HMM, kernel or forest classifier | 8 of 11 | ● Standard (Variant of [@mesbah2019lip]; no ablation.) |
| M07 Runtime aids | None; closed 26-letter set | Segmented isolated utterances |  | ● Standard (No language model needed.) |
| M08 Output | 26-way letter class | Letter class |  | ● Standard (Output layer of 26 classes.) |
| M09 Confirmation | Offline | Offline classification |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline classification |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus letter labels | Corpus labels |  | ● Standard (As released.) |
| M12 Evaluation | No split stated; AVLetters baselines | Prior AVLetters2 recognizers (11): test split stated | 10 of 11 | ▼ Behind (Undoes the main conclusion.) |
| M13 Hardware & limits | Lower cost claimed, no figure | Not reported |  | ✕ Not reported (Abstract; Sec. 6.) |

</details>

## Verdict

The headline 98.65% letter accuracy on AVLetters2 [[1]](#ref-1) shares no measure with earlier work because no train/test split is stated: the best earlier results are 91.8% with seen speakers [[2]](#ref-2) and, with held-out speakers, 36.8% (mean of ten runs) from video-only training [[3]](#ref-3) or 75.87% on one speaker after audio-visual training [[4]](#ref-4); the one [later] held-out result, 14.3% [[5]](#ref-5), moved no mark. The changed component, quaternion Meixner moments with GWO-tuned parameters before a small CNN, is standard: it swaps the Hahn moments of HCNN [[6]](#ref-6) for colour Meixner moments, and no experiment isolates what the swap adds. The comparison carrying the conclusion does not hold: all four baseline rows of the AVLetters2 table are the AVLetters values HCNN lists for that other corpus [[6]](#ref-6). Evaluation is behind: 10 of 11 earlier AVLetters2 recognizers state how test data are separated, the eleventh is known only from a later comparison table (Appendix), and the 39-point margin over HCNN is not evidence that the method is better<!--calc-->.

## Against the field, component by component

### M06 Front end: GWO-tuned quaternion Meixner moments before a CNN

**Usual approach:** of 11 earlier AVLetters2 recognizers, 8 use hand-engineered features with an HMM, kernel or random-forest classifier and 3 learn their features; none uses orthogonal moments or a convolutional network (Appendix) [[7]](#ref-7). The direct precedent is outside this corpus: HCNN (2019) applies Hahn moments as a fixed filter to each concatenated frame image, padded by repeating a frame, before a shallow CNN whose two fully connected layers have 300 and 240 neurons, as here (Fig. 2) [[6]](#ref-6). The paper changes the polynomials (Meixner), the colour encoding (quaternion) and the parameter choice (GWO).

**State of the art:** with held-out speakers, 36.8% (s.d. 2.9, ten runs) from an end-to-end encoder with a BLSTM (2019) [[3]](#ref-3); with seen speakers and a 60/40 split, 91.8% (2013, Table 4 of [[2]](#ref-2)). The paper's 98.65% would sit 6.9 points above the seen-speaker mark or 62 above the held-out one<!--calc-->; the paper does not say which applies.

GWO's fitness is reconstruction MSE (Algorithm 1), and Figs. 1 and 5 compare GWO with the classical parameters only by reconstruction. HCNN reported its CNN without the moment layer on the same split (39.23% against 59.23% on AVLetters, Table 4 of [[6]](#ref-6)); this paper has no such row, no Hahn run and no greyscale run. Verdict: standard. The design is new for AVLetters2, but novelty is judged against moment front ends on any corpus (Appendix), and no matched result shows the HCNN variant carries a gain.

### M12 Evaluation: test split, baselines and order selection

**Usual approach:** 10 of 11 earlier AVLetters2 recognizers state their split, 7 with seen speakers and 4 with held-out speakers (Appendix); the corpus authors report both, holding out a different speaker in each of five folds [[7]](#ref-7). The paper states no split, validation set or run count (Secs. 5.1-5.3).

**State of the art:** Petridis et al. (2019) hold out a test speaker per fold, keep a validation speaker and report mean and s.d. over ten runs [[3]](#ref-3).

The missing split undoes the conclusion "Our method clearly outperforms the compared methods" (Sec. 5.3). Table 2 is captioned as an AVLetters2 comparison, but its rows (44.64%, 58.85%, 58.10%, 59.23%) are the AVLetters values of HCNN's Table 4 [[6]](#ref-6), and the HMM row cites Matthews et al. (2002, the paper's reference 9), six years before AVLetters2 existed; Petridis and Pantic report 58.1% on AVLetters [[8]](#ref-8), and the paper's own introduction gives HCNN's 59.23% "on the AVLetters dataset" (Sec. 1). AVLetters has 780 clips from 10 speakers [[6]](#ref-6), AVLetters2 five speakers with seven repetitions (Sec. 5.1). Table 1 lists seven moment orders and the text takes the best ("order 300"); with no validation set named, the order is chosen on the reported data, as HCNN chose its order on test performance [[6]](#ref-6)<!--calc-->. Verdict: behind, against the best comparable work [[3]](#ref-3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | AVLetters2 voiced letters | Corpus recordings [[7]](#ref-7) | – | standard |
| M02 Training-only supervision | Letter labels only | Utterance class labels | – | standard |
| M03 Training and adaptation | From scratch; settings not stated | From-scratch supervised training | – | not reported |
| M04 Use-time action | Voiced letters, video only at test | Video of voiced speech | – | standard |
| M05 Sensors | RGB video; crop not stated | Mouth-region video crops | – | standard |
| M06 Processing and decoding | GWO-tuned quaternion Meixner moments, then a four-layer CNN | Prior AVLetters2 recognizers (11): hand-engineered features with HMM, kernel or forest classifier (8) | 91.8% seen speakers [[2]](#ref-2); 36.8% held-out [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None; closed 26-letter set | Segmented isolated utterances | – | standard |
| M08 Output | 26-way letter class | Letter class | – | standard |
| M09 Confirmation | Offline | Offline classification | – | not applicable |
| M10 Correction | Offline | Offline classification | – | not applicable |
| M11 Reference construction | Corpus letter labels | Corpus labels | – | standard |
| M12 Evaluation | No split stated; AVLetters baselines | Prior AVLetters2 recognizers (11): test split stated (10) | Held-out speakers, ten runs [[3]](#ref-3) | behind |
| M13 Device and cost | Lower cost claimed, no figure | Not reported | – | not reported |

## Where the claims outrun the evidence

- Two headline figures: 99.75% at order 300 (Table 1) and 98.65% (Table 2); the text does not say which order or run Table 2 uses (Sec. 5.3).
- Lower "training time" (Abstract) and lower computational requirements (Sec. 6): no time, parameter count or compute figure appears (Secs. 4-6).
- GWO "with the aim of ensuring high accuracy of classification" (Abstract): no accuracy with classical parameters is reported (Fig. 5 shows MSE only), so the accuracy benefit is asserted, not measured.

## What the field needs next

- M12: the five-fold speaker-held-out protocol of [[7]](#ref-7) with a validation speaker for order selection and repeated runs, as in [[3]](#ref-3).
- M06: one-split ablation: CNN alone, Hahn moments as in [[6]](#ref-6), greyscale Meixner, and quaternion Meixner with classical and with GWO parameters.
- M13: training time and parameter count with and without the moment layer.

## Questions for the authors

- Which split produced Tables 1 and 2, and was any validation set used to choose order 300?
- Were the Table 2 baselines measured on AVLetters2 or taken from AVLetters papers?
- What are the image size, mouth crop, optimizer, epochs and batch size?
- How do these experiments relate to the [concurrent] Knowledge-Based Systems paper by four of the authors on GWO-optimized quaternion Meixner moments for lip-reading [[9]](#ref-9)?

## Appendix: literature search

Population: every record whose main text or component text names AVLetters2, merged by real title (34 candidate studies in the collection, each decided), plus earlier AVLetters2 results named in Table 4 and Sec. 6 of [[3]](#ref-3) (3 outside the collection). Dated against 2025-01: prior before 2024-07, [concurrent] 2024-07 to 2025-07, [later] after; 11 prior studies (8 in the collection, 3 outside), 0 [concurrent], 1 [later] [[5]](#ref-5). Keyword scan over every source text (reference lists cut): avletters2 with optional spaces or hyphen, avl2; every match read at the matching passage.

- M06 and M12, avletters2-speaker-independent-letter-recognition; inclusion rule: recognizers that report a visual-only test result on AVLetters2 (any protocol, the A-F subset included), labelled by front-end design and by how test data are separated; audio at test, unsupervised-only use, mention-only records, theses and surveys excluded. Topic table: pattern match 34 unique studies, slot-filled 7,345. Labels, prior (11): hand-engineered features with HMM, kernel or forest classifier 8 [[7]](#ref-7), [[2]](#ref-2), [[10]](#ref-10); learned features 3 [[11]](#ref-11), [[4]](#ref-4), [[3]](#ref-3); orthogonal-moment transform 0; convolutional network 0. Test split stated in the study's own text 10 of 11: seen speakers 7 (60/40 split in [[2]](#ref-2)), held-out speakers 4 ([[7]](#ref-7), [[11]](#ref-11), [[4]](#ref-4), [[3]](#ref-3)); [[7]](#ref-7) reports both; [[10]](#ref-10) known only from its held-out row in Table 4 of Petridis et al. Known-item recall 1.0 (2 of 2 AVLetters2 decoders cited by the target and present in the collection: [[7]](#ref-7), Hilder et al. 2009). Read: [[3]](#ref-3), [[7]](#ref-7), [[4]](#ref-4), [[11]](#ref-11), [[2]](#ref-2), [[6]](#ref-6), [[8]](#ref-8), [[5]](#ref-5); [[10]](#ref-10) as listed by Petridis et al.
- Moment front ends outside the corpus: keyword scan of every source text for Hahn, Krawtchouk, Tchebichef, Chebyshev, Zernike, Legendre, Charlier, Meixner or orthogonal moments, 16 records, each read at the matching passage; 2 prior lip-reading decoders use moments themselves (Zernike lip features in [[12]](#ref-12); Hahn moments before a CNN in [[6]](#ref-6)); the rest are the target, surveys, theses and mentions. Novelty for M06 is judged against moment front ends on any corpus.
- Standing: AVLetters2 26-letter accuracy, video only in training and test, reported separately for held-out and seen speakers (audio-visual training noted separately); [[9]](#ref-9) is [concurrent] (online 2024-09).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ait Khayi, Y., El Ogri, O., El-Mekkaoui, J., Benslimane, M., Hjouji, A. “Automatic lipreading using convolutional neural networks and orthogonal moments.” *Mathematical Modeling and Computing*, 2025, 12(1), 90-100. doi:[10.23939/mmc2025.01.090](https://doi.org/10.23939/mmc2025.01.090). Target. [wiki: doi-10.23939-mmc2025.01.090](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.23939-mmc2025.01.090/article.md)
2. <a id="ref-2"></a>Pei, Y., Kim, T., Zha, H. “Unsupervised Random Forest Manifold Alignment for Lipreading.” *IEEE International Conference on Computer Vision (ICCV)*, 2013, 129-136. doi:[10.1109/ICCV.2013.23](https://doi.org/10.1109/ICCV.2013.23). 91.8% subject-dependent on AVLetters2 (60/40 split), Table 4.
3. <a id="ref-3"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). 36.8% mean of ten runs on the AVLetters2 five-fold speaker-held-out protocol. [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
4. <a id="ref-4"></a>Hu, D., Nie, F., Li, X. “Dense Multimodal Fusion for Hierarchically Joint Representation.” *arXiv preprint*, 2018. arXiv:[1810.03414](https://arxiv.org/abs/1810.03414). 75.87% on AVLetters2 with video-only input after audio-visual training, four speakers train. [wiki: arxiv-1810.03414](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.03414/article.md)
5. <a id="ref-5"></a>Makar, D., Vashkevich, M. “Neural Network Based on Convolutional, Recurrent Layers and an Attention Mechanism for Visual Speech Recognition.” *Doklady BGUIR*, 2026, 24(1), 75-82. doi:[10.35596/1729-7648-2026-24-1-75-82](https://doi.org/10.35596/1729-7648-2026-24-1-75-82). 14.3% mean on the AVLetters2 five-fold speaker-held-out protocol. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-network-based-on-convolutional-recurrent-layers-and-an-attention-mechanism-for-visual-spe) [wiki: bguir-2026-makarvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bguir-2026-makarvsr/article.md) [wiki: w7133723049-doklady](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w7133723049-doklady/article.md)
6. <a id="ref-6"></a>Mesbah, A., Berrahou, A., Hammouchi, H., Berbia, H., Qjidaa, H., Daoudi, M. “Lip reading with Hahn Convolutional Neural Networks.” *Image and Vision Computing*, 2019, 88, 76-83. doi:[10.1016/j.imavis.2019.04.010](https://doi.org/10.1016/j.imavis.2019.04.010). Hahn moments as a fixed filter on concatenated frame images before a CNN; AVLetters, OuluVS2, LRW. Cited by the target as [17]. [wiki: w3082193865-hahncnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w3082193865-hahncnn/article.md)
7. <a id="ref-7"></a>Cox, S., Harvey, R., Lan, Y., Newman, J., Theobald, B. “The challenge of multispeaker lip-reading.” *Proc. International Conference on Auditory-Visual Speech Processing (AVSP 2008)*, 2008, 179-184. <https://www.isca-archive.org/avsp_2008/cox08_avsp.html> AVLetters2 corpus and its five-fold speaker-held-out protocol; cited by the target as [10]. [wiki: isca-cox08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox08_avsp/article.md)
8. <a id="ref-8"></a>Petridis, S., Pantic, M. “Deep complementary bottleneck features for visual speech recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 2304-2308. doi:[10.1109/ICASSP.2016.7472088](https://doi.org/10.1109/ICASSP.2016.7472088). 58.1% on AVLetters; cited by the target as [15]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-complementary-bottleneck-features-for-visual-speech-recognition) [wiki: doi-10.1109-icassp.2016.7472088](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472088/article.md)
9. <a id="ref-9"></a>El Ogri, O., El-Mekkaoui, J., Benslimane, M., Hjouji, A. “Automatic lip-reading classification using deep learning approaches and optimized quaternion Meixner moments by GWO algorithm.” *Knowledge-Based Systems*, 2024, 304, 112430. doi:[10.1016/j.knosys.2024.112430](https://doi.org/10.1016/j.knosys.2024.112430). Same method family by four of the target's authors. [concurrent]
10. <a id="ref-10"></a>Frisky, A. Z. K., Wang, C., Santoso, A., Wang, J. “Lip-based visual speech recognition system.” *International Carnahan Conference on Security Technology (ICCST)*, 2015, 315-319. doi:[10.1109/CCST.2015.7389703](https://doi.org/10.1109/CCST.2015.7389703). LBP-TOP with a kernel sparse representation classifier; speaker-held-out AVLetters2 result as listed by Petridis et al.
11. <a id="ref-11"></a>Hu, D., Li, X., Lu, X. “Temporal Multimodal Learning in Audiovisual Speech Recognition.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2016, 3574-3582. doi:[10.1109/CVPR.2016.389](https://doi.org/10.1109/CVPR.2016.389). Four AVLetters2 speakers train, one tests.
12. <a id="ref-12"></a>Borde, P., Varpe, A., Manza, R., Yannawar, P. “Recognition of Isolated Words using Zernike and MFCC features for Audio Visual Speech Recognition.” *arXiv preprint*, 2014. arXiv:[1407.1165](https://arxiv.org/abs/1407.1165). Zernike moment lip features. [wiki: arxiv-1407.1165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1407.1165/article.md)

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
- [`components/M06/avletters2-speaker-independent-letter-recognition.csv`](../../components/M06/avletters2-speaker-independent-letter-recognition.csv): M06 topic "avletters2-speaker-independent-letter-recognition", every candidate paper with its decision (7345 slot-filled, 34 pattern match, usual design in 8, 6 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Analysis of Lip Reading of Assamese Digits using Deep Learning](../analysis-of-lip-reading-of-assamese-digits-using-deep-learning/) (2025). Its 83% on self-recorded Assamese digits shares no measure with earlier work (closest: 88.2% on English digits); augmentation before the data split leaves generalization untested.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

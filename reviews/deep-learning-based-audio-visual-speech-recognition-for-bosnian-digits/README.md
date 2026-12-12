# Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits

Husein Fazlić, Ali Abd Almisreb, Nooritawati Md Tahir. Jurnal Kejuruteraan 36(1), 147-154, 2024. [doi:10.17576/jkukm-2024-36(1)-14](https://doi.org/10.17576/jkukm-2024-36(1)-14)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced Bosnian digits 0 to 9, five self-recorded speakers | Voiced words or digits recorded by the authors |  | ● Standard |
| M02 Teacher signal | Prompted digit labels | Prompted class labels |  | ● Standard |
| M03 Train / calibrate | Supervised training of ImageNet-type CNNs with an LSTM, 300 epochs; noise augmentation | Supervised training on the authors' recordings |  | ● Standard |
| M04 Use-time act | Voiced digits, audio and video streams | Voiced speech video |  | ● Standard |
| M05 Sensing | Frontal camera, 1280 x 720 at 30 frames per second; 48 kHz audio; Viola-Jones mouth crop | Frontal camera with a mouth-region crop |  | ● Standard |
| M06 Decoding | GoogLeNet or ResNet-50 per frame with an LSTM; spectrogram CNN for audio; equal-weight sum of class scores | Convolutional front-end with an LSTM or GRU back-end | 4 of 8 | ● Standard (Audio alone already scores 100%, so the fusion is untested where audio errs.) |
| M07 Runtime aids | Closed set of ten digit classes | Closed class set |  | ● Standard |
| M08 Output | Digit class | Word or digit class |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Own corpus, 150 clips from five speakers; prompted digit as reference | Own corpus, prompted label |  | ● Standard (No release of the corpus is stated.) |
| M12 Evaluation | 72% visual and 100% audio-visual on an 80/10/10 division apparently drawn over 750 noise-augmented clips; one run; no speaker-held-out test | Test recordings kept out of training (held-out utterances, repetitions or environment) | 3 of 6 | ▼ Behind (The 75-clip test set implies augmented copies on both sides; undoes the unseen-data claim.) |
| M13 Hardware & limits | Offline evaluation | Offline evaluation |  | ● Standard |

</details>

## Verdict

The 72% visual-only accuracy on ten self-recorded Bosnian digits (ResNet-50 with an LSTM) [[1]](#ref-1) shares no measure with earlier work; the closest earlier task and design, ten self-recorded English digits from six speakers divided 80/20 over distinct utterances, gave 84.9% for a CNN-LSTM and 88.2% with attention [[2]](#ref-2), still the highest matched figure today (a [later] Assamese digit study reports 83% [[3]](#ref-3)), while the 100% audio-visual figure only equals the paper's own audio-only 100%. The recognition network (M06) is standard: 4 of 8 earlier classifiers of self-recorded word or digit sets put a recurrent layer after a convolutional front-end (Appendix), and the score-sum fusion is never tested where audio alone makes errors, so the claim that the combination "was successful" (Conclusion) has no support. Evaluation (M12) is behind: 3 of 6 earlier studies keep the test recordings out of training [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5) (Appendix), whereas the 75-clip audio test set (Fig. 8), 10% of the 750 noise-augmented samples, indicates that the paper divided augmented copies<!--calc-->. That undoes its statement that the test part measures performance "on unseen data" (Results and Discussion).

## Against the field, component by component

### M06 Recognition: ImageNet CNN with an LSTM, and score-sum fusion

**Usual approach:** 4 of 8 earlier classifiers of self-recorded word, phrase or digit sets pair a convolutional front-end with an LSTM or GRU (Appendix), among them Lu and Li's pretrained VGG19 with an LSTM on English digits [[2]](#ref-2) and Jeon and Kim's 3D CNN with a GRU [[4]](#ref-4). The paper's GoogLeNet or ResNet-50 per frame followed by an LSTM is this design. Earlier audio-visual members learn the fusion [[6]](#ref-6); the paper adds the two score vectors with equal weight.

**State of the art:** no result shares the target's data. The closest matched task and design is 88.2% on ten English digits (2019) [[2]](#ref-2), 16.2 points above the paper's 72%<!--calc-->, from six speakers recorded up to 100 times each; the [later] Assamese study reports 83% (2025) [[3]](#ref-3). The [concurrent] LRCN of Aripin and Setiawan reaches 95.42% on ten Indonesian words with a separate test set (2024) [[7]](#ref-7).

The paper calls its results "comparable to those obtained from a similarly sized English dataset" (Results and Discussion) citing only Shashidhar et al. 2020; Lu and Li's matched design scores 12.9 points higher without attention<!--calc--> [[2]](#ref-2), and their division over distinct utterances is the harder one. The fusion adds no measured value: audio alone is 100% (Fig. 8), so the audio-visual 100% (Fig. 9) shows no visual contribution. Jeon and Kim show what the test needs: in their café-noise sweep, audio-visual 98.17 ± 0.52% against 92.90 ± 1.64% for audio at the clean end, and 91.16% against 55.77% at 0 dB [[4]](#ref-4) Verdict: standard.

### M12 Evaluation: a test set apparently drawn after augmentation

**Usual approach:** of 6 earlier self-recorded word classifiers, 3 keep test recordings out of training: Lu and Li divide distinct utterances 80/20 [[2]](#ref-2), Jeon and Kim validate on held-out repetitions [[4]](#ref-4) and evaluate a second system in an environment different from data collection with augmentation on training data only [[5]](#ref-5); the other 3 state no division (Appendix). Jadczyk, outside that population, holds out speakers in 8 rotations [[8]](#ref-8).

**State of the art:** 95.42% on a held-out 10% test set beside a 10% validation set, ten Indonesian words (2024) [[7]](#ref-7) [concurrent].

The paper states an 80/10/10 division, but noise augmentation in preprocessing expands 150 samples to 750 (Methodology), and the audio test set holds 75 samples, 10% of 750 (Fig. 8). The order of augmentation and division is not stated; if the random division ran over the 750 clips, as the test-set size implies, almost every test clip has at least one of the other four versions of its recording in training (about 99.8%)<!--calc-->, and all five speakers appear on both sides<!--calc-->. The 100% scores then measure recall of seen recordings, not new utterances. Verdict: behind, against the best comparable work: three earlier studies meet the condition the paper fails, the best of them, Jeon and Kim's held-out repetitions [[4]](#ref-4), read.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced Bosnian digits 0 to 9, five self-recorded speakers | Voiced words or digits recorded by the authors | – | standard |
| M02 Training-only supervision | Prompted digit labels | Prompted class labels | – | standard |
| M03 Training and adaptation | Supervised training of ImageNet-type CNNs with an LSTM, 300 epochs; noise augmentation | Supervised training on the authors' recordings | – | standard |
| M04 Use-time action | Voiced digits, audio and video streams | Voiced speech video | – | standard |
| M05 Sensors | Frontal camera, 1280 x 720 at 30 frames per second; 48 kHz audio; Viola-Jones mouth crop | Frontal camera with a mouth-region crop | – | standard |
| M06 Processing and decoding | GoogLeNet or ResNet-50 per frame with an LSTM; spectrogram CNN for audio; equal-weight sum of class scores | Convolutional front-end with an LSTM or GRU back-end (4) | 88.2%, ten English digits [[2]](#ref-2) (2019) | standard |
| M07 Lexicon and LM | Closed set of ten digit classes | Closed class set | – | standard |
| M08 Output | Digit class | Word or digit class | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Own corpus, 150 clips from five speakers; prompted digit as reference | Own corpus, prompted label | – | standard |
| M12 Evaluation | 72% visual and 100% audio-visual on an 80/10/10 division apparently drawn over 750 noise-augmented clips; one run; no speaker-held-out test | Test recordings kept out of training (held-out utterances, repetitions or environment) (3) | – | behind |
| M13 Device and cost | Offline evaluation | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- **Fusion.** "Successful" (Conclusion) is a tie with audio at 100% (Fig. 9); no condition exists in which vision could help.
- **Backbone ranking.** On 75 test clips, 72% against 63% is roughly 54 against 47 correct<!--calc-->, one run each; the binomial standard error at 72% is about 5 points<!--calc-->, so "Res Net performed better" (Results and Discussion, on Table 2) is not established.

## What the field needs next

- M12: augmentation of training data only, after the division, and a leave-one-speaker-out test.
- M06: the fusion scored with audio mixed with noise at graded SNRs, as in [[8]](#ref-8).
- M11: a public release of the corpus; the authors plan more words and speakers (Conclusion).

## Questions for the authors

- Was the noise added to audio, video or both, and were augmented copies divided before or after the 80/10/10 split?
- Did any test clip share its source recording or speaker with training?

## Appendix: literature search

- **M06 self-recorded-word-lipreading-cnn-recurrent.** Inclusion rule: deep-network classifiers of closed word, phrase or digit sets from camera video recorded by the authors, labelled from the method section: convolutional front-end followed by an LSTM or GRU back-end / other. Target first public 2024-01 (available online 2024-01-30); prior before 2023-07-30, [concurrent] to 2024-07-30. Population and decisions from the topic table on self-recorded word lip reading (keyword matches 407 unique studies; slot-filled 6,960). Prior population 8: CNN with recurrent back-end 4 (Lu and Li 2019; Jeon and Kim 2022 twice; Atila and Sabaz 2022), other 4 (convolutional network only 3, LSTM over lip coordinates 1); 6 with a source record (3 and 3); Atila and Sabaz 2022 and Pourmousa and Özen 2022 labelled from the description in a [later] Turkish study. [Concurrent]: the driver-command study (2023-08) and Aripin and Setiawan (2024-04), both CNN with recurrent back-end. Tier: confirmed (design labels per study). Works the target cites: Shashidhar et al. 2020 and Ivanko and Ryumin 2021 unclassified (no record); Jadczyk 2018 excluded (HMM) but read; Kashevnik et al. 2021 excluded (corpus without classifier); LRW, LRS2/LRS3 and TCD-TIMIT decoders, a survey, an enhancement study and non-speech works excluded. Read: [[2]](#ref-2), [[6]](#ref-6), [[4]](#ref-4), [[8]](#ref-8); [later] Assamese digits, CNN with LSTM [[3]](#ref-3). Known-item recall 2 of 2 (Lu and Li 2019; Jeon and Kim 2022).
- **M12 self-recorded-word-lipreading-test-separation.** Inclusion rule: the same population and dates (keyword matches 407 unique studies; slot-filled 6,960), labelled by data division: test set kept apart from training and tuning data / training and validation division only, or train/test with no tuning set / not stated; and by whether test recordings are kept out of training. Prior studies 6: by division, train/test 1 (Lu and Li 2019), training/validation on held-out repetitions 1 (Jeon and Kim 2022, Sensors 22(20)), not stated 4; by test recordings kept out of training, 3 (those two and Jeon and Kim 2022, Sensors 22(8), evaluated in a different environment with augmentation on training data only), not stated 3. The two description-labelled studies unclassified. [Concurrent]: Aripin and Setiawan keep a test set apart; the driver-command study states none. Outside the population, read: Jadczyk 2018, held-out speakers. Target label: test set kept apart on paper, apparently divided after augmentation. Tier: confirmed. Read: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8), [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Fazlić, H., Almisreb, A. A., Tahir, N. M. “Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits.” *Jurnal Kejuruteraan*, 2024, 36(1), 147-154. doi:[10.17576/jkukm-2024-36(1)-14](https://doi.org/10.17576/jkukm-2024-36(1)-14). Target. Available online 2024-01-30. [wiki: doi-10.17576-jkukm-2024-36-1-14](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.17576-jkukm-2024-36-1-14/article.md)
2. <a id="ref-2"></a>Lu, Y., Li, H. “Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory.” *Applied Sciences*, 2019, 9(8), 1599. doi:[10.3390/app9081599](https://doi.org/10.3390/app9081599). Prior; ten self-recorded English digits, six speakers, random 80/20 division; 88.2% with attention, 84.9% CNN-LSTM. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho) [wiki: doi-10.3390-app9081599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app9081599/article.md)
3. <a id="ref-3"></a>Prasad, R. K., Kalita, D., Mondal, Z. M., Singh, M. T., Askari, S. M. S., Kalita, C. “Analysis of Lip Reading of Assamese Digits using Deep Learning.” *Science and Technology Journal*, 2025, 13(1), 207-216. doi:[10.22232/stj.2025.13.01.18](https://doi.org/10.22232/stj.2025.13.01.18). Later; self-recorded Assamese digits, CNN with LSTM, 83%. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/analysis-of-lip-reading-of-assamese-digits-using-deep-learning) [wiki: stj-13-1-18-assamese-lip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/stj-13-1-18-assamese-lip/article.md)
4. <a id="ref-4"></a>Jeon, S., Kim, M. S. “Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications.” *Sensors*, 2022, 22(20), 7738. doi:[10.3390/s22207738](https://doi.org/10.3390/s22207738). Prior; self-recorded keywords, 40 speakers; audio-visual accuracy under synthesised noise with spreads. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/noise-robust-multimodal-audio-visual-speech-recognition-system-for-speech-based-interaction-appl) [wiki: doi-10.3390-s22207738](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22207738/article.md) [wiki: pmc-9609693-mavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9609693-mavsr/article.md)
5. <a id="ref-5"></a>Jeon, S., Kim, M. S. “End-to-End Lip-Reading Open Cloud-Based Speech Architecture.” *Sensors*, 2022, 22(8), 2938. doi:[10.3390/s22082938](https://doi.org/10.3390/s22082938). Prior; self-recorded keywords; augmentation on training data; evaluated in an environment different from data collection. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-lip-reading-open-cloud-based-speech-architecture) [wiki: doi-10.3390-s22082938](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22082938/article.md) [wiki: pmc-9029225-cloudlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9029225-cloudlip/article.md)
6. <a id="ref-6"></a>Shashidhar, R., Patilkulkarni, S. “Integration of Audio video Speech Recognition using LSTM and Feed Forward Convolutional Neural Network.” *Research Square (preprint)*, 2021. doi:[10.21203/rs.3.rs-173380/v1](https://doi.org/10.21203/rs.3.rs-173380/v1). Prior; same group as the target's ref. Shashidhar et al. 2020; learned feed-forward audio-visual fusion, 92.38%. [wiki: doi-10.21203-rs.3.rs-173380-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-173380-v1/article.md)
7. <a id="ref-7"></a>Aripin, Setiawan, A. “Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network.” *Applied Computational Intelligence and Soft Computing*, 2024, 6479124. doi:[10.1155/2024/6479124](https://doi.org/10.1155/2024/6479124). Concurrent; self-recorded Indonesian words; LRCN; 95.42% on a separate 10% test set. [concurrent] [wiki: acisc-6479124-inlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acisc-6479124-inlip/article.md)
8. <a id="ref-8"></a>Jadczyk, T. “Audio-visual speech-processing system for Polish applicable to human-computer interaction.” *Computer Science (AGH)*, 2018, 19(1), 41-64. doi:[10.7494/csci.2018.19.1.2398](https://doi.org/10.7494/csci.2018.19.1.2398). Prior, cited by the target; 24 speakers, held-out speakers, audio-visual fusion tested from 30 dB to 0 dB SNR. [wiki: doi-10.7494-csci.2018.19.1.2398](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.7494-csci.2018.19.1.2398/article.md)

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
- [`components/M06/self-recorded-word-lipreading-cnn-recurrent.csv`](../../components/M06/self-recorded-word-lipreading-cnn-recurrent.csv): M06 topic "self-recorded-word-lipreading-cnn-recurrent", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/self-recorded-word-lipreading-test-separation.csv`](../../components/M12/self-recorded-word-lipreading-test-separation.csv): M12 topic "self-recorded-word-lipreading-test-separation", every candidate paper with its decision (6960 slot-filled, 407 pattern match, usual design in 7, 4 read in full)


## More reviews in Lip & face video

- [A data-efficient and easy-to-use lip language interface based on wearable motion capture and speech movement reconstruction](../a-data-efficient-and-easy-to-use-lip-language-interface-based-on-wearable-motion-capture-and-speech/) (2024). First wearable sentence decoder trained only on sentences spliced from word recordings: 92.0% on 93 spoken sentences; but trials were voiced and it can only pick among those 93 sentences.
- [A Study of Dropout-Induced Modality Bias on Robustness to Missing Video Frames for Audio-Visual Speech Recognition](../a-study-of-dropout-induced-modality-bias-on-robustness-to-missing-video-frames-for-audio-visual-spee/) (2024). Best MISP2021 audio-visual result without external data at publication (21.53% vs 24.58% CER), likely carried by a retrained baseline; its missing-video distillation repeats an earlier teacher idea.
- [AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model](../akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model/) (2024). The quantized audio memory is a standard memory-recall design; its gains repeat over a no-memory baseline, but the LRS3 state-of-the-art claim and the edge over distillation do not hold.
- [AV2AV: Direct Audio-Visual Speech to Audio-Visual Speech Translation with Unified Audio-Visual Speech Representation](../av2av-direct-audio-visual-speech-to-audio-visual-speech-translation-with-unified-audio-visual-speech/) (2024). New best on LRS3-T audio-visual speech translation (50.9 vs 45.2 BLEU) and the first direct system to output translated speech with a face; the lead rests on far more training speech.
- [Conformers are All You Need for Visual Speech Recognition](../conformers-are-all-you-need-for-visual-speech-recognition/) (2024). New best LRS3 lip-reading WER at release (12.8% vs 17.0%), still the lowest in recent comparison tables; the gain comes from training throughput and private data, not better visual features.
- [Efficient Training for Multilingual Visual Speech Recognition: Pre-training with Discretized Visual Speech Representation](../efficient-training-for-multilingual-visual-speech-recognition-pre-training-with-discretized-visual-s/) (2024). New best mTEDx lip-reading WER in four languages with one model (42.7% vs 56.3% Spanish); gains come mostly from more labels and a multilingual encoder; the time saving is unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

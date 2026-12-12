# Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits

Husein Fazlić, Ali Abd Almisreb, Nooritawati Md Tahir. Jurnal Kejuruteraan 36(1), 147-154, 2024. [doi:10.17576/jkukm-2024-36(1)-14](https://doi.org/10.17576/jkukm-2024-36(1)-14)

## Verdict

The 72% visual-only accuracy on ten self-recorded Bosnian digits (ResNet-50 with an LSTM) [[1]](#ref-1) shares no measure with earlier work; the closest earlier task and design, ten self-recorded English digits from six speakers under a random 80/20 division, gave 84.9% for a CNN-LSTM and 88.2% with attention [[2]](#ref-2), and that remains the closest comparison today, while the 100% audio-visual figure only equals the paper's own audio-only 100%. The recognition network (M06) is standard: 4 of 8 earlier classifiers of self-recorded word or digit sets put a recurrent layer after a convolutional front-end (Appendix), and the score-sum fusion is never tested with noisy audio. Evaluation (M12) is standard: none of 6 earlier studies with source text keeps a test set apart (Appendix), and the paper's 10% test set is drawn after noise augmentation has turned 150 recordings into 750 samples, so copies of one recording can sit on both sides. That undoes the conclusion that the combination "was successful" (Conclusion), and the ResNet-50 lead over GoogLeNet rests on about seven test clips<!--calc-->. No release of the five-speaker corpus is stated.

## Against the field, component by component

### M06 Recognition: ImageNet CNN with an LSTM, and score-sum fusion

**Usual approach:** 4 of 8 earlier classifiers of self-recorded word, phrase or digit sets pair a convolutional front-end with an LSTM or GRU (Appendix), among them Lu and Li's pretrained VGG19 with an LSTM on English digits [[2]](#ref-2) and Jeon and Kim's 3D CNN with a GRU [[3]](#ref-3). The paper's GoogLeNet or ResNet-50 per frame followed by an LSTM is this design. For fusion, earlier audio-visual members learn a feed-forward fusion [[4]](#ref-4) or test it under added noise [[3]](#ref-3); the paper adds the two score vectors with equal weight.

**State of the art:** no result shares the target's data. The closest matched task and design is 88.2% on ten English digits (2019) [[2]](#ref-2), 16.2 points above the paper's 72%<!--calc-->, with six speakers recorded up to 100 times each against 150 clips here. The [concurrent] LRCN of Aripin and Setiawan reaches 95.42% on ten Indonesian words with a separate test set [[5]](#ref-5).

The paper's claim that its results "are comparable to those obtained from a similarly sized English dataset" (Results and Discussion) cites only Shashidhar et al. 2020, not Lu and Li, whose matched design scores 12.9 points higher without attention<!--calc--> [[2]](#ref-2). The fusion adds no measured value: audio alone is 100% (Fig. 8), so the audio-visual 100% (Fig. 9) shows no visual contribution. Jeon and Kim show what the test needs: with café noise, audio-visual 98.17 ± 0.52% against 92.90 ± 1.64% for audio, a gain of 5.27 points<!--calc--> [[3]](#ref-3); Jadczyk, whom the paper cites, mixes noise from 30 dB to 0 dB and cuts word error from 36% to 24.76% at 0 dB with vision [[6]](#ref-6). Verdict: standard.

### M12 Evaluation: a test set drawn after noise augmentation

**Usual approach:** all 6 earlier self-recorded word classifiers with source text keep no test set apart from training and tuning data or state no division (Appendix); Lu and Li divide recordings randomly 80/20 [[2]](#ref-2) and Jeon and Kim validate on held-out repetitions [[3]](#ref-3). Jadczyk, outside that population, tests held-out speakers in 8 rotations [[6]](#ref-6).

**State of the art:** 95.42% on a held-out 10% test set beside a 10% validation set, ten Indonesian words (2024) [[5]](#ref-5) [concurrent].

On paper the target keeps a 10% test set apart. But noise augmentation in preprocessing expands 150 samples to 750 (Methodology), and the audio test set holds 75 samples, 10% of 750 (Fig. 8). If the random division ran over the 750 clips, almost every test clip has at least one of the other four versions of its recording in training (about 99.8%)<!--calc-->. With all five speakers on both sides of such a division<!--calc-->, the 100% audio and audio-visual scores measure recall of seen recordings, not recognition of new utterances. The authors themselves warn that results "depend on the nature of the dataset" (Conclusion). Verdict: standard; behind would need at least three earlier studies in this population with a stricter verified division, and none exists (Appendix).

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
| M12 Evaluation | 72% visual and 100% audio-visual on a random 80/10/10 division of 750 noise-augmented clips; one run; no speaker-held-out or noisy-audio test | No test set kept apart from training and tuning data, or division not stated (6) | – | standard |
| M13 Device and cost | Offline evaluation | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- **Fusion.** "Successful" (Conclusion) is a tie with audio at 100% (Fig. 9); no condition exists in which vision could help.
- **Backbone ranking.** On 75 test clips, 72% against 63% is roughly 54 against 47 correct<!--calc-->, one run each; the binomial standard error at 72% is about 5 points<!--calc-->, so "Res Net performed better" (Table 2) is not established.

## What the field needs next

- M12: augmentation after the division, applied to training data only, and a leave-one-speaker-out test over the five speakers.
- M06: the fusion scored with audio mixed with noise at graded SNRs, as in [[6]](#ref-6).
- M11: release of the Bosnian corpus, with more speakers, as the authors plan (Conclusion).

## Questions for the authors

- Was the noise added to audio, video or both, and were augmented copies divided before or after the 80/10/10 split?
- Did any test clip share its source recording or speaker with training?
- How many test clips per class, and what is the spread over repeated divisions?

## Appendix: literature search

- **M06 self-recorded-word-lipreading-cnn-recurrent.** Inclusion rule: deep-network classifiers of closed word, phrase or digit sets from camera video recorded by the authors, labelled from the method section: convolutional front-end followed by an LSTM or GRU back-end / other. Target first public 2024-01 (available online 2024-01-30); prior before 2023-07-30, [concurrent] to 2024-07-30. Population and decisions from the topic table on self-recorded word lip reading (keyword matches 407 unique studies; slot-filled 6,960). Prior population 8: CNN with recurrent back-end 4 (Lu and Li 2019; Jeon and Kim 2022 twice; Atila and Sabaz 2022), other 4 (convolutional network only 3, LSTM over lip coordinates 1); 6 with source text (3 and 3); Atila and Sabaz 2022 and Pourmousa and Özen 2022 labelled from the description in a [later] Turkish study. [Concurrent]: the driver-command study (2023-08) and Aripin and Setiawan (2024-04), both CNN with recurrent back-end. Tier: confirmed (design labels per study). Works the target cites: Shashidhar et al. 2020 and Ivanko and Ryumin 2021 unclassified (no record); Jadczyk 2018 excluded (HMM) but read; Kashevnik et al. 2021 excluded (corpus without classifier); LRW, LRS2/LRS3 and TCD-TIMIT decoders, a survey, an enhancement study and non-speech works excluded. Read: [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3), [[6]](#ref-6). Known-item recall 2 of 2 (Lu and Li 2019; Jeon and Kim 2022).
- **M12 self-recorded-word-lipreading-test-separation.** Inclusion rule: the same population and dates (keyword matches 407 unique studies; slot-filled 6,960), labelled by data division: test set kept apart from training and tuning data / training and validation division only, or train/test with no tuning set / not stated. Prior with source text 6: test kept apart 0, train/test only 1, training/validation only 1, not stated 4; the two description-labelled studies unclassified. [Concurrent]: Aripin and Setiawan keep a test set apart; the driver-command study states none. Outside the population, read: Jadczyk 2018, held-out speakers. Target label: test set kept apart on paper, divided after augmentation. Tier: confirmed. Read: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [deep-learning-based-audio-visual-speech-recognition-for-bosnian-digits.bib](deep-learning-based-audio-visual-speech-recognition-for-bosnian-digits.bib).

1. <a id="ref-1"></a>Fazlić, H., Almisreb, A. A., Tahir, N. M. “Deep Learning-Based Audio-Visual Speech Recognition for Bosnian Digits.” *Jurnal Kejuruteraan*, 2024, 36(1), 147-154. doi:[10.17576/jkukm-2024-36(1)-14](https://doi.org/10.17576/jkukm-2024-36(1)-14). Target. Available online 2024-01-30. [wiki: doi-10.17576-jkukm-2024-36-1-14](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.17576-jkukm-2024-36-1-14/article.md)
2. <a id="ref-2"></a>Lu, Y., Li, H. “Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory.” *Applied Sciences*, 2019, 9(8), 1599. doi:[10.3390/app9081599](https://doi.org/10.3390/app9081599). Prior; ten self-recorded English digits, six speakers, random 80/20 division; 88.2% with attention, 84.9% CNN-LSTM. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho) [wiki: doi-10.3390-app9081599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app9081599/article.md)
3. <a id="ref-3"></a>Jeon, S., Kim, M. S. “Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications.” *Sensors*, 2022, 22(20), 7738. doi:[10.3390/s22207738](https://doi.org/10.3390/s22207738). Prior; self-recorded keywords, 40 speakers; audio-visual accuracy under synthesised noise with spreads. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/noise-robust-multimodal-audio-visual-speech-recognition-system-for-speech-based-interaction-appl) [wiki: doi-10.3390-s22207738](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22207738/article.md) [wiki: pmc-9609693-mavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9609693-mavsr/article.md)
4. <a id="ref-4"></a>Shashidhar, R., Patilkulkarni, S. “Integration of Audio video Speech Recognition using LSTM and Feed Forward Convolutional Neural Network.” *Research Square (preprint)*, 2021. doi:[10.21203/rs.3.rs-173380/v1](https://doi.org/10.21203/rs.3.rs-173380/v1). Prior; same group as the target's ref. Shashidhar et al. 2020; learned feed-forward audio-visual fusion, 92.38%. [wiki: doi-10.21203-rs.3.rs-173380-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-173380-v1/article.md)
5. <a id="ref-5"></a>Aripin, Setiawan, A. “Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network.” *Applied Computational Intelligence and Soft Computing*, 2024, 6479124. doi:[10.1155/2024/6479124](https://doi.org/10.1155/2024/6479124). Concurrent; self-recorded Indonesian words; LRCN; 95.42% on a separate 10% test set. [concurrent] [wiki: acisc-6479124-inlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acisc-6479124-inlip/article.md)
6. <a id="ref-6"></a>Jadczyk, T. “Audio-visual speech-processing system for Polish applicable to human-computer interaction.” *Computer Science (AGH)*, 2018, 19(1), 41-64. doi:[10.7494/csci.2018.19.1.2398](https://doi.org/10.7494/csci.2018.19.1.2398). Prior, cited by the target; 24 speakers, held-out speakers, audio-visual fusion tested from 30 dB to 0 dB SNR. [wiki: doi-10.7494-csci.2018.19.1.2398](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.7494-csci.2018.19.1.2398/article.md)

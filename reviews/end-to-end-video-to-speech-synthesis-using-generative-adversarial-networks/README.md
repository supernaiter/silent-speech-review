# End-to-End Video-To-Speech Synthesis using Generative Adversarial Networks

Rodrigo Mira, Konstantinos Vougioukas, Pingchuan Ma, Stavros Petridis, Björn W. Schuller, Maja Pantic. IEEE Transactions on Cybernetics 53(6), 3454-3466, 2023 (arXiv 2021). [doi:10.1109/TCYB.2022.3162495](https://doi.org/10.1109/TCYB.2022.3162495) · [arXiv:2104.13332](https://arxiv.org/abs/2104.13332)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Corpus speakers read aloud on camera | Paired AV corpus |  | ● Standard (No new action.) |
| M02 Teacher signal | Waveform and spectrogram critics; PASE, power, MFCC losses | Regression loss only | 11 of 12 | ● Standard (Critics cut WER on seen speakers only.) |
| M03 Train / calibrate | Supervised; loss weights tuned on GRID-4 validation | Supervised paired training |  | ● Standard (No adaptation.) |
| M04 Use-time act | Silent face video | Face or lip video |  | ● Standard (Offline clips.) |
| M05 Sensing | Mouth crop, 25 fps | Mouth crop |  | ● Standard (Mouth beats face (seen-speaker test only).) |
| M06 Decoding | ResNet-18, 2 BiGRU, waveform decoder | Intermediate representation, separate conversion | 11 of 12 | ▲ Ahead (Lowest WER on both GRID splits among re-scored systems.) |
| M07 Runtime aids | None | None |  | – Not applicable (No text or language model.) |
| M08 Output | 16 kHz waveform | Vocoded waveform |  | ● Standard (Follows from M06.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus transcripts | Corpus references |  | ● Standard (Standard references.) |
| M12 Evaluation | PESQ, STOI, MCD, ASR WER | Listener test | 7 of 12 | ▼ Behind (Realism claims untested by listeners.) |
| M13 Hardware & limits | 32 ms per 3 s, RTX 2080 Ti | Offline GPU |  | ● Standard (No device constraint.) |

</details>

## Verdict

At release (April 2021) [[1]](#ref-1) had the lowest GRID word error rate (WER) among video-to-speech systems scored with one recognizer: on four seen speakers 7.03% against 21.11% for the group's 2019 GAN [[2]](#ref-2) and 22.14% for Vid2Voc [[3]](#ref-3) (Table III), and 4.07% against Vid2Voc's 9.29% when re-scored [[4]](#ref-4); today it is 0.40 points behind the best, 3.67% from a cascade with about 3,500 hours of audio pre-training [[5]](#ref-5), and its re-scored 16.05% on unseen speakers is still the lowest<!--calc-->. The generator (M06) is ahead by result, not design: direct waveform output is the 2019 model's, and by elimination the new encoder carries most of the gain. The two-critic training (M02) is standard: as the authors note, the critics lower WER on seen speakers but not on unseen ones (§VII-A). Evaluation (M12) is behind: no listener test, so "remarkable realism" is unmeasured. No ablation isolates the new encoder (Table II), and the Vid2Voc baseline is weaker than its authors' samples [[4]](#ref-4).

## Against the field, component by component

### M06 Processing: video encoder and waveform generator

**Usual approach:** 11 of 12 classified earlier video-to-speech systems (13 prior, MyLipper unclassified; Appendix) predict an intermediate representation and convert it separately; [[2]](#ref-2) outputs the waveform directly. The paper keeps that route and replaces [[2]](#ref-2)'s five convolutional layers and GRU with a ResNet-18 and two bidirectional GRU layers (§I).

**State of the art:** GRID seen, 3.67% ([later], 2023), with audio pre-training and ground-truth audio in training, against this paper's 4.07% under one recognizer [[5]](#ref-5); GRID unseen, this paper's 16.05% is lowest, next 17.08% [[4]](#ref-4).

With one recognizer, the same speakers and split ratio, but each system's own test samples, the lead over the best earlier re-scored system is 5.22 points on seen speakers (4.07% against 9.29%) and 16.71 on unseen ones (16.05% against 32.76%) [[4]](#ref-4); with the paper's own recognizer the unseen lead is 23.13% against 37.10% (Table VII)<!--calc-->. Lip2Wav [[6]](#ref-6) was not re-scored (14.08% from a commercial recognizer); its STOI is higher (0.731 against 0.595; Table III). Training labels match [[2]](#ref-2): paired video and audio, no transcripts. Later, [[7]](#ref-7), [[8]](#ref-8) and SVTS [[9]](#ref-9) (all [later]) returned to spectrograms and vocoders; Facetron [[10]](#ref-10) ([concurrent]) and [[4]](#ref-4) keep waveforms. Verdict: ahead by result on matched GRID splits, carried by the encoder by elimination (below).

### M02 Training signal: waveform and spectrogram critics

**Usual approach:** 11 of 12 earlier systems use a regression loss only; [[2]](#ref-2) adds a Wasserstein waveform critic and a perceptual loss (Appendix). The paper adds a spectrogram critic and PASE, power and MFCC losses (§III).

**State of the art:** the 3.67% system [[5]](#ref-5) ([later], 2023) uses the group's later least-squares GAN with one waveform discriminator [[4]](#ref-4).

The second critic is new among the 12 (Appendix). Without both critics seen-speaker WER rises from 7.03% to 9.01% (Table II); on unseen speakers it is 22.82% against 23.13% (Table VI), as the authors note, while PESQ, STOI and MCD still improve with the critics (§VII-A). Verdict: standard: critic and perceptual loss are [[2]](#ref-2)'s, and the critics' WER gain does not repeat across splits.

### M12 Evaluation: no listener test

**Usual approach:** 7 of 12 earlier systems test the speech with listeners (Appendix), among them [[11]](#ref-11) and Lip2Wav [[6]](#ref-6). The paper uses objective metrics only, noting that none correlates highly with human perception (§V).

**State of the art:** on GRID, 30 raters gave a later system a naturalness score of 4.46 ± 0.07 of 5, against 4.82 for real speech [[12]](#ref-12) ([later], 2023).

This undoes the abstract's "remarkable realism" and the claim that realism "drastically improves when the critics are used" (§VI-A). On Lip2Wav's own videos, 15 raters gave the 2019 GAN this model extends 1.71 of 5 for naturalness, against 3.63 for Lip2Wav and 4.95 for real speech [[6]](#ref-6) (Table 6). Verdict: behind, against the best comparable work [[6]](#ref-6); seven earlier systems ran listener tests.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Corpus speakers read aloud on camera | Paired AV corpus | – | standard |
| M02 Training-only supervision | Waveform and spectrogram critics; PASE, power, MFCC losses | Regression loss only (11) | 3.67% WER, GRID 4 seen [[5]](#ref-5) | standard |
| M03 Training and adaptation | Supervised; loss weights tuned on GRID-4 validation | Supervised paired training | – | standard |
| M04 Use-time action | Silent face video | Face or lip video | – | standard |
| M05 Sensors | Mouth crop, 25 fps | Mouth crop | – | standard |
| M06 Processing and decoding | ResNet-18, 2 BiGRU, waveform decoder | Intermediate representation, separate conversion (11) | 3.67% WER, GRID 4 seen, audio pre-training [[5]](#ref-5) | ahead |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | 16 kHz waveform | Vocoded waveform | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus references | – | standard |
| M12 Evaluation | PESQ, STOI, MCD, ASR WER | Listener test (7) | Naturalness MOS 4.46, GRID [[12]](#ref-12) | behind |
| M13 Device and cost | 32 ms per 3 s, RTX 2080 Ti | Offline GPU | – | standard |

## Where the claims outrun the evidence

- Attribution: the run closest to [[2]](#ref-2)'s losses (PASE and critics) gives 9.71%, without critics 9.01% (Table II): the tested changes explain about 2.7 of the 14.08-point Table III gap to [[2]](#ref-2) (15.87 re-scored), leaving about 11.4 to the untested encoder<!--calc-->.
- Baselines: only first place survives re-scoring; Vid2Voc goes from 22.14% (Table III) to 9.29% on its authors' samples, passing the 2019 GAN (19.94%) [[4]](#ref-4).
- LRW: "the first end-to-end model to produce intelligible speech for LRW" holds for direct-waveform models only: Lip2Wav [[6]](#ref-6) reported 34.20% WER from a commercial recognizer; the 42.51% here is a word-classifier error, not comparable (Table VIII, §VIII-A).

## What the field needs next

- M06: the 2019 encoder with the new losses and critics, on both GRID splits.
- M12: listener transcription and naturalness tests on the critic ablation; all WERs from one recognizer.
- M02: the critic ablation over seeds on unseen speakers.

## Questions for the authors

- How many runs stand behind each table, and how was the checkpoint chosen?
- Were the Table III and VII values for [[2]](#ref-2) and [[3]](#ref-3) obtained by retraining on your splits?
- Does the PESQ resampling explain 2.10 here against 1.76 when re-scored [[4]](#ref-4)?

## Appendix: literature search

Target first public 2021-04 (arXiv v1, 27 April 2021; v1 and v3 give the same Table III, IV, VII and VIII values); prior means first public before 2020-10, [concurrent] 2020-10 to 2021-10, [later] after 2021-10; month from the arXiv id or earliest version; versions merged by real title. One population for all topics: 189 candidate entries (187 keyword-matched entries of the video-to-speech topic tables, one title match, one further version), each decided: 80 included and merged into 54 video-to-speech systems (12 prior, the target, 4 [concurrent], 37 [later]); 109 excluded (42 face or lip motion generation, 25 audio input at test, 17 other sensors, 12 other tasks, 6 recognition applications, 6 datasets, reviews or perception studies, 1 audio-visual coding). The target cites 12 video-to-speech systems: 11 are in the population; MyLipper (Kumar et al., IEEE ISM 2018, ref. 28) has no source text and counts as prior, unclassified (13 prior, 12 classified). Same-group prior: [[2]](#ref-2). Re-scored comparisons use the GRID recognizer at 0.1% WER on real audio [[4]](#ref-4), [[5]](#ref-5) on each system's own test samples (same speakers and split ratio; Lip2Wav not re-scored) unless a table of the target is named.

- M06, joint-end-to-end-lip-to-speech-training (topic table). Inclusion rule: prior video-to-speech synthesizers (lip or face video alone at test) classified in the text by waveform route: direct waveform output or an intermediate representation converted by a separate algorithm. Counts: slot-filled 7,345 and keyword matches 165 unique studies in the table. Prior, confirmed: intermediate representation 11 of 12 (LPC or LSP 3, STRAIGHT 2, WORLD 1, spectrogram with phase reconstruction 5); direct waveform 1 ([[2]](#ref-2)). [Concurrent] direct waveform: [[10]](#ref-10). Known-item recall 1.0 (11 of 11 cited systems with source text). Read in full: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5).
- M02, adversarial-loss-non-acoustic-to-speech (topic table). Inclusion rule: the same 12 prior systems classified by the training signal of the mapping network (regression only, adversarial critic, number and views of critics, perceptual loss); off-the-shelf GAN vocoders and speaker-adversarial losses excluded. Counts: slot-filled 31 and keyword matches 400 unique studies across non-acoustic signals in the table. Prior, confirmed: regression only 11 of 12; adversarial critic 1; two critics on different views 0; perceptual loss from a pretrained speech network 1. Known-item recall 1.0. Read in full: [[2]](#ref-2), [[4]](#ref-4).
- M12, video-to-speech-output-evaluation (topic table). Inclusion rule: the same 12 prior systems classified by whether people rate or transcribe the synthesized speech; PESQ mapped to an opinion score is not a listener test. Counts: slot-filled 6,960 and keyword matches 165 unique studies in the table. Prior, confirmed: listener test 7 of 12 ([[11]](#ref-11), [[13]](#ref-13), [[14]](#ref-14), [[6]](#ref-6), and the Le Cornu 2015, Hush-Hush and Lipper systems); objective metrics only 5. Known-item recall 1.0. Read in full: [[6]](#ref-6), Lipper, [[12]](#ref-12).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Mira, R., Vougioukas, K., Ma, P., Petridis, S., Schuller, B. W., Pantic, M. “End-to-End Video-to-Speech Synthesis Using Generative Adversarial Networks.” *IEEE Transactions on Cybernetics*, 2023, 53(6), 3454-3466. doi:[10.1109/TCYB.2022.3162495](https://doi.org/10.1109/TCYB.2022.3162495). arXiv:[2104.13332](https://arxiv.org/abs/2104.13332). Target. arXiv v1 27 Apr 2021, v3 15 Aug 2022. [wiki: arxiv-2104.13332](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.13332/article.md)
2. <a id="ref-2"></a>Vougioukas, K., Ma, P., Petridis, S., Pantic, M. “Video-Driven Speech Reconstruction Using Generative Adversarial Networks.” *Proc. Interspeech 2019*, 2019, 4125-4129. doi:[10.21437/Interspeech.2019-1445](https://doi.org/10.21437/Interspeech.2019-1445). arXiv:[1906.06301](https://arxiv.org/abs/1906.06301). Same-group prior: four of the six target authors. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/video-driven-speech-reconstruction-using-generative-adversarial-networks) [wiki: isca-vougioukas19_ganv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vougioukas19_ganv2s/article.md)
3. <a id="ref-3"></a>Michelsanti, D., Slizovskaia, O., Haro, G., Gómez, E., Tan, Z., Jensen, J. “Vocoder-Based Speech Synthesis from Silent Videos.” *Proc. Interspeech 2020*, 2020, 3530-3534. doi:[10.21437/Interspeech.2020-1026](https://doi.org/10.21437/Interspeech.2020-1026). arXiv:[2004.02541](https://arxiv.org/abs/2004.02541). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vocoder-based-speech-synthesis-from-silent-videos) [wiki: isca-michelsanti20-vid2voc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20-vid2voc/article.md) [wiki: isca-michelsanti20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20_interspeech/article.md)
4. <a id="ref-4"></a>Kefalas, T., Panagakis, Y., Pantic, M. “Large-Scale Unsupervised Audio Pre-Training for Video-to-Speech Synthesis.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 2255-2268. doi:[10.1109/TASLP.2024.3382500](https://doi.org/10.1109/TASLP.2024.3382500). arXiv:[2306.15464](https://arxiv.org/abs/2306.15464). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-unsupervised-audio-pre-training-for-video-to-speech-synthesis) [wiki: arxiv-2306.15464-v2apretrain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.15464-v2apretrain/article.md)
5. <a id="ref-5"></a>Kefalas, T., Panagakis, Y., Pantic, M. “Audio-visual video-to-speech synthesis with synthesized input audio.” *arXiv preprint*, 2023. arXiv:[2307.16584](https://arxiv.org/abs/2307.16584). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-video-to-speech-synthesis-with-synthesized-input-audio) [wiki: arxiv-2307.16584-av2acascade](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.16584-av2acascade/article.md)
6. <a id="ref-6"></a>Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. V. “Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2020, 13793-13802. doi:[10.1109/CVPR42600.2020.01381](https://doi.org/10.1109/CVPR42600.2020.01381). arXiv:[2005.08209](https://arxiv.org/abs/2005.08209). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis) [wiki: arxiv-2005.08209](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.08209/article.md) [wiki: cvf-prajwal20-lip2wav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-prajwal20-lip2wav/article.md)
7. <a id="ref-7"></a>Wang, D., Yang, S., Su, D., Liu, X., Yu, D., Meng, H. “VCVTS: Multi-Speaker Video-to-Speech Synthesis via Cross-Modal Knowledge Transfer from Voice Conversion.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022. doi:[10.1109/ICASSP43922.2022.9747427](https://doi.org/10.1109/ICASSP43922.2022.9747427). arXiv:[2202.09081](https://arxiv.org/abs/2202.09081). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vcvts-multi-speaker-video-to-speech-synthesis-via-cross-modal-knowledge-transfer-from-voice-conversion) [wiki: arxiv-2202.09081-vcvts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.09081-vcvts/article.md)
8. <a id="ref-8"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35(2), 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). [later] [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md) [wiki: doi-10.1109-tnnls.2022.3191677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnnls.2022.3191677/article.md)
9. <a id="ref-9"></a>Mira, R., Haliassos, A., Petridis, S., Schuller, B. W., Pantic, M. “SVTS: Scalable Video-to-Speech Synthesis.” *Proc. Interspeech 2022*, 2022, 1836-1840. doi:[10.21437/Interspeech.2022-10770](https://doi.org/10.21437/Interspeech.2022-10770). arXiv:[2205.02058](https://arxiv.org/abs/2205.02058). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/svts-scalable-video-to-speech-synthesis) [wiki: arxiv-2205.02058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.02058/article.md)
10. <a id="ref-10"></a>Um, S., Kim, J., Lee, J., Kang, H. “Facetron: A Multi-Speaker Face-to-Speech Model Based on Cross-Modal Latent Representations.” *Proc. 31st European Signal Processing Conference (EUSIPCO)*, 2023, 281-285. doi:[10.23919/EUSIPCO58844.2023.10290115](https://doi.org/10.23919/EUSIPCO58844.2023.10290115). arXiv:[2107.12003](https://arxiv.org/abs/2107.12003). [concurrent] [wiki: arxiv-2107.12003](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.12003/article.md)
11. <a id="ref-11"></a>Le Cornu, T., Milner, B. “Generating Intelligible Audio Speech From Visual Speech.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(9), 1751-1761. doi:[10.1109/TASLP.2017.2716178](https://doi.org/10.1109/TASLP.2017.2716178). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generating-intelligible-audio-speech-from-visual-speech) [wiki: doi-10.1109-taslp.2017.2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2716178/article.md) [wiki: doi-10.1109-taslp-2017-2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2716178/article.md)
12. <a id="ref-12"></a>Kim, J., Kim, J., Chung, J. S. “Let There Be Sound: Reconstructing High Quality Speech from Silent Videos.” *Proc. AAAI Conference on Artificial Intelligence*, 2024, 38(3), 2759-2767. doi:[10.1609/aaai.v38i3.28055](https://doi.org/10.1609/aaai.v38i3.28055). arXiv:[2308.15256](https://arxiv.org/abs/2308.15256). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/let-there-be-sound-reconstructing-high-quality-speech-from-silent-videos) [wiki: arxiv-2308.15256](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.15256/article.md)
13. <a id="ref-13"></a>Ephrat, A., Peleg, S. “Vid2speech: Speech Reconstruction from Silent Video.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 5095-5099. doi:[10.1109/ICASSP.2017.7953127](https://doi.org/10.1109/ICASSP.2017.7953127). arXiv:[1701.00495](https://arxiv.org/abs/1701.00495). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vid2speech-speech-reconstruction-from-silent-video) [wiki: arxiv-1701.00495](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.00495/article.md)
14. <a id="ref-14"></a>Akbari, H., Arora, H., Cao, L., Mesgarani, N. “Lip2Audspec: Speech Reconstruction from Silent Lip Movements Video.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 2516-2520. doi:[10.1109/ICASSP.2018.8461856](https://doi.org/10.1109/ICASSP.2018.8461856). arXiv:[1710.09798](https://arxiv.org/abs/1710.09798). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip2audspec-speech-reconstruction-from-silent-lip-movements-video) [wiki: arxiv-1710.09798](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.09798/article.md)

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
- [`components/M02/adversarial-loss-non-acoustic-to-speech.csv`](../../components/M02/adversarial-loss-non-acoustic-to-speech.csv): M02 topic "adversarial-loss-non-acoustic-to-speech", every candidate paper with its decision (31 slot-filled, 400 pattern match, usual design in 129, 3 read in full)
- [`components/M06/joint-end-to-end-lip-to-speech-training.csv`](../../components/M06/joint-end-to-end-lip-to-speech-training.csv): M06 topic "joint-end-to-end-lip-to-speech-training", every candidate paper with its decision (7345 slot-filled, 165 pattern match, usual design in 15, 3 read in full)
- [`components/M12/video-to-speech-output-evaluation.csv`](../../components/M12/video-to-speech-output-evaluation.csv): M12 topic "video-to-speech-output-evaluation", every candidate paper with its decision (6960 slot-filled, 165 pattern match, usual design in 83, 5 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC and Efficient Conformer back-ends: standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech and modality dropout are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder: standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/) (2023). Cross-attention with a bottleneck and AV contrastive alignment are standard; the Transformer baseline trails the published from-scratch row, cutting its noisy gain to 9.8%.
- [High-Quality Automatic Voice Over with Accurate Alignment: Supervision through Self-Supervised Discrete Speech Units](../high-quality-automatic-voice-over-with-accurate-alignment-supervision-through-self-supervised-discrete-speech-units/) (2023). An automatic voice-over system that supervises alignment by predicting self-supervised discrete speech units from text and lip video, improving lip-sync and speech quality on a single-speaker dataset. Not an SSI paper.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

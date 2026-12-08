# Lip-to-Speech Synthesis in the Wild with Multi-task Learning

Kim, M., Hong, J., Ro, Y. M. · ICASSP 2023 · 2023 · [DOI:10.1109/ICASSP49357.2023.10095582](https://doi.org/10.1109/ICASSP49357.2023.10095582) · [arXiv:2302.08841](https://arxiv.org/abs/2302.08841)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt read speech video, paired audio | Recorded overt speech video |  | ● Standard (LRS2, LRS3, LRW recordings.) |
| M02 Teacher signal | CTC on visual features + pretrained-ASR feature loss | Acoustic targets only (2 text loss, 2 SSL feature loss) | 20 of 24 | ● Standard (Both designs prior; one LRS2 test, no spread.) |
| M03 Train / calibrate | Runs not stated; ASR loss switched on late | Single training schedule, runs rarely stated |  | ● Standard (No spread reported; checkpoint by validation STOI in code.) |
| M04 Use-time act | Overt speech, audio muted | Overt speech video |  | ● Standard (Audio muted at test.) |
| M05 Sensing | 112 x 112 grayscale lip crop | Lip or face crop |  | ● Standard (Lip-reading front-end lineage.) |
| M06 Decoding | ResNet18 + conformer, deeper 1D-conv synthesizer | Encoder plus spectrogram decoder |  | ● Standard (Synthesizer depth change, 75.32% vs 76.40% WER.) |
| M07 Runtime aids | 0.5 s clip of the scored utterance itself | No use-time speaker input (4 audio, 2 face or video) | 18 of 24 | ● Standard (Audio reference has precedent (SVTS on LRW); disclosed as same-speaker clip.) |
| M08 Output | Mel spectrogram, Griffin-Lim | Spectrogram plus vocoder |  | ● Standard (Griffin-Lim waveform.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus transcripts and audio | Corpus references |  | ● Standard (LRS2 test speaker overlap not stated.) |
| M12 Evaluation | STOI, ESTOI, PESQ, WER (unnamed ASR) | Listener test (14 of 24 prior) | 14 of 24 | ▼ Behind (No listener test, no spread, recognizer unnamed.) |
| M13 Hardware & limits | Offline, no hardware stated | Offline |  | – Not applicable (Offline study.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes training-only supervision (M02), adding a CTC text loss and a pretrained-ASR feature loss; M02 and the speaker embedding (M07) are standard and evaluation (M12) is behind. Both loss types predate it [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4); Sec. 3.1 lists its references 2 and 5 only as depending on the reconstruction loss, omitting their perceptual loss through a pretrained self-supervised speech encoder. Under one named recognizer the LRS2 lead over SVTS falls from 33.37 to 13.6 points against a stronger SVTS model; on LRS3 it is 12.2 ([concurrent] [[5]](#ref-5)) and 25.0 in a re-test ([concurrent] [[6]](#ref-6)) (inference). Listeners do not hear a gain: LRS3 intelligibility is 2.29 against SVTS 2.35 [[5]](#ref-5) and 2.21 against 2.17 [[6]](#ref-6). The speaker clip, disclosed as same-speaker audio (Sec. 4.2.2), is the scored utterance's own first 0.5 s (released test.py), unlike video-only baselines.

## Against the field, component by component

### M02 Training-only supervision: CTC on visual features and ASR feature matching

**Usual approach:** Of 24 prior video-to-speech systems (pattern match; 1 same-group system unclassified, Appendix), 20 train on acoustic targets alone, 2 add a text loss on the visual encoder (jointly in vid2voc [[2]](#ref-2), as CTC pretraining in Facetron [[7]](#ref-7)), 2 a feature loss through a pretrained self-supervised speech encoder, none an ASR [[3]](#ref-3), [[4]](#ref-4), and 0 both. The paper combines both, with an ASR as the encoder (Sec. 3.1, 3.2).

**State of the art:** Under one recognizer (Ma et al. 2021, SVTS unseen-speaker LRS3 split), text-free speech-unit targets reach 50.2% WER against this paper's 65.8% ([concurrent]) [[5]](#ref-5); V2SFlow-A, adding an AV-HuBERT encoder and HiFi-GAN, reaches 28.5% (2024, [later]) [[8]](#ref-8).

vid2voc's CTC loss raised speaker-dependent GRID ESTOI only from 0.448 to 0.455 [[2]](#ref-2); here ESTOI rose from 0.291 to 0.312 and WER fell from 93.91% to 76.40% on LRS2 (Table 1). Mira et al. "experimented with multiple ASR models as feature extractors, but we found that they also did not improve results" (Sec. III) [[4]](#ref-4); the paper tests no alternative. Its text-free row (84.27%) also carries the synthesizer and embedding changes, so the "about 10%" credited to output-level supervision (Sec. 4.3) is not isolated (inference). Verdict: standard.

### M07 Lexicon and LM: speaker embedding from the scored utterance

**Usual approach:** Of 24 prior systems (pattern match), 18 use no speaker input at use time, 2 a face- or video-derived embedding and 4 reference audio; SVTS takes another clip of the same speaker, but on LRW the test clip's own audio, as earlier LRW systems did (Sec. 3.1) [[9]](#ref-9). The paper trains a three-layer encoder on a 0.5 s clip (Sec. 3.3, 4.2.2).

**State of the art:** V2SFlow-A reports 0.851 speaker-embedding cosine similarity on LRS3 unseen speakers (2024, [later]) [[8]](#ref-8); this paper reports none.

Sec. 4.2.2 discloses a "random short audio clip of the same speaker"; test.py, and validation for checkpoint choice (train.py), encode the first 50 mel frames of the scored utterance. This favours intrusive metrics over the video-only VCA-GAN baseline, and the 6.52-point gain credited to moving the embedding (Table 1) has no control (inference). Verdict: standard, since audio and test-clip references both have precedent.

### M12 Evaluation: unnamed WER recognizer, no listener test

**Usual approach:** Of 24 prior systems (pattern match, Appendix), 14 run a listener test, most on constrained corpora such as GRID; Lip2Wav's 15 participants rated unconstrained speech [[10]](#ref-10). 11 report ASR WER (mentions included); 0 repeated runs. The paper's WER recognizer is described only as different from the training ASR (Sec. 4.2.4).

**State of the art:** LipVoicer (2023 preprint, [concurrent]) re-tested this paper with a public ASR (1.0% WER on real LRS3) and 16 annotators per sample: LRS3 WER 57.4% against SVTS 82.4%, intelligibility 2.21 against 2.17 [[6]](#ref-6).

Baselines were retrained on LRS2 (Sec. 4.4); the LRS3 rows' source is not stated, and the released test script scores no WER. Verdict: behind (14 of 24 priors ran a listener test; closest: Lip2Wav [[10]](#ref-10)).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read speech video, paired audio | Recorded overt speech video | – | standard |
| M02 Training-only supervision | CTC on visual features + pretrained-ASR feature loss | Acoustic targets only (2 text loss, 2 SSL feature loss) (pattern match 20) | [[8]](#ref-8) (2024): LRS3 WER 28.5% with AV-HuBERT and HiFi-GAN; speech units 50.2% vs 65.8% here, same ASR | standard |
| M03 Training and adaptation | Runs not stated; ASR loss switched on late | Single training schedule, runs rarely stated | – | standard |
| M04 Use-time action | Overt speech, audio muted | Overt speech video | – | standard |
| M05 Sensors | 112 x 112 grayscale lip crop | Lip or face crop | – | standard |
| M06 Processing and decoding | ResNet18 + conformer, deeper 1D-conv synthesizer | Encoder plus spectrogram decoder | – | standard |
| M07 Lexicon and LM | 0.5 s clip of the scored utterance itself | No use-time speaker input (4 audio, 2 face or video) (pattern match 18) | [[8]](#ref-8) (2024): SECS 0.851 (none reported here) | standard |
| M08 Output | Mel spectrogram, Griffin-Lim | Spectrogram plus vocoder | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus transcripts and audio | Corpus references | – | standard |
| M12 Evaluation | STOI, ESTOI, PESQ, WER (unnamed ASR) | Listener test (14 of 24 prior) (pattern match 14) | [[6]](#ref-6) (2023 preprint): LRS3 WER 57.4% vs SVTS 82.4%; LRS3 MOS 2.21 vs 2.17 | behind |
| M13 Device and cost | Offline, no hardware stated | Offline | – | not applicable |

## Where the claims outrun the evidence

- Attribution. Sec. 3.1 says its references 2 and 5 "depend on the reconstruction loss"; both also use a pretrained-encoder perceptual loss [[3]](#ref-3), [[4]](#ref-4), and its reference 3 trained a CTC decoder jointly [[2]](#ref-2).
- Lip reading. "Comparable performance with the visual speech recognition tasks" (Sec. 4.3) rests on a 2018 system at about 65% WER; its reference 9 had reached 37.9% on LRS2 [[11]](#ref-11).
- Introduction versus Table 4. "The lowest Word Error Rates" (Sec. 1) fails on LRW, 13.86% against SVTS 12.53% (Table 4), which Sec. 4.4 calls comparable.

## What the field needs next

- M02: text, speech-unit and self-supervised losses on one architecture, several seeds, an independent recognizer.
- M07: WER and speaker similarity with a reference from another utterance, and with none.
- M12: a listener test and a named public recognizer, with released baselines.

## Questions for the authors

- Which recognizer scored WER, and did it share training audio with the supervising ASR?
- How does WER change with a speaker reference from another utterance, or none, and over how many runs?

## Appendix: literature search

Population for every topic: 188 candidate folders (the 165-study pattern population of the published video-to-speech tables, plus video-to-speech titles from the ledger), each with an include or exclude decision; 79 folders included and merged by ledger key and real title into 54 systems: the target, 23 prior (first public before 2022-08), 11 [concurrent] (2022-08 to 2023-08) and 19 [later]; 109 folders excluded (42 face or lip motion generation, 25 audio input at test, 17 other sensors, 12 other tasks, 6 recognition or lip-reading applications, 6 datasets, reviews or perception studies, 1 audio-visual coding). Dated against the target's first public month, 2023-02 (arXiv v1). Two same-group earlier systems are added: VisageSynTalk 2022 [[12]](#ref-12), classified from its arXiv text (video-derived speaker identity, a GRID listener test with 16 participants, no text or speech-network loss), giving 24 prior systems; Hong et al. 2021, the target's reference 17 [[13]](#ref-13), is closed access and unclassified (24 of 25 classified). The group's VCA-GAN [[14]](#ref-14) and memory-bridging system are among the 24. Counts are full-text pattern matches with reference lists removed; prior design counts are classified in the text, [concurrent] and [later] counts include mentions. Known-item recall 0.875 (7 of 8 video-to-speech systems the target cites; missed: its reference 17).

**M02, text-supervision-in-video-to-speech-training.** Inclusion rule: training-only content supervision beyond the acoustic target, either a text loss on the visual encoder or shared features, or a loss matching generated and real speech in a pretrained speech network; recognizers used only for scoring, cascaded lip-reading back-ends and text at inference do not count. Known-item recall 0.875 for the target's cited systems; 1.0 on the topic's published seed set. Slot-filled M02: 31 unique studies; pattern match 165 unique studies. Prior (24): text loss 2 (7 hits, 5 mentions or other uses), self-supervised encoder feature loss 2 (3 hits), both 0, neither 20. [Concurrent] (11): text-loss pattern 5, feature-loss pattern 4. [Later] (19): 5 and 4. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4); Sec. IV-A of [[7]](#ref-7); state of the art [[8]](#ref-8), [[5]](#ref-5).

**M07, reference-speaker-conditioning-at-inference.** Inclusion rule: speaker information supplied at use time (reference-audio embedding, face-derived embedding, none) and, for audio, whether the clip comes from another utterance or the test utterance. Slot-filled M07: 119 unique studies; pattern match 165 unique studies. Prior (24): reference audio 4 (7 hits), face- or video-derived 2, none 18. [Concurrent] (11): reference-audio pattern 10. [Later] (19): 13. Known-item recall 0.875 for the target's cited systems; 1.0 on the topic's published seed set. Read in full: [[9]](#ref-9); same-group [[12]](#ref-12); state of the art [[8]](#ref-8).

**M12, video-to-speech-output-evaluation.** Inclusion rule: listener or opinion-score test, ASR WER on the output with the recognizer named, repeated runs; PESQ reported as an automatic opinion score is not a listener test. Known-item recall 0.875 for the target's cited systems; 1.0 on the topic's published seed set. Slot-filled M12: 6,960 unique studies; pattern match 165 unique studies. Prior (24): listener test 14 (17 hits plus VisageSynTalk), ASR WER pattern 11, repeated runs 0. [Concurrent] (11): listener-test pattern 10, WER 9, repeated runs 0. [Later] (19): 14, 17 and 0. Read in full: [[14]](#ref-14), Sec. 6.3 of [[10]](#ref-10); state of the art [[6]](#ref-6), [[5]](#ref-5); lip-reading point [[11]](#ref-11).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kim, M., Hong, J., Ro, Y. M. “Lip-to-Speech Synthesis in the Wild with Multi-task Learning.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095582](https://doi.org/10.1109/ICASSP49357.2023.10095582). arXiv:[2302.08841](https://arxiv.org/abs/2302.08841). Target. Read as arXiv v1 (17 Feb 2023); DOI confirmed on Crossref. [wiki: arxiv-2302.08841](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08841/article.md)
2. <a id="ref-2"></a>Michelsanti, D., Slizovskaia, O., Haro, G., Gómez, E., Tan, Z., Jensen, J. “Vocoder-Based Speech Synthesis from Silent Videos.” *Proc. Interspeech 2020*, 2020, 3530-3534. doi:[10.21437/Interspeech.2020-1026](https://doi.org/10.21437/Interspeech.2020-1026). arXiv:[2004.02541](https://arxiv.org/abs/2004.02541). Prior; deciding prior for M02 (CTC text decoder trained jointly). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vocoder-based-speech-synthesis-from-silent-videos) [wiki: isca-michelsanti20-vid2voc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20-vid2voc/article.md) [wiki: isca-michelsanti20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20_interspeech/article.md)
3. <a id="ref-3"></a>Vougioukas, K., Ma, P., Petridis, S., Pantic, M. “Video-Driven Speech Reconstruction Using Generative Adversarial Networks.” *Proc. Interspeech 2019*, 2019, 4125-4129. doi:[10.21437/Interspeech.2019-1445](https://doi.org/10.21437/Interspeech.2019-1445). arXiv:[1906.06301](https://arxiv.org/abs/1906.06301). Prior; deciding prior for M02 (perceptual loss through a pretrained self-supervised speech encoder, plus L1 reconstruction). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/video-driven-speech-reconstruction-using-generative-adversarial-networks) [wiki: isca-vougioukas19_ganv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vougioukas19_ganv2s/article.md)
4. <a id="ref-4"></a>Mira, R., Vougioukas, K., Ma, P., Petridis, S., Schuller, B. W., Pantic, M. “End-to-End Video-to-Speech Synthesis Using Generative Adversarial Networks.” *IEEE Transactions on Cybernetics*, 2023, 53(6), 3454-3466. doi:[10.1109/TCYB.2022.3162495](https://doi.org/10.1109/TCYB.2022.3162495). arXiv:[2104.13332](https://arxiv.org/abs/2104.13332). Prior; deciding prior for M02 (PASE perceptual loss plus L1 losses; ASR extractors tried without gain). [wiki: arxiv-2104.13332](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.13332/article.md)
5. <a id="ref-5"></a>Choi, J., Kim, M., Ro, Y. M. “Intelligible Lip-to-Speech Synthesis with Speech Units.” *Proc. Interspeech 2023*, 2023, 4349-4353. doi:[10.21437/Interspeech.2023-194](https://doi.org/10.21437/Interspeech.2023-194). arXiv:[2305.19603](https://arxiv.org/abs/2305.19603). [concurrent]; same group; re-scores the target under one named ASR. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/intelligible-lip-to-speech-synthesis-with-speech-units) [wiki: arxiv-2305.19603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.19603/article.md) [wiki: isca-choi23-liptospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23-liptospeech/article.md) [wiki: isca-choi23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23_interspeech/article.md)
6. <a id="ref-6"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). [concurrent] (first public 2023-06, ICLR 2024); independent re-test of the target. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
7. <a id="ref-7"></a>Um, S., Kim, J., Lee, J., Kang, H. “Facetron: A Multi-Speaker Face-to-Speech Model Based on Cross-Modal Latent Representations.” *2023 31st European Signal Processing Conference (EUSIPCO)*, 2023, 281-285. doi:[10.23919/EUSIPCO58844.2023.10290115](https://doi.org/10.23919/EUSIPCO58844.2023.10290115). arXiv:[2107.12003](https://arxiv.org/abs/2107.12003). Prior; lip encoder pretrained with CTC before synthesis. [wiki: arxiv-2107.12003](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.12003/article.md)
8. <a id="ref-8"></a>Choi, J., Kim, J., Li, J., Chung, J. S., Liu, S. “V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow.” *arXiv preprint*, 2024. arXiv:[2411.19486](https://arxiv.org/abs/2411.19486). [later]; state of the art on LRS3 unseen speakers. [later] [wiki: arxiv-2411.19486](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.19486/article.md)
9. <a id="ref-9"></a>Mira, R., Haliassos, A., Petridis, S., Schuller, B. W., Pantic, M. “SVTS: Scalable Video-to-Speech Synthesis.” *Proc. Interspeech 2022*, 2022, 1836-1840. doi:[10.21437/Interspeech.2022-10770](https://doi.org/10.21437/Interspeech.2022-10770). arXiv:[2205.02058](https://arxiv.org/abs/2205.02058). Prior; the target's baseline; on LRW takes the speaker embedding from the test clip's own audio. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/svts-scalable-video-to-speech-synthesis) [wiki: arxiv-2205.02058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.02058/article.md)
10. <a id="ref-10"></a>Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. V. “Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis.” *2020 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2020, 13793-13802. doi:[10.1109/CVPR42600.2020.01381](https://doi.org/10.1109/CVPR42600.2020.01381). arXiv:[2005.08209](https://arxiv.org/abs/2005.08209). Prior; listener test on unconstrained single-speaker speech. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis) [wiki: arxiv-2005.08209](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.08209/article.md) [wiki: cvf-prajwal20-lip2wav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-prajwal20-lip2wav/article.md)
11. <a id="ref-11"></a>Ma, P., Petridis, S., Pantic, M. “End-To-End Audio-Visual Speech Recognition with Conformers.” *ICASSP 2021 - 2021 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; the target's reference 9; LRS2 visual-only WER. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
12. <a id="ref-12"></a>Hong, J., Kim, M., Ro, Y. M. “VisageSynTalk: Unseen Speaker Video-to-Speech Synthesis via Speech-Visage Feature Selection.” *Computer Vision - ECCV 2022, Lecture Notes in Computer Science*, 2022, 452-468. doi:[10.1007/978-3-031-20059-5_26](https://doi.org/10.1007/978-3-031-20059-5_26). arXiv:[2206.07458](https://arxiv.org/abs/2206.07458). Prior; same group; classified from arXiv 2206.07458 (video-derived speaker identity, MOS test, no text loss). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visagesyntalk-unseen-speaker-video-to-speech-synthesis-via-speech-visage-feature-selection)
13. <a id="ref-13"></a>Hong, J., Kim, M., Park, S. J., Ro, Y. M. “Speech Reconstruction With Reminiscent Sound Via Visual Voice Memory.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2021, 29, 3654-3667. doi:[10.1109/TASLP.2021.3126925](https://doi.org/10.1109/TASLP.2021.3126925). Prior; same group; the target's reference 17; closed access, unclassified.
14. <a id="ref-14"></a>Kim, M., Hong, J., Ro, Y. M. “Lip to Speech Synthesis with Visual Context Attentional GAN.” *35th Conference on Neural Information Processing Systems (NeurIPS 2021)*, 2021. arXiv:[2204.01726](https://arxiv.org/abs/2204.01726). Prior; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-with-visual-context-attentional-gan) [wiki: arxiv-2204.01726](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01726/article.md)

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
- [`components/M02/text-supervision-in-video-to-speech-training.csv`](../../components/M02/text-supervision-in-video-to-speech-training.csv): M02 topic "text-supervision-in-video-to-speech-training", every candidate paper with its decision (31 slot-filled, 165 pattern match, usual design in 31, 4 read in full)
- [`components/M07/reference-speaker-conditioning-at-inference.csv`](../../components/M07/reference-speaker-conditioning-at-inference.csv): M07 topic "reference-speaker-conditioning-at-inference", every candidate paper with its decision (119 slot-filled, 165 pattern match, usual design in 21, 3 read in full)
- [`components/M12/video-to-speech-output-evaluation.csv`](../../components/M12/video-to-speech-output-evaluation.csv): M12 topic "video-to-speech-output-evaluation", every candidate paper with its decision (6960 slot-filled, 165 pattern match, usual design in 83, 5 read in full)


## More reviews in Lip & face video

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC (M02) and Efficient Conformer back-ends (M06): standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech (M06) and modality dropout (M03) are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels (M02) are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder (M03): standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [High-Quality Automatic Voice Over with Accurate Alignment: Supervision through Self-Supervised Discrete Speech Units](../high-quality-automatic-voice-over-with-accurate-alignment-supervision-through-self-supervised-discrete-speech-units/) (2023). An automatic voice-over system that supervises alignment by predicting self-supervised discrete speech units from text and lip video, improving lip-sync and speech quality on a single-speaker dataset. Not an SSI paper.
- [Improving the Gap in Visual Speech Recognition Between Normal and Silent Speech Based on Metric Learning](../improving-the-gap-in-visual-speech-recognition-between-normal-and-silent-speech-based-on-metric-learning/) (2023). Joint normal-silent training does most of the gap closing; the viseme KL terms add 0.93 WER points with no run count reported, so the metric-learning gain is not established.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

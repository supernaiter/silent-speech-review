# Lip-to-Speech Synthesis in the Wild with Multi-task Learning

Kim, M., Hong, J., Ro, Y. M. · ICASSP 2023 · 2023 · [DOI:10.1109/ICASSP49357.2023.10095582](https://doi.org/10.1109/ICASSP49357.2023.10095582) · [arXiv:2302.08841](https://arxiv.org/abs/2302.08841)

## Verdict

The paper [[1]](#ref-1) changes training-only supervision (M02), adding a CTC text loss and a frozen-ASR feature loss; M02 and the speaker embedding (M07) are standard and evaluation (M12) is behind. Both losses predate it in video-to-speech [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), so the statement that its references 2 and 5 "depend on the reconstruction loss" (Sec. 3.1) is wrong. Under independent recognizers the lead over SVTS shrinks from 33.37 points on LRS2 in the authors' table to 13.6 ([concurrent] [[5]](#ref-5)) and to 25.0 on LRS3 ([concurrent] [[6]](#ref-6)) (inference). At test the speaker embedding comes from the first 0.5 s of the test utterance's own audio (released test.py), so the reported system is not video-only.

## Against the field, component by component

### M02 Training-only supervision: CTC on visual features and frozen-ASR feature matching

**Usual approach:** Of 23 prior video-to-speech systems (pattern match, hits checked; 2 same-group systems unclassified, Appendix), 19 train on acoustic targets alone, 2 add a text loss on the visual features [[2]](#ref-2), [[7]](#ref-7), 2 a feature loss through a frozen pretrained speech network [[3]](#ref-3), [[4]](#ref-4), and 0 both. The paper combines a CTC loss on the conformer output with an MSE between frozen-ASR features of generated and real speech (Sec. 3.1, 3.2).

**State of the art:** V2SFlow-A reaches 28.5% LRS3 WER (2024, [later]; SVTS unseen-speaker split, ASR of Ma et al. 2021, audio-derived speaker embedding) [[8]](#ref-8); this paper scores 65.8% under the same recognizer [[5]](#ref-5).

In vid2voc the CTC loss raised GRID ESTOI only from 0.448 to 0.455 (Table 3) [[2]](#ref-2); this paper shows the loss at LRS2 scale, 93.91% to 76.40% WER (Table 1). Mira et al. "experimented with multiple ASR models as feature extractors, but we found that they also did not improve results" (Sec. III) [[4]](#ref-4). The paper tests no alternative extractor; its effect, 68.80% to 60.54%, is one LRS2 comparison with no spread reported (Table 1). Verdict: standard.

### M07 Lexicon and auxiliary information: speaker embedding from the test utterance

**Usual approach:** Of the 23 prior systems (pattern match, hits checked), 18 use no speaker input at use time, 1 a face-derived embedding and 4 an embedding from reference audio, SVTS from another clip of the same speaker [[9]](#ref-9). The paper trains a three-layer encoder jointly on a 0.5 s clip (Sec. 3.3, 4.2.2).

**State of the art:** V2SFlow-A reports 0.851 speaker-embedding cosine similarity on LRS3 unseen speakers (2024, [later]) [[8]](#ref-8); this paper reports no speaker-similarity measure.

The text says "random short audio clip of the same speaker" (Sec. 4.2.2), but test.py encodes the first 50 mel frames of the test utterance's own audio. A reference sharing voice, channel and first words with the scoring target favours STOI, ESTOI and PESQ, and the 6.52-point WER gain credited to the new embedding has no control (Table 1) (inference). Verdict: standard.

### M12 Evaluation: unnamed WER recognizer, no listener test

**Usual approach:** Of the 23 prior systems (pattern match, Appendix), 13 run a listener test (hits checked), among them the group's VCA-GAN with 12 participants [[10]](#ref-10); 11 report ASR WER (mentions included); 0 report repeated runs. The paper reports STOI, ESTOI, PESQ and WER from a recognizer described only as different from the training ASR (Sec. 4.2.4), with no listener test.

**State of the art:** LipVoicer (2023, [concurrent]) re-tested this paper with a public ASR (1.0% WER on real LRS3): 57.4% against SVTS 82.4%, and an LRS2 intelligibility score of 2.07 against 4.33 for ground truth [[6]](#ref-6).

The authors retrained both baselines (Sec. 4.4) and the released test script scores no WER. Verdict: behind: 13 of 23 prior systems ran a listener test, the best comparable being VCA-GAN [[10]](#ref-10).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read speech video, paired audio | Recorded overt speech video | – | standard |
| M02 Training-only supervision | CTC on visual features + frozen-ASR feature loss | Acoustic targets only (2 text loss, 2 feature loss) (pattern match 19) | [[8]](#ref-8) (2024): LRS3 WER 28.5% (this paper 65.8%, same ASR) | standard |
| M03 Training and adaptation | One run per setting; ASR loss switched on late | Single training run | – | standard |
| M04 Use-time action | Overt speech, audio muted | Overt speech video | – | standard |
| M05 Sensors | 112 x 112 grayscale lip crop | Lip or face crop | – | standard |
| M06 Processing and decoding | ResNet18 + conformer, deeper 1D-conv synthesizer | Encoder plus spectrogram decoder | – | standard |
| M07 Lexicon and LM | 0.5 s clip of the test utterance itself | No use-time speaker input (4 audio reference) (pattern match 18) | [[8]](#ref-8) (2024): SECS 0.851 (none reported here) | standard |
| M08 Output | Mel spectrogram, Griffin-Lim | Spectrogram plus vocoder | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus transcripts and audio | Corpus references | – | standard |
| M12 Evaluation | STOI, ESTOI, PESQ, WER (unnamed ASR) | Listener test (13 of 23 prior) (pattern match 13) | [[6]](#ref-6) (2023): re-test LRS3 WER 57.4%, MOS 2.07 | behind |
| M13 Device and cost | Offline, no hardware stated | Offline | – | not applicable |

## Where the claims outrun the evidence

- Attribution. Sec. 3.1 lists its references 2 and 5 among works that "depend on the reconstruction loss", yet both train with a frozen speech-encoder feature loss [[3]](#ref-3), [[4]](#ref-4); its reference 3 trained a CTC decoder jointly [[2]](#ref-2).
- Baseline strength. Table 1 isolates each loss on LRS2 only, one value per row, against an SVTS the authors trained (Sec. 4.4); re-scored with one named recognizer, the LRS2 gap is 71.4% against 57.8% ([concurrent] [[5]](#ref-5)).
- Lip reading. "Comparable performance with the visual speech recognition tasks" (Sec. 4.3) rests on a 2018 system at about 65% WER; LipVoicer's lip reader reaches 14.6% on LRS2 ([concurrent] [[6]](#ref-6)).
- Abstract versus Table 4. "The lowest Word Error Rates" (Abstract) fails on LRW, 13.86% against SVTS 12.53% (Table 4).

## What the field needs next

- M02: text, speech-unit and self-supervised feature losses on one architecture, three or more seeds, an independent scoring recognizer.
- M07: WER and speaker similarity with a reference from another utterance of the same speaker, and with none.
- M12: a listener test and WER under a named public recognizer, with baselines from released checkpoints.

## Questions for the authors

- Which recognizer scored WER, and was it trained on the same audio as the supervising ASR?
- Is the test-time speaker reference the first 0.5 s of the test utterance, as in test.py, and how does WER change with another utterance or none?
- How many runs stand behind each table entry, and was the checkpoint chosen by validation STOI, as in the code?

## Appendix: literature search

Population for every topic: 188 candidate folders (the 165-study pattern population of the published video-to-speech tables, plus video-to-speech titles from the index), each with an include or exclude decision; 79 folders included and merged by ledger key and real title into 54 systems: the target, 23 prior (first public before 2022-08), 11 [concurrent] (2022-08 to 2023-08) and 19 [later]; 109 folders excluded (42 face or lip motion generation, 25 audio input at test, 17 other sensors, 12 other tasks, 7 recognition or lip-reading applications, 7 datasets, reviews or perception studies, 1 audio-visual coding). Dated against the target's first public month, 2023-02 (arXiv v1). Two same-group earlier systems are unclassified: Hong et al. 2021, the target's reference 17 [[11]](#ref-11), and VisageSynTalk 2022 [[12]](#ref-12); the group's VCA-GAN [[10]](#ref-10) and memory-bridging system are among the 23. Counts are full-text pattern matches with reference lists removed; prior hits are checked in text, [concurrent] and [later] counts include mentions. Known-item recall 1.0 (7 of 7: the video-to-speech systems the target cites).

**M02, text-supervision-in-video-to-speech-training.** Inclusion rule: training-only content supervision beyond the acoustic target, either a text loss on the visual encoder or shared features, or a loss matching generated and real speech in a frozen pretrained speech network; recognizers used only for scoring, cascaded lip-reading back-ends and text at inference do not count. Known-item recall 1.0. Slot-filled M02: 31 unique studies; pattern match 165 unique studies. Prior (23): text loss 2 (7 hits, 5 mentions or other uses), frozen-network feature loss 2 (3 hits), both 0, neither 19. [Concurrent] (11): text-loss pattern 5, feature-loss pattern 4. [Later] (19): 5 and 4. Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4); checked passage [[7]](#ref-7); state of the art [[8]](#ref-8), [[5]](#ref-5).

**M07, reference-speaker-conditioning-at-inference.** Inclusion rule: speaker information supplied at use time (reference-audio embedding, face-derived embedding, none) and, for audio, whether the clip comes from another utterance or the test utterance. Slot-filled M07: 119 unique studies; pattern match 165 unique studies. Prior (23): reference audio 4 (7 hits), face-derived 1, none 18. [Concurrent] (11): reference-audio pattern 10. [Later] (19): 13. Read in full: [[9]](#ref-9); state of the art [[8]](#ref-8).

**M12, video-to-speech-output-evaluation.** Inclusion rule: listener or opinion-score test, ASR WER on the output with the recognizer named, repeated runs; PESQ reported as an automatic opinion score is not a listener test. Known-item recall 1.0. Slot-filled M12: 6,960 unique studies; pattern match 165 unique studies. Prior (23): listener test 13 (17 hits), ASR WER pattern 11, repeated runs 0. [Concurrent] (11): listener-test pattern 10, WER 9, repeated runs 0. [Later] (19): 14, 17 and 0. Read in full: [[10]](#ref-10); state of the art [[6]](#ref-6), [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [lip-to-speech-synthesis-in-the-wild-with-multi-task-learning.bib](lip-to-speech-synthesis-in-the-wild-with-multi-task-learning.bib).

1. <a id="ref-1"></a>Kim, M., Hong, J., Ro, Y. M. “Lip-to-Speech Synthesis in the Wild with Multi-task Learning.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095582](https://doi.org/10.1109/ICASSP49357.2023.10095582). arXiv:[2302.08841](https://arxiv.org/abs/2302.08841). Target. Read as arXiv v1 (17 Feb 2023); DOI confirmed on Crossref. [wiki: arxiv-2302.08841](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08841/article.md)
2. <a id="ref-2"></a>Michelsanti, D., Slizovskaia, O., Haro, G., Gómez, E., Tan, Z., Jensen, J. “Vocoder-Based Speech Synthesis from Silent Videos.” *Proc. Interspeech 2020*, 2020, 3530-3534. doi:[10.21437/Interspeech.2020-1026](https://doi.org/10.21437/Interspeech.2020-1026). arXiv:[2004.02541](https://arxiv.org/abs/2004.02541). Prior; deciding prior for M02 (CTC text decoder trained jointly). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vocoder-based-speech-synthesis-from-silent-videos) [wiki: isca-michelsanti20-vid2voc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20-vid2voc/article.md) [wiki: isca-michelsanti20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20_interspeech/article.md)
3. <a id="ref-3"></a>Vougioukas, K., Ma, P., Petridis, S., Pantic, M. “Video-Driven Speech Reconstruction Using Generative Adversarial Networks.” *Proc. Interspeech 2019*, 2019, 4125-4129. doi:[10.21437/Interspeech.2019-1445](https://doi.org/10.21437/Interspeech.2019-1445). arXiv:[1906.06301](https://arxiv.org/abs/1906.06301). Prior; deciding prior for M02 (frozen speech-encoder perceptual loss). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/video-driven-speech-reconstruction-using-generative-adversarial-networks) [wiki: isca-vougioukas19_ganv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vougioukas19_ganv2s/article.md)
4. <a id="ref-4"></a>Mira, R., Vougioukas, K., Ma, P., Petridis, S., Schuller, B. W., Pantic, M. “End-to-End Video-to-Speech Synthesis Using Generative Adversarial Networks.” *IEEE Transactions on Cybernetics*, 2023, 53(6), 3454-3466. doi:[10.1109/TCYB.2022.3162495](https://doi.org/10.1109/TCYB.2022.3162495). arXiv:[2104.13332](https://arxiv.org/abs/2104.13332). Prior; deciding prior for M02 (frozen PASE perceptual loss, ASR extractors tried). [wiki: arxiv-2104.13332](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.13332/article.md)
5. <a id="ref-5"></a>Choi, J., Kim, M., Ro, Y. M. “Intelligible Lip-to-Speech Synthesis with Speech Units.” *Proc. Interspeech 2023*, 2023, 4349-4353. doi:[10.21437/Interspeech.2023-194](https://doi.org/10.21437/Interspeech.2023-194). arXiv:[2305.19603](https://arxiv.org/abs/2305.19603). [concurrent]; same group; re-scores the target under one named ASR. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/intelligible-lip-to-speech-synthesis-with-speech-units) [wiki: arxiv-2305.19603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.19603/article.md) [wiki: isca-choi23-liptospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23-liptospeech/article.md) [wiki: isca-choi23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23_interspeech/article.md)
6. <a id="ref-6"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). [concurrent]; independent re-test of the target. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
7. <a id="ref-7"></a>Um, S., Kim, J., Lee, J., Kang, H. “Facetron: A Multi-Speaker Face-to-Speech Model Based on Cross-Modal Latent Representations.” *2023 31st European Signal Processing Conference (EUSIPCO)*, 2023. doi:[10.23919/EUSIPCO58844.2023.10290115](https://doi.org/10.23919/EUSIPCO58844.2023.10290115). arXiv:[2107.12003](https://arxiv.org/abs/2107.12003). Prior; CTC-trained lip encoder (checked passage). [wiki: arxiv-2107.12003](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.12003/article.md)
8. <a id="ref-8"></a>Choi, J., Kim, J., Li, J., Chung, J. S., Liu, S. “V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow.” *arXiv preprint*, 2024. arXiv:[2411.19486](https://arxiv.org/abs/2411.19486). [later]; state of the art on LRS3 unseen speakers. [later] [wiki: arxiv-2411.19486](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.19486/article.md)
9. <a id="ref-9"></a>Mira, R., Haliassos, A., Petridis, S., Schuller, B. W., Pantic, M. “SVTS: Scalable Video-to-Speech Synthesis.” *Proc. Interspeech 2022*, 2022. doi:[10.21437/Interspeech.2022-10770](https://doi.org/10.21437/Interspeech.2022-10770). arXiv:[2205.02058](https://arxiv.org/abs/2205.02058). Prior; the target's baseline. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/svts-scalable-video-to-speech-synthesis) [wiki: arxiv-2205.02058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.02058/article.md)
10. <a id="ref-10"></a>Kim, M., Hong, J., Ro, Y. M. “Lip to Speech Synthesis with Visual Context Attentional GAN.” *35th Conference on Neural Information Processing Systems (NeurIPS 2021)*, 2021. arXiv:[2204.01726](https://arxiv.org/abs/2204.01726). Prior; same group. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-with-visual-context-attentional-gan) [wiki: arxiv-2204.01726](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01726/article.md)
11. <a id="ref-11"></a>Hong, J., Kim, M., Park, S. J., Ro, Y. M. “Speech Reconstruction With Reminiscent Sound Via Visual Voice Memory.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2021, 29, 3654-3667. doi:[10.1109/TASLP.2021.3126925](https://doi.org/10.1109/TASLP.2021.3126925). Prior; same group; the target's reference 17; unclassified.
12. <a id="ref-12"></a>Hong, J., Kim, M., Ro, Y. M. “VisageSynTalk: Unseen Speaker Video-to-Speech Synthesis via Speech-Visage Feature Selection.” *Computer Vision - ECCV 2022, Lecture Notes in Computer Science*, 2022, 452-468. doi:[10.1007/978-3-031-20059-5_26](https://doi.org/10.1007/978-3-031-20059-5_26). arXiv:[2206.07458](https://arxiv.org/abs/2206.07458). Prior; same group; unclassified. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visagesyntalk-unseen-speaker-video-to-speech-synthesis-via-speech-visage-feature-selection)

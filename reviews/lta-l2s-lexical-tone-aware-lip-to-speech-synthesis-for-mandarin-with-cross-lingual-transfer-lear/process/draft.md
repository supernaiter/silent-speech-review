# LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning

Yang, K., Liang, Y., Liu, F., Xie, Z., Zheng, C. · arXiv preprint · 2025 · [arXiv:2509.25670](https://arxiv.org/abs/2509.25670)

## Verdict

At first public (September 2025) LTA-L2S [[1]](#ref-1) set the best Mandarin lip-to-speech result on CN-CVS unseen speakers under its own scoring, 61.2% character error rate (CER) and 40.9% tone error rate (TER) against 74.9% and 50.3% for Intelligible [[2]](#ref-2) retrained on the same split (Table 1), and it still stands, because no later study reports on its re-transcribed references, made by an unnamed FunASR model (Sec. 3.4). The lead comes from the English-pretrained encoder (M03, ahead on result): randomly initialized, the same model scores 74.6% CER (Table 4). The tone parts are standard: the unit target's 3.2-point CER gain over HuBERT units is not label-matched (M02), and removing the pitch predictor leaves TER at 40.9% (M06, Table 3)<!--calc-->. The test labels come without the recognizer's error on real audio (M11, behind), and earlier Mandarin video-to-speech, LipSound2 [[3]](#ref-3) and FA-GAN [[4]](#ref-4), goes uncited.

## Against the field, component by component

### M03 Training: English-pretrained encoder

**Usual approach:** Of 342 earlier non-English or multilingual visual-speech studies (Appendix), 43 mention training from scratch, 31 cross-lingual or English pretraining and 24 AV-HuBERT; LipSound2 pretrained on mostly non-tonal VoxCeleb2 before fine-tuning on Mandarin CMLR (ESTOI 0.28, PESQ 1.21, unseen speakers; Table V) [[3]](#ref-3).

**State of the art:** On CN-CVS unseen speakers the paper's 61.2% CER (2025) is the only value (Appendix); in Mandarin recognition, English-only pretraining gives 16.2% CER against 22.6% for Mandarin-only [[5]](#ref-5) (2023).

English initialization lowers CER from 74.6% to 61.2% against random initialization (Table 4), 18% relative, with the same labels on both sides, and covers the whole lead over Intelligible<!--calc-->. The design is prior [[3]](#ref-3) [[5]](#ref-5); the component earns ahead on result: 13.7 CER points below the best earlier system on a matched split, four times the largest tone-variant gap (Tables 1, 3 and 4)<!--calc-->. Multilingual pretraining, better in recognition (Sec. 5.2) [[5]](#ref-5), is untested. Verdict: ahead.

### M02 Supervision: ASR-fine-tuned unit target

**Usual approach:** Of 28 earlier studies synthesizing speech from non-acoustic signals with self-supervised targets (Appendix), 21 name HuBERT units and 8 an F0 target, as V2SFlow does [[6]](#ref-6); none uses an ASR-fine-tuned target (Appendix).

**State of the art:** The paper's own HuBERT-unit row (2025) is the only matched comparison (Appendix): 64.4% CER and 42.8% TER against 61.2% and 40.9% (Table 4).

The gain is not label-matched: w2v2-ft was fine-tuned on transcribed speech in an unstated language, HuBERT was not (Sec. 2.2), so text supervision is confounded with the tone content the authors credit (Sec. 4.3). Verdict: standard.

### M06 Decoding: flow-matching F0 and postnet

**Usual approach:** Of 131 earlier video-to-speech studies (Appendix), 34 use adversarial training, 7 a pitch or F0 predictor, from VCVTS [[7]](#ref-7) (2022) to V2SFlow [[6]](#ref-6), and 5 a flow decoder; Mandarin lip reading already predicted tone from video in CSSMCM [[8]](#ref-8) (2019).

**State of the art:** V2SFlow (2024; pitch from video, rectified-flow decoder) reaches 28.5% WER on LRS3 unseen speakers [[6]](#ref-6); no earlier Mandarin video-to-speech study reports a tone score (Appendix).

V2SFlow is cited (Sec. 1) but not compared (Tables 1-2). Without the pitch predictor TER stays at 40.9% (Table 3), as V2SFlow's WER stays at 28.5% without pitch [[6]](#ref-6); flow matching beats L1 F0 by 2.0 CER and 1.1 TER points, unrepeated (Table 3)<!--calc-->. Dropping the postnet gives the lowest CER, 61.0% (Table 3). Verdict: standard.

### M11 Reference construction: re-transcribed test labels

**Usual approach:** Of 131 earlier video-to-speech studies (Appendix), 18 report the recognizer's error on real test audio, and SVTS [[9]](#ref-9) used ASR transcripts of real audio as reference, as this paper does with FunASR (Sec. 3.1).

**State of the art:** V2SFlow (2024) prints 2.5% WER for real LRS3 audio beside every system [[6]](#ref-6).

The ground-truth row has no CER or TER (Table 1), so the labels' error floor is unknown; Intelligible [[2]](#ref-2), GAN-based video-to-speech [[10]](#ref-10), SVTS and V2SFlow report it. Values are protocol-bound: VCA-GAN scores 49.70% WER on single-speaker CN-CVS in FA-GAN [[4]](#ref-4), 96.5% CER here (Table 1). Verdict: behind the best comparable work.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | CN-CVS speech video | Recorded speech video | – | standard |
| M02 Training-only supervision | ASR-fine-tuned w2v2 units, F0 | HuBERT units (21) | – | standard |
| M03 Training and adaptation | English AV-HuBERT init | Encoder trained from scratch (43) | – | ahead |
| M04 Use-time action | Overt, audio muted | Overt speech video, audio muted | – | standard |
| M05 Sensors | 96x96 lip crop | Camera video of the lips | – | standard |
| M06 Processing and decoding | Flow F0, flow postnet | Adversarial training (34) | – | standard |
| M07 Lexicon and LM | Speaker embedding | No lexicon or LM | – | standard |
| M08 Output | HiFi-GAN | Neural vocoder waveform | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | FunASR test labels | Corpus transcripts as reference | – | behind |
| M12 Evaluation | 15 listeners, CER/TER | Listener test (74) | – | standard |
| M13 Device and cost | Two GPUs | Laboratory GPU training | – | standard |

## Where the claims outrun the evidence

- Tone-aware (title): TER scores FunASR text through g2pM (Sec. 3.4), not the generated F0, and does not move when the pitch predictor is removed (Table 3).
- "Significantly" (Abstract): no statistical test; MOS ± undefined (Table 2).
- The test speaker embedding's audio source is unstated (Sec. 2.3), so SECS 0.828 (Table 1) does not show voice from lips alone.
- "A nascent field" (Sec. 1): LipSound2 [[3]](#ref-3) and FA-GAN [[4]](#ref-4) are absent from the reference list.

## What the field needs next

- M03: English, multilingual and Mandarin-pretrained encoders on one CN-CVS split, with baselines initialized alike [[5]](#ref-5).
- M06: tone scored from the synthesized F0 contour over several seeds, with and without the pitch path.
- M11: real-audio CER and TER against both corpus and FunASR labels, with the FunASR model named.

## Questions for the authors

- Which FunASR model made the test labels, and how many differ from the corpus text?
- How was each baseline's encoder initialized, and did Intelligible use its AV-HuBERT variant?
- On which language and data was w2v2-ft fine-tuned?
- How many runs stand behind Tables 3-4, and what is ± in Table 2?

## Appendix: literature search

Target first public 2025-09 (arXiv 2509.25670 v1); prior means first public before 2025-03, [concurrent] 2025-03 to 2026-03, [later] after 2026-03; a year without a month inside that span is unresolved. Design counts are keyword matches in the main text (reference list removed) over unique studies with versions merged by title; a study counts under every design it names (upper bound). Standing: the CER and TER values on the paper's CN-CVS protocol are its own and those of its retrained baselines; the earlier Mandarin video-to-speech results use ESTOI and PESQ on CMLR [[3]](#ref-3) or WER from a CN-CVS-trained recognizer on one speaker [[4]](#ref-4).

- M03, cross-lingual-encoder-transfer-to-video-speech. Inclusion rule: lip-reading, visual speech recognition and video-to-speech studies that name a non-English target language or a multilingual or cross-lingual setting; designs compared: visual encoder trained from scratch, transferred from English or other-language pretraining, or AV-HuBERT-family; audio-only encoders excluded; versions counted once. Counts: slot-filled 1,526 unique studies for M03; keyword matches 468 unique studies: 342 prior, 29 [concurrent], 13 [later], 82 unresolved. Designs among the 342 prior: from scratch 43, English or cross-lingual pretraining 31, AV-HuBERT 24. Read in full: [[5]](#ref-5), [[3]](#ref-3). Known-item recall 1.0 (4 of 4 seeds).
- M02, ssl-speech-unit-target. Inclusion rule: speech synthesized from a non-acoustic signal with the encoder trained to predict self-supervised speech representations from paired audio; recognition-only studies, self-generated targets and acoustic-input conversion excluded; versions counted once. Counts: slot-filled 31 unique studies for M02; keyword matches 54 unique studies: 28 prior, 10 [concurrent], 3 [later], 13 unresolved. Designs among the 28 prior: HuBERT units 21, F0 or pitch target 8, ASR-fine-tuned target 0 (1 with the target). Read in full: [[2]](#ref-2), [[6]](#ref-6). Known-item recall 0.75 (3 of 4 seeds).
- M06, video-to-speech-one-to-many-decoder. Inclusion rule: video-to-speech studies (speech synthesized from talking-face or lip video, audio muted at test), compared by decoder design; enhancement with noisy audio at test, talking-head generation and video-to-text-to-speech pipelines excluded; versions counted once. Counts: slot-filled 7,345 unique studies for M06; keyword matches 165 unique studies: 131 prior, 15 [concurrent], 4 [later], 12 unresolved. Designs among the 131 prior: adversarial training 34, Mandarin or Chinese data 12, pitch or F0 predictor 7, flow decoder 5, lexical tone named 1. Read in full: [[6]](#ref-6), [[7]](#ref-7), [[11]](#ref-11), [[2]](#ref-2), [[3]](#ref-3); outside the population, [[8]](#ref-8) (Mandarin lip reading). Known-item recall 0.64 (7 of 11 seeds).
- M11, asr-retranscribed-evaluation-reference. Inclusion rule: the M06 video-to-speech population, compared by how the text reference for scoring the output is built (ASR transcripts of real audio as reference) and whether the recognizer's error on real test audio is reported; versions counted once. Counts: slot-filled 234 unique studies for M11; keyword matches 165 unique studies, 131 prior. Designs among the 131 prior: real-audio error reported 18, ASR transcripts of real audio as reference 1 ([[9]](#ref-9)). Read in full: [[9]](#ref-9), [[2]](#ref-2), [[10]](#ref-10), [[6]](#ref-6), [[4]](#ref-4). Known-item recall 1.0 (4 of 4 seeds).
- M12, video-to-speech-output-evaluation. Inclusion rule: the same video-to-speech population, compared by the evaluation protocols its main text names. Counts: slot-filled 6,960 unique studies for M12; keyword matches 165 unique studies, 131 prior. Designs among the 131 prior: listener test 74, recognizer error on the output 42, repeated runs or seeds named 0. Earlier CN-CVS video-to-speech in the population: 1, [[4]](#ref-4). Read in full: [[4]](#ref-4), [[12]](#ref-12), [[9]](#ref-9). Known-item recall 0.64 (7 of 11 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [lta-l2s-lexical-tone-aware-lip-to-speech-synthesis-for-mandarin-with-cross-lingual-transfer-lear.bib](lta-l2s-lexical-tone-aware-lip-to-speech-synthesis-for-mandarin-with-cross-lingual-transfer-lear.bib).

1. <a id="ref-1"></a>Yang, K., Liang, Y., Liu, F., Xie, Z., Zheng, C. “LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2509.25670](https://doi.org/10.48550/arXiv.2509.25670). arXiv:[2509.25670](https://arxiv.org/abs/2509.25670). Target; arXiv v1. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lta-l2s-lexical-tone-aware-lip-to-speech-synthesis-for-mandarin-with-cross-lingual-transfer-lear) [wiki: arxiv-2509.25670](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.25670/article.md) [wiki: arxiv-2509.25670-ltal2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.25670-ltal2s/article.md)
2. <a id="ref-2"></a>Choi, J., Kim, M., Ro, Y. M. “Intelligible Lip-to-Speech Synthesis with Speech Units.” *Proc. Interspeech 2023*, 2023, 4349-4353. doi:[10.21437/Interspeech.2023-194](https://doi.org/10.21437/Interspeech.2023-194). arXiv:[2305.19603](https://arxiv.org/abs/2305.19603). Prior; strongest earlier system in the target's Table 1. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/intelligible-lip-to-speech-synthesis-with-speech-units) [wiki: arxiv-2305.19603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.19603/article.md) [wiki: isca-choi23-liptospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23-liptospeech/article.md) [wiki: isca-choi23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23_interspeech/article.md)
3. <a id="ref-3"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35(2), 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). Prior; Mandarin video-to-speech after non-Mandarin pretraining (M03); not cited by the target. [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md)
4. <a id="ref-4"></a>Yang, Q., Bai, Y., Liu, F., Zhang, W. “Integrated visual transformer and flash attention for lip-to-speech generation GAN.” *Scientific Reports*, 2024, 14, 4525. doi:[10.1038/s41598-024-55248-6](https://doi.org/10.1038/s41598-024-55248-6). Prior; earlier CN-CVS video-to-speech study, single speaker; not cited by the target. [wiki: doi-10.1038-s41598-024-55248-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-55248-6/article.md) [wiki: pmc-10894270-fagan-lts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10894270-fagan-lts/article.md)
5. <a id="ref-5"></a>Zinonos, A., Haliassos, A., Ma, P., Petridis, S., Pantic, M. “Learning Cross-Lingual Visual Speech Representations.” *Proc. IEEE ICASSP 2023*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10094585](https://doi.org/10.1109/ICASSP49357.2023.10094585). arXiv:[2303.09455](https://arxiv.org/abs/2303.09455). Prior; pretraining language compared for Mandarin recognition (M03). [wiki: arxiv-2303.09455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.09455/article.md)
6. <a id="ref-6"></a>Choi, J., Kim, J., Li, J., Chung, J. S., Liu, S. “V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow.” *Proc. IEEE ICASSP 2025*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889780](https://doi.org/10.1109/ICASSP49660.2025.10889780). arXiv:[2411.19486](https://arxiv.org/abs/2411.19486). Prior; closest decoder design (M06); real-audio ASR error (M11). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/v2sflow-video-to-speech-generation-with-speech-decomposition-and-rectified-flow) [wiki: arxiv-2411.19486](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.19486/article.md)
7. <a id="ref-7"></a>Wang, D., Yang, S., Su, D., Liu, X., Yu, D., Meng, H. “VCVTS: Multi-Speaker Video-to-Speech Synthesis via Cross-Modal Knowledge Transfer from Voice Conversion.” *Proc. IEEE ICASSP 2022*, 2022, 7252-7256. doi:[10.1109/ICASSP43922.2022.9747427](https://doi.org/10.1109/ICASSP43922.2022.9747427). arXiv:[2202.09081](https://arxiv.org/abs/2202.09081). Prior; pitch predictor inferring F0 (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vcvts-multi-speaker-video-to-speech-synthesis-via-cross-modal-knowledge-transfer-from-voice-conversion) [wiki: arxiv-2202.09081-vcvts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.09081-vcvts/article.md)
8. <a id="ref-8"></a>Zhao, Y., Xu, R., Song, M. “A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading.” *Proc. ACM Multimedia Asia 2019*, 2019, 1-6. doi:[10.1145/3338533.3366579](https://doi.org/10.1145/3338533.3366579). arXiv:[1908.04917](https://arxiv.org/abs/1908.04917). Prior; tone predicted from video in Mandarin lip reading (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading) [wiki: arxiv-1908.04917](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.04917/article.md) [wiki: doi-10.1145-3338533.3366579](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3338533.3366579/article.md)
9. <a id="ref-9"></a>Mira, R., Haliassos, A., Petridis, S., Schuller, B. W., Pantic, M. “SVTS: Scalable Video-to-Speech Synthesis.” *Proc. Interspeech 2022*, 2022, 1836-1840. doi:[10.21437/Interspeech.2022-10770](https://doi.org/10.21437/Interspeech.2022-10770). arXiv:[2205.02058](https://arxiv.org/abs/2205.02058). Prior; ASR transcripts of real audio as reference (M11). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/svts-scalable-video-to-speech-synthesis) [wiki: arxiv-2205.02058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.02058/article.md)
10. <a id="ref-10"></a>Vougioukas, K., Ma, P., Petridis, S., Pantic, M. “Video-Driven Speech Reconstruction using Generative Adversarial Networks.” *Proc. Interspeech 2019*, 2019, 4125-4129. doi:[10.21437/Interspeech.2019-1445](https://doi.org/10.21437/Interspeech.2019-1445). Prior; reports real-audio ASR error (M11). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/video-driven-speech-reconstruction-using-generative-adversarial-networks) [wiki: isca-vougioukas19_ganv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vougioukas19_ganv2s/article.md)
11. <a id="ref-11"></a>Kim, M., Hong, J., Ro, Y. M. “Lip to Speech Synthesis with Visual Context Attentional GAN.” *Advances in Neural Information Processing Systems 34 (NeurIPS 2021)*, 2021, 34, 2758-2770. arXiv:[2204.01726](https://arxiv.org/abs/2204.01726). Prior; baseline of the target; adversarial decoder (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-with-visual-context-attentional-gan) [wiki: arxiv-2204.01726](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01726/article.md)
12. <a id="ref-12"></a>Kim, M., Hong, J., Ro, Y. M. “Lip-to-Speech Synthesis in the Wild with Multi-Task Learning.” *Proc. IEEE ICASSP 2023*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095582](https://doi.org/10.1109/ICASSP49357.2023.10095582). arXiv:[2302.08841](https://arxiv.org/abs/2302.08841). Prior; baseline of the target (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-in-the-wild-with-multi-task-learning) [wiki: arxiv-2302.08841](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08841/article.md)

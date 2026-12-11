# LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning

Yang, K., Liang, Y., Liu, F., Xie, Z., Zheng, C. · arXiv preprint · 2025 · [arXiv:2509.25670](https://arxiv.org/abs/2509.25670)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | CN-CVS speech video | Recorded speech video |  | ● Standard (Unchanged.) |
| M02 Teacher signal | ASR-fine-tuned w2v2 units, F0 | HuBERT unit target |  | ● Standard (Gain not label-matched.) |
| M03 Train / calibrate | English AV-HuBERT init | No dominant design |  | ● Standard (Lead tied to unmatched initialization.) |
| M04 Use-time act | Overt, audio muted | Overt speech video, audio muted |  | ● Standard (Unchanged.) |
| M05 Sensing | 96x96 lip crop | Camera video of the lips |  | ● Standard (Unchanged.) |
| M06 Decoding | Flow F0, flow postnet | Adversarial training | 34 of 131 | ● Standard (Pitch removal leaves TER.) |
| M07 Runtime aids | No lexicon or LM | No lexicon or LM |  | ● Standard (Unchanged.) |
| M08 Output | HiFi-GAN | Neural vocoder waveform |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline | None |  | – Not applicable (Offline.) |
| M10 Correction | Offline | None |  | – Not applicable (Offline.) |
| M11 Eval reference | FunASR test labels | Corpus transcripts as reference |  | ✕ Not reported (No agreement with checked labels.) |
| M12 Evaluation | 15 listeners, CER/TER | Listener test | 74 of 131 | ● Standard (No repeats reported.) |
| M13 Hardware & limits | Two GPUs | Laboratory GPU training |  | ● Standard (No runtime.) |

</details>

## Verdict

At first public (September 2025) LTA-L2S [[1]](#ref-1) reported the best Mandarin lip-to-speech result on CN-CVS unseen speakers, 61.2% character error rate (CER) and 40.9% tone error rate (TER) against 74.9% and 50.3% for Intelligible [[2]](#ref-2) retrained by the authors (Table 1); today there is no shared measure, since its FunASR test labels are unpublished (Secs. 3.1 and 3.4), so the later TriVisionTalk [[3]](#ref-3) cannot be set beside it. The lead is not matched: Intelligible's own paper also runs on a pretrained AV-HuBERT encoder, the retrain's initialization is unstated (Sec. 3.3), and with its own encoder randomly initialized LTA-L2S scores 74.6% CER, level with Intelligible (Table 4). No component is ahead: English-to-Mandarin transfer (M03) dates from LipSound2 [[4]](#ref-4), the unit target's 3.2-point gain (M02) is not label-matched, and removing the pitch predictor leaves TER at 40.9% (M06, Table 3)<!--calc-->. The test labels replace human-checked CN-CVS transcripts [[5]](#ref-5) with no agreement figure (M11, not reported).

## Against the field, component by component

### M03 Training: English-pretrained encoder

**Usual approach:** Among 342 earlier non-English or multilingual visual-speech studies no encoder design dominates (Appendix); in Mandarin video-to-speech, LipSound2 pretrained on mostly non-tonal VoxCeleb2 before fine-tuning on CMLR (ESTOI 0.28, PESQ 1.21, unseen speakers; Table V) [[4]](#ref-4).

**State of the art:** The paper's 61.2% CER (2025) is the best value on its own protocol (Table 1). In Mandarin recognition, English-only pretraining on 1,333 hours gives 16.2% CER against 22.6% for Mandarin-only on 65 hours, while at matched hours monolingual wins (Sec. 5.3) [[6]](#ref-6) (2023).

English initialization lowers CER from 74.6% to 61.2% against random initialization (Table 4), 18% relative with the same labels<!--calc-->, a real gain within the paper. But the design is prior, from LipSound2 for Mandarin synthesis [[4]](#ref-4) and Intelligible's AV-HuBERT variant for lip-to-speech [[2]](#ref-2), and the cross-system lead exists only against a baseline of unstated initialization (Sec. 3.3). Verdict: standard.

### M02 Supervision: ASR-fine-tuned unit target

**Usual approach:** HuBERT units are the common target, as in Intelligible [[2]](#ref-2) and V2SFlow [[7]](#ref-7); none of 28 earlier studies synthesizing speech from non-acoustic signals with self-supervised targets names an ASR-fine-tuned target (Appendix).

**State of the art:** The paper's own HuBERT-unit row (2025) is the only matched comparison: 64.4% CER and 42.8% TER against 61.2% and 40.9% (Table 4).

The gain is not label-matched: w2v2-ft was fine-tuned on transcribed speech in an unstated language (Sec. 2.2), and the HuBERT comparator is the one "frequently used in English L2S" (Sec. 4.3), so text supervision and pretraining language are both confounded with the tone content the authors credit. Verdict: standard.

### M06 Decoding: flow-matching F0 and postnet

**Usual approach:** Of 131 earlier video-to-speech studies (Appendix), 34 use adversarial training, 7 a pitch or F0 predictor, from VCVTS [[8]](#ref-8) (2022) to V2SFlow [[7]](#ref-7) and the same group's NaturalL2S [[9]](#ref-9), which predicts F0 from video; Mandarin lip reading already predicted tone from video in CSSMCM [[10]](#ref-10) (2019).

**State of the art:** No earlier Mandarin video-to-speech study reports a tone score (Appendix); V2SFlow (2024) is the closest pitch-from-video design [[7]](#ref-7).

V2SFlow is cited (Sec. 1), not compared (Tables 1-2). Without the pitch predictor TER stays at 40.9% (Table 3), as V2SFlow's WER stays at 28.5% without pitch [[7]](#ref-7); flow matching beats L1 F0 by 2.0 CER and 1.1 TER points, unrepeated (Table 3)<!--calc-->. Dropping the postnet gives the lowest CER, 61.0% (Table 3). Verdict: standard.

### M11 Reference construction: re-transcribed test labels

**Usual approach:** Earlier video-to-speech scores against corpus text; of 131 earlier studies only SVTS [[11]](#ref-11) used ASR transcripts of real audio as reference (Appendix). The paper re-labels the CN-CVS test set with FunASR (Sec. 3.1).

**State of the art:** CNVSRC 2023 (2024) labelled CN-CVS by ASR with manual correction to transcription CER below 2% [[5]](#ref-5).

The paper never reports how far its FunASR labels depart from these transcripts; if one recognizer labels and scores, a real-audio row sits near zero by construction<!--calc-->. Values are protocol-bound: VCA-GAN scores 49.70% WER on single-speaker CN-CVS in FA-GAN [[12]](#ref-12), 96.5% CER here (Table 1). Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | CN-CVS speech video | Recorded speech video | – | standard |
| M02 Training-only supervision | ASR-fine-tuned w2v2 units, F0 | HuBERT unit target | – | standard |
| M03 Training and adaptation | English AV-HuBERT init | No dominant design | – | standard |
| M04 Use-time action | Overt, audio muted | Overt speech video, audio muted | – | standard |
| M05 Sensors | 96x96 lip crop | Camera video of the lips | – | standard |
| M06 Processing and decoding | Flow F0, flow postnet | Adversarial training (34) | – | standard |
| M07 Lexicon and LM | No lexicon or LM | No lexicon or LM | – | standard |
| M08 Output | HiFi-GAN | Neural vocoder waveform | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | FunASR test labels | Corpus transcripts as reference | – | not reported |
| M12 Evaluation | 15 listeners, CER/TER | Listener test (74) | – | standard |
| M13 Device and cost | Two GPUs | Laboratory GPU training | – | standard |

## Where the claims outrun the evidence

- Tone-aware (title): TER scores FunASR text through g2pM (Sec. 3.4), not the generated F0, and does not move when the pitch predictor is removed (Table 3).
- "Significantly" (Abstract): no test; MOS ± undefined (Table 2).
- The test speaker embedding's audio source is unstated (Sec. 2.3), so SECS 0.828 (Table 1) does not show voice from lips alone.
- "A nascent field" (Sec. 1): LipSound2 [[4]](#ref-4) already named tone as the obstacle for Mandarin synthesis (Sec. V-A.3), and it and FA-GAN [[12]](#ref-12) are absent from the reference list.

## What the field needs next

- M03: English, multilingual and Mandarin-pretrained encoders on one CN-CVS split, with baselines initialized alike [[6]](#ref-6).
- M06: tone scored from the synthesized F0 contour over several seeds, with and without the pitch path.
- M11: scoring against the human-checked CN-CVS transcripts [[5]](#ref-5), with the FunASR labels' CER against them reported.

## Questions for the authors

- Which FunASR model made the test labels, and what is their CER against the checked CN-CVS transcripts?
- How was each baseline's encoder initialized, and did Intelligible use its AV-HuBERT variant?
- On which language and data was w2v2-ft fine-tuned?
- How many runs stand behind Tables 3-4, and what is ± in Table 2?

## Appendix: literature search

Target first public 2025-09 (arXiv 2509.25670 v1); prior means first public before 2025-03, [concurrent] 2025-03 to 2026-03, [later] after 2026-03; a year without a month inside that span is unresolved. Design counts are keyword matches in the main text (reference list removed) over unique studies with versions merged by title; a study counts under every design it names (upper bound). Standing: the CER and TER values on the paper's CN-CVS protocol are its own and those of its retrained baselines; the earlier Mandarin video-to-speech results use ESTOI and PESQ on CMLR [[4]](#ref-4) or WER from a CN-CVS-trained recognizer on one speaker [[12]](#ref-12); the later TriVisionTalk [[3]](#ref-3) cannot use the unpublished FunASR labels.

- M03, cross-lingual-encoder-transfer-to-video-speech. Inclusion rule: lip-reading, visual speech recognition and video-to-speech studies that name a non-English target language or a multilingual or cross-lingual setting; designs compared: visual encoder trained from scratch, transferred from English or other-language pretraining, or AV-HuBERT-family; audio-only encoders excluded; versions counted once. Counts: slot-filled 1,526 unique studies for M03; keyword matches 468 unique studies: 342 prior, 29 [concurrent], 13 [later], 82 unresolved. Designs among the 342 prior: from scratch 43, English or cross-lingual pretraining 31, AV-HuBERT 24 (overlapping; recognition and synthesis mixed; no design above 13%). Read in full: [[6]](#ref-6), [[4]](#ref-4). Known-item recall 1.0 (4 of 4 seeds).
- M02, ssl-speech-unit-target. Inclusion rule: speech synthesized from a non-acoustic signal with the encoder trained to predict self-supervised speech representations from paired audio; recognition-only studies, self-generated targets and acoustic-input conversion excluded; versions counted once. Counts: slot-filled 31 unique studies for M02; keyword matches 54 unique studies: 28 prior, 10 [concurrent], 3 [later], 13 unresolved. Designs among the 28 prior: HuBERT named 21 and F0 named 8 (AV-HuBERT encoders and F0 metrics included); by stricter expressions, HuBERT unit target 6 and predicted F0 5; ASR-fine-tuned target 0 (1 with the target). Read in full: [[2]](#ref-2), [[7]](#ref-7). Known-item recall 0.75 (3 of 4 seeds).
- M06, video-to-speech-one-to-many-decoder. Inclusion rule: video-to-speech studies (speech synthesized from talking-face or lip video, audio muted at test), compared by decoder design; enhancement with noisy audio at test, talking-head generation and video-to-text-to-speech pipelines excluded; versions counted once. Counts: slot-filled 7,345 unique studies for M06; keyword matches 165 unique studies: 131 prior, 15 [concurrent], 4 [later], 12 unresolved. Designs among the 131 prior: adversarial training 34, Mandarin or Chinese data 12, pitch or F0 predictor 7, flow decoder 5, lexical tone named 1. Read in full: [[7]](#ref-7), [[8]](#ref-8), [[13]](#ref-13), [[2]](#ref-2), [[4]](#ref-4), [[9]](#ref-9); outside the population, [[10]](#ref-10) (Mandarin lip reading). Known-item recall 0.64 (7 of 11 seeds).
- M11, asr-retranscribed-evaluation-reference. Inclusion rule: the M06 video-to-speech population, compared by how the text reference for scoring the output is built (ASR transcripts of real audio as reference) and whether the recognizer's error on real test audio is reported; versions counted once. Counts: slot-filled 234 unique studies for M11; keyword matches 165 unique studies, 131 prior. Designs among the 131 prior: real-audio error reported 18, ASR transcripts of real audio as reference 1 ([[11]](#ref-11)). Read in full: [[11]](#ref-11), [[2]](#ref-2), [[14]](#ref-14), [[7]](#ref-7), [[12]](#ref-12), [[5]](#ref-5). Known-item recall 1.0 (4 of 4 seeds).
- M12, video-to-speech-output-evaluation. Inclusion rule: the same video-to-speech population, compared by the evaluation protocols its main text names. Counts: slot-filled 6,960 unique studies for M12; keyword matches 165 unique studies, 131 prior. Designs among the 131 prior: listener test 74, recognizer error on the output 42, repeated runs or seeds named 0 (a bound from a narrow expression). Earlier CN-CVS video-to-speech in the population: 1, [[12]](#ref-12). Read in full: [[12]](#ref-12), [[15]](#ref-15), [[11]](#ref-11). Known-item recall 0.64 (7 of 11 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yang, K., Liang, Y., Liu, F., Xie, Z., Zheng, C. “LTA-L2S: Lexical Tone-Aware Lip-to-Speech Synthesis for Mandarin with Cross-Lingual Transfer Learning.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2509.25670](https://doi.org/10.48550/arXiv.2509.25670). arXiv:[2509.25670](https://arxiv.org/abs/2509.25670). Target; arXiv v1. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lta-l2s-lexical-tone-aware-lip-to-speech-synthesis-for-mandarin-with-cross-lingual-transfer-lear) [wiki: arxiv-2509.25670](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.25670/article.md) [wiki: arxiv-2509.25670-ltal2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.25670-ltal2s/article.md)
2. <a id="ref-2"></a>Choi, J., Kim, M., Ro, Y. M. “Intelligible Lip-to-Speech Synthesis with Speech Units.” *Proc. Interspeech 2023*, 2023, 4349-4353. doi:[10.21437/Interspeech.2023-194](https://doi.org/10.21437/Interspeech.2023-194). arXiv:[2305.19603](https://arxiv.org/abs/2305.19603). Prior; strongest earlier system in the target's Table 1. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/intelligible-lip-to-speech-synthesis-with-speech-units) [wiki: arxiv-2305.19603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.19603/article.md) [wiki: isca-choi23-liptospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23-liptospeech/article.md) [wiki: isca-choi23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23_interspeech/article.md)
3. <a id="ref-3"></a>Meng, H., Fang, Q., Guo, M., Wei, J. “TriVisionTalk: Mandarin Lip-to-Speech Synthesis with Multiple Visual Pattern Information and Multi-Scale Hybrid Attention.” *Proc. IEEE ICASSP 2026*, 2026, 18712-18716. doi:[10.1109/ICASSP55912.2026.11463021](https://doi.org/10.1109/ICASSP55912.2026.11463021). Later Mandarin lip-to-speech study. [later]
4. <a id="ref-4"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35(2), 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). Prior; Mandarin video-to-speech after non-Mandarin pretraining (M03); not cited by the target. [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md)
5. <a id="ref-5"></a>Chen, C., Liu, Z., Li, X., Li, L., Wang, D. “CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge.” *Proc. Interspeech 2024*, 2024, 1930-1934. doi:[10.21437/Interspeech.2024-2509](https://doi.org/10.21437/Interspeech.2024-2509). arXiv:[2406.10313](https://arxiv.org/abs/2406.10313). Prior; human-checked CN-CVS transcripts (M11). [wiki: arxiv-2406.10313](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10313/article.md) [wiki: isca-chen24y-cnvsrc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chen24y-cnvsrc/article.md)
6. <a id="ref-6"></a>Zinonos, A., Haliassos, A., Ma, P., Petridis, S., Pantic, M. “Learning Cross-Lingual Visual Speech Representations.” *Proc. IEEE ICASSP 2023*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10094585](https://doi.org/10.1109/ICASSP49357.2023.10094585). arXiv:[2303.09455](https://arxiv.org/abs/2303.09455). Prior; pretraining language compared for Mandarin recognition (M03). [wiki: arxiv-2303.09455](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.09455/article.md)
7. <a id="ref-7"></a>Choi, J., Kim, J., Li, J., Chung, J. S., Liu, S. “V2SFlow: Video-to-Speech Generation with Speech Decomposition and Rectified Flow.” *Proc. IEEE ICASSP 2025*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889780](https://doi.org/10.1109/ICASSP49660.2025.10889780). arXiv:[2411.19486](https://arxiv.org/abs/2411.19486). Prior; closest decoder design (M06); real-audio ASR error (M11). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/v2sflow-video-to-speech-generation-with-speech-decomposition-and-rectified-flow) [wiki: arxiv-2411.19486](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.19486/article.md)
8. <a id="ref-8"></a>Wang, D., Yang, S., Su, D., Liu, X., Yu, D., Meng, H. “VCVTS: Multi-Speaker Video-to-Speech Synthesis via Cross-Modal Knowledge Transfer from Voice Conversion.” *Proc. IEEE ICASSP 2022*, 2022, 7252-7256. doi:[10.1109/ICASSP43922.2022.9747427](https://doi.org/10.1109/ICASSP43922.2022.9747427). arXiv:[2202.09081](https://arxiv.org/abs/2202.09081). Prior; pitch predictor inferring F0 (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vcvts-multi-speaker-video-to-speech-synthesis-via-cross-modal-knowledge-transfer-from-voice-conversion) [wiki: arxiv-2202.09081-vcvts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.09081-vcvts/article.md)
9. <a id="ref-9"></a>Liang, Y., Liu, F., Li, A., Li, X., Lei, C., Zheng, C. “NaturalL2S: End-to-End High-Quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing.” *Neural Networks*, 2026, 194, 108163. doi:[10.1016/j.neunet.2025.108163](https://doi.org/10.1016/j.neunet.2025.108163). arXiv:[2502.12002](https://arxiv.org/abs/2502.12002). Prior, same group; frozen AV-HuBERT features and video F0 predictor (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/naturall2s-end-to-end-high-quality-multispeaker-lip-to-speech-synthesis-with-differential-digita) [wiki: arxiv-2502.12002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.12002/article.md)
10. <a id="ref-10"></a>Zhao, Y., Xu, R., Song, M. “A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading.” *Proc. ACM Multimedia Asia 2019*, 2019, 1-6. doi:[10.1145/3338533.3366579](https://doi.org/10.1145/3338533.3366579). arXiv:[1908.04917](https://arxiv.org/abs/1908.04917). Prior; tone predicted from video in Mandarin lip reading (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading) [wiki: arxiv-1908.04917](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.04917/article.md) [wiki: doi-10.1145-3338533.3366579](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3338533.3366579/article.md)
11. <a id="ref-11"></a>Mira, R., Haliassos, A., Petridis, S., Schuller, B. W., Pantic, M. “SVTS: Scalable Video-to-Speech Synthesis.” *Proc. Interspeech 2022*, 2022, 1836-1840. doi:[10.21437/Interspeech.2022-10770](https://doi.org/10.21437/Interspeech.2022-10770). arXiv:[2205.02058](https://arxiv.org/abs/2205.02058). Prior; ASR transcripts of real audio as reference (M11). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/svts-scalable-video-to-speech-synthesis) [wiki: arxiv-2205.02058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.02058/article.md)
12. <a id="ref-12"></a>Yang, Q., Bai, Y., Liu, F., Zhang, W. “Integrated visual transformer and flash attention for lip-to-speech generation GAN.” *Scientific Reports*, 2024, 14, 4525. doi:[10.1038/s41598-024-55248-6](https://doi.org/10.1038/s41598-024-55248-6). Prior; earlier CN-CVS video-to-speech study, single speaker; not cited by the target. [wiki: doi-10.1038-s41598-024-55248-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-55248-6/article.md) [wiki: pmc-10894270-fagan-lts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10894270-fagan-lts/article.md)
13. <a id="ref-13"></a>Kim, M., Hong, J., Ro, Y. M. “Lip to Speech Synthesis with Visual Context Attentional GAN.” *Advances in Neural Information Processing Systems 34 (NeurIPS 2021)*, 2021, 34, 2758-2770. arXiv:[2204.01726](https://arxiv.org/abs/2204.01726). Prior; baseline of the target; adversarial decoder (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-with-visual-context-attentional-gan) [wiki: arxiv-2204.01726](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01726/article.md)
14. <a id="ref-14"></a>Vougioukas, K., Ma, P., Petridis, S., Pantic, M. “Video-Driven Speech Reconstruction using Generative Adversarial Networks.” *Proc. Interspeech 2019*, 2019, 4125-4129. doi:[10.21437/Interspeech.2019-1445](https://doi.org/10.21437/Interspeech.2019-1445). Prior; reports real-audio ASR error (M11). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/video-driven-speech-reconstruction-using-generative-adversarial-networks) [wiki: isca-vougioukas19_ganv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vougioukas19_ganv2s/article.md)
15. <a id="ref-15"></a>Kim, M., Hong, J., Ro, Y. M. “Lip-to-Speech Synthesis in the Wild with Multi-Task Learning.” *Proc. IEEE ICASSP 2023*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095582](https://doi.org/10.1109/ICASSP49357.2023.10095582). arXiv:[2302.08841](https://arxiv.org/abs/2302.08841). Prior; baseline of the target (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-in-the-wild-with-multi-task-learning) [wiki: arxiv-2302.08841](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08841/article.md)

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
- [`components/M02/ssl-speech-unit-target.csv`](../../components/M02/ssl-speech-unit-target.csv): M02 topic "ssl-speech-unit-target", every candidate paper with its decision (31 slot-filled, 54 pattern match, usual design in 11, 2 read in full)
- [`components/M03/cross-lingual-encoder-transfer-to-video-speech.csv`](../../components/M03/cross-lingual-encoder-transfer-to-video-speech.csv): M03 topic "cross-lingual-encoder-transfer-to-video-speech", every candidate paper with its decision (1526 slot-filled, 468 pattern match, usual design in 43, 1 read in full)
- [`components/M06/video-to-speech-one-to-many-decoder.csv`](../../components/M06/video-to-speech-one-to-many-decoder.csv): M06 topic "video-to-speech-one-to-many-decoder", every candidate paper with its decision (7345 slot-filled, 165 pattern match, usual design in 54, 4 read in full)
- [`components/M11/asr-retranscribed-evaluation-reference.csv`](../../components/M11/asr-retranscribed-evaluation-reference.csv): M11 topic "asr-retranscribed-evaluation-reference", every candidate paper with its decision (234 slot-filled, 165 pattern match, usual design in 20, 5 read in full)
- [`components/M12/video-to-speech-output-evaluation.csv`](../../components/M12/video-to-speech-output-evaluation.csv): M12 topic "video-to-speech-output-evaluation", every candidate paper with its decision (6960 slot-filled, 165 pattern match, usual design in 83, 5 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# LightL2S: Ultra-Low Complexity Lip-to-Speech Synthesis for Multi-Speaker Scenarios

Liang, Y., Yang, K., Liu, F., Li, A., Li, X., Zheng, C. · Interspeech 2025 · 2025 · [doi:10.21437/Interspeech.2025-1478](https://doi.org/10.21437/Interspeech.2025-1478)

## Verdict

On LRS3, LightL2S [[1]](#ref-1) is the first lip-to-speech system under 1 GMac per second of video (0.80 GMacs at 64.8% WER, Table 1), about 18 times below the lightest earlier system the authors measured, Multi-task at 14.62 GMacs and 56.8% [[2]](#ref-2)<!--calc-->; its intelligibility was below the best then and still is, against LipVoicer's 21.4% [[3]](#ref-3), 20.62% under one recognizer in a [concurrent] table [[4]](#ref-4). The cost result (M13) is ahead as a first demonstration: none of 40 earlier video-to-speech systems states an operation count (Appendix); earlier efficiency work reported speed or parameters [[5]](#ref-5), [[6]](#ref-6). The encoder change (M06) is standard: a mobile video backbone already encodes the lip video in LipVoicer [[3]](#ref-3), and the Zipformer, new to the task (0 of 40, Appendix), buys 0.29 GMacs and 1.5 WER points in one ablation row (Table 3)<!--calc-->. No ablation swaps MoViNet-A0 for ResNet-18, so the saving is not attributed, and baselines also differ in AV-HuBERT, text supervision and data, as the authors concede (§4.1). "Optimized for edge devices" (§1) has no device measurement.

## Against the field, component by component

### M13 Device and cost: operation budget

**Usual approach:** Of 40 earlier video-to-speech systems (Appendix), 32 give no inference-cost figure for their own model; 4 state a parameter count, 6 a measured run time, and none an operation count or an on-device measurement. LightL2S reports GMacs per second of video for itself and four baselines (Table 1).

**State of the art:** No system in the population states a lower operation count on LRS3 than LightL2S (2025, 0.80 GMacs); the error-rate frontier is 20.62% WER ([concurrent], 2026) [[4]](#ref-4), against 64.8% here.

Efficiency-minded priors stop short of a budget: FastLTS reports a 19.76× speedup over Lip2Wav at 50.09 M parameters on three lecture speakers [[5]](#ref-5); VCA-GAN 25.89 ms for 3 s of speech [[7]](#ref-7); Hegde et al. 18 M parameters and 0.5 s per second of speech on LRS3 [[6]](#ref-6); SVTS 27.3 to 87.6 M parameters [[8]](#ref-8). Against matched rows in one table, LightL2S beats VCA-GAN by 24.8 WER points at about one thirty-seventh of its compute, and trails Multi-task by 8.0 points (14% relative) at one eighteenth<!--calc-->. This is a new operating point, not a better system; the authors call intelligibility the open problem (§5). Verdict: ahead, as a first demonstration of in-the-wild lip-to-speech under 1 GMac; closest prior Multi-task at 14.62 GMacs. The edge claim stays untested: GMacs are all it reports (§4.1), with no counting tool named.

### M06 Processing: visual encoder and sequence backbone

**Usual approach:** Of 40 earlier systems (Appendix), 16 encode the lip video with a ResNet, either a 3D stem with ResNet-18 as in SVTS [[8]](#ref-8) or AV-HuBERT; 13 use plain convolution stacks, 2 transformer front ends, 1 a mobile backbone. LightL2S swaps ResNet-18 for MoViNet-A0 and the Conformer for a Zipformer (§2.2-2.3).

**State of the art:** LipVoicer (2023), guided by lip-reader text at inference, has the lowest LRS3 WER, 20.62% under one recognizer ([concurrent], 2026) [[4]](#ref-4) and 21.4% in its own paper [[3]](#ref-3); LightL2S is 43.4 points behind, three times the error<!--calc-->.

A mobile backbone is not new to the task: LipVoicer encodes the lip video with a 3D convolution, ShuffleNet v2 and a temporal convolution network [[3]](#ref-3), and FastLTS had already replaced the 3D-CNN front end for speed [[5]](#ref-5). MoViNet-A0 itself appears in no earlier system, and the Zipformer in none of the 40 (Appendix). The only backbone evidence is one ablation row, Conformer 66.3% WER at 1.09 GMacs against Zipformer 64.8% at 0.80 (Table 3), with no run count or spread, too thin for "the overall performance is improved" (§4.3); the front end has no ablation. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS3 overt speech video | Recorded speech video | – | standard |
| M02 Training-only supervision | HuBERT units (200 clusters), F0, waveform | Paired-audio targets | – | standard |
| M03 Training and adaptation | One A100, 100 epochs; runs not stated | Training records | – | standard |
| M04 Use-time action | Overt speech, audio muted | Silent or overt | – | standard |
| M05 Sensors | 88x88 grayscale mouth crop | Camera video | – | standard |
| M06 Processing and decoding | MoViNet-A0, Zipformer, DDSP vocoder | Of 40 earlier systems: ResNet-based encoder (16) | [[4]](#ref-4) (2026): LRS3 WER 20.62% | standard |
| M07 Lexicon and LM | Reference speaker embedding (ESPnet) | Reference-audio speaker embedding | – | standard |
| M08 Output | 16 kHz waveform | Waveform | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | LRS3 recordings, original splits | Corpus references | – | standard |
| M12 Evaluation | Auto-AVSR WER, UTMOS, 10 listeners | ASR WER and listener test | – | standard |
| M13 Device and cost | 0.80 GMacs per second of video | Of 40 earlier systems: no cost figure (32) | – | ahead |

## Where the claims outrun the evidence

- Speaker similarity (§4.1-4.2): LightL2S conditions F0 on a reference speaker embedding (§2.3; asterisk, Table 1). Its SECS (0.72) and similarity MOS (3.72) are set against DiffV2S and NaturalL2S, which get no reference audio (SECS 0.63 each); among reference-conditioned systems it trails IntelligibleL2S, 0.72 against 0.76 [[9]](#ref-9). The embedding's test audio is not stated (§3.2).
- "Comparable to IntelligibleL2S and DiffV2S" (§4.2) holds for naturalness (3.63 against 3.29 and 3.69), not intelligibility (3.20 against 3.72 and 3.49, Table 2; 10 listeners).
- Synchronization (§4.1): LSE-C of 8.01 exceeds ground truth (7.63), so it cannot rank synchronization.
- The intelligibility gap is framed against five baselines (Table 1); the lowest earlier LRS3 WER, LipVoicer's 21.4% [[3]](#ref-3), is neither compared nor cited.
- The "first attempt" claim (§1) holds against the 40 earlier systems (Appendix); the compute comparison omits DiffV2S, whose code is unreleased (§4.1).

## What the field needs next

- M13: run time, peak memory and energy on a named phone or embedded board for LightL2S and the baselines, with the counting tool stated.
- M06: a matched ablation of MoViNet-A0, ShuffleNet v2 and ResNet-18 front ends with Conformer and Zipformer backbones on the same LRS3 data, over several seeds.
- M02: distillation from an AV-HuBERT teacher, or lip-reader text [[3]](#ref-3), within the 1-GMac budget, to tell a capacity limit from a supervision limit.

## Questions for the authors

- How were GMacs counted, and do they include the speaker-embedding extractor and face alignment?
- From which audio is the test-time reference speaker embedding taken?
- How many training runs underlie Tables 1 and 3, and what is the spread?
- Is WER computed on the full LRS3 test set, and with which text normalization?

## Appendix: literature search

**M13, video-to-speech-compute-cost-reporting.** Inclusion rule: the 54 video-to-speech systems of the shared population (speech synthesized from talking-face or lip video, audio muted at test; include and exclude decisions of the topic table M06 video-to-speech-flow-matching-decoder), each labelled by the inference cost its main text reports for its own model; motivation-only mentions, ablation-only parameter figures and server-side inference behind a mobile front end are not reports; versions count once. Counts: 6,075 slot-filled (unique studies); 165 keyword matches (unique studies). Population against first public 2025-08: 40 prior, 10 [concurrent], 3 [later]. Usual design over the 40 prior systems (confirmed): no cost figure 32; parameter count 4; measured run time 6; analytic latency estimate 1; operation count 0; on-device measurement 0. [Concurrent]: FLOPs and latency in [[10]](#ref-10), real-time factor in one more. Keyword matches for operation counts, parameters, run time, latency, model size, throughput and device names were checked at each passage for all 40. Read: [[8]](#ref-8) Table 1, [[5]](#ref-5) Abstract and Table 5, [[7]](#ref-7) Table 9, [[6]](#ref-6) Sec. 4.2 (prior); [[4]](#ref-4) Table 1 ([concurrent]). Known-item recall 1.0 (4 seeds).

**M06, video-to-speech-visual-encoder-efficiency.** Inclusion rule: the same 54 systems, each prior system labelled by the visual encoder its main text names for its own model (ResNet-based, including AV-HuBERT; plain convolution stack; mobile backbone such as MobileNet, ShuffleNet, MoViNet, EfficientNet or depthwise-separable blocks; transformer front end; handcrafted features; not named) and by whether its sequence model is a Zipformer; encoders named only in related work or for auxiliary face or speaker models do not count. Counts: 7,345 slot-filled (unique studies); 165 keyword matches (unique studies). Usual design over the 40 prior systems (confirmed): ResNet-based 16; plain convolution stack 13; not named 6; transformer front end 2; handcrafted features 2; mobile backbone 1 ([[3]](#ref-3)); Zipformer 0. Read: [[8]](#ref-8) Sec. 2, [[3]](#ref-3) Sec. 4 and Table 4, [[5]](#ref-5) Abstract (prior); [[4]](#ref-4) Table 1 ([concurrent]). Known-item recall 1.0 (4 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liang, Y., Yang, K., Liu, F., Li, A., Li, X., Zheng, C. “LightL2S: Ultra-Low Complexity Lip-to-Speech Synthesis for Multi-Speaker Scenarios.” *Interspeech 2025*, 2025, 3783-3787. doi:[10.21437/Interspeech.2025-1478](https://doi.org/10.21437/Interspeech.2025-1478). Target. Read as the ISCA Archive proceedings version. [wiki: isca-liang25d-lightl2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liang25d-lightl2s/article.md) [wiki: isca-liang25d_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liang25d_interspeech/article.md)
2. <a id="ref-2"></a>Kim, M., Hong, J., Ro, Y. M. “Lip-to-Speech Synthesis in the Wild with Multi-task Learning.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10095582](https://doi.org/10.1109/ICASSP49357.2023.10095582). arXiv:[2302.08841](https://arxiv.org/abs/2302.08841). Prior; baseline of the target; its WER and GMacs are the target's measurements (Table 1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-in-the-wild-with-multi-task-learning) [wiki: arxiv-2302.08841](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08841/article.md)
3. <a id="ref-3"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). Prior; not cited by the target; deciding prior for M06 (ShuffleNet v2 lip encoder) and state of the art in its own paper. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
4. <a id="ref-4"></a>Liang, Y., Li, A., Yang, K., Yu, G., Liu, F., Dai, L., et al. “SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2602.11477](https://doi.org/10.48550/arXiv.2602.11477). arXiv:[2602.11477](https://arxiv.org/abs/2602.11477). Same-group follow-up; its Table 1 scores LRS3 systems with one recognizer. State of the art for M06. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sld-l2s-hierarchical-subspace-latent-diffusion-for-high-fidelity-lip-to-speech-synthesis) [wiki: arxiv-2602.11477](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477/article.md) [wiki: arxiv-2602.11477-sldl2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477-sldl2s/article.md)
5. <a id="ref-5"></a>Wang, Y., Zhao, Z. “FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis.” *Proceedings of the 30th ACM International Conference on Multimedia*, 2022, 5678-5687. doi:[10.1145/3503161.3548194](https://doi.org/10.1145/3503161.3548194). arXiv:[2207.03800](https://arxiv.org/abs/2207.03800). Prior; deciding prior for M13 and M06 (speed-oriented system, transformer front end). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis) [wiki: arxiv-2207.03800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.03800/article.md)
6. <a id="ref-6"></a>Hegde, S. B., Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. “Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild.” *Proceedings of the 30th ACM International Conference on Multimedia*, 2022, 6250-6258. doi:[10.1145/3503161.3548081](https://doi.org/10.1145/3503161.3548081). arXiv:[2209.00642](https://arxiv.org/abs/2209.00642). Prior; cited by the target; deciding prior for M13 (parameter count and run time, LRS3 test). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-for-arbitrary-speakers-in-the-wild) [wiki: arxiv-2209.00642](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.00642/article.md)
7. <a id="ref-7"></a>Kim, M., Hong, J., Ro, Y. M. “Lip to Speech Synthesis with Visual Context Attentional GAN.” *Advances in Neural Information Processing Systems 34 (NeurIPS 2021)*, 2021. arXiv:[2204.01726](https://arxiv.org/abs/2204.01726). Prior; baseline of the target; deciding prior for M13 (inference time). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-with-visual-context-attentional-gan) [wiki: arxiv-2204.01726](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01726/article.md)
8. <a id="ref-8"></a>Mira, R., Haliassos, A., Petridis, S., Schuller, B. W., Pantic, M. “SVTS: Scalable Video-to-Speech Synthesis.” *Interspeech 2022*, 2022, 1836-1840. doi:[10.21437/Interspeech.2022-10770](https://doi.org/10.21437/Interspeech.2022-10770). arXiv:[2205.02058](https://arxiv.org/abs/2205.02058). Prior; cited by the target; deciding prior for M06 (3D stem with ResNet-18 and Conformer) and M13 (parameter counts). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/svts-scalable-video-to-speech-synthesis) [wiki: arxiv-2205.02058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.02058/article.md)
9. <a id="ref-9"></a>Choi, J., Kim, M., Ro, Y. M. “Intelligible Lip-to-Speech Synthesis with Speech Units.” *Interspeech 2023*, 2023, 4349-4353. doi:[10.21437/Interspeech.2023-194](https://doi.org/10.21437/Interspeech.2023-194). arXiv:[2305.19603](https://arxiv.org/abs/2305.19603). Prior; baseline of the target; its SECS is the target's measurement (Table 1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/intelligible-lip-to-speech-synthesis-with-speech-units) [wiki: arxiv-2305.19603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.19603/article.md) [wiki: isca-choi23-liptospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23-liptospeech/article.md) [wiki: isca-choi23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23_interspeech/article.md)
10. <a id="ref-10"></a>Liu, Y., Fang, Y., Lin, Z. “DiVISe: Direct Visual-Input Speech Synthesis Preserving Speaker Characteristics And Intelligibility.” *arXiv preprint*, 2025. arXiv:[2503.05223](https://arxiv.org/abs/2503.05223). [concurrent]; reports FLOPs and latency on LRS3 (Sec. 6). [concurrent] [wiki: arxiv-2503.05223](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.05223/article.md)

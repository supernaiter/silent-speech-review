# LightL2S: Ultra-Low Complexity Lip-to-Speech Synthesis for Multi-Speaker Scenarios

Liang, Y., Yang, K., Liu, F., Li, A., Li, X., Zheng, C. · Interspeech 2025 · 2025 · [doi:10.21437/Interspeech.2025-1478](https://doi.org/10.21437/Interspeech.2025-1478)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS3 overt speech video | Recorded speech video |  | ● Standard (Inherited from the LRS3 lip-to-speech lineage.) |
| M02 Teacher signal | HuBERT units (200 clusters), F0, waveform | Paired-audio targets |  | ● Standard (Unit targets follow ReVISE and IntelligibleL2S; no text.) |
| M03 Train / calibrate | One A100, 100 epochs; runs not stated | Training records |  | ● Standard (No run count or spread for Tables 1 and 3.) |
| M04 Use-time act | Overt speech, audio muted | Silent or overt |  | ● Standard (Inherited.) |
| M05 Sensing | 88x88 grayscale mouth crop | Camera video |  | ● Standard (Inherited.) |
| M06 Decoding | MoViNet-A0, Zipformer, DDSP vocoder | Of 40 earlier systems: ResNet-based encoder | 16 of 40 | ● Standard (Mobile lip encoder precedes it (LipVoicer); front end not ablated.) |
| M07 Runtime aids | Reference speaker embedding (ESPnet) | Reference-audio speaker embedding |  | ● Standard (Source audio at test not stated.) |
| M08 Output | 16 kHz waveform | Waveform |  | ● Standard (Inherited.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 recordings, original splits | Corpus references |  | ● Standard (Inherited.) |
| M12 Evaluation | Auto-AVSR WER, UTMOS, 10 listeners | ASR WER and listener test |  | ● Standard (Similarity compared across reference and reference-free systems.) |
| M13 Hardware & limits | 0.80 GMacs per second of video | Of 40 earlier systems: no cost figure | 32 of 40 | ▲ Ahead (First sub-1-GMac LRS3 system; no device measurement.) |

</details>

## Verdict

On LRS3, LightL2S [[1]](#ref-1) is the first lip-to-speech system shown under 1 GMac per second of video (0.80 GMacs at 64.8% WER, Table 1), about 18 times below the lightest earlier system measured, Multi-task (14.62 GMacs, 56.8%) [[2]](#ref-2)<!--calc-->; its intelligibility was and is below the best, LipVoicer at 21.4% [[3]](#ref-3), 20.62% under Auto-AVSR in a [concurrent] table [[4]](#ref-4). The cost result (M13) is ahead as a first demonstration: the three earlier systems measured alongside it need 14.62-32.34 GMacs (Table 1), and none of 40 earlier systems states an operation count (Appendix). The encoder change (M06) is standard: a mobile lip encoder already appears in LipVoicer [[3]](#ref-3), and the Zipformer, new to the task (0 of 40, Appendix), buys 0.29 GMacs and 1.5 WER points in one ablation row (Table 3)<!--calc-->. No ablation swaps MoViNet-A0 for ResNet-18, and baselines also differ in AV-HuBERT, text supervision and data (§4.1); "optimized for edge devices" (§1) has no device measurement.

## Against the field, component by component

### M13 Device and cost: operation budget

**Usual approach:** Of 40 earlier video-to-speech systems (Appendix), 32 give no inference-cost figure for their own model; 4 state a parameter count, 6 a measured run time, and none an operation count or an on-device measurement. LightL2S reports GMacs per second of video for itself and four baselines (Table 1).

**State of the art:** No system in the population states a lower operation count on LRS3 than LightL2S (2025, 0.80 GMacs); the error-rate frontier is LipVoicer (2023), 20.62% WER (M06).

The authors claim the first attempt at this complexity (§1), and the priors do not contradict it: FastLTS reports a 19.76× speedup over Lip2Wav on 3-s inputs of one speaker, at 50.09 M parameters [[5]](#ref-5); VCA-GAN 25.89 ms for 3 s of speech [[6]](#ref-6); Hegde et al. 18 M parameters and 0.5 s per second of speech on LRS3 [[7]](#ref-7); SVTS 27.3 to 87.6 M parameters [[8]](#ref-8). Such figures do not place any of the 40 under 1 GMac (Appendix). Against matched rows in one table, LightL2S beats VCA-GAN by 24.8 WER points at about one thirty-seventh of its compute, and trails Multi-task by 8.0 points (14% relative) at one eighteenth<!--calc-->. This is a new operating point, not a better system; the authors call intelligibility the open problem (§5). Verdict: ahead, first in-the-wild lip-to-speech shown under 1 GMac; closest prior Multi-task. The edge claim stays untested: GMacs are all it reports (§4.1).

### M06 Processing: visual encoder and sequence backbone

**Usual approach:** Of 40 earlier systems (Appendix), 16 encode the lip video with a ResNet, either a 3D stem with ResNet-18 as in SVTS [[8]](#ref-8) or AV-HuBERT; 13 use plain convolution stacks, 2 transformer front ends, 1 a mobile backbone. LightL2S swaps ResNet-18 for MoViNet-A0 and the Conformer for a Zipformer (§2.2-2.3).

**State of the art:** LipVoicer (2023), guided by lip-reader text at inference, has the lowest LRS3 WER, 20.62% re-scored with Auto-AVSR in a [concurrent] 2026 table [[4]](#ref-4); under the same recognizer LightL2S is 44.2 points behind, about three times the error<!--calc-->.

A mobile backbone is not new to the task: LipVoicer's diffusion model encodes the lip crop with a 3D convolution, ShuffleNet v2 and a temporal convolution network, though its full pipeline also runs a ResNet-18 face encoder and a lip reader [[3]](#ref-3); FastLTS had replaced the 3D-CNN front end with a transformer at equal performance [[5]](#ref-5). MoViNet-A0 itself appears in no earlier system, and the Zipformer in none of the 40 (Appendix). The Zipformer, an off-the-shelf ASR encoder, does not earn ahead: its evidence is one ablation row, Conformer 66.3% WER at 1.09 GMacs against 64.8% at 0.80 (Table 3), with no run count or spread, too thin for "the overall performance is improved" (§4.3). The front end has no ablation. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS3 overt speech video | Recorded speech video | – | standard |
| M02 Training-only supervision | HuBERT units (200 clusters), F0, waveform | Paired-audio targets | – | standard |
| M03 Training and adaptation | One A100, 100 epochs; runs not stated | Training records | – | standard |
| M04 Use-time action | Overt speech, audio muted | Silent or overt | – | standard |
| M05 Sensors | 88x88 grayscale mouth crop | Camera video | – | standard |
| M06 Processing and decoding | MoViNet-A0, Zipformer, DDSP vocoder | Of 40 earlier systems: ResNet-based encoder (16) | LipVoicer re-scored in [[4]](#ref-4): LRS3 WER 20.62% | standard |
| M07 Lexicon and LM | Reference speaker embedding (ESPnet) | Reference-audio speaker embedding | – | standard |
| M08 Output | 16 kHz waveform | Waveform | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | LRS3 recordings, original splits | Corpus references | – | standard |
| M12 Evaluation | Auto-AVSR WER, UTMOS, 10 listeners | ASR WER and listener test | – | standard |
| M13 Device and cost | 0.80 GMacs per second of video | Of 40 earlier systems: no cost figure (32) | – | ahead |

## Where the claims outrun the evidence

- Speaker similarity (§4.2): the authors mark reference-embedding systems (asterisk, Table 1) and credit the speaker embedding (§4.1), yet call the top similarity MOS (3.72) proof of identity preservation. DiffV2S (video-derived embedding) [[9]](#ref-9) and [concurrent] same-group NaturalL2S (none) [[10]](#ref-10) get no reference audio; on SECS LightL2S trails reference-conditioned IntelligibleL2S, 0.72 against 0.76 [[11]](#ref-11). The embedding's test audio is not stated (§3.2).
- "Comparable to IntelligibleL2S and DiffV2S" (§4.2) holds for naturalness (3.63 against 3.29 and 3.69), not intelligibility (3.20 against 3.72 and 3.49, Table 2; 10 listeners).
- The intelligibility gap is framed against five baselines (Table 1); the lowest earlier LRS3 WER, LipVoicer's 21.4% [[3]](#ref-3), is neither compared nor cited.
- The compute comparison omits DiffV2S, whose code is unreleased (§4.1).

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

**M13, video-to-speech-compute-cost-reporting.** Inclusion rule: the 54 video-to-speech systems of the shared population (speech synthesized from talking-face or lip video, audio muted at test; include and exclude decisions of the topic table M06 video-to-speech-flow-matching-decoder), each labelled by the inference cost its main text reports for its own model; motivation-only mentions, ablation-only parameter figures and server-side inference behind a mobile front end are not reports; versions count once. Counts: 6,075 slot-filled (unique studies); 165 keyword matches (unique studies). Population against first public 2025-08: 40 prior, 10 [concurrent], 3 [later]. Usual design over the 40 prior systems (confirmed): no cost figure 32; parameter count 4; measured run time 6; analytic latency estimate 1; operation count 0; on-device measurement 0. [Concurrent]: FLOPs and latency in [[12]](#ref-12), real-time factor in one more. Keyword matches for operation counts, parameters, run time, latency, model size, throughput and device names were checked at each passage for all 40. Read: [[8]](#ref-8) Table 1, [[5]](#ref-5) Abstract and Table 5, [[6]](#ref-6) Table 9, [[7]](#ref-7) Sec. 4.2 (prior); [[4]](#ref-4) Table 1 ([concurrent]). Known-item recall 1.0 (4 seeds).

**M06, video-to-speech-visual-encoder-efficiency.** Inclusion rule: the same 54 systems, each prior system labelled by the visual encoder its main text names for its own model (ResNet-based, including AV-HuBERT; plain convolution stack; mobile backbone such as MobileNet, ShuffleNet, MoViNet, EfficientNet or depthwise-separable blocks; transformer front end; handcrafted features; not named) and by whether its sequence model is a Zipformer; encoders named only in related work or for auxiliary face or speaker models do not count. Counts: 7,345 slot-filled (unique studies); 165 keyword matches (unique studies). Usual design over the 40 prior systems (confirmed): ResNet-based 16; plain convolution stack 13; not named 6; transformer front end 2; handcrafted features 2; mobile backbone 1 ([[3]](#ref-3); its ResNet-18 encodes the face image, an auxiliary input under the rule); Zipformer 0. Read: [[8]](#ref-8) Sec. 2, [[3]](#ref-3) Sec. 4 and Table 4, [[5]](#ref-5) Abstract (prior); [[4]](#ref-4) Table 1 ([concurrent]). Known-item recall 1.0 (4 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liang, Y., Yang, K., Liu, F., Li, A., Li, X., Zheng, C. “LightL2S: Ultra-Low Complexity Lip-to-Speech Synthesis for Multi-Speaker Scenarios.” *Interspeech 2025*, 2025, 3783-3787. doi:[10.21437/Interspeech.2025-1478](https://doi.org/10.21437/Interspeech.2025-1478). Target; ISCA Archive proceedings version. [wiki: isca-liang25d-lightl2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liang25d-lightl2s/article.md) [wiki: isca-liang25d_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liang25d_interspeech/article.md)
2. <a id="ref-2"></a>Kim, M., Hong, J., Ro, Y. M. “Lip-to-Speech Synthesis in the Wild with Multi-task Learning.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10095582](https://doi.org/10.1109/ICASSP49357.2023.10095582). arXiv:[2302.08841](https://arxiv.org/abs/2302.08841). Prior; baseline of the target; its WER and GMacs are the target's measurements (Table 1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-in-the-wild-with-multi-task-learning) [wiki: arxiv-2302.08841](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08841/article.md)
3. <a id="ref-3"></a>Yemini, Y., Shamsian, A., Bracha, L., Gannot, S., Fetaya, E. “LipVoicer: Generating Speech from Silent Videos Guided by Lip Reading.” *International Conference on Learning Representations (ICLR)*, 2024. arXiv:[2306.03258](https://arxiv.org/abs/2306.03258). Prior; not cited by the target; deciding prior for M06 (ShuffleNet v2 lip encoder) and state of the art in its own paper. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipvoicer-generating-speech-from-silent-videos-guided-by-lip-reading) [wiki: arxiv-2306.03258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.03258/article.md)
4. <a id="ref-4"></a>Liang, Y., Li, A., Yang, K., Yu, G., Liu, F., Dai, L., et al. “SLD-L2S: Hierarchical Subspace Latent Diffusion for High-Fidelity Lip to Speech Synthesis.” *AAAI 2026 (arXiv:2602.11477)*, 2026. doi:[10.48550/arXiv.2602.11477](https://doi.org/10.48550/arXiv.2602.11477). arXiv:[2602.11477](https://arxiv.org/abs/2602.11477). [concurrent] same-group study; its Table 1 re-scores LRS3 systems with Auto-AVSR. State of the art for M06. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sld-l2s-hierarchical-subspace-latent-diffusion-for-high-fidelity-lip-to-speech-synthesis) [wiki: arxiv-2602.11477](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477/article.md) [wiki: arxiv-2602.11477-sldl2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.11477-sldl2s/article.md)
5. <a id="ref-5"></a>Wang, Y., Zhao, Z. “FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis.” *Proceedings of the 30th ACM International Conference on Multimedia*, 2022, 5678-5687. doi:[10.1145/3503161.3548194](https://doi.org/10.1145/3503161.3548194). arXiv:[2207.03800](https://arxiv.org/abs/2207.03800). Prior; deciding prior for M13 and M06 (non-autoregressive speedup, transformer front end). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis) [wiki: arxiv-2207.03800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.03800/article.md)
6. <a id="ref-6"></a>Kim, M., Hong, J., Ro, Y. M. “Lip to Speech Synthesis with Visual Context Attentional GAN.” *Advances in Neural Information Processing Systems 34 (NeurIPS 2021)*, 2021. arXiv:[2204.01726](https://arxiv.org/abs/2204.01726). Prior; baseline of the target; deciding prior for M13 (inference time). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-with-visual-context-attentional-gan) [wiki: arxiv-2204.01726](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01726/article.md)
7. <a id="ref-7"></a>Hegde, S. B., Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. “Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild.” *Proceedings of the 30th ACM International Conference on Multimedia*, 2022, 6250-6258. doi:[10.1145/3503161.3548081](https://doi.org/10.1145/3503161.3548081). arXiv:[2209.00642](https://arxiv.org/abs/2209.00642). Prior; cited by the target; deciding prior for M13 (parameter count and run time, LRS3 test). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-for-arbitrary-speakers-in-the-wild) [wiki: arxiv-2209.00642](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.00642/article.md)
8. <a id="ref-8"></a>Mira, R., Haliassos, A., Petridis, S., Schuller, B. W., Pantic, M. “SVTS: Scalable Video-to-Speech Synthesis.” *Interspeech 2022*, 2022, 1836-1840. doi:[10.21437/Interspeech.2022-10770](https://doi.org/10.21437/Interspeech.2022-10770). arXiv:[2205.02058](https://arxiv.org/abs/2205.02058). Prior; cited by the target; deciding prior for M06 (3D stem with ResNet-18 and Conformer) and M13 (parameter counts). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/svts-scalable-video-to-speech-synthesis) [wiki: arxiv-2205.02058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.02058/article.md)
9. <a id="ref-9"></a>Choi, J., Hong, J., Ro, Y. M. “DiffV2S: Diffusion-based Video-to-Speech Synthesis with Vision-guided Speaker Embedding.” *2023 IEEE/CVF International Conference on Computer Vision (ICCV)*, 2023, 7778-7787. doi:[10.1109/ICCV51070.2023.00718](https://doi.org/10.1109/ICCV51070.2023.00718). arXiv:[2308.07787](https://arxiv.org/abs/2308.07787). Prior; baseline of the target; speaker embedding derived from video. [wiki: arxiv-2308.07787-diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.07787-diffv2s/article.md) [wiki: cvf23-choi_diffv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-choi_diffv2s/article.md)
10. <a id="ref-10"></a>Liang, Y., Liu, F., Li, A., Li, X., Zheng, C. “NaturalL2S: End-to-End High-quality Multispeaker Lip-to-Speech Synthesis with Differential Digital Signal Processing.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2502.12002](https://doi.org/10.48550/arXiv.2502.12002). arXiv:[2502.12002](https://arxiv.org/abs/2502.12002). [concurrent] same-group study; baseline of the target; no reference speaker embedding. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/naturall2s-end-to-end-high-quality-multispeaker-lip-to-speech-synthesis-with-differential-digita) [wiki: arxiv-2502.12002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.12002/article.md)
11. <a id="ref-11"></a>Choi, J., Kim, M., Ro, Y. M. “Intelligible Lip-to-Speech Synthesis with Speech Units.” *Interspeech 2023*, 2023, 4349-4353. doi:[10.21437/Interspeech.2023-194](https://doi.org/10.21437/Interspeech.2023-194). arXiv:[2305.19603](https://arxiv.org/abs/2305.19603). Prior; baseline of the target; its SECS is the target's measurement (Table 1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/intelligible-lip-to-speech-synthesis-with-speech-units) [wiki: arxiv-2305.19603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.19603/article.md) [wiki: isca-choi23-liptospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23-liptospeech/article.md) [wiki: isca-choi23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23_interspeech/article.md)
12. <a id="ref-12"></a>Liu, Y., Fang, Y., Lin, Z. “DiVISe: Direct Visual-Input Speech Synthesis Preserving Speaker Characteristics And Intelligibility.” *arXiv preprint*, 2025. arXiv:[2503.05223](https://arxiv.org/abs/2503.05223). [concurrent]; reports FLOPs and latency on LRS3 (Sec. 6). [concurrent] [wiki: arxiv-2503.05223](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2503.05223/article.md)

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
- [`components/M06/video-to-speech-visual-encoder-efficiency.csv`](../../components/M06/video-to-speech-visual-encoder-efficiency.csv): M06 topic "video-to-speech-visual-encoder-efficiency", every candidate paper with its decision (7345 slot-filled, 165 pattern match, usual design in 16, 4 read in full)
- [`components/M13/video-to-speech-compute-cost-reporting.csv`](../../components/M13/video-to-speech-compute-cost-reporting.csv): M13 topic "video-to-speech-compute-cost-reporting", every candidate paper with its decision (6075 slot-filled, 165 pattern match, usual design in 32, 5 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [Evaluation of End-to-End Continuous Spanish Lipreading in Different Data Conditions](../evaluation-of-end-to-end-continuous-spanish-lipreading-in-different-data-conditions/) (2025). Slightly behind the authors' own earlier Spanish lip-reading results (VLRF 24.8% vs 21.8% WER); the state-of-the-art claim omits them, and the training is a standard fine-tune.
- [From Faces to Voices: Learning Hierarchical Representations for High-quality Video-to-Speech](../from-faces-to-voices-learning-hierarchical-representations-for-high-quality-video-to-speech/) (2025). Most natural speech on LRS3 with the voice inferred from video in 2025 (UTMOS 4.031 vs 3.058 for DiffV2S), still above later video-only reports; WER trails Intelligible and the face cues add little.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

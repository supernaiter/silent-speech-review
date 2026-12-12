# Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition

Qianhui Liu, Jiadong Wang, Yang Wang, Xin Yang, Gang Pan, Haizhou Li. IEEE Transactions on Computers 74(9), 2025. [doi:10.1109/TC.2025.3582069](https://doi.org/10.1109/TC.2025.3582069) · [arXiv:2408.16564](https://arxiv.org/abs/2408.16564)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | DVSlip-Audio (DVS-Lip events with their audio) and EventLRW (100 LRW words converted to events by simulation) | Existing recorded corpora |  | ● Standard (No new recording; EventLRW split sizes not stated.) |
| M02 Teacher signal | Word labels only | Word labels |  | ● Standard (No auxiliary supervision.) |
| M03 Train / calibrate | Each branch pre-trained alone, then fine-tuned jointly; babble noise added for the noise tests | Training on the target corpus |  | ● Standard (Speaker-independent split from DVS-Lip.) |
| M04 Use-time act | Voiced speech: audio plus lip events | Voiced speech |  | ● Standard (As in the field.) |
| M05 Sensing | DAVIS346 lip events downsampled to 44x44; 40-dimensional filterbank audio | Event-camera lip crops; filterbank audio |  | ● Standard (Downsampling below the 88x88 used by earlier event lip readers.) |
| M06 Decoding | Spiking network; visual cues query speech features in two attention blocks under a causal mask | Concatenation of the two spiking streams | 3 of 6 | ● Standard (Leads re-implemented fusions by 0.74-1.2 points; visual stream 50.03% against 72.10% prior and 75.3% concurrent spiking.) |
| M07 Runtime aids | None (closed-vocabulary classifier) | None for word classification |  | – Not applicable (Word classification.) |
| M08 Output | One of 100 words | Word class |  | ● Standard (As in the field.) |
| M09 Confirmation | None | None in offline studies |  | – Not applicable (Offline study.) |
| M10 Correction | None | None in offline studies |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus word labels | Corpus labels |  | ● Standard (As in the field.) |
| M12 Evaluation | Held-out speakers, top-1 accuracy; re-implemented baselines; one run each | Held-out test set, one run per system |  | ✕ Not reported (Run spread not given for leads of about one point; cue configuration fixed on test subsets.) |
| M13 Hardware & limits | Causal network but per-clip input segmentation; energy from 45 nm operation counts | Operation-count energy estimates |  | ● Standard (Not measured on hardware.) |

</details>

## Verdict

The paper's 86.53% (86.41% in the journal version) [[1]](#ref-1) is the first and still the only published audio-visual result on DVSlip-Audio (DVS-Lip lip events with audio, 100 words, 10 held-out speakers), so it opened a benchmark; on the same split its best re-implemented spiking fusion reaches 85.21% and the authors' own non-spiking model 87.34%. The changed component, spiking attention in which visual cues query the speech features under a causal mask (M06), is standard: it departs from the concatenation used by 3 of 6 earlier spiking audio-visual recognisers (Appendix), but cross-modal attention was already in one of them [[2]](#ref-2), and the 1.2-point lead over the best re-implemented fusion comes from one run per system. The real gain is in babble noise. The visual cue is weak: the visual stream alone scores 50.03% on the same test speakers where the best prior event lip reader reached 72.10% [[3]](#ref-3) and a [concurrent] spiking one 75.3% [[4]](#ref-4). Causality stops at the network's input.

## Against the field, component by component

### M06 Decoding: visual-cued spiking fusion

**Usual approach:** earlier spiking audio-visual recognisers mostly concatenate the streams (3 of 6, Appendix), the rest add currents or merge connectivity [[5]](#ref-5); here the visual embedding queries the speech features in two attention blocks.

**State of the art:** DVSlip-Audio has no result from any other group (Appendix); the bar is the paper's own non-spiking ResNet+LSTM (2025) at 87.34% on DVSlip-Audio and 97.06% on EventLRW (Table III, p. 10), 0.93 and 0.30 points above HI-AVSNN<!--calc-->.

Guo et al. had cross-attention in both directions [[2]](#ref-2); new is one stream querying the other at several depths under a causal mask (0 of 6, Appendix). No ablation swaps query and key (Sec. IV-F, p. 9), so the cueing direction is asserted, not tested.

The five comparison fusions are the authors' re-implementations with matched frontends (Sec. IV-C, p. 6). HI-AVSNN leads Jiang et al.'s current addition by 1.2 points on DVSlip-Audio (86.41 vs 85.21) and Liu et al. by 0.74 on EventLRW (96.76 vs 96.02), there with 13.03M parameters against 11.42M<!--calc-->. Treated as independent samples of 4,975 items, that lead is under two binomial standard errors; no run spread is given<!--calc-->.

At -5 dB babble, accuracy is 62.43% audio-only, 73.87% with concatenation and 76.87% with HI-AVSNN on DVSlip-Audio, and 81.52, 87.00 and 91.10 on EventLRW (Table II, p. 8): a 31.5% relative cut in errors over concatenation on EventLRW and 11.5% on DVSlip-Audio<!--calc-->. Only concatenation is run in noise.

The visual stream reaches 50.03% alone. On the same DVS-Lip test set the non-spiking MSTP reached 72.10% [[3]](#ref-3) and its spiking adaptation 60.2% [[6]](#ref-6); [concurrent] work reached 75.08% [[7]](#ref-7) and, spiking, 75.3% [[4]](#ref-4). The first author's own spiking event lip reader [[8]](#ref-8), cited in Sec. II-A, is not used as the frontend, and the events are downsampled to 44 by 44 pixels (Sec. IV-B, p. 6). A cue 22 to 25 points below these readers says little about cueing with a good one<!--calc-->. Verdict: standard.

### M13 Operation: causality and energy

**Usual approach:** energy from operation counts, the community's common approach per Sec. IV-G (p. 9); the target names only Yu et al. and Guo et al. as non-causal (Sec. IV-E, p. 8).

**State of the art:** no energy figure on DVSlip-Audio besides the target's; on another task, GRID sentence recognition, NAVIR (2026) [[9]](#ref-9) measures energy on a neuromorphic chip, about 5-fold lower per inference than a Raspberry Pi CPU.

The network is causal, the input pipeline is not: each clip is cut into 28 or 29 segments and longer audio is resampled to that count (Sec. IV-B, p. 6), which needs the end of the clip. The authors note that memory-access energy lies outside their estimate (Sec. IV-G, p. 10). Against a ResNet+LSTM ANN the estimate is 1.20 against 2.10 mJ for 0.93 points less accuracy, about 1.75 times; the first version's 3 times was against a same-structure ANN, a comparison the journal version drops<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | DVSlip-Audio (DVS-Lip events with their audio) and EventLRW (100 LRW words converted to events by simulation) | Existing recorded corpora | – | standard |
| M02 Training-only supervision | Word labels only | Word labels | – | standard |
| M03 Training and adaptation | Each branch pre-trained alone, then fine-tuned jointly; babble noise added for the noise tests | Training on the target corpus | – | standard |
| M04 Use-time action | Voiced speech: audio plus lip events | Voiced speech | – | standard |
| M05 Sensors | DAVIS346 lip events downsampled to 44x44; 40-dimensional filterbank audio | Event-camera lip crops; filterbank audio | – | standard |
| M06 Processing and decoding | Spiking network; visual cues query speech features in two attention blocks under a causal mask | Concatenation of the two spiking streams (3) | – | standard |
| M07 Lexicon and LM | None (closed-vocabulary classifier) | None for word classification | – | not applicable |
| M08 Output | One of 100 words | Word class | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | Corpus word labels | Corpus labels | – | standard |
| M12 Evaluation | Held-out speakers, top-1 accuracy; re-implemented baselines; one run each | Held-out test set, one run per system | – | not reported |
| M13 Device and cost | Causal network but per-clip input segmentation; energy from 45 nm operation counts | Operation-count energy estimates | – | standard |

## Where the claims outrun the evidence

- "Outperforms existing audio-visual SNN fusion techniques" (Abstract, p. 1) rests on re-implementations, one run each, with leads of 0.74 to 1.2 points (Table I, p. 7).
- "Causal, real-time" (Sec. III-D, p. 5) conflicts with per-clip segmentation (Sec. IV-B, p. 6).
- Between versions only the HI-AVSNN rows change (Table II, p. 8).
- The cue configuration (2,3) is fixed from ablations on DVSlip-Audio clean and noisy samples, apparently test samples, since no validation split is described (Sec. IV-F, p. 9).

## What the field needs next

- M06: swap query and key, and test the fusion with a visual stream near the 75% of current spiking event lip readers<!--calc-->.
- M06: repeated runs with spread, and the noise test for every comparison fusion.
- M13: fixed-duration input segments timed in seconds, and energy measured on neuromorphic hardware.

## Questions for the authors

- What are the EventLRW split sizes?
- Was the (2,3) configuration chosen on test data?
- Why not use the spiking lip reader of Liu, Ge and Li as the visual frontend?
- How many runs stand behind each Table I row, and what is their spread?

## Appendix: literature search

Topic spiking-neural-network-decoder (M06), appended to the topic table. Inclusion rule: spiking audio-visual recognisers that classify speech or other categories from an audio stream fused with a visual stream (lip events, lip video or paired images); the design compared is the fusion operator; visual-only spiking lip readers, non-spiking audio-visual recognisers, datasets validated only with non-spiking networks, Siamese networks and reviews excluded; every spiking audio-visual recogniser the target cites is decided. Counts: 7,345 slot-filled unique studies scanned; 29 unique studies by pattern match, all decided. Population: 6 earlier spiking audio-visual recognisers, 1 in the collection [[5]](#ref-5) and 5 cited by the target [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12), [[2]](#ref-2), [[13]](#ref-13), plus 1 [later] [[9]](#ref-9). Usual design: concatenation, 3 of 6 (confirmed, per-study design labels; designs of the 5 cited works from the target's Sec. II-C); current addition 1 of 6; connectivity-level merging 2 of 6; cross-modal attention 1 of 6; one stream querying the other at several depths with a causal mask 0 of 6 (categories overlap: Guo et al. combine cross-attention with concatenation). Studies in the whole collection that report results on DVSlip-Audio or EventLRW, besides the target: 0 (one [later] study names the dataset only [[9]](#ref-9)). Visual-stream comparison: event lip readers on the DVS-Lip test set, prior [[3]](#ref-3), [[6]](#ref-6) and [concurrent] [[7]](#ref-7), [[4]](#ref-4). Papers read in full or at the matching passage: [[5]](#ref-5), [[3]](#ref-3), [[6]](#ref-6), [[7]](#ref-7), [[4]](#ref-4), [[9]](#ref-9). Known-item recall 1.0 (5 of 5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, Q., Wang, J., Wang, Y., Yang, X., Pan, G., Li, H. “Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition.” *IEEE Transactions on Computers*, 2025, 74(9), 2950–2961. doi:[10.1109/TC.2025.3582069](https://doi.org/10.1109/TC.2025.3582069). arXiv:[2408.16564](https://arxiv.org/abs/2408.16564). arXiv v1 (29 Aug 2024) titled Human-Inspired Audio-Visual Speech Recognition: Spike Activity, Cueing Interaction and Causal Processing [wiki: arxiv-2408.16564](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.16564/article.md)
2. <a id="ref-2"></a>Guo, L., Gao, Z., Qu, J., Zheng, S., Jiang, R., Lu, Y., et al. “Transformer-Based Spiking Neural Networks for Multimodal Audiovisual Classification.” *IEEE Transactions on Cognitive and Developmental Systems*, 2024, 16(3), 1077–1086. doi:[10.1109/TCDS.2023.3327081](https://doi.org/10.1109/TCDS.2023.3327081).
3. <a id="ref-3"></a>Tan, G., Wang, Y., Han, H., Cao, Y., Wu, F., Zha, Z. “Multi-Grained Spatio-Temporal Features Perceived Network for Event-Based Lip-Reading.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2022, 20062–20071. doi:[10.1109/CVPR52688.2022.01946](https://doi.org/10.1109/CVPR52688.2022.01946). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-grained-spatio-temporal-features-perceived-network-for-event-based-lip-reading) [wiki: cvf-tan22-dvs-lip-mstp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-tan22-dvs-lip-mstp/article.md)
4. <a id="ref-4"></a>Dampfhoffer, M., Mesquida, T. “Neuromorphic Lip-Reading with Signed Spiking Gated Recurrent Units.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)*, 2024, 2141–2151. doi:[10.1109/CVPRW63382.2024.00219](https://doi.org/10.1109/CVPRW63382.2024.00219). [concurrent] [wiki: cea-4613773-sgrulip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cea-4613773-sgrulip/article.md)
5. <a id="ref-5"></a>Jia, S., Zhang, T., Zuo, R., Xu, B. “Explaining Cocktail Party Effect and McGurk Effect with a Spiking Neural Network Improved by Motif-Topology.” *Frontiers in Neuroscience*, 2023, 17, 1132269. doi:[10.3389/fnins.2023.1132269](https://doi.org/10.3389/fnins.2023.1132269). [wiki: doi-10.3389-fnins.2023.1132269](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2023.1132269/article.md)
6. <a id="ref-6"></a>Bulzomi, H., Schweiker, M., Gruel, A., Martinet, J. “End-to-End Neuromorphic Lip Reading.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)*, 2023, 4101–4108. doi:[10.1109/CVPRW59228.2023.00431](https://doi.org/10.1109/CVPRW59228.2023.00431). [wiki: hal-4183135-neurolip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/hal-4183135-neurolip/article.md)
7. <a id="ref-7"></a>Zhang, W., Wang, J., Luo, Y., Yu, L., Yu, W., He, Z., et al. “MTGA: Multi-View Temporal Granularity Aligned Aggregation for Event-Based Lip-Reading.” *AAAI Conference on Artificial Intelligence*, 2025, 39(10), 10176–10184. doi:[10.1609/aaai.v39i10.33104](https://doi.org/10.1609/aaai.v39i10.33104). arXiv:[2404.11979](https://arxiv.org/abs/2404.11979). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mtga-multi-view-temporal-granularity-aligned-aggregation-for-event-based-lip-reading) [wiki: arxiv-2404.11979](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2404.11979/article.md)
8. <a id="ref-8"></a>Liu, Q., Ge, M., Li, H. “Intelligent Event-Based Lip Reading Word Classification with Spiking Neural Networks Using Spatio-Temporal Attention Features and Triplet Loss.” *Information Sciences*, 2024, 675, 120660. doi:[10.1016/j.ins.2024.120660](https://doi.org/10.1016/j.ins.2024.120660). [concurrent]
9. <a id="ref-9"></a>Delimpasis, L., Moraiti, P., Porichis, A., Chatzakos, P., Karamousadakis, M. “NAVIR: Neuromorphic Audio-Visual Speech Recognition for Robust Human-Robot Interaction on Edge Hardware.” *arXiv*, 2026. arXiv:[2609.24391](https://arxiv.org/abs/2609.24391). [later] [wiki: arxiv-2609.24391](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.24391/article.md)
10. <a id="ref-10"></a>Zhang, M., Luo, X., Chen, Y., Wu, J., Belatreche, A., Pan, Z., et al. “An Efficient Threshold-Driven Aggregate-Label Learning Algorithm for Multimodal Information Processing.” *IEEE Journal of Selected Topics in Signal Processing*, 2020, 14(3), 592–602. doi:[10.1109/JSTSP.2020.2983547](https://doi.org/10.1109/JSTSP.2020.2983547).
11. <a id="ref-11"></a>Liu, Q., Xing, D., Feng, L., Tang, H., Pan, G. “Event-Based Multimodal Spiking Neural Network with Attention Mechanism.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8922–8926. doi:[10.1109/ICASSP43922.2022.9746865](https://doi.org/10.1109/ICASSP43922.2022.9746865).
12. <a id="ref-12"></a>Yu, X., Wang, L., Chen, C., Tie, J., Guo, S. “Multimodal Learning of Audio-Visual Speech Recognition with Liquid State Machine.” *International Conference on Neural Information Processing (ICONIP 2022), CCIS*, 2023, 552–563. doi:[10.1007/978-981-99-1645-0_46](https://doi.org/10.1007/978-981-99-1645-0_46).
13. <a id="ref-13"></a>Jiang, R., Han, J., Xue, Y., Wang, P., Tang, H. “CMCI: A Robust Multimodal Fusion Method for Spiking Neural Networks.” *International Conference on Neural Information Processing (ICONIP)*, 2023, 159–171. doi:[10.1007/978-981-99-8067-3_12](https://doi.org/10.1007/978-981-99-8067-3_12).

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/spiking-neural-network-decoder.csv`](../../components/M06/spiking-neural-network-decoder.csv): M06 topic "spiking-neural-network-decoder", every candidate paper with its decision (7345 slot-filled, 29 pattern match, usual design in 3, 3 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition](../alignvsr-audio-visual-cross-modal-alignment-for-visual-speech-recognition/) (2025). New best LRS2 lip reading without extra video (30.2% vs 33.6% WER), level with concurrent SyncVSR; its alignment loss repeats a 2021 design, and its 0.5-point edge over SyncVSR is within run spread.
- [Analysis of Lip Reading of Assamese Digits using Deep Learning](../analysis-of-lip-reading-of-assamese-digits-using-deep-learning/) (2025). Its 83% on self-recorded Assamese digits shares no measure with earlier work (closest: 88.2% on English digits); augmentation before the data split leaves generalization untested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

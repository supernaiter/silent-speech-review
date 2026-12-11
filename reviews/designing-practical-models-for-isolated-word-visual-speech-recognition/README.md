# Designing Practical Models for Isolated Word Visual Speech Recognition

Iason Ioannis Panagos, Giorgos Sfikas, Christophoros Nikou. arXiv preprint, 2025. [arXiv:2508.17894](https://arxiv.org/abs/2508.17894)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW training clips | Benchmark speech video |  | ● Standard (LRW training split as released.) |
| M02 Teacher signal | Word labels only | Word labels only |  | ● Standard (No audio, no distillation.) |
| M03 Train / calibrate | From scratch; SGD, cosine, mixup | LRW recipe of the MS-TCN line |  | ● Standard (80 epochs, one run each.) |
| M04 Use-time act | Pre-cut 29-frame clips, audio unused | Pre-cut clips, offline |  | ● Standard (Overt speech video.) |
| M05 Sensing | Grayscale 88x88 mouth crops | Grayscale mouth crops |  | ● Standard (LRW preprocessing of the MS-TCN line.) |
| M06 Decoding | Unpooled MobileNetV4-S + Star-V TCN | Full-size CNN front end | 70 of 80 | ● Standard (Lightweight front ends in 9 of 80 earlier; Star-V tested only inside a plain TCN.) |
| M07 Runtime aids | None (closed 500-word softmax) | None |  | ● Standard (No language model or boundaries.) |
| M08 Output | One of 500 words | Word class |  | ● Standard (As released.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRW labels and splits | Benchmark labels |  | ● Standard (Splits as released.) |
| M12 Evaluation | Top-1, one run each; choices on test set | One value, no run spread |  | ● Standard (Block, variant and TCN shape picked on LRW test.) |
| M13 Hardware & limits | FLOPs and parameters; no timing | No FLOPs reported | 55 of 62 | ● Standard (Unpooled baseline inflates the FLOPs savings.) |

</details>

## Verdict

When it appeared in August 2025, the headline model was below the best comparable LRW result, and it still is: 88.1% top-1 without word boundaries, outside data or audio [[1]](#ref-1), against 90.67% for SwinLip [[2]](#ref-2) and 90.4% for a ResNet-18 with a dense TCN [[3]](#ref-3) under the same conditions. At about 14 M parameters it trails the authors' own 2024 hypercomplex model, 88.4% at 13.8 M [[4]](#ref-4), [[5]](#ref-5), and leads it only in compute: 2.0 GFLOPs against the 10.64 of the uncompressed ResNet-18 + DC-TCN that model compresses (Table 4). Both changed components are standard. Lightweight front ends predate it in 9 of 80 earlier LRW word decoders, including an uncited backbone benchmark [[6]](#ref-6); the Star-V block, new to lip reading, is tested only inside a plain TCN, never against a multi-scale or dense one. The strongest confound is the removed pooling layer, which has no number; the comparison table omits the strongest and the smallest priors.

## Against the field, component by component

### M06 Network: lightweight front end and Star-V temporal block

**Usual approach:** a full-size convolutional front end (3D convolution and ResNet-18 in most) with a standard recurrent or temporal-convolution back end, in 70 of 80 earlier LRW word decoders (Appendix). The paper uses an unpooled MobileNetV4-S and a TCN of 1-D Star-V blocks.

**State of the art:** SwinLip (2024) reaches 90.67% without word boundaries, outside data or audio, at 3.40 GFLOPs and 53.84 M parameters by its own count [[2]](#ref-2), 2.6 points above the paper<!--calc-->. A [later] graph model (2026) reports 92.3 ± 0.2% over five runs without stating word-boundary use [[7]](#ref-7).

Earlier lightweight front ends include a mobile network [[8]](#ref-8), ShuffleNet v2 [[9]](#ref-9) and EfficientNetV2 [[10]](#ref-10), and Arakane and Saitoh already compared ResNet, EfficientNet-b0 and ViT front ends on LRW [[6]](#ref-6). Lightweight temporal blocks appear in 3 of 80; the authors' own February 2025 partial TCN already swapped FasterNet and ShuffleNet blocks into the TCN (86.48% at 12.23 M) [[11]](#ref-11), and Star-V is the next block in that slot. No earlier decoder uses a StarNet block (0 of 80, Appendix).

The Star-V gain is measured against the weakest back end: MobileNetV4-S is never paired with a multi-scale or dense TCN (Tables 2-4), so "Star-V scales well with all networks" (§5.2) rests on the plain TCN. With ResNet-18, Star-V gives 90.0% (Table 3), below the 90.4% of the dense TCN under its own recipe [[3]](#ref-3). The authors concede lower accuracy than larger systems (§5.3). At matched size their 2024 model is 0.3 points better, so the gain is compute, not accuracy per parameter<!--calc-->. Verdict: standard.

### M13 Cost: FLOPs and parameters without device timing

**Usual approach:** no FLOPs in 55 of 62 earlier LRW word decoders with source text (Appendix). The paper reports FLOPs and parameters for one 29-frame 88×88 clip and no run time.

**State of the art:** the authors' own 2024 models were timed on a named GPU and CPU (88.4% at 31.0 ms GPU, 1375 ms CPU) [[5]](#ref-5); [concurrent] TD3Net (2025) times the full model over the LRW test set [[12]](#ref-12). This paper drops timing.

Without pooling, the paper's ResNet-18 baseline costs 31.2 GFLOPs (Table 1), against 10.31 for ResNet-18 with MS-TCN in its own Table 4 and 10.67 for ResNet-18 with DC-TCN in SwinLip's count [[2]](#ref-2). The "≥ 94%" (§6) and "15.65×" (§5.2) savings are therefore against a baseline about three times costlier than the field's<!--calc-->. The authors themselves give 5× against the pooled systems (§5.3). The claim that the models "can be deployed in a wide range of devices" (§1) has no latency, memory or energy measurement. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW training clips | Benchmark speech video | – | standard |
| M02 Training-only supervision | Word labels only | Word labels only | – | standard |
| M03 Training and adaptation | From scratch; SGD, cosine, mixup | LRW recipe of the MS-TCN line | – | standard |
| M04 Use-time action | Pre-cut 29-frame clips, audio unused | Pre-cut clips, offline | – | standard |
| M05 Sensors | Grayscale 88x88 mouth crops | Grayscale mouth crops | – | standard |
| M06 Processing and decoding | Unpooled MobileNetV4-S + Star-V TCN | Full-size CNN front end (70) | 90.67% LRW without boundaries, 53.84 M [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None (closed 500-word softmax) | None | – | standard |
| M08 Output | One of 500 words | Word class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRW labels and splits | Benchmark labels | – | standard |
| M12 Evaluation | Top-1, one run each; choices on test set | One value, no run spread | 89.54 ± 0.08% LRW without boundaries, three runs [[12]](#ref-12) | standard |
| M13 Device and cost | FLOPs and parameters; no timing | No FLOPs reported (55) | GPU and CPU runtimes of 2024 compact models [[5]](#ref-5) | standard |

## Where the claims outrun the evidence

- Block, Star variant and TCN shape are chosen on the LRW test set (§3; Tables 2, 5, 6), and 88.1% is the best of those comparisons. Star-III ties it; Star-I and Star-IV are 0.2 points lower, two to three times the 0.08-point three-run spread a [concurrent] study reports on LRW [[12]](#ref-12)<!--calc-->. Variant V does not "achieve the highest performance" (§5.4) on this evidence.
- §5.2 gives the Star-V gain over the plain TCN as 2.7 points; Table 2 gives 84.8% to 88.1%, 3.3 points<!--calc-->. The same paragraph calls the model "10 million parameters smaller" and 15.65× cheaper than the Table 1 baseline; those savings fit the ResNet-18 + Star-V model of Table 3 (24.0 M, 31.3 GFLOPs), which is 1.9 points more accurate, not the 17.7 M baseline it beats by 0.4<!--calc-->.
- "The smallest one in this comparison" and "only about 1.0%" behind "some of the larger models" (§5.3) hold only because Table 4 omits 90.67% [[2]](#ref-2), 90.4% [[3]](#ref-3), 89.52% [[10]](#ref-10), the authors' hypercomplex models [[4]](#ref-4) and the 9.3 M row of [[9]](#ref-9).
- Pooling "significantly harms recognition performance" (§3.1), with no number; removing it was the authors' own suggestion in February 2025 [[11]](#ref-11). Under closer recipes, the unpooled ResNet-18 + Star-V (90.0%, Table 3) is 0.4 points below the pooled dense TCN (90.4%) [[3]](#ref-3)<!--calc-->.

## What the field needs next

- M06: both front ends with and without pooling, each with plain, multi-scale, dense and Star-V back ends, three seeds, choices on validation data.
- M13: latency and memory on a named phone or board next to FLOPs, from one counter for every row.

## Questions for the authors

- What do both front ends score, and cost, with pooling kept?
- What do the chosen block, variant and configuration score on the validation set?
- Which model do "10 million parameters smaller" and "15.65× fewer FLOP count" (§5.2) refer to?
- How does Star-V compare with a dense TCN on MobileNetV4-S?

## Appendix: literature search

Population (both topics): word-level lip-reading decoders reporting top-1 accuracy on LRW or LRW-1000, merged by real title. The 262 candidate records (including the target's reference list and one uncited LRW backbone benchmark) each have an include or exclude decision: 80 included studies are prior (62 with source text, 18 decided on the citing paper's description), 8 [concurrent], 5 [later], 3 date unresolved. Window by day: target first public 2025-08-25 (arXiv v1); prior before 2025-02-25, so the authors' arXiv paper of 2025-02-07 [[11]](#ref-11) is prior, although the reference list tags it [concurrent] by month. Known-item recall over the cited LRW decoders with records: 1.0 (9 of 9).

- M06, lightweight lipreading network. Inclusion rule: the population above, classified by front end (full-size CNN, or lightweight: mobile backbone, Ghost or compressed layers, efficient transformer) and temporal block (standard, lightweight, or StarNet star block); related-work mentions do not count. Counts: slot-filled 7345 studies in the topic table; pattern match over the 80 prior decoders: full-size CNN front end 70; lightweight front end 9; side-by-side comparison of image backbones 4; lightweight temporal block 3; StarNet star block 0 (keyword matches over all 62 prior main texts; the two element-wise-product matches are sigmoid gates and a thresholding module). Read: [[2]](#ref-2), [[3]](#ref-3), [[11]](#ref-11), [[9]](#ref-9), [[6]](#ref-6), [[5]](#ref-5), [[12]](#ref-12), [[7]](#ref-7). Known-item recall: 1.0 here; 0.5 in the topic table's earlier general lip-reading population.
- M13, word lipreading encoder compute reporting. Inclusion rule: the population above, classified by what the main text reports about inference cost (FLOPs or multiply-adds, parameters, measured run time). Counts: slot-filled 6075 studies in the topic table; pattern match over the 62 prior decoders with source text: FLOPs or multiply-adds in 7, none in 55. Read: [[2]](#ref-2), [[11]](#ref-11), [[5]](#ref-5), [[12]](#ref-12). Known-item recall: 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Panagos, I. I., Sfikas, G., Nikou, C. “Designing Practical Models for Isolated Word Visual Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2508.17894](https://arxiv.org/abs/2508.17894). Target. [wiki: arxiv-2508.17894](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.17894/article.md)
2. <a id="ref-2"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *Neurocomputing*, 2025, 639, 130289. doi:[10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289). arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). Prior (SSRN preprint, December 2024); best earlier LRW result without word boundaries, outside data or audio; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer) [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)
3. <a id="ref-3"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Prior; 90.4% on LRW without word boundaries or self-distillation; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
4. <a id="ref-4"></a>Panagos, I. I., Sfikas, G., Nikou, C. “Visual Speech Recognition Using Compact Hypercomplex Neural Networks.” *Pattern Recognition Letters*, 2024, 186, 1-7. doi:[10.1016/j.patrec.2024.09.002](https://doi.org/10.1016/j.patrec.2024.09.002). Prior, same authors; compact LRW models cited by the target but absent from its comparison table; values as reprinted in the first author's thesis.
5. <a id="ref-5"></a>Panagos, I. I. “Lightweight Methods and Models for Practical Visual Speech Recognition from Video Sequences.” *Doctoral dissertation, University of Ioannina*, 2025. <https://olympias.lib.uoi.gr/jspui/handle/123456789/39749> Chapter 3 reprints the 2024 hypercomplex paper (Tables 3.2 and 3.4); Chapter 5 is the target. [concurrent]
6. <a id="ref-6"></a>Arakane, T., Saitoh, T. “Efficient DNN Model for Word Lip-Reading.” *Algorithms*, 2023, 16(6), 269. doi:[10.3390/a16060269](https://doi.org/10.3390/a16060269). Prior; LRW benchmark of image backbones (ResNet, WideResNet, EfficientNet-b0, ViT) as lip-reading front ends; not cited by the target.
7. <a id="ref-7"></a>Hoang, V. T., Dinh, N., Phuong, L. Q., Tran-Trung, K., Hong, H. D. T., Van, B. N., et al. “NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition.” *Computers, Materials & Continua*, 2026, 1-10. doi:[10.32604/cmc.2026.078089](https://doi.org/10.32604/cmc.2026.078089). Later; 92.3 ± 0.2% on LRW over five runs, word-boundary use not stated. [later] [wiki: cmc-nestlipgnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cmc-nestlipgnn/article.md)
8. <a id="ref-8"></a>Shrivastava, N., Saxena, A., Kumar, Y., Shah, R. R., Stent, A., Mahata, D., et al. “MobiVSR: Efficient and Light-Weight Neural Network for Visual Speech Recognition on Mobile Devices.” *Interspeech 2019*, 2019, 2753-2757. doi:[10.21437/Interspeech.2019-3273](https://doi.org/10.21437/Interspeech.2019-3273). arXiv:[1905.03968](https://arxiv.org/abs/1905.03968). Prior; mobile lip-reading network with FLOPs. [wiki: arxiv-1905.03968](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.03968/article.md) [wiki: isca-shrivastava19-mobivsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shrivastava19-mobivsr/article.md) [wiki: isca-shrivastava19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shrivastava19_interspeech/article.md)
9. <a id="ref-9"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). Prior; ShuffleNet v2 front end and depthwise-separable TCN. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-practical-lipreading-with-distilled-and-efficient-models) [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)
10. <a id="ref-10"></a>Koumparoulis, A., Potamianos, G. “Accurate and Resource-Efficient Lipreading with Efficientnetv2 and Transformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8467-8471. doi:[10.1109/ICASSP43922.2022.9747729](https://doi.org/10.1109/ICASSP43922.2022.9747729). Prior; EfficientNetV2 front end, 89.52% on LRW without word boundaries as listed by SwinLip; not cited by the target.
11. <a id="ref-11"></a>Panagos, I. I., Sfikas, G., Nikou, C. “Lightweight Operations for Visual Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2502.04834](https://arxiv.org/abs/2502.04834). Prior, same authors (arXiv v1 7 Feb 2025, 6 months 18 days before the target); Ghost modules and partial temporal blocks built from image-classification blocks. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lightweight-operations-for-visual-speech-recognition) [concurrent] [wiki: arxiv-2502.04834](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.04834/article.md)
12. <a id="ref-12"></a>Lee, B. H., Shin, W., Han, S. W. “TD3Net: A Temporal Densely Connected Multi-Dilated Convolutional Network for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.16073](https://arxiv.org/abs/2506.16073). Concurrent; three-run spreads on LRW and full-model inference time. [concurrent] [wiki: arxiv-2506.16073](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.16073/article.md)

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
- [`components/M06/lightweight-lipreading-network.csv`](../../components/M06/lightweight-lipreading-network.csv): M06 topic "lightweight-lipreading-network", every candidate paper with its decision (7345 slot-filled, 52 pattern match, usual design in 2, 6 read in full)
- [`components/M13/word-lipreading-encoder-compute-reporting.csv`](../../components/M13/word-lipreading-encoder-compute-reporting.csv): M13 topic "word-lipreading-encoder-compute-reporting", every candidate paper with its decision (6075 slot-filled, 249 pattern match, usual design in 45, 3 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Automatic lipreading using convolutional neural networks and orthogonal moments](../automatic-lipreading-using-convolutional-neural-networks-and-orthogonal-moments/) (2025). Its 98.65% AVLetters2 letter accuracy has no stated test split; the baselines it beats by 39 points are AVLetters results from a different corpus.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

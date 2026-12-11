# InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech Recognition

Junxiao Xue, Xiaozhen Liu, Xuecheng Wu, Fei Yu, Jun Wang. arXiv preprint, 2025. [arXiv:2508.02460](https://arxiv.org/abs/2508.02460)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW and LRW-1000 videos, overt speech | LRW / LRW-1000 lineage |  | ● Standard (Unchanged from the LRW / LRW-1000 lineage.) |
| M02 Teacher signal | Word labels only | Word labels |  | ● Standard (Unchanged from the LRW / LRW-1000 lineage.) |
| M03 Train / calibrate | AdamW, 120 epochs, mixup, time masking (LRW only), label smoothing, from scratch | Recipe of [@ma2022training] |  | ● Standard (Recipe taken from the recipe study; label smoothing 0.95 as printed; time masking dropped on LRW-1000.) |
| M04 Use-time act | Overt speech; audio unused | LRW / LRW-1000 lineage |  | ● Standard (Unchanged from the LRW / LRW-1000 lineage.) |
| M05 Sensing | Grayscale 88x88 mouth crops | LRW / LRW-1000 lineage |  | ● Standard (Unchanged from the LRW / LRW-1000 lineage.) |
| M06 Decoding | Six Transformer encoder layers before a DC-TCN back end | No self-attention combined with a TCN, prior n=126 | 122 of 126 | ▲ Ahead (Ahead by the LRW-1000 result (60.72 vs 58.17), credit shared with the recipe; design precedents LiRA and Koumparoulis and Potamianos.) |
| M07 Runtime aids | Word-boundary indicator at test | Boundary-indicator lineage [@feng2020learn], [@ma2022training] |  | ● Standard (Boundary input kept; baselines with and without boundaries are mixed in Tables 1-2.) |
| M08 Output | One word class (500 or 1,000) | LRW / LRW-1000 lineage |  | ● Standard (Unchanged from the LRW / LRW-1000 lineage.) |
| M09 Confirmation | Offline | Not applicable (offline) |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Not applicable (offline) |  | – Not applicable (Offline study.) |
| M11 Eval reference | Dataset word labels | LRW / LRW-1000 lineage |  | ● Standard (Unchanged from the LRW / LRW-1000 lineage.) |
| M12 Evaluation | Top-1 per model; one value each; configuration split not named | One value per system |  | ● Standard (Baseline below its source recipe; discussed under claims.) |
| M13 Hardware & limits | No parameter or FLOP count | Parameters and FLOPs reported by comparable back-end papers [@park2025swinlip], [@lee2025td3net] |  | ✕ Not reported (Size of the six added layers not given; computational efficiency claimed (Sec. IV-C).) |

</details>

## Verdict

On LRW-1000 with word-boundary input its 60.7% [[1]](#ref-1) was a new best at publication, 2.55 points above the best earlier result trained on word labels alone (58.17% [[2]](#ref-2)) and 2.5 above SyncVSR's 58.2% with audio-token training targets [[3]](#ref-3), and the [concurrent] SwinLip (59.41%) and TD3Net (59.20%) stay below it [[4]](#ref-4), [[5]](#ref-5); on LRW with word boundaries its 92.0% sat below the earlier 92.4% of a CRO-TSM DC-TCN [[6]](#ref-6) and 92.1% of the recipe it builds on (92.8% self-distilled) [[7]](#ref-7), and SyncVSR reaches 95.0%<!--calc-->. The one changed component, six Transformer encoder layers before the DC-TCN back end, is ahead only by that LRW-1000 result, a credit it shares with the recipe: LiRA already put six self-attention blocks before an MS-TCN [[8]](#ref-8), and without the layers the pipeline reaches 59.54% (Table 3), so their own 1.18-point increment is one unrepeated run. The strongest confound is the baseline: the layers' 0.73-point LRW gain is measured against a DC-TCN at 91.25%, below the recipe's own 92.1% [[7]](#ref-7). The LRW "state of the art" claim cites that study's no-boundary ensemble (91.6%, Table 1).

## Against the field, component by component

### M06 Network: self-attention layers before a DC-TCN back end

**Usual approach:** one temporal model after the 3D-conv + ResNet-18 front end; 122 of 126 earlier lip-reading studies that name LRW or LRW-1000 combine no self-attention with a TCN (Appendix). The paper keeps the DC-TCN recipe with word boundaries [[7]](#ref-7) and inserts six Transformer encoder layers before the DC-TCN (Sec. III-B).

**State of the art:** on LRW, SyncVSR (2024) gives 95.0% with word boundaries and 93.2% without, mean of three runs, with audio-token targets in training [[3]](#ref-3); trained on word labels alone, CRO-TSM reached 92.4% [[6]](#ref-6), [[4]](#ref-4). On LRW-1000 the paper's 60.72% (Table 3) leads the earlier 58.17% [[2]](#ref-2) and the [concurrent] 59.41% [[4]](#ref-4) and 59.20% ± 0.11 [[5]](#ref-5), all with word boundaries.

Self-attention before a TCN on the visual stream appeared at least twice before: LiRA ran six conformer blocks, then an MS-TCN, on LRW words (88.1%) [[8]](#ref-8), and Koumparoulis and Potamianos combined a Transformer encoder with a TCN [[9]](#ref-9), [[5]](#ref-5) (89.5%, the paper's Table 1; Sec. II discusses only its front end). Two more put self-attention after an MS-TCN [[10]](#ref-10) or on a landmark stream ahead of one [[11]](#ref-11) (Appendix). The design is not new.

The LRW-1000 result is. Against 58.17% [[2]](#ref-2), 60.72% is 2.55 points higher, far beyond the 0.11-point three-run spread TD3Net reports there [[5]](#ref-5)<!--calc-->. Most of the lead is not the attention layers: without them the pipeline scores 59.54%, 1.37 points above the earlier best, and the layers add 1.18 (Table 3)<!--calc-->. The gain is carried mostly by the DC-TCN recipe with word boundaries [[7]](#ref-7), evaluated there on LRW only, applied to LRW-1000. On LRW the system is 0.1 below that recipe's 92.1% and 0.4 below 92.4% [[6]](#ref-6)<!--calc-->. Verdict: ahead, by result on LRW-1000, not by design; each value is one run.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW and LRW-1000 videos, overt speech | LRW / LRW-1000 lineage | – | standard |
| M02 Training-only supervision | Word labels only | Word labels | – | standard |
| M03 Training and adaptation | AdamW, 120 epochs, mixup, time masking (LRW only), label smoothing, from scratch | Recipe of [[7]](#ref-7) | – | standard |
| M04 Use-time action | Overt speech; audio unused | LRW / LRW-1000 lineage | – | standard |
| M05 Sensors | Grayscale 88x88 mouth crops | LRW / LRW-1000 lineage | – | standard |
| M06 Processing and decoding | Six Transformer encoder layers before a DC-TCN back end | No self-attention combined with a TCN, prior n=126 (122) | [[3]](#ref-3) (2024): 95.0% LRW with word boundaries; LRW-1000: 60.72% here, [concurrent] 59.41% [[4]](#ref-4) | ahead |
| M07 Lexicon and LM | Word-boundary indicator at test | Boundary-indicator lineage [[12]](#ref-12), [[7]](#ref-7) | – | standard |
| M08 Output | One word class (500 or 1,000) | LRW / LRW-1000 lineage | – | standard |
| M09 Confirmation | Offline | Not applicable (offline) | – | not applicable |
| M10 Correction | Offline | Not applicable (offline) | – | not applicable |
| M11 Reference construction | Dataset word labels | LRW / LRW-1000 lineage | – | standard |
| M12 Evaluation | Top-1 per model; one value each; configuration split not named | One value per system | – | standard |
| M13 Device and cost | No parameter or FLOP count | Parameters and FLOPs reported by comparable back-end papers [[4]](#ref-4), [[5]](#ref-5) | – | not reported |

## Where the claims outrun the evidence

- "New state-of-the-art" on LRW (Abstract): Table 1 lists the recipe study at 91.6%, its no-boundary ensemble; with boundaries, as InfoSyncNet uses (Sec. III-C), it reports 92.1% for one model and 93.4% ensembled [[7]](#ref-7).
- The "5.0%" LRW-1000 gain (Sec. IV-B) is counted from 55.7% [[12]](#ref-12); Table 2 omits 58.17% [[2]](#ref-2) and 58.2% [[3]](#ref-3), which leave 2.5 points<!--calc-->. It also ranks the boundary-free DC-TCN (43.7%) with boundary systems, while InfoSyncNet itself falls to 51.55% without boundaries (Table 5).
- InfoSyncNet* reaches 91.25% (Table 3) after 120 epochs at batch 64 with label smoothing added (Sec. IV-A); the recipe study reports 92.1% for the same augmentations and boundaries after 80 epochs at batch 32 [[7]](#ref-7). This 0.85-point shortfall, about eight times the 0.1-point three-run spreads reported on LRW [[5]](#ref-5), [[3]](#ref-3), exceeds the 0.73 points credited to the layers<!--calc-->; Sec. IV-A omits the recipe's variable-length augmentation. No parameter-matched DC-TCN is run.
- The LRW-1000 headline turns time masking off; with all four strategies Table 5 gives 58.88%, 1.84 points lower<!--calc-->. Sec. IV-A cites "prior experimental experience", and no table names its split (Fig. 4 plots validation accuracy). At 58.88% the lead shrinks to 0.71 points<!--calc-->.
- "Non-uniform quantization" (Fig. 1) is a standard Transformer encoder with no quantization step (Eqs. 3-8); the dense-connection argument (Sec. III-B) has no experiment; and the strategies are said to address lighting and orientation "while maintaining computational efficiency" (Sec. IV-C) with no robustness test and no cost figure.

## What the field needs next

- M06: the attention-then-DC-TCN back end against a parameter-matched DC-TCN and the Transformer-plus-TCN back end of [[9]](#ref-9), under the recipe of [[7]](#ref-7) reproduced to its 92.1%.
- M12: three or more runs per row of Tables 3-5 and the LRW-1000 configuration chosen on validation data, as TD3Net and SyncVSR report spreads [[5]](#ref-5), [[3]](#ref-3).
- M07: results with and without word boundaries on both benchmarks, ranked separately (Tables 1-2).

## Questions for the authors

- How many runs stand behind each value in Tables 1-5, and what is their spread?
- On which split was time masking switched off for LRW-1000?
- Is the label-smoothing parameter 0.95 as printed (Sec. IV-A)? Under Eq. 17 it gives the true class a target of about 0.05 over 500 classes<!--calc-->.

## Appendix: literature search

Shared population: lip-reading decoders (word-level, sentence-level and audio-visual) whose main text names LRW, LRW-1000 or CAS-VSR-W1K (video at test, model named; surveys, dataset papers, keyword spotting, synthesis and forgery titles removed; versions merged by title and key), 161 unique studies dated against 2025-08: prior (before 2025-02) 120, [concurrent] 15, [later] 6, date unresolved 20. Six word-level decoders cited by the target and absent from the collection are added as prior, giving 126. Keyword counts are over the main text (reference lists cut); design labels are per study.

- M06, word-lipreading-self-attention-with-tcn-back-end; inclusion rule: the shared population labelled by whether self-attention layers are combined with a temporal-convolution back end, and where (before the TCN on the visual stream, on an auxiliary stream before it, after it); related-work mentions, comparison-table rows, back ends compared one at a time, squeeze-and-excitation channel attention, spatial window attention and attention-weighted pooling count as no combination. Topic table: pattern match 161 unique studies, slot-filled 7,345. Labels, prior: self-attention combined with a TCN on the visual stream 2 of 126 ([[8]](#ref-8) before it; [[9]](#ref-9), order unstated), on an auxiliary stream 1 [[11]](#ref-11), after a TCN 1 [[10]](#ref-10), no combination 122; [concurrent] 1 of 15 [[4]](#ref-4); date unresolved 0 of 20; [later] 0 of 6. All keyword passages of prior, [concurrent] and unresolved hits read; recall sample of 16 prior studies naming both a TCN and a Transformer outside the keyword windows: 0 with the design. Known-item recall 1.0 (18 of 18 word-level decoders cited by the target and present in the collection). Read: [[8]](#ref-8), [[7]](#ref-7), [[2]](#ref-2), [[12]](#ref-12), [[10]](#ref-10), [[11]](#ref-11), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5).
- Standing: LRW-1000 and LRW top-1, word-boundary input, video only at test, single model, no outside video; audio-token training [[3]](#ref-3) (word-boundary use on LRW-1000 not stated) and self-distillation or ensembles [[7]](#ref-7) reported separately; the CRO-TSM value [[6]](#ref-6) as listed in [[4]](#ref-4) and LipGen.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Xue, J., Liu, X., Wu, X., Yu, F., Wang, J. “InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2508.02460](https://arxiv.org/abs/2508.02460). Target. [wiki: arxiv-2508.02460](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.02460/article.md)
2. <a id="ref-2"></a>Li, H., Yadikar, N., Zhu, Y., Mamut, M., Ubul, K. “Learning the Relative Dynamic Features for Word-Level Lipreading.” *Sensors*, 2022, 22(10), 3732. doi:[10.3390/s22103732](https://doi.org/10.3390/s22103732). Two-stream word lip reader with word boundaries; 58.17% on LRW-1000. [wiki: pmc-9147953-reldyn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9147953-reldyn/article.md) [wiki: pmc-9147953-reldyn-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9147953-reldyn-lipread/article.md) [wiki: doi-10.3390-s22103732](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22103732/article.md)
3. <a id="ref-3"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Audio-token targets in training; means of three runs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: isca-ahn24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md)
4. <a id="ref-4"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *Neurocomputing*, 2025, 639, 130289. doi:[10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289). arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). Temporal multi-head self-attention module before DC-TCN or Bi-GRU back ends. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer) [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)
5. <a id="ref-5"></a>Lee, B. H., Shin, W., Han, S. W. “TD3Net: A Temporal Densely Connected Multi-Dilated Convolutional Network for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.16073](https://arxiv.org/abs/2506.16073). Means and standard deviations over three runs on LRW and LRW-1000. [concurrent] [wiki: arxiv-2506.16073](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.16073/article.md)
6. <a id="ref-6"></a>Xiang, Y., Mamut, M., Yadikar, N., Ibrahim, G., Ubul, K. “The Collaboration of 3D Convolutions and CRO-TSM in Lipreading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 4890-4894. doi:[10.1109/ICASSP48485.2024.10446453](https://doi.org/10.1109/ICASSP48485.2024.10446453). DC-TCN with word boundaries and CRO-TSM; 92.4% on LRW as listed in SwinLip Table 9 and LipGen Table I.
7. <a id="ref-7"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). DC-TCN recipe with mixup, time masking and word boundaries; 92.1% single model, 92.8% self-distilled, 93.4% ensemble on LRW. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
8. <a id="ref-8"></a>Ma, P., Mira, R., Petridis, S., Schuller, B. W., Pantic, M. “LiRA: Learning Visual Speech Representations from Audio through Self-supervision.” *Interspeech 2021*, 2021, 3011-3015. doi:[10.21437/Interspeech.2021-1360](https://doi.org/10.21437/Interspeech.2021-1360). arXiv:[2106.09171](https://arxiv.org/abs/2106.09171). Six conformer blocks after the visual front end, MS-TCN on top for LRW words. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lira-learning-visual-speech-representations-from-audio-through-self-supervision) [wiki: arxiv-2106.09171](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.09171/article.md) [wiki: isca-ma21c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma21c_interspeech/article.md)
9. <a id="ref-9"></a>Koumparoulis, A., Potamianos, G. “Accurate and Resource-Efficient Lipreading with EfficientNetV2 and Transformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8467-8471. doi:[10.1109/ICASSP43922.2022.9747729](https://doi.org/10.1109/ICASSP43922.2022.9747729). Transformer encoder combined with a TCN in the back end; 89.5% on LRW.
10. <a id="ref-10"></a>Chen, H., Du, J., Hu, Y., Dai, L., Lee, C., Yin, B. “Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries.” *Interspeech 2021*, 2021, 3001-3005. doi:[10.21437/Interspeech.2021-723](https://doi.org/10.21437/Interspeech.2021-723). arXiv:[2012.14360](https://arxiv.org/abs/2012.14360). Self-attention consensus after an MS-TCN back end; arXiv preprint titled Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention. [wiki: arxiv-2012.14360](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.14360/article.md) [wiki: isca-chen21k-hpc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chen21k-hpc/article.md) [wiki: isca-chen21k_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chen21k_interspeech/article.md)
11. <a id="ref-11"></a>Daou, S., Ben-Hamadou, A., Rekik, A., Kallel, A. “Cross-Attention Fusion of Visual and Geometric Features for Large Vocabulary Arabic Lipreading.” *arXiv preprint*, 2024. arXiv:[2402.11520](https://arxiv.org/abs/2402.11520). Transformer encoder on a landmark stream, fused before an MS-TCN decoder. [wiki: arxiv-2402.11520](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.11520/article.md)
12. <a id="ref-12"></a>Feng, D., Yang, S., Shan, S., Chen, X. “Learn an Effective Lip Reading Model without Pains.” *arXiv preprint*, 2020. arXiv:[2011.07557](https://arxiv.org/abs/2011.07557). BiGRU with mixup, label smoothing and word boundaries; 55.7% on LRW-1000. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learn-an-effective-lip-reading-model-without-pains) [wiki: arxiv-2011.07557](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.07557/article.md)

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
- [`components/M06/word-lipreading-self-attention-with-tcn-back-end.csv`](../../components/M06/word-lipreading-self-attention-with-tcn-back-end.csv): M06 topic "word-lipreading-self-attention-with-tcn-back-end", every candidate paper with its decision (7345 slot-filled, 161 pattern match, usual design in 122, 10 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Automatic lipreading using convolutional neural networks and orthogonal moments](../automatic-lipreading-using-convolutional-neural-networks-and-orthogonal-moments/) (2025). Its 98.65% AVLetters2 letter accuracy has no stated test split; the baselines it beats by 39 points are AVLetters results from a different corpus.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

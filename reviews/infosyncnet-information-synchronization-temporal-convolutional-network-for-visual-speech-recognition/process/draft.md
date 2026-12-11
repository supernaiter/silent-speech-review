# InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech Recognition

Junxiao Xue, Xiaozhen Liu, Xuecheng Wu, Fei Yu, Jun Wang. arXiv preprint, 2025. [arXiv:2508.02460](https://arxiv.org/abs/2508.02460)

## Verdict

On LRW-1000 with word-boundary input its 60.7% [[1]](#ref-1) was a new best at publication, 2.55 points above the earlier video-only 58.17% [[2]](#ref-2), and the [concurrent] SwinLip (59.41%) and TD3Net (59.20%) stay below it [[3]](#ref-3), [[4]](#ref-4); on LRW its 92.0% sat below the earlier 92.8% single model of the recipe it builds on [[5]](#ref-5) and SyncVSR's 95.0% [[6]](#ref-6), all with word boundaries<!--calc-->. The one changed component, six Transformer encoder layers before the DC-TCN back end, is ahead only by that LRW-1000 result: the design repeats the Transformer-plus-TCN back end of [[7]](#ref-7), listed in the paper's own Table 1, and without the layers the pipeline already reaches 59.54% (Table 3). The strongest confound is the baseline: the 0.73-point LRW gain of the layers is measured against a DC-TCN at 91.25%, below the 92.1% the source recipe reports for the same augmentations and boundaries [[5]](#ref-5). The LRW "state of the art" claim cites that study's no-boundary ensemble (91.6%, Table 1), and the 5.0-point LRW-1000 lead omits the two strongest earlier results.

## Against the field, component by component

### M06 Network: self-attention layers before a DC-TCN back end

**Usual approach:** one temporal model after the 3D-conv + ResNet-18 front end; 123 of 126 earlier word-level LRW / LRW-1000 decoders combine no self-attention with a TCN (Appendix). The strongest convolutional lineage is the DC-TCN with word-boundary indicators, mixup and time masking [[5]](#ref-5); the paper keeps it and inserts six Transformer encoder layers before the DC-TCN (Sec. III-B).

**State of the art:** on LRW, SyncVSR (2024) gives 95.0% with word boundaries and 93.2% without, mean of three runs, with audio-token targets in training [[6]](#ref-6). On LRW-1000 the paper's 60.72% (Table 3) leads the earlier 58.17% [[2]](#ref-2) and the [concurrent] 59.41% [[3]](#ref-3) and 59.20% ± 0.11 [[4]](#ref-4), all with word boundaries.

Self-attention before a TCN on the visual stream appeared once before: Koumparoulis and Potamianos combined a Transformer encoder with a TCN [[7]](#ref-7), [[4]](#ref-4), at 89.5% on LRW in the paper's Table 1 and not discussed in Sec. II. Two other earlier studies put self-attention after an MS-TCN [[8]](#ref-8) or on a landmark stream ahead of one [[9]](#ref-9) (Appendix). The design is not new.

The LRW-1000 result is. Against 58.17% [[2]](#ref-2), 60.72% is 2.55 points higher, over twenty times the 0.11-point three-run spread TD3Net reports there [[4]](#ref-4)<!--calc-->. Most of the lead is not the attention layers: without them the pipeline scores 59.54%, 1.37 points above the earlier best, and the layers add 1.18 (Table 3)<!--calc-->. The gain is carried by the DC-TCN recipe with word boundaries [[5]](#ref-5), which that study evaluated on LRW only, applied to LRW-1000, plus the layers. On LRW the system is level with that recipe, 91.98% against 92.1% [[5]](#ref-5). Verdict: ahead, by result on LRW-1000, not by design; each value is one run.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW and LRW-1000 videos, overt speech | LRW / LRW-1000 lineage | – | standard |
| M02 Training-only supervision | Word labels only | Word labels | – | standard |
| M03 Training and adaptation | AdamW, 120 epochs, mixup, time masking (LRW only), label smoothing, from scratch | Recipe of [[5]](#ref-5) | – | standard |
| M04 Use-time action | Overt speech; audio unused | LRW / LRW-1000 lineage | – | standard |
| M05 Sensors | Grayscale 88x88 mouth crops | LRW / LRW-1000 lineage | – | standard |
| M06 Processing and decoding | Six Transformer encoder layers before a DC-TCN back end | No self-attention combined with a TCN, prior n=126 (123) | [[6]](#ref-6) (2024): 95.0% LRW with word boundaries; LRW-1000: 60.72% here, [concurrent] 59.41% [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | Word-boundary indicator at test | Boundary-indicator lineage [[10]](#ref-10), [[5]](#ref-5) | – | standard |
| M08 Output | One word class (500 or 1,000) | LRW / LRW-1000 lineage | – | standard |
| M09 Confirmation | Offline | Not applicable (offline) | – | not applicable |
| M10 Correction | Offline | Not applicable (offline) | – | not applicable |
| M11 Reference construction | Dataset word labels | LRW / LRW-1000 lineage | – | standard |
| M12 Evaluation | Top-1 per model; one value each; configuration split not named | One value per system | – | standard |
| M13 Device and cost | No parameter or FLOP count | Not stated | – | not reported |

## Where the claims outrun the evidence

- "New state-of-the-art" on LRW (Abstract): Table 1 lists the recipe study at 91.6%, an ensemble of four models without word boundaries; with boundaries that study reports 92.1% for one model, 92.8% self-distilled and 93.4% ensembled [[5]](#ref-5). InfoSyncNet uses boundaries (Sec. III-C), so its 92.0% is below the matched earlier results.
- The "5.0%" LRW-1000 gain (Sec. IV-B) is counted from 55.7% [[10]](#ref-10); Table 2 omits 58.17% [[2]](#ref-2) and 58.2% [[6]](#ref-6), which leave 2.5 points<!--calc-->. It also ranks the boundary-free MS-TCN (41.4%) and DC-TCN (43.7%) with boundary systems, while InfoSyncNet itself falls to 51.55% without boundaries (Table 5).
- InfoSyncNet* reaches 91.25% (Table 3) after 120 epochs at batch 64 with label smoothing added (Sec. IV-A); the recipe study reports 92.1% for the same augmentations and boundaries after 80 epochs at batch 32 [[5]](#ref-5). This 0.85-point shortfall exceeds the 0.73 points credited to the layers<!--calc-->, and no parameter-matched DC-TCN is run.
- The LRW-1000 headline turns time masking off; with all four strategies Table 5 gives 58.88%, 1.84 points lower<!--calc-->. Sec. IV-A cites "prior experimental experience", and no table names its split (Fig. 4 plots validation accuracy). The authors hedge the explanation themselves ("it may impair", Sec. IV-C). At 58.88% the lead shrinks to 0.71 points<!--calc-->.
- "Non-uniform quantization" (Fig. 1) is a standard Transformer encoder with no quantization step (Eqs. 3-8); the dense-connection argument (Sec. III-B) has no experiment; and lighting and orientation robustness (Sec. IV-C) has no test set.

## What the field needs next

- M06: the attention-then-DC-TCN back end against a parameter-matched DC-TCN and the Transformer-plus-TCN back end of [[7]](#ref-7), under the recipe of [[5]](#ref-5) reproduced to its 92.1%.
- M12: three or more runs per row of Tables 3-5 and the LRW-1000 configuration chosen on validation data, as TD3Net and SyncVSR report spreads [[4]](#ref-4), [[6]](#ref-6).
- M07: results with and without word boundaries side by side on both benchmarks, so that the two kinds of system are ranked separately (Tables 1-2).

## Questions for the authors

- How many runs stand behind each value in Tables 1-5, and what is their spread?
- On which split was time masking switched off for LRW-1000?
- Is the label-smoothing parameter 0.95 as printed (Sec. IV-A)? Under Eq. 17 it gives the true class a target of about 0.05 over 500 classes<!--calc-->.
- How many parameters and FLOPs do the six Transformer layers add?
- Why does Table 1 cite the recipe study's no-boundary ensemble rather than its word-boundary results?

## Appendix: literature search

Shared population: word-level lip-reading decoders whose main text names LRW, LRW-1000 or CAS-VSR-W1K (video at test, model named; surveys, dataset papers, keyword spotting, synthesis and forgery titles removed; versions merged by title and key), 161 unique studies dated against 2025-08: prior (before 2025-02) 120, [concurrent] 15, [later] 6, date unresolved 20. Six word-level decoders cited by the target and absent from the collection are added as prior, giving 126. Keyword counts are over the main text (reference lists cut); design labels are per study.

- M06, word-lipreading-self-attention-with-tcn-back-end; inclusion rule: word-level LRW / LRW-1000 decoders labelled by whether self-attention layers are combined with a temporal-convolution back end, and where (before the TCN on the visual stream, on an auxiliary stream before it, after it); related-work mentions, comparison-table rows, back ends compared one at a time, squeeze-and-excitation channel attention, spatial window attention and attention-weighted pooling count as no combination. Topic table: pattern match 161 unique studies, slot-filled 7,345. Labels, prior: self-attention before a TCN on the visual stream 1 of 126 [[7]](#ref-7), on an auxiliary stream 1 [[9]](#ref-9), after a TCN 1 [[8]](#ref-8), no combination 123; [concurrent] 1 of 15 [[3]](#ref-3); date unresolved 0 of 20; [later] 0 of 6. All keyword passages of prior, [concurrent] and unresolved hits read; recall sample of 16 prior studies naming both a TCN and a Transformer outside the keyword windows: 0 with the design. Known-item recall 1.0 (18 of 18 word-level decoders cited by the target and present in the collection). Read: [[5]](#ref-5), [[2]](#ref-2), [[10]](#ref-10), [[8]](#ref-8), [[9]](#ref-9), [[6]](#ref-6), [[3]](#ref-3), [[4]](#ref-4).
- Standing: LRW-1000 and LRW top-1, word-boundary input, video only at test, single model, no outside video; audio-token training [[6]](#ref-6) and self-distillation or ensembles [[5]](#ref-5) reported separately.

## References

Numbered by first citation. BibTeX in the same order and keys: [infosyncnet-information-synchronization-temporal-convolutional-network-for-visual-speech-recognition.bib](infosyncnet-information-synchronization-temporal-convolutional-network-for-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Xue, J., Liu, X., Wu, X., Yu, F., Wang, J. “InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2508.02460](https://arxiv.org/abs/2508.02460). Target. [wiki: arxiv-2508.02460](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.02460/article.md)
2. <a id="ref-2"></a>Li, H., Yadikar, N., Zhu, Y., Mamut, M., Ubul, K. “Learning the Relative Dynamic Features for Word-Level Lipreading.” *Sensors*, 2022, 22(10), 3732. doi:[10.3390/s22103732](https://doi.org/10.3390/s22103732). Two-stream word lip reader with word boundaries; 58.17% on LRW-1000. [wiki: pmc-9147953-reldyn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9147953-reldyn/article.md) [wiki: pmc-9147953-reldyn-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9147953-reldyn-lipread/article.md) [wiki: doi-10.3390-s22103732](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22103732/article.md)
3. <a id="ref-3"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *arXiv preprint*, 2025. arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). Temporal multi-head self-attention module before DC-TCN or Bi-GRU back ends. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer) [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)
4. <a id="ref-4"></a>Lee, B. H., Shin, W., Han, S. W. “TD3Net: A Temporal Densely Connected Multi-Dilated Convolutional Network for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.16073](https://arxiv.org/abs/2506.16073). Means and standard deviations over three runs on LRW and LRW-1000. [concurrent] [wiki: arxiv-2506.16073](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.16073/article.md)
5. <a id="ref-5"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). DC-TCN recipe with mixup, time masking and word boundaries; 92.1% single model, 92.8% self-distilled, 93.4% ensemble on LRW. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
6. <a id="ref-6"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Audio-token targets in training; means of three runs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: isca-ahn24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md)
7. <a id="ref-7"></a>Koumparoulis, A., Potamianos, G. “Accurate and Resource-Efficient Lipreading with EfficientNetV2 and Transformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8467-8471. doi:[10.1109/ICASSP43922.2022.9747729](https://doi.org/10.1109/ICASSP43922.2022.9747729). Transformer encoder combined with a TCN back end; 89.5% on LRW.
8. <a id="ref-8"></a>Chen, H., Du, J., Hu, Y., Dai, L., Lee, C., Yin, B. “Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention.” *arXiv preprint*, 2020. arXiv:[2012.14360](https://arxiv.org/abs/2012.14360). Self-attention consensus after an MS-TCN back end. [wiki: arxiv-2012.14360](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.14360/article.md) [wiki: isca-chen21k-hpc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chen21k-hpc/article.md) [wiki: isca-chen21k_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chen21k_interspeech/article.md)
9. <a id="ref-9"></a>Daou, S., Ben-Hamadou, A., Rekik, A., Kallel, A. “Cross-Attention Fusion of Visual and Geometric Features for Large Vocabulary Arabic Lipreading.” *arXiv preprint*, 2024. arXiv:[2402.11520](https://arxiv.org/abs/2402.11520). Transformer encoder on a landmark stream, fused before an MS-TCN decoder. [wiki: arxiv-2402.11520](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.11520/article.md)
10. <a id="ref-10"></a>Feng, D., Yang, S., Shan, S., Chen, X. “Learn an Effective Lip Reading Model without Pains.” *arXiv preprint*, 2020. arXiv:[2011.07557](https://arxiv.org/abs/2011.07557). BiGRU with mixup, label smoothing and word boundaries; 55.7% on LRW-1000. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learn-an-effective-lip-reading-model-without-pains) [wiki: arxiv-2011.07557](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.07557/article.md)

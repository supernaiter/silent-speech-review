# A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model

Xiangliang Zhang, Yu Hu, Xiangzhi Liu, Yu Gu, Tong Li, Jibin Yin, Tao Liu. Sensors 25(8), 2366, 2025. [doi:10.3390/s25082366](https://doi.org/10.3390/s25082366)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW and LRW-1000 benchmark video | Benchmark speech video |  | ● Standard (Benchmark corpora as released.) |
| M02 Teacher signal | Word class labels | Word labels only |  | ● Standard (No auxiliary training targets.) |
| M03 Train / calibrate | Partition-Time Masking: one time mask per equal segment | No video time masking | 51 of 54 | ● Standard (Fixed-count form of multi-mask time masking; with word boundaries gains of -0.27 to +0.4 points, one run each.) |
| M04 Use-time act | Pre-cut word clips, offline | Pre-cut clips, offline |  | ● Standard (Benchmark clips.) |
| M05 Sensing | Grayscale 88x88 mouth crops | Grayscale mouth crops |  | ● Standard (Benchmark preprocessing.) |
| M06 Decoding | 3D convolution + densely connected Swin Transformer, DC-TCN back end | 3D convolution + ResNet-18 | 43 of 54 | ▲ Ahead (No earlier word-level lip reader used windowed attention; no matched ResNet-18 run, and the paper's own DC-TCN runs score higher on LRW.) |
| M07 Runtime aids | Word-boundary input in headline results | Word boundaries common |  | ● Standard (Boundaries added in Table 3 before the headline values.) |
| M08 Output | Word class | Word class |  | ● Standard (Closed vocabularies of 500 and 1,000 words.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (No user loop.) |
| M11 Eval reference | Benchmark labels | Benchmark labels |  | ● Standard (Labels as released.) |
| M12 Evaluation | Highest accuracy per model, variant per benchmark, no run spread | One value, no run spread | 53 of 54 | ● Standard (Epochs and variants picked after results; no validation split named.) |
| M13 Hardware & limits | No FLOPs or parameters | No FLOPs reported |  | ✕ Not reported (Authors concede high cost (Sec. 5) but give no figures.) |

</details>

## Verdict

With word boundaries, benchmark video only and no audio in training, ST3D's 91.8% on LRW and 56.1% on LRW-1000 [[1]](#ref-1) were below the best earlier results, 92.8% for a self-distilled single model [[2]](#ref-2) and 58.17% [[3]](#ref-3); today the LRW mark still stands and LRW-1000 has reached 60.72% [[4]](#ref-4) [concurrent], 4.62 points above ST3D<!--calc-->. With audio-token targets in training, SyncVSR had already reached 95.0% and 58.2% [[5]](#ref-5). The Swin front end (M06) is ahead by design, new among 63 earlier word-level lip readers (Appendix) and shown on two benchmarks, but no matched ResNet-18 run supports the claim that it beats ResNet-18, and the paper's own numbers point the other way. Partition-Time Masking (M03) is standard: it is a fixed-count form of multi-mask time masking, and with word boundaries its gains run from −0.27 to +0.4 points, one run each, the DC-TCN and MS-TCN ones inside a 0.1-point run spread [[6]](#ref-6)<!--calc-->.

## Against the field, component by component

### M06 Processing: Swin Transformer visual front end

**Usual approach:** A 3D-convolution stem and a ResNet-18 trunk, named in 43 of 54 earlier LRW and LRW-1000 word-level decoders (Appendix), as in [[2]](#ref-2). Windowed attention appears in none of the 63 earlier decoders and a transformer front end in two, 3DCvT [[7]](#ref-7) and a ViT front end at 79.9% on LRW [[8]](#ref-8) (Appendix).

**State of the art:** InfoSyncNet [[4]](#ref-4) [concurrent] (2025): 60.72% on LRW-1000 and 91.98% on LRW with word boundaries, 4.62 and 0.18 points above ST3D<!--calc-->.

The only earlier Swin lip-video encoder, FA-GAN [[9]](#ref-9), synthesises speech; SwinLip [[10]](#ref-10) [concurrent] reached 59.41% on LRW-1000 against a 55.16% ResNet-18 baseline. ST3D runs on two benchmarks (Sec. 4.3). Verdict: ahead, by design.

The accuracy gain is not shown. Table 4 lists ResNet-18 + DC-TCN [[2]](#ref-2) at 92.0%, above 91.8%, and the paper's own DC-TCN runs reach 92.11% and 92.15% (Table 2), 0.31 and 0.35 points above ST3D<!--calc-->; their front end is unnamed (Sec. 4.2), presumably ResNet-18<!--calc-->. On LRW-1000, 56.1% beats Feng et al.'s 55.7% [[11]](#ref-11) with another back end, and ST3D is worse on 5 of 10 confusable pairs (Table 6).

### M03 Training: Partition-Time Masking

**Usual approach:** No video time masking in 51 of 54 earlier decoders (Appendix). The strongest user masks one block per clip [[2]](#ref-2), losing 2.4 points without it. Sentence-level systems already used several masks per clip: one per second [[12]](#ref-12), or a count proportional to length [[13]](#ref-13).

**State of the art:** 92.8% on LRW for a single model with one-block masking [[2]](#ref-2) (2022); Partition-Time Masking's best, 92.15%, is 0.65 points below<!--calc-->.

One mask per equal segment (Sec. 3.1) is a fixed-count form of these multi-mask designs. With DC-TCN and word boundaries it loses 0.27 points to time masking at 80 epochs (91.84% against 92.11%) and gains 0.07 and 0.05 after epoch retuning (Table 2); with boundaries it also gains 0.03 with MS-TCN, 0.2 with Bi-GRU on LRW-1000 (Table 1), and 0.4 on LRW and 0.3 on LRW-1000 as ST3D's last step (Table 3)<!--calc-->. Three of these seven, and DC-TCN without boundaries (+0.42), clear TD3Net's 0.10 and 0.11-point spreads [[6]](#ref-6) [concurrent]<!--calc-->. Verdict: standard.

### M12 Evaluation: selection and run spread

**Usual approach:** One top-1 value per system, no run spread, in 53 of 54 earlier decoders; SyncVSR averages three seeds [[5]](#ref-5) (Appendix).

**State of the art:** TD3Net [[6]](#ref-6) [concurrent] (2025) reports three-run means, 91.41 ± 0.10% on LRW and 59.20 ± 0.11% on LRW-1000.

The headline is "the highest output accuracy of each model" (Sec. 4.3) with no validation split named, and the variant differs per benchmark. Sec. 4.2 concludes that Partition-Time Masking "significantly improves network performance more than the Time Masking method", but with boundaries three of its four comparisons (−0.27, +0.07, +0.03) fall inside or below TD3Net's 0.10-point spread [[6]](#ref-6), the +0.07 only after epochs were retuned on the results (Table 2); it rests on one Bi-GRU run (+0.2) and runs without boundaries<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW and LRW-1000 benchmark video | Benchmark speech video | – | standard |
| M02 Training-only supervision | Word class labels | Word labels only | – | standard |
| M03 Training and adaptation | Partition-Time Masking: one time mask per equal segment | No video time masking (51) | 92.8% LRW, single model, one-block time masking [[2]](#ref-2) | standard |
| M04 Use-time action | Pre-cut word clips, offline | Pre-cut clips, offline | – | standard |
| M05 Sensors | Grayscale 88x88 mouth crops | Grayscale mouth crops | – | standard |
| M06 Processing and decoding | 3D convolution + densely connected Swin Transformer, DC-TCN back end | 3D convolution + ResNet-18 (43) | 60.72% LRW-1000 with word boundaries [[4]](#ref-4) | ahead |
| M07 Lexicon and LM | Word-boundary input in headline results | Word boundaries common | – | standard |
| M08 Output | Word class | Word class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Benchmark labels | Benchmark labels | – | standard |
| M12 Evaluation | Highest accuracy per model, variant per benchmark, no run spread | One value, no run spread (53) | 91.41 ± 0.10% LRW, 59.20 ± 0.11% LRW-1000 over three runs [[6]](#ref-6) | standard |
| M13 Device and cost | No FLOPs or parameters | No FLOPs reported | – | not reported |

## Where the claims outrun the evidence

- "surpassing the best existing recognition results" on LRW-1000 (Sec. 5): 58.17% [[3]](#ref-3) and 58.2% with audio-token targets [[5]](#ref-5) came earlier, and the authors cite 3DCvT (ref. 46) but leave it out of Table 4. Table 4 lists Feng et al. at 88.8% on LRW against their 88.4% [[11]](#ref-11), and Ma et al. at 92.0% against their 92.8% single model and 93.4% ensemble [[2]](#ref-2).
- Strategy labels conflict: Sec. 3.1 defines RD as two segments with the input mean, Sec. 4.2 calls RD optimal "where the number of subsequences is three", Sec. 5 names PD. PD (90.08%) beats RD (90.03%), yet Tables 1-2 use RD.
- Table 1 ticks only word boundaries for 92.11%, Table 2 adds time masking; Table 3 ends at 91.9% and 55.7%, the headline says 91.8% and 56.1%.
- The authors concede higher cost (Sec. 5) and too many parameters for real time (Sec. 6) but give no FLOPs or parameter count.

## What the field needs next

- M06: ST3D against ResNet-18 under one recipe, three seeds, both benchmarks, with FLOPs and parameters (M13).
- M03: Partition-Time Masking against one-block and length-proportional masking at a matched masked fraction, three seeds, epochs chosen on validation data.

## Questions for the authors

- Which split chose the epoch count (Table 2) and the ST3D variant for each benchmark (Sec. 4.3)?
- Which front end and augmentations did the Sec. 4.2 models use?
- Which strategy produced Tables 1-3, what did PF score, and what is α?

## Appendix: literature search

Target first public 2025-04-08 (Sensors 25(8):2366; received 2025-03-07; no preprint). Prior: before 2024-10-08; [concurrent]: 2024-10-08 to 2025-10-08; [later]: after. SwinLip (SSRN, 2024-12-14), TD3Net (2025-06-19) and InfoSyncNet (2025-06-30) are [concurrent]; SyncVSR (2024-06-18) is prior. One population serves all topics.

Population (inclusion rule): word-level lip-reading decoders (visual-only or audio-visual) reporting top-1 accuracy on English LRW or Mandarin LRW-1000 (CAS-VSR-W1K), merged by real title, plus every decoder the target cites. Excluded: sentence-level systems using LRW only for pre-training, keyword spotting, synthesis, enhancement, forgery detection, other-language corpora, datasets without a decoder, and surveys. The topic table's 249 candidate studies, every one decided, re-dated to this target, with two sentence-level systems that use LRW only for pre-training excluded ([[12]](#ref-12) and one other) and one prior decoder without a record added [[8]](#ref-8): 63 prior decoders, 54 of them with source text; 11 [concurrent]. Known-item recall: 9 of 9 cited decoders with a record in the collection (1.0); 3DCvT [[7]](#ref-7) and one EfficientNetV2 system have no record and are decided on the target's description.

- M06, topic word-lipreading-window-attention-visual-encoder (topic table). Inclusion rule: the population above, classified by visual front end. Counts: slot-filled 7,345 unique studies; keyword matches 249 unique studies. Prior: 3D convolution and a ResNet trunk named in 43 of 54 with source text (keyword matches); windowed (Swin-type) attention 0 of 63; transformer front end 2 of 63 ([[7]](#ref-7), [[8]](#ref-8)). Whole-collection search for swin or shifted window: 40 records on lip reading or visual speech; before 2024-10-08 no lip-reading decoder, one synthesis encoder [[9]](#ref-9), the rest mentions. [concurrent]: [[10]](#ref-10). Read: [[3]](#ref-3), [[2]](#ref-2), [[9]](#ref-9), [[4]](#ref-4), [[10]](#ref-10), [[8]](#ref-8). Known-item recall 1.0.
- M03, topic word-lipreading-temporal-augmentation (topic table). Inclusion rule: the same 63 prior decoders, classified by video time masking used in the main text (one block per clip, or several masks along the clip); audio masking, attention masks, saliency masking and related-work mentions are not designs. Counts: slot-filled 1,526 unique studies; keyword matches 156 unique studies (topic table); in this population 9 keyword hits, each classified at the matching passage: video time masking used in 3 of 54, several masks per clip in 0 of 54; outside the population, [[12]](#ref-12) and [[13]](#ref-13). Read: [[2]](#ref-2), [[12]](#ref-12), [[13]](#ref-13).
- M12, topic word-lipreading-baseline-and-run-spread (topic table). Inclusion rule: the population above, classified by whether LRW or LRW-1000 accuracy carries a spread over runs or seeds. Counts: slot-filled 6,960 unique studies; keyword matches 249 unique studies. Prior: run spread in 1 of 54 with source text [[5]](#ref-5); other hits are inference timing and other corpora. [concurrent]: [[6]](#ref-6). Read: [[5]](#ref-5), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, X., Hu, Y., Liu, X., Gu, Y., Li, T., Yin, J., et al. “A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model.” *Sensors*, 2025, 25(8), 2366. doi:[10.3390/s25082366](https://doi.org/10.3390/s25082366). Target. [wiki: doi-10.3390-s25082366](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25082366/article.md) [wiki: mdpi-s25082366_ptm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-s25082366_ptm/article.md) [wiki: pmc-12031098-ptmst3d](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031098-ptmst3d/article.md) [wiki: pmc-12031098-st3d-ptm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031098-st3d-ptm/article.md)
2. <a id="ref-2"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Prior; one-block time masking and the best earlier LRW single model without audio supervision. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
3. <a id="ref-3"></a>Li, H., Yadikar, N., Zhu, Y., Mamut, M., Ubul, K. “Learning the Relative Dynamic Features for Word-Level Lipreading.” *Sensors*, 2022, 22(10), 3732. doi:[10.3390/s22103732](https://doi.org/10.3390/s22103732). Prior; best earlier LRW-1000 result with word boundaries, not cited by the target. [wiki: doi-10.3390-s22103732](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22103732/article.md) [wiki: pmc-9147953-reldyn-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9147953-reldyn-lipread/article.md)
4. <a id="ref-4"></a>Xue, J., Liu, X., Wu, X., Yu, F., Wang, J. “InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech Recognition.” *International Joint Conference on Neural Networks (IJCNN)*, 2025, 1-8. doi:[10.1109/IJCNN64981.2025.11228396](https://doi.org/10.1109/IJCNN64981.2025.11228396). arXiv:[2508.02460](https://arxiv.org/abs/2508.02460). Concurrent; best LRW-1000 result today. [concurrent] [wiki: arxiv-2508.02460](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.02460/article.md)
5. <a id="ref-5"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Prior; best LRW result, with audio-token targets in training; three-seed spread. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
6. <a id="ref-6"></a>Lee, B. H., Shin, W., Han, S. W. “TD3Net: A Temporal Densely Connected Multi-Dilated Convolutional Network for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.16073](https://arxiv.org/abs/2506.16073). Concurrent; three-run spread on LRW and LRW-1000 with word boundaries. [concurrent] [wiki: arxiv-2506.16073](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.16073/article.md)
7. <a id="ref-7"></a>Wang, H., Pu, G., Chen, T. “A Lip Reading Method Based on 3D Convolutional Vision Transformer.” *IEEE Access*, 2022, 10, 77205-77212. doi:[10.1109/ACCESS.2022.3193231](https://doi.org/10.1109/ACCESS.2022.3193231). Prior; transformer visual front end, cited by the target.
8. <a id="ref-8"></a>Arakane, T., Saitoh, T. “Efficient DNN Model for Word Lip-Reading.” *Algorithms*, 2023, 16(6), 269. doi:[10.3390/a16060269](https://doi.org/10.3390/a16060269). Prior; ViT and ViViT front ends for LRW word lip reading.
9. <a id="ref-9"></a>Yang, Q., Bai, Y., Liu, F., Zhang, W. “Integrated visual transformer and flash attention for lip-to-speech generation GAN.” *Scientific Reports*, 2024, 14, 4525. doi:[10.1038/s41598-024-55248-6](https://doi.org/10.1038/s41598-024-55248-6). Prior; Swin Transformer lip-video encoder for lip-to-speech synthesis. [wiki: doi-10.1038-s41598-024-55248-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-55248-6/article.md) [wiki: pmc-10894270-liptospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10894270-liptospeech/article.md) [wiki: pmc-10894270-fagan-lts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10894270-fagan-lts/article.md)
10. <a id="ref-10"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *Neurocomputing*, 2025, 639, 130289. doi:[10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289). arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). Concurrent; Swin Transformer visual encoder for word-level lip reading. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer) [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)
11. <a id="ref-11"></a>Feng, D., Yang, S., Shan, S., Chen, X. “Learn an Effective Lip Reading Model without Pains.” *arXiv preprint*, 2020. arXiv:[2011.07557](https://arxiv.org/abs/2011.07557). Prior; LRW and LRW-1000 recipe listed in the target Table 4. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learn-an-effective-lip-reading-model-without-pains) [wiki: arxiv-2011.07557](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.07557/article.md)
12. <a id="ref-12"></a>Burchi, M., Timofte, R. “Audio-Visual Efficient Conformer for Robust Speech Recognition.” *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*, 2023, 2257-2266. doi:[10.1109/WACV56688.2023.00229](https://doi.org/10.1109/WACV56688.2023.00229). arXiv:[2301.01456](https://arxiv.org/abs/2301.01456). Prior; several video time masks per clip, one per second. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-efficient-conformer-for-robust-speech-recognition) [wiki: arxiv-2301.01456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.01456/article.md) [wiki: cvf-burchi23-avec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-burchi23-avec/article.md)
13. <a id="ref-13"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; number of video time masks proportional to sequence length (sentence-level). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)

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
- [`components/M03/word-lipreading-temporal-augmentation.csv`](../../components/M03/word-lipreading-temporal-augmentation.csv): M03 topic "word-lipreading-temporal-augmentation", every candidate paper with its decision (1526 slot-filled, 156 pattern match, usual design in 40, 3 read in full)
- [`components/M06/word-lipreading-window-attention-visual-encoder.csv`](../../components/M06/word-lipreading-window-attention-visual-encoder.csv): M06 topic "word-lipreading-window-attention-visual-encoder", every candidate paper with its decision (7345 slot-filled, 249 pattern match, usual design in 41, 6 read in full)
- [`components/M12/word-lipreading-baseline-and-run-spread.csv`](../../components/M12/word-lipreading-baseline-and-run-spread.csv): M12 topic "word-lipreading-baseline-and-run-spread", every candidate paper with its decision (6960 slot-filled, 249 pattern match, usual design in 50, 5 read in full)


## More reviews in Lip & face video

- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition](../alignvsr-audio-visual-cross-modal-alignment-for-visual-speech-recognition/) (2025). New best LRS2 lip reading without extra video (30.2% vs 33.6% WER), level with concurrent SyncVSR; its alignment loss repeats a 2021 design, and its 0.5-point edge over SyncVSR is within run spread.
- [Analysis of Lip Reading of Assamese Digits using Deep Learning](../analysis-of-lip-reading-of-assamese-digits-using-deep-learning/) (2025). Its 83% on self-recorded Assamese digits shares no measure with earlier work (closest: 88.2% on English digits); augmentation before the data split leaves generalization untested.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition

Vinh Truong Hoang, Nghia Dinh, Luu Quang Phuong, Kiet Tran-Trung, Ha Duong Thi Hong, Bay Nguyen Van, Hau Nguyen Trung, Thien Ho Huong. Computers, Materials & Continua 88(1):54, 2026. [doi:10.32604/cmc.2026.078089](https://doi.org/10.32604/cmc.2026.078089)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW, LRS2, LRS3, GRID; overt speech | Overt-speech video corpora |  | ● Standard (Standard benchmark corpora.) |
| M02 Teacher signal | Phoneme (audio-aligned), viseme and word targets with a consistency loss | Word labels only | 60 of 70 | ● Standard (Adds a phoneme head to the viseme-plus-word multitask design of [@chen2024collaborative]; 0.7 points over viseme+word in Table 7.) |
| M03 Train / calibrate | AdamW, mixup, time masking, from scratch | Supervised training from scratch with mixup and time masking |  | ● Standard (Common LRW recipe.) |
| M04 Use-time act | Overt speech video; audio unused at test | Overt-speech video |  | ● Standard (Visual-only at test.) |
| M05 Sensing | RGB mouth crop and 20 lip landmarks | Mouth-crop video |  | ● Standard (Landmarks come from the same video.) |
| M06 Decoding | Learned 20-node lip graph with graph-aware temporal attention | Pixel-only front end; landmark graph in 6 earlier lip readers |  | ● Standard (Landmark-graph lip readers since 2020; none cited; 0.6 points above the best earlier one.) |
| M07 Runtime aids | Decoder and language model not stated | Stated decoding and language-model condition |  | ✕ Not reported (Sec. 4.3-4.4 give no decoding condition.) |
| M08 Output | Word class (LRW) or text (sentence corpora) | Word class or text |  | ● Standard (Standard outputs.) |
| M09 Confirmation | Offline | Not applicable (offline) |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Not applicable (offline) |  | – Not applicable (Offline study.) |
| M11 Eval reference | Dataset transcripts; phoneme labels by forced alignment | Dataset transcripts |  | ● Standard (Standard references.) |
| M12 Evaluation | Five runs on LRW; baselines misstated (Tables 3-4) | One value per system |  | ● Standard (Run spread on LRW is better than usual; Tables 3-4 misstate baselines (see claims section).) |
| M13 Hardware & limits | Parameters, FLOPs, throughput; no hardware | Parameter count |  | ● Standard (Cost table without measurement conditions.) |

</details>

## Verdict

On LRW its 92.3 ± 0.2% top-1 over five runs [[1]](#ref-1) sat below the best earlier comparable result, SyncVSR's 93.2 ± 0.1% without word boundaries with audio-derived training targets [[2]](#ref-2), still the best matched figure; on LRS3 its 28.7% WER would lead the best earlier result at a similar data scale, SyncVSR's 31.2% at 438 hours [[2]](#ref-2), but the paper states neither training hours nor decoder, and larger-data systems reach 19.1% [[3]](#ref-3) and 12.8% [[4]](#ref-4). The landmark graph is standard: six earlier lip readers fed a landmark graph to the recognizer, the closest reaching 91.69% on LRW [[5]](#ref-5), none cited by the paper (Appendix). The phoneme-viseme-word supervision is also standard: it adds a phoneme head to the viseme sub-word plus word multitask design of [[6]](#ref-6), worth 0.7 points in its own Table 7. The claim of state-of-the-art results on four benchmarks does not hold: Tables 3 and 4 credit baselines with scores below those their sources report, or on benchmarks those sources never ran.

## Against the field, component by component

### M06 Processing: landmark graph with graph-aware temporal attention

**Usual approach:** lip readers encode mouth-crop pixels with a 3D convolution and ResNet front end; a graph over lip landmarks beside the pixels is a minority design with six earlier instances (Appendix). NestLipGNN uses a learned 20-node lip graph (Sec. 3.2-3.4).

**State of the art:** the best matched LRW result is SyncVSR's 93.2% (2024, no word boundaries, three seeds) [[2]](#ref-2); among landmark-graph systems the best earlier value is 91.69% (2025) [[5]](#ref-5). NestLipGNN is 0.9 points below the first and 0.6 above the second<!--calc-->.

The design is not new: a graph over lip key points beside an image branch on LRW [[7]](#ref-7), an adaptive graph over mouth-contour points [[8]](#ref-8), landmarks as GCN nodes [[9]](#ref-9), graph attention over landmarks beside a visual stream [[10]](#ref-10), and two 2025 landmark-graph and pixel fusions [[11]](#ref-11), [[5]](#ref-5). Sec. 2.2 nonetheless says "the targeted and systematic use of GNNs for lip reading has received comparatively little attention". The 0.6-point lead over LandVFE also reflects mixup, time masking and four auxiliary losses (Sec. 4.2); the ablation adds the graph to a weak 85.2% baseline (Table 5). Verdict: standard.

### M02 Training-only supervision: phoneme, viseme and word targets together

**Usual approach:** 60 of 70 earlier word-level LRW and LRW-1000 decoders train on word labels only; 7 use audio-derived targets, 1 phoneme targets and 2 viseme or viseme sub-word targets (Appendix). NestLipGNN adds phoneme targets from forced alignment of the training audio, 12-class viseme targets mapped from them, and a consistency loss (Sec. 3.5, 4.1).

**State of the art:** the best LRW result with a training-only sub-word target is SyncVSR's 93.2% (2024, audio tokens) [[2]](#ref-2); with viseme targets, LipGen's 92.8% (2025), which also adds synthetic video [[12]](#ref-12). NestLipGNN's 92.3% is below both.

No earlier word-level decoder trains phoneme and viseme targets together (Appendix), but the closest design, viseme sub-word plus word multitask training [[6]](#ref-6), differs only by the phoneme head, and a viseme-then-phoneme training hierarchy dates to the paper's own ref. 20 [[13]](#ref-13). In Table 7, adding phonemes to viseme+word supervision gives 0.7 points (90.8% to 91.5%), one value per row<!--calc-->; the larger rise from word-only 89.1% to 92.3% includes the consistency loss. Phoneme labels come from aligning the training audio (Sec. 4.1), so training is not visual-only. Sec. 2.4 calls the hierarchy "novel to this work". Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW, LRS2, LRS3, GRID; overt speech | Overt-speech video corpora | – | standard |
| M02 Training-only supervision | Phoneme (audio-aligned), viseme and word targets with a consistency loss | Word labels only, prior n=70 (60) | [[2]](#ref-2) (2024): 93.2% LRW, audio-token targets | standard |
| M03 Training and adaptation | AdamW, mixup, time masking, from scratch | Supervised training from scratch with mixup and time masking | – | standard |
| M04 Use-time action | Overt speech video; audio unused at test | Overt-speech video | – | standard |
| M05 Sensors | RGB mouth crop and 20 lip landmarks | Mouth-crop video | – | standard |
| M06 Processing and decoding | Learned 20-node lip graph with graph-aware temporal attention | Pixel-only front end; landmark graph in 6 earlier lip readers | [[2]](#ref-2) (2024): 93.2% LRW; landmark graph 91.69% [[5]](#ref-5) | standard |
| M07 Lexicon and LM | Decoder and language model not stated | Stated decoding and language-model condition | – | not reported |
| M08 Output | Word class (LRW) or text (sentence corpora) | Word class or text | – | standard |
| M09 Confirmation | Offline | Not applicable (offline) | – | not applicable |
| M10 Correction | Offline | Not applicable (offline) | – | not applicable |
| M11 Reference construction | Dataset transcripts; phoneme labels by forced alignment | Dataset transcripts | – | standard |
| M12 Evaluation | Five runs on LRW; baselines misstated (Tables 3-4) | One value per system | – | standard |
| M13 Device and cost | Parameters, FLOPs, throughput; no hardware | Parameter count | – | standard |

## Where the claims outrun the evidence

- Table 3 places LP-Conformer at 90.5% and AV-HuBERT at 89.8% on LRW; neither source reports LRW [[4]](#ref-4), [[14]](#ref-14). Ma et al. (ref. 25), at 90.2%, use LRW only for initialisation [[15]](#ref-15), and the "DC-TCN" row cites a conformer paper that also uses LRW only for pre-training. Kim et al. appear at 89.5%, not 88.5% [[2]](#ref-2). The claimed 2.1-point gain is measured from the Ma et al. row; against LP-Conformer as printed it is 1.8<!--calc-->.
- Table 4 lists Auto-AVSR at 24.5% (LRS2) and 30.5% (LRS3) against a reported 14.6% and 19.1% [[3]](#ref-3), and AV-HuBERT at 30.2% on LRS3 against 26.9%, and on LRS2 and GRID, which it never reports [[14]](#ref-14). Auto-AVSR and Ma et al. report no GRID result either [[3]](#ref-3), [[15]](#ref-15).
- On LRS3 the printed 28.7% is 2.5 points below SyncVSR's 31.2% at 438 hours [[2]](#ref-2), from a model whose own baseline is 45.2% (Table 6); with no hours, decoder or language model stated, the lead is unexplained<!--calc-->.
- The paired t-test behind "all improvements over the strongest baseline are statistically significant" (Sec. 4.4) needs baseline outputs; the baselines are single printed numbers.

## What the field needs next

- M06: the landmark graph against LandVFE's multi-graph [[5]](#ref-5) and a pixel-only ResNet-18 baseline under one recipe.
- M02: joint targets against the viseme sub-word design of [[6]](#ref-6), with text-lookup against audio-aligned labels.
- M12: Tables 3 and 4 rebuilt from the cited sources, with training hours and language-model use per row.

## Questions for the authors

- Where do the LRW and GRID scores in Tables 3-4 for systems whose papers lack them come from?
- Does the LRW model receive word-boundary indicators?
- Which decoder, language model and training hours produce the sentence WERs?

## Appendix: literature search

Dates: target first public 2026-05 (published 8 May 2026, no earlier version); prior before 2025-11, [concurrent] 2025-11 to 2026-11. Labels are per study.

- M06, lip-landmark-geometric-stream; inclusion rule: lip-reading, VSR or AVSR decoders whose main text puts a graph-network term within 150 characters of a landmark term, plus landmark-graph decoders cited by the target, the read priors or citing works, labelled by whether a landmark graph enters the recognizer; landmarks used only to crop or align, related-work mentions and surveys count as no landmark graph. Topic table: slot filled 7,345, pattern match 1,116 unique studies (pixel-only front end in 368, keyword matches). This review: keyword matches 25 records, 12 unique studies besides the target, plus 3 added from read priors and citing works, 15 in all (2 outside the collection). Prior: 8 included, 1 excluded (survey); landmark graph 6 [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[5]](#ref-5); landmark point cloud without a graph 1 [[2]](#ref-2); no landmark graph 1. [concurrent] 1, no landmark graph; date unresolved 5: no landmark graph 4, unclassified 1. The target cites 0 of the six (target reference list). Read: [[7]](#ref-7), [[9]](#ref-9), [[10]](#ref-10), [[5]](#ref-5), [[2]](#ref-2).
- M02, word-lipreading-phonetic-auxiliary-targets; inclusion rule: LRW / LRW-1000 word decoders of the topic table, merged by real title, re-dated to the 2026-05 target; the 56 labelled studies before 2024-07 keep their labels, and studies of 2024-07 to 2025-10 (and 2024 without month) plus one cited word-level decoder outside the collection are labelled here; studies that use LRW only for pre-training or not at all are excluded (7). Topic table: pattern match 241 records, slot filled 7 unique studies. Prior population 70: word labels only 60, audio-derived targets 7, phoneme targets 1 [[16]](#ref-16), viseme or viseme sub-word targets 2 [[12]](#ref-12), [[6]](#ref-6), phoneme and viseme together 0; [concurrent] 3 and date unresolved 4 unlabelled. Viseme supervision outside the word-level population: [[13]](#ref-13), [[17]](#ref-17), [[18]](#ref-18), [[19]](#ref-19), [[20]](#ref-20). Read: [[12]](#ref-12), [[16]](#ref-16), [[13]](#ref-13), [[2]](#ref-2), [[21]](#ref-21), [[17]](#ref-17), [[18]](#ref-18), [[19]](#ref-19), [[20]](#ref-20).
- Standing: LRW top-1, video only at test, LRW training video only, no word boundaries [[2]](#ref-2); LRS3 visual-only WER grouped by training hours [[2]](#ref-2), with the larger-data values from the sources [[3]](#ref-3), [[4]](#ref-4), [[14]](#ref-14).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hoang, V. T., Dinh, N., Phuong, L. Q., Tran-Trung, K., Hong, H. D. T., Van, B. N., et al. “NestLipGNN: A Hierarchical Graph Neural Network Framework with Nested Multi-Granularity Learning for Robust Visual Speech Recognition.” *Computers, Materials & Continua*, 2026, 88(1), 54. doi:[10.32604/cmc.2026.078089](https://doi.org/10.32604/cmc.2026.078089). Target. [wiki: cmc-nestlipgnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cmc-nestlipgnn/article.md)
2. <a id="ref-2"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Audio-token targets in training; 93.2% on LRW without word boundaries, mean of three seeds; landmark-only LRW comparison in Table 2. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
3. <a id="ref-3"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). 14.6% LRS2 and 19.1% LRS3 visual-only WER; no LRW or GRID result. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
4. <a id="ref-4"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformer is All You Need for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10136-10140. doi:[10.1109/ICASSP48485.2024.10446532](https://doi.org/10.1109/ICASSP48485.2024.10446532). arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). 12.8% LRS3 visual-only WER with 100k hours of non-public video; no LRW result. [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
5. <a id="ref-5"></a>Yang, L., Jin, J., Zhang, M., He, Y., Chen, B., Wang, S. “Landmark Guided Visual Feature Extractor for Visual Speech Recognition with Limited Resource.” *Proceedings of the 4th International Workshop on Multimodal Human Understanding for the Web and Social Media (MUWS '25)*, 2025. arXiv:[2508.07233](https://arxiv.org/abs/2508.07233). Spatio-temporal multi-graph convolution over facial landmarks beside a pixel stream; 91.69% on LRW. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/landmark-guided-visual-feature-extractor-for-visual-speech-recognition-with-limited-resource) [wiki: arxiv-2508.07233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.07233/article.md) [wiki: arxiv-2508.07233-landvfe](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.07233-landvfe/article.md)
6. <a id="ref-6"></a>Chen, H., Wang, Q., Du, J., Wan, G., Xiong, S., Yin, B., et al. “Collaborative Viseme Subword and End-to-End Modeling for Word-Level Lip Reading.” *IEEE Transactions on Multimedia*, 2024, 26, 9358-9371. doi:[10.1109/TMM.2024.3390148](https://doi.org/10.1109/TMM.2024.3390148). Viseme sub-word targets with word targets for word-level lip reading.
7. <a id="ref-7"></a>Liu, H., Chen, Z., Yang, B. “Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion.” *Proc. Interspeech 2020*, 2020, 3520–3524. doi:[10.21437/Interspeech.2020-3146](https://doi.org/10.21437/Interspeech.2020-3146). Lip graph over lip key points beside an image branch; 84.25% on LRW (visual stream). [wiki: isca-liu20r-lipgraph](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu20r-lipgraph/article.md) [wiki: isca-liu20r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu20r_interspeech/article.md)
8. <a id="ref-8"></a>Sheng, C., Zhu, X., Xu, H., Pietikainen, M., Liu, L. “Adaptive Semantic-Spatio-Temporal Graph Convolutional Network for Lip Reading.” *IEEE Transactions on Multimedia*, 2022, 24, 3545-3557. doi:[10.1109/TMM.2021.3102433](https://doi.org/10.1109/TMM.2021.3102433). Adaptive graph convolution over mouth-contour points beside an appearance stream.
9. <a id="ref-9"></a>Pouthier, B., Pilati, L., Valenti, G., Bouveyron, C., Precioso, F. “Another Point of View on Visual Speech Recognition.” *Proc. Interspeech 2023*, 2023, 4089-4093. doi:[10.21437/Interspeech.2023-969](https://doi.org/10.21437/Interspeech.2023-969). Landmark graph processed by a GCN for visual speech recognition. [wiki: isca-pouthier23-povvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-pouthier23-povvsr/article.md) [wiki: isca-pouthier23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-pouthier23_interspeech/article.md) [wiki: interspeech-2023-969-pov](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/interspeech-2023-969-pov/article.md)
10. <a id="ref-10"></a>Daou, S., Ben-Hamadou, A., Rekik, A., Kallel, A. “Cross-Attention Fusion of Visual and Geometric Features for Large Vocabulary Arabic Lipreading.” *arXiv preprint*, 2024. arXiv:[2402.11520](https://arxiv.org/abs/2402.11520). Graph attention over facial landmarks beside a visual stream, Arabic word lipreading. [wiki: arxiv-2402.11520](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.11520/article.md)
11. <a id="ref-11"></a>Teng, M. K. K., Zhang, H., Saitoh, T. “Phoneme-Level Visual Speech Recognition via Point-Visual Fusion and Language Model Reconstruction.” *arXiv preprint*, 2025. arXiv:[2507.18863](https://arxiv.org/abs/2507.18863). ST-GCN landmark stream beside a pixel stream, sentence-level, LRW used for pre-training. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/phoneme-level-visual-speech-recognition-via-point-visual-fusion-and-language-model-reconstruction) [wiki: arxiv-2507.18863](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.18863/article.md)
12. <a id="ref-12"></a>Hao, B., Zhou, D., Li, X., Zhang, X., Xie, L., Wu, J., et al. “LipGen: Viseme-Guided Lip Video Generation for Enhancing Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889163](https://doi.org/10.1109/ICASSP49660.2025.10889163). arXiv:[2501.04204](https://arxiv.org/abs/2501.04204). Viseme classification auxiliary task and synthetic training video; 92.8% on LRW. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipgen-viseme-guided-lip-video-generation-for-enhancing-visual-speech-recognition) [wiki: arxiv-2501.04204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04204/article.md)
13. <a id="ref-13"></a>Bear, H. L., Harvey, R. “Decoding Visemes: Improving Machine Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 2009-2013. doi:[10.1109/ICASSP.2016.7472029](https://doi.org/10.1109/ICASSP.2016.7472029). arXiv:[1710.01169](https://arxiv.org/abs/1710.01169). Phoneme classifiers trained from viseme classifiers in two passes. [wiki: arxiv-1710.01169](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.01169/article.md)
14. <a id="ref-14"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). 26.9% LRS3 visual-only WER with 433 labelled hours; no LRW, LRS2 or GRID result. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
15. <a id="ref-15"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). 25.5% LRS2 and 31.5% LRS3 (best of ten runs); LRW used for initialisation only. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md) [wiki: doi-10.21203-rs.3.rs-1386805-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-1386805-v1/article.md)
16. <a id="ref-16"></a>Luo, M., Yang, S., Chen, X., Liu, Z., Shan, S. “Synchronous Bidirectional Learning for Multilingual Lip Reading.” *British Machine Vision Conference (BMVC)*, 2020. arXiv:[2005.03846](https://arxiv.org/abs/2005.03846). Phoneme-sequence targets for word-level lip reading. [wiki: arxiv-2005.03846](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.03846/article.md)
17. <a id="ref-17"></a>Sahrawat, D., Kumar, Y., Aggarwal, S., Yin, Y., Shah, R. R., Zimmermann, R. “"Notic My Speech" -- Blending Speech Patterns With Multimedia.” *arXiv preprint*, 2020. arXiv:[2006.08599](https://arxiv.org/abs/2006.08599). Viseme recognition on LRW clips, viseme error rate only. [wiki: arxiv-2006.08599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.08599/article.md)
18. <a id="ref-18"></a>Fenghour, S., Chen, D., Guo, K., Xiao, P. “Lip Reading Sentences Using Deep Learning With Only Visual Cues.” *IEEE Access*, 2020, 8, 215516-215530. doi:[10.1109/ACCESS.2020.3040906](https://doi.org/10.1109/ACCESS.2020.3040906). Viseme classifier for English sentences. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-using-deep-learning-with-only-visual-cues) [wiki: doi-10.1109-access.2020.3040906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2020.3040906/article.md) [wiki: ieee-9272286-vislrs2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieee-9272286-vislrs2/article.md)
19. <a id="ref-19"></a>Peymanfard, J., Reza Mohammadi, M., Zeinali, H., Mozayani, N. “Lip reading using external viseme decoding.” *International Conference on Machine Vision and Image Processing (MVIP)*, 2022, 1-5. doi:[10.1109/MVIP53647.2022.9738749](https://doi.org/10.1109/MVIP53647.2022.9738749). arXiv:[2104.04784](https://arxiv.org/abs/2104.04784). Video-to-viseme then viseme-to-character decoding on LRS2 and LRS3. [wiki: arxiv-2104.04784](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.04784/article.md)
20. <a id="ref-20"></a>Peymanfard, J., Saeedi, V., Mohammadi, M. R., Zeinali, H., Mozayani, N. “Leveraging Visemes for Better Visual Speech Representation and Lip Reading.” *arXiv preprint*, 2023. arXiv:[2307.10157](https://arxiv.org/abs/2307.10157). Viseme targets for Persian lip reading. [wiki: arxiv-2307.10157](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.10157/article.md)
21. <a id="ref-21"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). DC-TCN training recipe for LRW. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)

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
- [`components/M02/word-lipreading-phonetic-auxiliary-targets.csv`](../../components/M02/word-lipreading-phonetic-auxiliary-targets.csv): M02 topic "word-lipreading-phonetic-auxiliary-targets", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/lip-landmark-geometric-stream.csv`](../../components/M06/lip-landmark-geometric-stream.csv): M06 topic "lip-landmark-geometric-stream", every candidate paper with its decision (7345 slot-filled, 1116 pattern match, usual design in 368, 5 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

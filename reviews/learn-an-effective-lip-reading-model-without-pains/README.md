# Learn an Effective Lip Reading Model without Pains

Dalu Feng, Shuang Yang, Shiguang Shan, Xilin Chen. arXiv preprint, 2020. [arXiv:2011.07557](https://arxiv.org/abs/2011.07557)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW, LRW-1000 video | As in LRW |  | ● Standard (LRW lineage.) |
| M02 Teacher signal | Word labels | As in LRW |  | ● Standard (LRW lineage.) |
| M03 Train / calibrate | Mixup, label smoothing, cosine schedule | No mixup or label smoothing, prior n=25 | 24 of 25 | ● Standard (Mixup and SE absent from the 25 prior LRW decoders, label smoothing in 1; each gain is 0.3 to 0.5 points on LRW with no run count, and on LRW the gains do not add up (2.2 against 1.3 points).) |
| M04 Use-time act | Overt speech, video only | As in LRW |  | ● Standard (LRW lineage.) |
| M05 Sensing | Aligned lip crop; 40-frame LRW-1000 window | Mouth crop without alignment, prior n=25 | 20 of 25 | ● Standard (Alignment, used by 5 of 25 prior decoders including the strongest prior recipe, adds 0.5 points on LRW; the LRW-1000 window adds context beyond the official extents and the released code drops words over 40 frames.) |
| M06 Decoding | SE-ResNet-18 + 3-layer GRU | 3D conv + ResNet, recurrent, prior n=25 | 21 of 25 | ● Standard (SE absent from the 25 prior LRW decoders, 0.4 / 0.3 points with no run count; back-end ranking rests on a literature Transformer row and an MS-TCN of unstated regime.) |
| M07 Runtime aids | Boundary indicator (WB rows); no LM | Indicator of Stafylakis et al. (2018) |  | ● Standard (Indicator taken from Stafylakis et al.; adds 2.8 points on LRW.) |
| M08 Output | One word class | As in LRW |  | ● Standard (LRW lineage.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline benchmark.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | Dataset labels, splits | As in LRW |  | ● Standard (LRW-1000 test words over 40 frames dropped in the released code.) |
| M12 Evaluation | Top-1, no run count | One value, no run count, prior n=25 | 25 of 25 | ● Standard (Protocol matches the field; LRW state-of-the-art margin holds only with word boundaries, 0.32 points over 88.08%.) |
| M13 Hardware & limits | No size or FLOPs | Not compared |  | ● Standard (No cost reported.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the training recipe (M03: mixup, label smoothing, cosine schedule), the input preparation (M05: aligned crops, a 40-frame LRW-1000 window) and the front end (M06: SE-ResNet-18). All three are standard: mixup and SE were absent from the 25 prior LRW / LRW-1000 decoders and label smoothing appears once [[2]](#ref-2) (Appendix), but each adds under a point, and the recipe without word boundaries reaches 85.0% on LRW, below the prior 85.3% of [[3]](#ref-3). The headline LRW-1000 gain starts from a literature 38.2%; from the authors' own 46.5% it is 9.2 points, not 17.5 (inference). Word boundaries alone give 2.8 of the 4.7 LRW points and 7.1 of the 9.2 LRW-1000 points (Table 3, inference). The "first" study and same-conditions back-end claims outrun earlier LRW ablations [[4]](#ref-4) and Table 2.

## Against the field, component by component

### M03 Training: mixup, label smoothing, schedule

**Usual approach:** cross-entropy with plateau or step decay: 0 of 25 prior LRW / LRW-1000 decoders name mixup, 1 label smoothing [[2]](#ref-2), 1 a cosine schedule [[3]](#ref-3), 2 feed word-boundary indicators [[5]](#ref-5), [[4]](#ref-4) (pattern match, read; Appendix). The paper adds mixup, label smoothing and cosine (§4.3–4.4).

**State of the art:** [[6]](#ref-6) [later] (2022), from scratch with mixup and a DC-TCN: 90.4% without word boundaries, 92.1% with, 5.4 and 3.7 points above the target (inference).

The authors credit the schedule to [[3]](#ref-3) (§1) and the indicator to [[4]](#ref-4) (§4.2); mixup appeared four months earlier in [concurrent] work [[7]](#ref-7), and label smoothing in 4 of 212 prior decoders, all trained on sentences [[2]](#ref-2), [[8]](#ref-8), [[9]](#ref-9) (Appendix). Alone, mixup, label smoothing and cosine add 0.3, 0.5 and 0.5 points on LRW, no run count; with SE and alignment the single gains sum to 2.2 points, the combined recipe gains 1.3 (Tables 1, 3–5) (inference). Verdict: standard; mixup is new to LRW, but its 0.3 points are not repeated; [[6]](#ref-6) later found it worth 1.1 points.

### M05 Sensors: aligned crop and LRW-1000 window

**Usual approach:** a mouth crop without alignment in 20 of 25 prior LRW / LRW-1000 decoders; 5 align first, among them [[3]](#ref-3) and [[10]](#ref-10) (pattern match, read; Appendix). The paper aligns with dlib and Procrustes (§4.2) and pads each LRW-1000 word to 40 frames centred on it (§3).

**State of the art:** [[11]](#ref-11) [later] (2024): 58.2% on LRW-1000 (three seeds).

Alignment adds 0.5 points on LRW (Table 3, inference); the same group had lost 0.2 to 0.3 points aligning whole faces [[10]](#ref-10). The authors credit the LRW-1000 gain over the 38.2% row to "our particular setting on LRW-1000 and the learning rate schedule" (§4.1); their 46.5% baseline beats every LRW-1000 entry of Table 5. The released code (2025 commit) places the window from annotated times on all splits and drops words over 40 frames (scripts/prepare_lrw1000.py), though words last up to 2.25 s [[7]](#ref-7): the LRW-1000 rows add context beyond the official extents on a smaller test set (inference). Verdict: standard; alignment follows [[3]](#ref-3), not the majority.

### M06 Processing: SE front end, back-end ranking

**Usual approach:** 3D convolution and ResNet co-mentioned in 21 of 25 prior LRW / LRW-1000 decoders, LSTM or GRU in 25 of 25 (mention counts, pattern match; Appendix). The paper adds SE blocks and keeps a 3-layer GRU.

**State of the art:** [[11]](#ref-11) [later] (2024): 93.2% LRW without boundaries (three seeds), a Transformer with pre-trained audio-tokenizer (vq-wav2vec) targets.

SE blocks are in 0 of 25 prior decoders (Appendix), though the same group's [[12]](#ref-12) had used a SENet-inspired front-end mask; SE adds 0.4 and 0.3 points (Table 1), no run count. The claim that the GRU back end "always performs better" under "exactly the same conditions" (§4.1) fails on Table 2, whose Transformer row is existing work; its 76.2% matches WAS on LRW [[2]](#ref-2) (inference). In [[3]](#ref-3) the BGRU lost 2.2 points (inference) under the variable-length training its TCN used (84.60% vs 82.40%; TCN 85.30%); the regime of the 83.4% MS-TCN is not stated. In [[6]](#ref-6) [later], BGRU trails MS-TCN by 0.3 points in a matched recipe (inference). Verdict: standard.

### M12 Evaluation: comparisons

**Usual approach:** one top-1 value per system, no run count, in 25 of 25 prior LRW / LRW-1000 decoders (1 pattern hit, 0 on reading; Appendix).

**State of the art:** [[11]](#ref-11) [later] (2024), 93.2% top-1 on 500-word LRW without boundaries (chance 0.2%, inference), three seeds, pre-trained audio-token targets.

Without boundaries 85.0% trails [[3]](#ref-3) by 0.3 points (inference) and the [concurrent] best single model of [[7]](#ref-7), 87.9% (45.3% on LRW-1000; Table 5 lists 87.7% and 43.2%). With boundaries 88.4% is 0.32 points above the 88.08% of [[4]](#ref-4) (inference), which Table 5 lists as 88.8% (11.92% error in the paper). Verdict: standard; on LRW the state-of-the-art claim holds only with boundaries, with no run count.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW, LRW-1000 video | As in LRW | – | standard |
| M02 Training-only supervision | Word labels | As in LRW | – | standard |
| M03 Training and adaptation | Mixup, label smoothing, cosine schedule | No mixup or label smoothing, prior n=25 (pattern match 24) | [[6]](#ref-6) (2022): 90.4% LRW | standard |
| M04 Use-time action | Overt speech, video only | As in LRW | – | standard |
| M05 Sensors | Aligned lip crop; 40-frame LRW-1000 window | Mouth crop without alignment, prior n=25 (pattern match 20) | [[11]](#ref-11) (2024): 58.2% LRW-1000 | standard |
| M06 Processing and decoding | SE-ResNet-18 + 3-layer GRU | 3D conv + ResNet, recurrent, prior n=25 (pattern match 21) | [[11]](#ref-11) (2024): 93.2% LRW | standard |
| M07 Lexicon and LM | Boundary indicator (WB rows); no LM | Indicator of Stafylakis et al. (2018) | – | standard |
| M08 Output | One word class | As in LRW | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Dataset labels, splits | As in LRW | – | standard |
| M12 Evaluation | Top-1, no run count | One value, no run count, prior n=25 (pattern match 25) | [[11]](#ref-11) (2024): 93.2% LRW | standard |
| M13 Device and cost | No size or FLOPs | Not compared | – | standard |

## Where the claims outrun the evidence

- Abstract: 38.2% is a literature value (Table 1; 38.19% in [[13]](#ref-13)), not the authors' 46.5% baseline (Tables 1, 3).
- "For the ﬁrst time" (Abstract): [[4]](#ref-4) and [[14]](#ref-14) compared design choices on LRW before; new are mixup, label smoothing and schedules (Appendix).

## What the field needs next

- M03: leave-one-out ablation of the full recipe, several seeds per row.
- M05: LRW-1000 on official clip extents and the full test set.
- M06: back ends each under its own length augmentation, several seeds.

## Questions for the authors

1. How many runs and seeds stand behind each row of Tables 1–5?
2. Why does the repository report 86.2% and 48.3% without boundaries where Table 5 gives 85.0% and 48.0%?

## Appendix: literature search

- Shared population for all topics: the lip-reading decoder population of the published two-stream 3D CNN lipreading review (lip-reading, VSR and AVSR decoders named in title or ledger; surveys, datasets, perception, neuroimaging, enhancement or separation without recognition, synthesis, talking heads, forgery, synchronisation and keyword spotting removed; decoders with dataset titles added on reading [[13]](#ref-13); versions merged; target excluded), dated by first public month against 2020-11: prior before 2020-05, [concurrent] 2020-05 to 2021-05, [later] after 2021-05 (Crossref dates for two studies without arXiv ids). 610 unique studies: prior 212, [concurrent] 25, [later] 365, date unresolved 8 (none with a mixup, label-smoothing or SE hit). LRW / LRW-1000 subset: 100 unique studies (prior 25, [concurrent] 10, [later] 65). Counts are full-text mention counts (pattern match, upper bounds) over these denominators; counts "on reading" are classified from the passages, with 0 left unclassified. Same-group priors ([[13]](#ref-13), [[10]](#ref-10) and three further 2020 group papers) are counted as priors. The training-trick check uses the whole population because the paper presents the tricks as new to lip reading.
- M03, word-lipreading-temporal-augmentation (published table, reused). Inclusion rule: the LRW / LRW-1000 subset classified by mixup, label smoothing, cosine schedule, word-boundary indicator input and multi-factor comparisons of training choices; prior hits read. Ledger: 1,526 unique studies slot-filled for M03, 156 pattern match (published). Prior counts of 25: mixup 0, label smoothing 1 ([[2]](#ref-2), used), cosine 1 (used, [[3]](#ref-3)), word boundary 10 mentions (indicator input 2: [[5]](#ref-5), [[4]](#ref-4); other uses 2; not used or mention only 6). Whole population prior 212: mixup 0, label smoothing 4 (all sentence-trained, used, among them [[2]](#ref-2), [[8]](#ref-8), [[9]](#ref-9)), SE 0, cosine 1. Design comparisons on LRW before 2020-05: [[15]](#ref-15), [[4]](#ref-4), [[14]](#ref-14); none compares mixup, label smoothing or learning-rate schedules. [Concurrent] 10: mixup 1 ([[7]](#ref-7)), label smoothing 3 hits, cosine 3. Read in full: [[3]](#ref-3), [[4]](#ref-4), [[7]](#ref-7), [[6]](#ref-6). Known-item recall 1.0 (published).
- M05, visual-speech-roi-selection (published table, reused). Inclusion rule: the LRW / LRW-1000 subset classified by landmark-based face or mouth alignment before the crop versus a crop without alignment, and by the LRW-1000 temporal window; prior hits read. Ledger: 7,329 unique studies slot-filled for M05, 1,108 pattern match (published); published usual design mouth or lip RoI, 133 of 172. Prior counts of 25: crop without alignment 20; alignment 8 mentions, used 5, reference or temporal-alignment sense 3. Read in full: [[10]](#ref-10), [[3]](#ref-3), [[4]](#ref-4). Known-item recall 1.0 (published).
- M06, word-lipreading-visual-frontend (published table, reused). Inclusion rule: the same subset classified by 3D convolution with a ResNet trunk and by SE blocks. Ledger: 7,345 unique studies slot-filled for M06, 156 pattern match (published). Prior counts of 25: 3D convolution and ResNet co-mentioned 21, SE block 0 (whole population 0 of 212), SENet-inspired attention mask 1 on reading ([[12]](#ref-12), same group; the squeeze-and-excitation phrase only in its reference list); [concurrent] SE in a back end 1; SE in a front end 1 outside the LRW subset (MobiLipNetV3, TCD-TIMIT). Read in full: [[15]](#ref-15), [[13]](#ref-13), [[11]](#ref-11). Known-item recall 1.0 (published).
- M06, word-lipreading-temporal-backend (published table, reused). Inclusion rule: the same subset classified by recurrent, temporal-convolution and Transformer back ends, with matched-recipe comparisons read. Ledger: 7,345 unique studies slot-filled for M06, 156 pattern match (published). Prior counts of 25: recurrent 25, temporal convolution 17, Transformer 4 (mentions); matched back-end comparison 1 on reading ([[3]](#ref-3)). Read in full: [[3]](#ref-3), [[6]](#ref-6), [[11]](#ref-11). Known-item recall 1.0 (published).
- M12, lrw-word-accuracy (published table, reused). Inclusion rule: the same subset classified by run count or dispersion (hits read) and by the best visual-only LRW and LRW-1000 top-1 accuracy, with and without word boundaries. Ledger: 6,960 unique studies slot-filled for M12, 155 pattern match (published). Prior counts of 25: run variability 1 hit, 0 on reading. Best prior LRW without boundaries 85.3% [[3]](#ref-3), 85.02% [[10]](#ref-10); with boundaries 88.08% [[4]](#ref-4) (inference); LRW-1000 45.24% [[10]](#ref-10). Read in full: [[15]](#ref-15), [[4]](#ref-4), [[3]](#ref-3), [[10]](#ref-10), [[13]](#ref-13), [[7]](#ref-7), [[6]](#ref-6), [[11]](#ref-11). Known-item recall 0.75 (published).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Feng, D., Yang, S., Shan, S., Chen, X. “Learn an Effective Lip Reading Model without Pains.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2011.07557](https://doi.org/10.48550/arXiv.2011.07557). arXiv:[2011.07557](https://arxiv.org/abs/2011.07557). Target. Read as arXiv:2011.07557v1 (15 Nov 2020); code at github.com/Fengdalu/learn-an-effective-lip-reading-model-without-pains. [wiki: arxiv-2011.07557](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.07557/article.md)
2. <a id="ref-2"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR 2017)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior; WAS attention encoder-decoder, 23.8% word error on LRW; cited by the target as [7]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
3. <a id="ref-3"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *Proc. IEEE ICASSP 2020*, 2020, 6319-6323. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). Prior; 85.3% LRW and 41.4% LRW-1000; cosine schedule; matched BGRU / TCN rows; cited by the target as [12]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
4. <a id="ref-4"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs.” *Computer Vision and Image Understanding*, 2018, 176-177, 22-32. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Prior; word-boundary indicator variables, 11.92% error with and 15.67% without; cited by the target as [17]. [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)
5. <a id="ref-5"></a>Stafylakis, T., Tzimiropoulos, G. “Deep Word Embeddings for Visual Speech Recognition.” *Proc. IEEE ICASSP 2018*, 2018. doi:[10.1109/ICASSP.2018.8461347](https://doi.org/10.1109/ICASSP.2018.8461347). arXiv:[1710.11201](https://arxiv.org/abs/1710.11201). Prior; word boundaries passed to the back end as a feature. [wiki: arxiv-1710.11201](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.11201/article.md)
6. <a id="ref-6"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *Proc. IEEE ICASSP 2022*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Ablation of training strategies on LRW; 90.4% without and 92.1% with word boundaries, single model from scratch. [later] [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
7. <a id="ref-7"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *Proc. IEEE ICASSP 2021*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). Mixup (0.4) and cosine schedule; 87.9% LRW single model, 45.3% LRW-1000; cited by the target as [13]. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-practical-lipreading-with-distilled-and-efficient-models) [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)
8. <a id="ref-8"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2022, 44(12). doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior; label smoothing in sentence-level lip reading. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [wiki: doi-10.1109-tpami.2018.2889052](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)
9. <a id="ref-9"></a>Petridis, S., Stafylakis, T., Ma, P., Tzimiropoulos, G., Pantic, M. “Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture.” *IEEE Spoken Language Technology Workshop (SLT 2018)*, 2018. doi:[10.1109/SLT.2018.8639643](https://doi.org/10.1109/SLT.2018.8639643). arXiv:[1810.00108](https://arxiv.org/abs/1810.00108). Prior; label smoothing for the visual model. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture) [wiki: arxiv-1810.00108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.00108/article.md) [wiki: doi-10.1109-slt.2018.8639643](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt.2018.8639643/article.md)
10. <a id="ref-10"></a>Zhang, Y., Yang, S., Xiao, J., Shan, S., Chen, X. “Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020, 356-363. doi:[10.1109/FG47880.2020.00134](https://doi.org/10.1109/FG47880.2020.00134). arXiv:[2003.03206](https://arxiv.org/abs/2003.03206). Prior, same group; aligned face with Cutout, 85.02% LRW, 45.24% LRW-1000; cited by the target as [31]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition) [wiki: arxiv-2003.03206](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.03206/article.md)
11. <a id="ref-11"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). State of the art: 93.2% LRW, 95.0% with word boundaries, 58.2% CAS-VSR-W1K, mean of three seeds. [later] [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
12. <a id="ref-12"></a>Xiao, J. “3D Feature Pyramid Attention Module for Robust Visual Speech Recognition.” *arXiv preprint*, 2018. doi:[10.48550/arXiv.1810.06178](https://doi.org/10.48550/arXiv.1810.06178). arXiv:[1810.06178](https://arxiv.org/abs/1810.06178). Prior, same group; SENet-inspired attention mask on front-end features, LRW and GRID. [wiki: arxiv-1810.06178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06178/article.md)
13. <a id="ref-13"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG 2019)*, 2019. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). Prior, same group; 3D+2D model with a two-layer BiGRU, 38.19% on LRW-1000; cited by the target as [8]. [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
14. <a id="ref-14"></a>Walawalkar, D., He, Y., Pillai, R. “An Empirical Analysis of Deep Audio-Visual Models for Speech Recognition.” *arXiv preprint*, 2018. doi:[10.48550/arXiv.1812.09336](https://doi.org/10.48550/arXiv.1812.09336). arXiv:[1812.09336](https://arxiv.org/abs/1812.09336). Prior; empirical comparison of attention, ResNet-34 backbone and noise on LRW. [wiki: arxiv-1812.09336](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1812.09336/article.md)
15. <a id="ref-15"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Prior; ResNet-34 with a two-layer Bi-LSTM, 83.0% on LRW, network ablations N1-N7; cited by the target as [11]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: isca-stafylakis17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_lipread/article.md) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md)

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
- [`components/M05/visual-speech-roi-selection.csv`](../../components/M05/visual-speech-roi-selection.csv): M05 topic "visual-speech-roi-selection", every candidate paper with its decision (7329 slot-filled, 1108 pattern match, usual design in 133, 8 read in full)
- [`components/M06/word-lipreading-temporal-backend.csv`](../../components/M06/word-lipreading-temporal-backend.csv): M06 topic "word-lipreading-temporal-backend", every candidate paper with its decision (7345 slot-filled, 156 pattern match, usual design in 115, 6 read in full)
- [`components/M06/word-lipreading-visual-frontend.csv`](../../components/M06/word-lipreading-visual-frontend.csv): M06 topic "word-lipreading-visual-frontend", every candidate paper with its decision (7345 slot-filled, 156 pattern match, usual design in 106, 6 read in full)
- [`components/M12/lrw-word-accuracy.csv`](../../components/M12/lrw-word-accuracy.csv): M12 topic "lrw-word-accuracy", every candidate paper with its decision (6960 slot-filled, 155 pattern match, usual design in 90, 2 read in full)


## More reviews in Lip & face video

- [ASR is all you need: cross-modal distillation for lip reading](../asr-is-all-you-need-cross-modal-distillation-for-lip-reading/) (2020). ASR-teacher labels (M02) replaced transcribed-data alignment targets; standard: LRS2 parity holds, but effects differ across datasets, one WER each, and distillation is not isolated.
- [Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset](../audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset/) (2020). Gated AV fusion for overlapped speech (M06) is standard: AV-driven fusion weights (2006) and mixture recognition with lips (2016) came first; 15.20% to 10.31% WER, no seeds; test interferers unstated.
- [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/) (2020). Face Cutout (M03) is ahead but untested on mouth crops; the face RoI (M05) is standard, as face and mouth were compared before; the GRID 2.9% claim relies on an LM.
- [Deformation Flow Based Two-Stream Network for Lip Reading](../deformation-flow-based-two-stream-network-for-lip-reading/) (2020). Learned deformation-flow stream (M06) and two-way distillation (M02): standard; flow ties PWC-Net in a like pipeline; 0.06-point LRW margin omits a prior 84.33%; LRW-1000 +3.74.
- [Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers](../hearing-lips-improving-lip-reading-by-distilling-speech-recognizers/) (2020). Recognizer-to-lip-reader distillation (M02) is ahead of the prior record and repeats over two datasets and three teachers; the audio rationale is untested and the LRS2 state-of-the-art claim fails.
- [Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis](../learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis/) (2020). Lip2Wav's per-speaker natural corpus (M03) is ahead; its attention decoder (M06) is standard, since LipSound had one in 2019; two Table 2 baseline WERs match another recognizer's values.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

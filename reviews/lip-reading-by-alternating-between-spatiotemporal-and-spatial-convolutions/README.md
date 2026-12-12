# Lip Reading by Alternating between Spatiotemporal and Spatial Convolutions

Dimitrios Tsourounis, Dimitris Kastaniotis, Spiros Fotopoulos. Journal of Imaging 7(5):91, 2021. [doi:10.3390/jimaging7050091](https://doi.org/10.3390/jimaging7050091)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | L R W   b r o a d c a s t   w o r d   c l i p s ;   L R G W - 1 0   s m a r t p h o n e   c l i p s   o f   1 0   s p e a k e r s | As in the benchmarks |  | ● Standard (Benchmark recordings; LRGW-10 from the group's earlier work.) |
| M02 Teacher signal | W o r d   l a b e l s   o n l y | Word labels |  | ● Standard (No auxiliary targets.) |
| M03 Train / calibrate | R e s N e t - 1 8   i n i t i a l i s e d   f r o m   I m a g e N e t ;   L R W   w a r m - u p ;   L R W   p r e t r a i n i n g   b e f o r e   L R G W - 1 0 | As in [@martinez2020tcn], which trains from scratch |  | ● Standard (ImageNet initialisation departs from the recipe it compares with (Sec. 4.1); which LRW warm-up was used is not stated.) |
| M04 Use-time act | O v e r t   s p e e c h   v i d e o ,   v i s u a l   o n l y | As in LRW |  | ● Standard (Audio unused.) |
| M05 Sensing | G r e y - s c a l e   m o u t h   c r o p s ,   a l i g n e d   8 8 x 8 8   ( L R W ) ,   1 1 2 x 1 1 2   ( L R G W - 1 0 ) | As in [@martinez2020tcn] |  | ● Standard (Pre-processing of the baseline.) |
| M06 Decoding | A L S O S   m o d u l e s   ( 3 D ,   2 D ,   3 D   c o n v o l u t i o n )   b e t w e e n   R e s N e t - 1 8   s t a g e s ;   M S - T C N   b a c k   e n d | Temporal convolution only at the input stage, of 33 prior LRW decoders | 23 of 33 | ● Standard (87.01% on LRW, below the prior 88.36% (DC-TCN); 3D modules between ResNet stages existed (3D feature-pyramid attention, Xiao et al. 2018), as did factorised filters in every block (P3D) and deep 3D trunks (6/33); the 1.71-point lead over the published MS-TCN value adds ImageNet initialisation.) |
| M07 Runtime aids | N o   l e x i c o n   o r   L M ;   n o   w o r d - b o u n d a r y   i n p u t | As in [@martinez2020tcn] |  | ● Standard (Headline without boundary input.) |
| M08 Output | O n e   o f   5 0 0   E n g l i s h   w o r d s   ( L R W ) ;   o n e   o f   1 0   G r e e k   w o r d s   ( L R G W - 1 0 ) | As in the benchmarks |  | ● Standard (Closed vocabulary.) |
| M09 Confirmation | O f f l i n e | Offline |  | – Not applicable (Offline classification.) |
| M10 Correction | O f f l i n e | Offline |  | – Not applicable (Offline classification.) |
| M11 Eval reference | B e n c h m a r k   l a b e l s   a n d   s p l i t s ;   L R G W - 1 0   o n e   s e q u e n c e   p e r   w o r d   i n   t e s t | As in the benchmarks |  | ● Standard (LRGW-10 test-set size not stated.) |
| M12 Evaluation | T o p - 1   a n d   t o p - K   o n   t h e   L R W   t e s t   s e t ;   L R G W - 1 0   a c c u r a c y ;   o n e   v a l u e   p e r   s y s t e m | Single value per system |  | ● Standard (No run count; MS-TCN row is the published value; top-3 and top-5 columns of Table 5 inconsistent.) |
| M13 Hardware & limits | G M A C s ,   r u n   t i m e   a n d   p a r a m e t e r s   p e r   s y s t e m   ( T a b l e   1 ) | Often reported |  | ● Standard (Alternating system 41.23M parameters against 36.36M for the MS-TCN system.) |

</details>

## Verdict

On LRW without word boundaries, the 87.01% of [[1]](#ref-1) was below the best earlier result under the same condition, 88.36% with the densely connected TCN of [[2]](#ref-2) (87.9% for one self-distilled model and 88.5% for an ensemble [[3]](#ref-3)), and today the best from LRW video alone is 90.4% [[4]](#ref-4), or 93.2% with audio-token targets [[5]](#ref-5). The one changed component is the visual front end (M06): 3D-2D-3D convolution modules between ResNet-18 stages depart from the 23 of 33 earlier LRW / LRW-1000 decoders that model time only at the input (Appendix), but [[6]](#ref-6) had already placed 3D modules before and between all four ResNet-34 stages on LRW two and a half years earlier. The component is standard: the pattern was known and the result trails the best prior. The 1.71-point lead over the published 85.3% of [[7]](#ref-7) adds ImageNet initialisation (Sec. 4.1), absent from that recipe, and 13% more parameters (Table 1)<!--calc-->. The cleanest evidence is internal: ALSOS between ResNet-18 stages beats ALSOS before ResNet-18 by 1.36 points on the same recipe (Table 4)<!--calc-->, with no run count reported.

## Against the field, component by component

### M06 Processing: where the front end models time

**Usual approach:** 23 of 33 earlier LRW / LRW-1000 word decoders confine front-end temporal convolution to one or a few 3D layers before a 2D residual trunk, as in [[7]](#ref-7) and [[2]](#ref-2) (Appendix); the paper inserts ALSOS modules (3D-2D-3D convolutions) between ResNet-18 stages (Sec. 3.2, Fig. 3).
**State of the art:** [[4]](#ref-4) [later] (2022): 90.4% on LRW without word boundaries from LRW video alone, one model (Table 3), 3.39 points above the paper<!--calc-->; 93.2% with audio-token targets, three seeds [[5]](#ref-5) [later]; the best prior, 88.36% [[2]](#ref-2), led by 1.35 points<!--calc--> with a plain 3D convolution + ResNet-18 front end.

Ten of the 33 earlier decoders model time beyond the input stage (Appendix). Closest is [[6]](#ref-6): 3D attention modules before and between all four ResNet-34 stages (Fig. 8) lift LRW from 77.80% to 79.26%, against 78.95% with one module (Table IV), the placement ablation the paper repeats. The others: six deep 3D trunks, such as the I3D of [[8]](#ref-8), the SlowFast of [[9]](#ref-9) and the 3D DenseNet of [[10]](#ref-10) (78.0% against 83.0% for 3D+2D, Table III); factorised spatial and temporal filters in every block of the P3D ResNet-50 of [[11]](#ref-11) (84.8%, Table 1); convolutional LSTMs at all scales [[12]](#ref-12); and spatial-temporal graph convolutions on landmarks (Liu et al. 2020). The paper names only [[8]](#ref-8) as an earlier deep spatiotemporal stage (Sec. 2), though it cites Tran et al. 2018 (its reference 36) on mixing 3D and 2D convolutions in action recognition. ALSOS differs from [[6]](#ref-6) in passing features rather than an attention mask: a variant, not a new class.

The credited gain is not label-matched: [[7]](#ref-7) trains from scratch (Sec. 1 there), the paper adds ImageNet weights (Sec. 4.1), and no baseline is retrained. Inside the paper, ALSOS between stages leads ALSOS before ResNet-18 by 1.36 points and the four-stacked ALSOS-only front end by 2.63 points<!--calc-->, but the latter also loses the ImageNet-initialised trunk, so placement and pretrained weights are not separated. On Greek LRGW-10, with the same pretraining as the group's earlier 3D convolution + ResNet-18 system, accuracy rises from 50.2% to 54.3% (Table 2) on a test set of unstated size. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW broadcast word clips; LRGW-10 smartphone clips of 10 speakers | As in the benchmarks | – | standard |
| M02 Training-only supervision | Word labels only | Word labels | – | standard |
| M03 Training and adaptation | ResNet-18 initialised from ImageNet; LRW warm-up; LRW pretraining before LRGW-10 | As in [[7]](#ref-7), which trains from scratch | – | standard |
| M04 Use-time action | Overt speech video, visual only | As in LRW | – | standard |
| M05 Sensors | Grey-scale mouth crops, aligned 88x88 (LRW), 112x112 (LRGW-10) | As in [[7]](#ref-7) | – | standard |
| M06 Processing and decoding | ALSOS modules (3D, 2D, 3D convolution) between ResNet-18 stages; MS-TCN back end | Temporal convolution only at the input stage, of 33 prior LRW decoders (23) | [[4]](#ref-4) (2022): 90.4% LRW without boundaries, LRW video only; 93.2% with audio-token targets [[5]](#ref-5) | standard |
| M07 Lexicon and LM | No lexicon or LM; no word-boundary input | As in [[7]](#ref-7) | – | standard |
| M08 Output | One of 500 English words (LRW); one of 10 Greek words (LRGW-10) | As in the benchmarks | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Benchmark labels and splits; LRGW-10 one sequence per word in test | As in the benchmarks | – | standard |
| M12 Evaluation | Top-1 and top-K on the LRW test set; LRGW-10 accuracy; one value per system | Single value per system | – | standard |
| M13 Device and cost | GMACs, run time and parameters per system (Table 1) | Often reported | – | standard |

## Where the claims outrun the evidence

- "For the first time" (Abstract) and the claim that time at all spatial scales was unexplored (Sec. 2) fail against [[6]](#ref-6) and [[11]](#ref-11), not cited, and against [[12]](#ref-12), to which the authors relate their design (Sec. 4.4; Appendix).
- Table 4, captioned a summary of the state of the art, omits the prior 88.36% [[2]](#ref-2) and 87.9% [[3]](#ref-3), posted eight and ten months earlier<!--calc-->, so "at least comparable with the state-of-the-art" (Sec. 4.4) holds only against that selection. The authors concede that a fair comparison is difficult (Sec. 4.4).
- "It is obvious that 3D convolutional layers generalize better when used in later stages of a CNN" (Sec. 4.4) rests on a comparison whose losing system also lacks ImageNet weights, as does reading the 0.35-point lead over 85.30% as evidence for ALSOS; the authors ask for further study (Sec. 4.4).
- Table 5 is implausible: for the best system top-3 exceeds top-1 by only 1.69 points while top-5 adds 9.3 more<!--calc-->, against 83.4% top-1 and 96.8% top-5 for [[12]](#ref-12) (Table 1); the four-stacked row (86.8% then 97.3%) shows the same jump.

## What the field needs next

- M06: retrain the MS-TCN baseline with the same ImageNet-initialised ResNet-18, then compare ALSOS with 3D attention modules, P3D and (2+1)D blocks at matched FLOPs over several seeds.
- M06: pair the ALSOS front end with the DC-TCN back end of [[2]](#ref-2) to test whether front-end and back-end gains add.
- M12: LRGW-10 with its test-set size and repeated splits.

## Questions for the authors

1. Was the 85.30% MS-TCN row retrained with ImageNet-initialised ResNet-18, or copied from Martinez et al.?
2. How many training runs stand behind each Table 2 and Table 4 value, and with which seeds?
3. Which LRW warm-up, the 20-word subset or the progressive schedule, produced the Table 4 rows?
4. How many sequences form the LRGW-10 test set, given non-integer accuracies such as 54.3%?
5. Are the top-3 values in Table 5 correct?

## Appendix: literature search

- Population: the LRW / LRW-1000 word-level decoders of the topic table's lip-reading population (lip-reading, VSR and AVSR decoders named in title or component records, versions merged by real title), 100 unique studies after removing the two records of the target and adding the [concurrent] [[13]](#ref-13); every one given an include decision. Dated against 2021-05 (published 20 May 2021): prior before 2020-11-20, [concurrent] 2020-11-20 to 2021-11-20, [later] after; arXiv v1 day where it decides the side (arXiv:2011.07557, 15 Nov 2020, prior; arXiv:2111.01740, 2 Nov 2021, [concurrent]). Prior 33, [concurrent] 9, [later] 58. Known-item recall 1.0 (14 of 14 LRW decoders cited by the target that are in the collection). The two same-group papers the target cites (Kastaniotis et al. 2019 and 2020, its references 30 and 21) are not in the collection; the 2020 system is a 3D convolution + ResNet-18 + MS-TCN (target Table 2).
- M06, word-lipreading-visual-frontend. Inclusion rule: the 100 decoders above, each prior study labelled on reading of its front-end description (keyword matches for 3D, inflated, SlowFast, pseudo-3D, DenseNet3D and convolutional-LSTM front ends checked first) by where its front end models time: only at the input stage, throughout a deep 3D trunk, with 3D modules between the stages of a 2D residual trunk, with spatial and temporal filters factorised inside every residual block, with recurrent layers at all spatial scales, or with alternating spatial and temporal graph convolutions on landmarks; back-end temporal modelling and related-work mentions do not count. Counts: 7345 unique studies slot-filled for M06; 156 keyword matches for the topic table (all years). Prior 33: keyword matches 17 (main text); input stage only 23 (confirmed per study); 3D modules before and between the stages of a 2D residual trunk 1 ([[6]](#ref-6)); deep 3D trunk 6 studies, 5 designs ([[8]](#ref-8) and its same-author I3D preprint counted once; [[10]](#ref-10); [[9]](#ref-9); Wang 2019; Chung and Zisserman 2016, EF-3 variant); factorised filters in every residual block 1 ([[11]](#ref-11)); convolutional LSTMs at all spatial scales 1 ([[12]](#ref-12)); alternating spatial and temporal graph convolutions 1 (Liu et al. 2020). [Concurrent] 9, not labelled. Read for this topic: [[7]](#ref-7), [[2]](#ref-2), [[3]](#ref-3), [[11]](#ref-11), [[12]](#ref-12), [[8]](#ref-8), [[9]](#ref-9), [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5); [[10]](#ref-10) at the matching passage.
- Standing: best earlier LRW top-1 without word boundaries and without outside video data, 88.36% [[2]](#ref-2) (Table 3); next 87.9%, one self-distilled model, and 88.5% for an ensemble [[3]](#ref-3) (Table 1). [Concurrent]: 86.83% [[13]](#ref-13). Today: from LRW video alone, 90.4%, one model without self-distillation [[4]](#ref-4) (Table 3); with audio-token targets from the pretrained vq-wav2vec, 93.2%, mean of three seeds [[5]](#ref-5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Tsourounis, D., Kastaniotis, D., Fotopoulos, S. “Lip Reading by Alternating between Spatiotemporal and Spatial Convolutions.” *Journal of Imaging*, 2021, 7(5), 91. doi:[10.3390/jimaging7050091](https://doi.org/10.3390/jimaging7050091). Target. Published 20 May 2021 (received 16 April, accepted 18 May 2021); open access (PMC8321361). [wiki: doi-10.3390-jimaging7050091](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-jimaging7050091/article.md) [wiki: pmc-8321361-altconv-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8321361-altconv-lipread/article.md)
2. <a id="ref-2"></a>Ma, P., Wang, Y., Shen, J., Petridis, S., Pantic, M. “Lip-reading with Densely Connected Temporal Convolutional Networks.” *Proc. IEEE/CVF WACV 2021*, 2021, 2856-2865. doi:[10.1109/WACV48630.2021.00290](https://doi.org/10.1109/WACV48630.2021.00290). arXiv:[2009.14233](https://arxiv.org/abs/2009.14233). Prior (arXiv v1, Sep 2020); densely connected TCN back end on a 3D convolution + ResNet-18 front end, 88.36% on LRW without word boundaries. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-with-densely-connected-temporal-convolutional-networks) [wiki: cvf-ma21-dctcn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-ma21-dctcn/article.md) [wiki: arxiv-2009.14233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.14233/article.md)
3. <a id="ref-3"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *2021 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). Prior (arXiv v1, Jul 2020); self-distilled ResNet-18 + MS-TCN, 87.9% single model and 88.5% ensemble on LRW. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-practical-lipreading-with-distilled-and-efficient-models) [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)
4. <a id="ref-4"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *Proc. IEEE ICASSP 2022*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). [Later]; DC-TCN with time masking and mixup, 90.4% single model on LRW without word boundaries, trained on LRW only (Table 3). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
5. <a id="ref-5"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Audio-token targets from the pretrained vq-wav2vec, 93.2% / 95.0% on LRW without / with word boundaries, mean of three seeds; lists Ma et al. 2022 at 90.4% without audio targets. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
6. <a id="ref-6"></a>Xiao, J. “3D Feature Pyramid Attention Module for Robust Visual Speech Recognition.” *arXiv preprint*, 2018. arXiv:[1810.06178](https://arxiv.org/abs/1810.06178). Prior; 3D feature-pyramid attention modules before and between the four ResNet-34 stages on LRW, 77.80% to 79.26% (Table IV). [wiki: arxiv-1810.06178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06178/article.md)
7. <a id="ref-7"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *Proc. IEEE ICASSP 2020*, 2020, 6319-6323. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). Prior; 3D convolution, ResNet-18 trained from scratch and multi-scale TCN, 85.3% on LRW; the recipe the target follows. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
8. <a id="ref-8"></a>Weng, X., Kitani, K. “Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1905.02540](https://doi.org/10.48550/arXiv.1905.02540). arXiv:[1905.02540](https://arxiv.org/abs/1905.02540). Prior; two-stream I3D front end with ImageNet and Kinetics pretraining, 84.07% on LRW; the target's [20]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading) [wiki: arxiv-1905.02540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.02540/article.md)
9. <a id="ref-9"></a>Wiriyathammabhum, P. “SpotFast Networks with Memory Augmented Lateral Transformers for Lipreading.” *arXiv preprint*, 2020. arXiv:[2005.10903](https://arxiv.org/abs/2005.10903). Prior; Kinetics-pretrained SlowFast ResNet-50 front end on LRW. [wiki: arxiv-2005.10903](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.10903/article.md)
10. <a id="ref-10"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *2019 14th IEEE International Conference on Automatic Face & Gesture Recognition (FG 2019)*, 2019, 1-8. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). Prior; LRW-1000 benchmark, fully 3D DenseNet (D3D) front end at 78.0% on LRW against 83.0% for 3D+2D. [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
11. <a id="ref-11"></a>Xu, B., Lu, C., Guo, Y., Wang, J. “Discriminative Multi-Modality Speech Recognition.” *Proc. IEEE/CVF CVPR 2020*, 2020, 14421-14430. doi:[10.1109/CVPR42600.2020.01444](https://doi.org/10.1109/CVPR42600.2020.01444). arXiv:[2005.05592](https://arxiv.org/abs/2005.05592). Prior; P3D ResNet-50 visual front end with spatial and temporal filters in every residual block, 84.8% on LRW; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/discriminative-multi-modality-speech-recognition) [wiki: cvf-xu20-aemsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-xu20-aemsr/article.md)
12. <a id="ref-12"></a>Courtney, L., Sreenivas, R. “Learning from Videos with Deep Convolutional LSTM Networks.” *arXiv preprint*, 2019. arXiv:[1904.04817](https://arxiv.org/abs/1904.04817). Prior; deep convolutional LSTM network with temporal state at all spatial scales, 83.4% on LRW (85.2% with LRS2 pretraining); conference version ACPR 2019, doi:10.1007/978-3-030-41299-9_24, the target's [41]. [wiki: arxiv-1904.04817](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04817/article.md)
13. <a id="ref-13"></a>Chen, H., Du, J., Hu, Y., Dai, L., Yin, B., Lee, C. “Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries.” *Proc. Interspeech 2021*, 2021, 3001-3005. doi:[10.21437/Interspeech.2021-723](https://doi.org/10.21437/Interspeech.2021-723). arXiv:[2012.14360](https://arxiv.org/abs/2012.14360). [Concurrent]; hierarchical pyramidal convolution in the ResNet-18 trunk, 86.83% on LRW without word boundaries (arXiv v1, 28 Dec 2020). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-with-hierarchical-pyramidal-convolution-and-self-attention) [wiki: arxiv-2012.14360](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.14360/article.md) [wiki: isca-chen21k-hpc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chen21k-hpc/article.md) [wiki: isca-chen21k_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chen21k_interspeech/article.md)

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
- [`components/M06/word-lipreading-visual-frontend.csv`](../../components/M06/word-lipreading-visual-frontend.csv): M06 topic "word-lipreading-visual-frontend", every candidate paper with its decision (7345 slot-filled, 156 pattern match, usual design in 106, 6 read in full)


## More reviews in Lip & face video

- [An Effective Conversion of Visemes to Words for High-Performance Automatic Lipreading](../an-effective-conversion-of-visemes-to-words-for-high-performance-automatic-lipreading/) (2021). Its 20.4% LRS2 word error rate would beat the then-best 37.9%, but its viseme-to-word converter was trained on a five-fold split of a pool that probably included most test sentences.
- [Analysis of Visual Features for Continuous Lipreading in Spanish](../analysis-of-visual-features-for-continuous-lipreading-in-spanish/) (2021). No shared measure: 23.7% WER on Spanish TV video, but with a language model built from the 120 test sentences; open decoding exceeded 90%. The feature ranking is within the error bars.
- [Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments](../audio-visual-information-fusion-using-cross-modal-teacher-student-learning-for-voice-activity-detect/) (2021). No shared benchmark: 95.73% frame accuracy on a private car test set, 0.99 points over its own audio-only detector. Bilinear fusion and teacher-student training each add under a point.
- [Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party](../audio-visual-multi-talker-speech-recognition-in-a-cocktail-party/) (2021). With a same-conference rival, first to transcribe two overlapping talkers from every face in one encoder: 9.10% WER, half its audio-only baseline. No matched earlier result or face-order control.
- [Audio-Visual Speech Recognition is Worth 32x32x8 Voxels](../audio-visual-speech-recognition-is-worth-32x32x8-voxels/) (2021). Tubelet-transformer lip-reading front end with no prior match (decoding, Appendix), but standard: 5.3x baseline parameters, no spread; video-only gain on two test sets, AV gain absent.
- [Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries](../lip-reading-with-hierarchical-pyramidal-convolution-and-self-attention/) (2021). New LRW best over prior work in 2020 (86.83% vs 85.3%), already behind concurrent systems; the multi-scale front end carries the gain, while the attention pooling repeats earlier frame weighting.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Lip-reading with Densely Connected Temporal Convolutional Networks

Pingchuan Ma, Yujiang Wang, Jie Shen, Stavros Petridis, Maja Pantic. WACV 2021. [doi:10.1109/WACV48630.2021.00290](https://doi.org/10.1109/WACV48630.2021.00290) · [arXiv:2009.14233](https://arxiv.org/abs/2009.14233)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | L R W   a n d   L R W - 1 0 0 0   b r o a d c a s t   w o r d   c l i p s | As in the benchmarks |  | ● Standard (Benchmark recordings.) |
| M02 Teacher signal | W o r d   l a b e l s   o n l y | Word labels |  | ● Standard (No auxiliary targets.) |
| M03 Train / calibrate | F r o m   s c r a t c h ;   A d a m W ,   c o s i n e   s c h e d u l e ,   v a r i a b l e - l e n g t h   a u g m e n t a t i o n | As in [@martinez2020tcn] |  | ● Standard (Recipe of the MS-TCN baseline with AdamW.) |
| M04 Use-time act | O v e r t   s p e e c h   v i d e o ,   v i s u a l   o n l y | As in LRW |  | ● Standard (Audio unused.) |
| M05 Sensing | G r e y - s c a l e   m o u t h   c r o p ,   9 6 x 9 6   ( L R W ) ,   1 2 2 x 1 2 2   ( L R W - 1 0 0 0 ) | As in [@martinez2020tcn] |  | ● Standard (Landmark-aligned crop on LRW; provided crops on LRW-1000.) |
| M06 Decoding | D e n s e   c o n n e c t i o n s   i n   a   1 - D   t e m p o r a l   b a c k   e n d ,   w i t h   s q u e e z e - a n d - e x c i t a t i o n | Recurrent, 21/21 prior LRW (mention count) |  | ● Standard (Dense temporal back end 0 of 21 prior LRW decoders; 3D DenseNet front ends 2; gain -0.11 to +0.31 points at near-equal size in a later re-test.) |
| M07 Runtime aids | N o   l e x i c o n ,   L M   o r   w o r d - b o u n d a r y   i n p u t | As in [@martinez2020tcn] |  | ● Standard (No use-time auxiliary input.) |
| M08 Output | O n e   o f   5 0 0   o r   1 0 0 0   w o r d s | As in the benchmarks |  | ● Standard (Closed vocabulary.) |
| M09 Confirmation | O f f l i n e | Offline |  | – Not applicable (Offline classification.) |
| M10 Correction | O f f l i n e | Offline |  | – Not applicable (Offline classification.) |
| M11 Eval reference | B e n c h m a r k   l a b e l s   a n d   s p l i t s | As in the benchmarks |  | ● Standard (Official splits.) |
| M12 Evaluation | T o p - 1 ,   n o   s p r e a d ;   s e a r c h   s p l i t   n o t   n a m e d | Single value, 21/21 prior LRW |  | ● Standard (No run count; best search value equals the test value; LRW-1000 record not held against a same-group [concurrent] model.) |
| M13 Hardware & limits | T r a i n i n g   t i m e   o n l y | – |  | ✕ Not reported (No parameter count or FLOPs.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the temporal back end (M06), replacing the same group's multi-scale TCN [[2]](#ref-2) with dense temporal convolutions plus squeeze-and-excitation; evaluation (M12) is incidental. M06 is standard: dense connections in a 1-D temporal back end are new (0 of 207 prior lip-reading decoders, Appendix), though 3D DenseNet front ends [[3]](#ref-3) and an ECoG decoder [[4]](#ref-4) already connected convolutions over time densely, and at near-equal size a later re-test finds the gain at -0.11 to +0.31 points [[5]](#ref-5)<!--calc-->. On LRW 88.36% beat every prior value, including the boundary-fed 88.08% of [[6]](#ref-6)<!--calc-->. The LRW-1000 record claim (§5) does not hold: two months earlier the same group's [concurrent] [[7]](#ref-7) reported 45.3% single on the same public version. The best architecture-search value equals the Table 3 test result, so the headline number was also the selection number<!--calc-->. Today [[8]](#ref-8), trained with audio-token targets, is 4.8 points higher without boundaries<!--calc-->.

## Against the field, component by component

### M06 Processing: dense temporal convolution back end

**Usual approach:** a recurrent back end is named in 21 of 21 prior LRW / LRW-1000 decoders (mention count); only the same group's multi-scale TCN [[2]](#ref-2) used a multi-branch temporal convolution, and none used dense connections in a temporal back end or squeeze-and-excitation (term search, every hit classified; Appendix).

**State of the art:** [[8]](#ref-8) [later] (2024): 93.2% on LRW without boundaries, Transformer, three seeds, audio-token targets from the pre-trained vq-wav2vec; not a back-end test.

The authors' "first densely connected TCN" claim (§2.3, §5) holds: across 7388 unique studies, all 28 term-search hits are the target or works citing it (Appendix). Dense connectivity over time does not: [[3]](#ref-3) (D3D) and the 3D-DenseNet of Multi-grained ST (target Table 3) are prior lip-reading front ends, and [[4]](#ref-4) applies dense blocks to ECoG over electrodes and time (Fig. 3); the paper itself cites a dense TCN for sign language (§2.3). The paper compares DC-TCN at 88.36% with MS-TCN at 85.3% from [[2]](#ref-2) (Table 3), under a different optimiser (AdamW against Adam, §4.2; [[2]](#ref-2) §5.1). A later count gives 52.54 M parameters for ResNet + DC-TCN against 36.4 M for ResNet-18 + MS-TCN at almost the same FLOPs (10.64 against 10.31 G) [[5]](#ref-5) (Table II). Re-tests keep the direction at larger size: 2.1 points in the same group's recipe with word boundaries [[9]](#ref-9) (§4), 89.1% against 87.87% at 37.81 against 25.06 M [[5]](#ref-5). At near-equal size the same table gives 87.58% against 87.69% (29.48 against 28.02 M) and 87.82% against 87.51% (40.53 against 39.07 M) (Table II). Squeeze-and-excitation adds 0.23 to 0.41 points (Table 2), which §4.3 calls "validated" from single values<!--calc-->. Verdict: standard; two datasets meet the repetition condition, but the effect is not shown at matched size (Table II of [[5]](#ref-5)).

### M12 Evaluation: like-for-like LRW and LRW-1000 comparison

**Usual approach:** one top-1 value per system, no run count or dispersion, in 21 of 21 prior LRW / LRW-1000 decoders (term search, every hit classified; Appendix).

**State of the art:** [[8]](#ref-8) [later] (2024): 93.2% without and 95.0% with boundaries on LRW, three seeds, audio-token targets; 58.2% on CAS-VSR-W1K, a column without boundary flags that lists a boundary-fed 55.7% (Table 1); 4.8 points above the target on LRW without boundaries<!--calc-->.

On LRW the paper beats the best prior without boundaries, 85.3% [[2]](#ref-2), by 3.06 points, a 21% relative error cut, and the boundary-fed 88.08% of [[6]](#ref-6) (Table 6) by 0.28<!--calc-->; Table 3 lists that work at its no-boundary 84.3%. [Concurrent] [[7]](#ref-7) retrained MS-TCN at 85.3% on LRW, matching the copied value, but at 43.2% on public LRW-1000 (Table 2), so the LRW-1000 lead over the group's own baseline is 0.45 points, not 2.25<!--calc-->. Verdict: standard; single values, as in 21 of 21 prior LRW decoders (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW and LRW-1000 broadcast word clips | As in the benchmarks | – | standard |
| M02 Training-only supervision | Word labels only | Word labels | – | standard |
| M03 Training and adaptation | From scratch; AdamW, cosine schedule, variable-length augmentation | As in [[2]](#ref-2) | – | standard |
| M04 Use-time action | Overt speech video, visual only | As in LRW | – | standard |
| M05 Sensors | Grey-scale mouth crop, 96x96 (LRW), 122x122 (LRW-1000) | As in [[2]](#ref-2) | – | standard |
| M06 Processing and decoding | Dense connections in a 1-D temporal back end, with squeeze-and-excitation | Recurrent, 21/21 prior LRW (mention count) | [[8]](#ref-8) (2024): 93.2%, not a back-end test | standard |
| M07 Lexicon and LM | No lexicon, LM or word-boundary input | As in [[2]](#ref-2) | – | standard |
| M08 Output | One of 500 or 1000 words | As in the benchmarks | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Benchmark labels and splits | As in the benchmarks | – | standard |
| M12 Evaluation | Top-1, no spread; search split not named | Single value, 21/21 prior LRW | [[8]](#ref-8) (2024): 93.2% LRW, no boundaries, 3 seeds | standard |
| M13 Device and cost | Training time only | – | – | not reported |

## Where the claims outrun the evidence

- Selection on the reported number: Tables 1 and 2 do not name their split, checkpoints are chosen on validation (§4.2), and the Table 2 best (88.36%) equals the Table 3 test value, so the architecture appears tuned on the reported test figure<!--calc-->.
- "Superior temporal robustness" (§4.4): with five frames dropped (Table 5) PD falls 15.1 points and FD 14.2 against 13.8 for MS-TCN; the leads shrink from 3.1 to 1.8 (PD) and 2.7 to 2.3 (FD)<!--calc-->. The authors themselves attribute the tolerance of both TCN models mainly to variable-length augmentation (§4.4).
- Difficulty categories (§4.4, Fig. 6) come from MS-TCN's own accuracy, so any stronger model gains most where MS-TCN was weakest; "significant" rests on no test<!--calc-->.

## What the field needs next

- M06: DC-TCN against MS-TCN and a recurrent back end at matched parameter count, several seeds, LRW and LRW-1000.
- M06: dense connections, squeeze-and-excitation and the dilation set ablated separately under one seed set.
- M12: architecture search on validation only; with- and without-boundary rows reported apart.

## Questions for the authors

1. Which split do Tables 1 and 2 report?
2. How many runs and seeds stand behind each value?
3. What are the parameter count and FLOPs of DC-TCN and of the MS-TCN baseline?
4. Was MS-TCN retrained with AdamW and the DC-TCN recipe, and what weight decay was used?

## Appendix: literature search

- Shared population for all topics: lip-reading, VSR and AVSR decoders named in title or component records; surveys, datasets, perception, neuroimaging, enhancement or separation without recognition, synthesis, talking heads, forgery, synchronisation and keyword spotting removed; versions merged by real title; both versions of the target excluded. Dated by first public month against 2020-09 (arXiv:2009.14233v1; WACV 2021 proceedings 2021-01): prior before 2020-03, [concurrent] 2020-03 to 2021-03, [later] after 2021-03. 610 unique studies: prior 207, [concurrent] 25, [later] 370, date unresolved 8. LRW / LRW-1000 subset: 100 unique (prior 21, [concurrent] 12, [later] 67). Counts are term-search mention counts unless a design count is stated; 0 prior or [concurrent] hits unclassified. Same-group priors ([[2]](#ref-2) and the group's earlier end-to-end audiovisual and pose-invariant decoders) are counted as priors.
- M06, word-lipreading-temporal-backend. Inclusion rule: the LRW / LRW-1000 subset classified by the temporal back end named (recurrent, temporal convolution, multi-scale TCN, dense connections in a temporal back end, Transformer), by 3D DenseNet front ends and by squeeze-and-excitation. Counts: 7345 unique studies slot-filled for M06, 156 by term search. Prior 21: recurrent 21, temporal convolution 14 (upper bound; the term also matches spatiotemporal front ends), Transformer 4 (mention counts); multi-scale TCN used 1 (same group); dense temporal back end 0; 3D DenseNet front end 2 ([[3]](#ref-3) and Multi-grained ST); squeeze-and-excitation 0. Whole population prior 207: dense temporal back end 0, squeeze-and-excitation 0. [Concurrent] 12: dense temporal back end 0; squeeze-and-excitation 1, in a front end. Dense temporal back-end term over all 7388 unique studies (all years): 28 unique hits, the target and 27 studies citing or reusing it. Outside lip reading, prior dense blocks over time: [[4]](#ref-4). Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[9]](#ref-9), [[5]](#ref-5), [[8]](#ref-8). Known-item recall 1.0.
- M12, lrw-word-accuracy. Inclusion rule: the same subset classified by run count or dispersion and by best visual-only LRW top-1, labelled by word-boundary input, outside data or distillation and ensemble. Counts: 6960 unique studies slot-filled for M12, 155 by term search. Prior 21: run statistics 0 (1 hit, a normalisation statistic); word-boundary indicator input 2 of 9 boundary hits. [Concurrent] 12: run statistics 0 (2 hits); indicator input 1. Read in full: [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7), [[10]](#ref-10), [[8]](#ref-8). Known-item recall 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ma, P., Wang, Y., Shen, J., Petridis, S., Pantic, M. “Lip-reading with Densely Connected Temporal Convolutional Networks.” *Proc. IEEE/CVF WACV 2021*, 2021, 2856-2865. doi:[10.1109/WACV48630.2021.00290](https://doi.org/10.1109/WACV48630.2021.00290). arXiv:[2009.14233](https://arxiv.org/abs/2009.14233). Target. [wiki: cvf-ma21-dctcn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-ma21-dctcn/article.md) [wiki: arxiv-2009.14233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.14233/article.md)
2. <a id="ref-2"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *Proc. IEEE ICASSP 2020*, 2020, 6319-6323. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). Same group; MS-TCN, 85.3% LRW and 41.4% LRW-1000; the baseline the target improves on. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
3. <a id="ref-3"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *2019 14th IEEE International Conference on Automatic Face & Gesture Recognition (FG 2019)*, 2019, 1-8. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). D3D front end, a 3D DenseNet; cited by the target as [52]. [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
4. <a id="ref-4"></a>Angrick, M., Herff, C., Mugler, E., Tate, M. C., Slutzky, M. W., Krusienski, D. J., et al. “Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks.” *Journal of Neural Engineering*, 2019, 16(3), 036019. doi:[10.1088/1741-2552/ab0c59](https://doi.org/10.1088/1741-2552/ab0c59). Dense blocks over electrodes and time for ECoG-to-speech. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks) [wiki: doi-10.1088-1741-2552-ab0c59](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ab0c59/article.md) [wiki: pmc-6822609-3dcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6822609-3dcnn/article.md) [wiki: doi-10.1101-478644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-478644/article.md)
5. <a id="ref-5"></a>Panagos, I. I., Sfikas, G., Nikou, C. “Lightweight Operations for Visual Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2502.04834](https://arxiv.org/abs/2502.04834). FLOPs and parameter counts of LRW systems; Ghost-module DC-TCN and MS-TCN under one recipe. [later] [wiki: arxiv-2502.04834](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.04834/article.md)
6. <a id="ref-6"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs.” *Computer Vision and Image Understanding*, 2018, 176-177, 22-32. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Word-boundary indicator input; 11.92% error on LRW (15.67% without boundaries). [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)
7. <a id="ref-7"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *Proc. IEEE ICASSP 2021*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). Same group; self-distillation: LRW 87.9% single, 88.5% ensemble; public LRW-1000 retrained MS-TCN 43.2%, 45.3% single, 46.6% ensemble. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-practical-lipreading-with-distilled-and-efficient-models) [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)
8. <a id="ref-8"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). 93.2% / 95.0% LRW without / with word boundaries, three seeds; audio-token targets. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
9. <a id="ref-9"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-reading.” *Proc. IEEE ICASSP 2022*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Same group; replacing DC-TCN with MS-TCN costs 2.1 points under a recipe with word boundaries. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
10. <a id="ref-10"></a>Feng, D., Yang, S., Shan, S., Chen, X. “Learn an Effective Lip Reading Model without Pains.” *arXiv preprint*, 2020. arXiv:[2011.07557](https://arxiv.org/abs/2011.07557). Training-trick study; 85.0% / 88.4% LRW and 48.0% / 55.7% LRW-1000 without / with word boundaries. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learn-an-effective-lip-reading-model-without-pains) [wiki: arxiv-2011.07557](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.07557/article.md)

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
- [`components/M06/word-lipreading-temporal-backend.csv`](../../components/M06/word-lipreading-temporal-backend.csv): M06 topic "word-lipreading-temporal-backend", every candidate paper with its decision (7345 slot-filled, 156 pattern match, usual design in 115, 6 read in full)
- [`components/M12/lrw-word-accuracy.csv`](../../components/M12/lrw-word-accuracy.csv): M12 topic "lrw-word-accuracy", every candidate paper with its decision (6960 slot-filled, 155 pattern match, usual design in 90, 2 read in full)


## More reviews in Lip & face video

- [An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech](../an-attention-self-supervised-contrastive-learning-based-three-stage-model-for-hand-shape-feature-rep/) (2021). No shared measure: 20.37% French phoneme error vs 29.12% before, both on undocumented random splits; contrastive hand-encoder pretraining helps single frames, barely whole sentences.
- [Analysis of Visual Features for Continuous Lipreading in Spanish](../analysis-of-visual-features-for-continuous-lipreading-in-spanish/) (2021). No shared measure: 23.7% WER on Spanish TV video, but with a language model built from the 120 test sentences; open decoding exceeded 90%. The feature ranking is within the error bars.
- [Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments](../audio-visual-information-fusion-using-cross-modal-teacher-student-learning-for-voice-activity-detect/) (2021). No shared benchmark: 95.73% frame accuracy on a private car test set, 0.99 points over its own audio-only detector. Bilinear fusion and teacher-student training each add under a point.
- [Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party](../audio-visual-multi-talker-speech-recognition-in-a-cocktail-party/) (2021). With a same-conference rival, first to transcribe two overlapping talkers from every face in one encoder: 9.10% WER, half its audio-only baseline. No matched earlier result or face-order control.
- [Audio-Visual Speech Recognition is Worth 32x32x8 Voxels](../audio-visual-speech-recognition-is-worth-32x32x8-voxels/) (2021). Tubelet-transformer lip-reading front end with no prior match (decoding, Appendix), but standard: 5.3x baseline parameters, no spread; video-only gain on two test sets, AV gain absent.
- [Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries](../lip-reading-with-hierarchical-pyramidal-convolution-and-self-attention/) (2021). New LRW best over prior work in 2020 (86.83% vs 85.3%), already behind concurrent systems; the multi-scale front end carries the gain, while the attention pooling repeats earlier frame weighting.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

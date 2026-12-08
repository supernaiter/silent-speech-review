# Lip-reading with Densely Connected Temporal Convolutional Networks

Pingchuan Ma, Yujiang Wang, Jie Shen, Stavros Petridis, Maja Pantic. WACV 2021. [doi:10.1109/WACV48630.2021.00290](https://doi.org/10.1109/WACV48630.2021.00290) · [arXiv:2009.14233](https://arxiv.org/abs/2009.14233)

## Verdict

The paper [[1]](#ref-1) changes the temporal back end (M06), replacing the same group's multi-scale TCN [[2]](#ref-2) with dense temporal convolutions plus squeeze-and-excitation; evaluation (M12) is incidental. M06 is standard: dense temporal convolution is new to lip reading (0 of 207 prior lip-reading decoders, Appendix), but the authors themselves trace it to a dense TCN for sign language translation (§2.3), and the 3.1-point LRW gain is measured against a copied MS-TCN value, with no spread and a model that a later count puts at 44% more parameters [[3]](#ref-3) (inference). The state-of-the-art claim holds at the time only without word boundaries (88.36% against 85.3%); a boundary-fed prior had 88.08% [[4]](#ref-4) (inference). Later matched re-tests keep a 2.1-point [[5]](#ref-5) and a 1.2-point [[3]](#ref-3) lead over MS-TCN (inference), but none matches parameter count. The best architecture-search value equals the Table 3 test result, so the headline number was also the selection number (inference). Today [[6]](#ref-6) is 4.8 points higher without boundaries (inference).

## Against the field, component by component

### M06 Processing: dense temporal convolution back end

**Usual approach:** a recurrent back end is named in 21 of 21 prior LRW / LRW-1000 decoders (mention count); only the same group's multi-scale TCN [[2]](#ref-2) used a multi-branch temporal convolution, and none used dense temporal convolution or squeeze-and-excitation (term search, every hit classified; Appendix).

**State of the art:** [[6]](#ref-6) [later] (2024): 93.2% on LRW without boundaries, Transformer, three seeds, audio-token targets from the pre-trained vq-wav2vec; not a back-end test. Its Table 1 lists a DC-TCN model (MTLAM) at 91.7%.

The authors' "first" claim (§2.3, §5) holds inside lip reading: 0 of 7388 unique studies before the target use dense temporal convolution; all 28 term-search hits are the target or works citing it (Appendix). The design is not: the paper cites a dense TCN for sign language translation and dense dilated convolutions for segmentation as its sources (§2.3). The paper compares DC-TCN at 88.36% with MS-TCN at 85.3% copied from [[2]](#ref-2) (Table 3), under a different optimiser (AdamW against Adam, §4.2; [[2]](#ref-2) §5.1). A later count gives 52.54 M parameters for ResNet + DC-TCN against 36.4 M for ResNet-18 + MS-TCN at almost the same FLOPs (10.64 against 10.31 G) [[3]](#ref-3) (Table II), so capacity is a confound. Later re-tests support the direction: swapping DC-TCN for MS-TCN in the same group's recipe with word boundaries costs 2.1 points [[5]](#ref-5) (§4), and Ghost-module back ends under one recipe give 89.1% for DC-TCN against 87.87% for MS-TCN, again with more parameters (37.81 against 25.06 M) [[3]](#ref-3) (Table II). Squeeze-and-excitation adds 0.23 to 0.41 points (Table 2), which §4.3 calls "validated" from single values (inference). Verdict: standard; new to lip reading and shown on two datasets, but transferred from other fields (§2.3) and not compared at matched parameter count in the paper or in the two re-tests.

### M12 Evaluation: like-for-like LRW and LRW-1000 comparison

**Usual approach:** one top-1 value per system, no run count or dispersion, in 21 of 21 prior LRW / LRW-1000 decoders (term search, every hit classified; Appendix).

**State of the art:** [[6]](#ref-6) [later] (2024): 93.2% without and 95.0% with boundaries on LRW, 58.2% on CAS-VSR-W1K (LRW-1000), three seeds; 4.8 and 14.6 points above the paper's 88.36% and 43.65% (inference).

Without boundaries the paper beats the best prior, 85.3% [[2]](#ref-2), by 3.06 points, a 21% relative error cut (inference). Table 3 fairly lists [[4]](#ref-4) at its no-boundary 84.3%, but with boundary indicators that work reports 11.92% error (Table 6), so "new record" holds only without boundaries (inference). On LRW-1000 the 2.25-point lead over 41.4% (inference) was overtaken within two months by [concurrent] [[7]](#ref-7), 48.0% without boundaries (Table 5). [Concurrent] same-group self-distillation reached 87.9% single and 88.5% ensembled on LRW [[8]](#ref-8). Verdict: standard; single values, as in 21 of 21 prior LRW decoders (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW and LRW-1000 broadcast word clips | As in the benchmarks | – | standard |
| M02 Training-only supervision | Word labels only | Word labels | – | standard |
| M03 Training and adaptation | From scratch; AdamW, cosine schedule, variable-length augmentation | As in [[2]](#ref-2) | – | standard |
| M04 Use-time action | Overt speech video, visual only | As in LRW | – | standard |
| M05 Sensors | Grey-scale mouth crop, 96x96 (LRW), 122x122 (LRW-1000) | As in [[2]](#ref-2) | – | standard |
| M06 Processing and decoding | Dense temporal convolution with squeeze-and-excitation | Recurrent, 21/21 prior LRW (mention count) | [[6]](#ref-6) (2024): 93.2%, not a back-end test | standard |
| M07 Lexicon and LM | No lexicon, LM or word-boundary input | As in [[2]](#ref-2) | – | standard |
| M08 Output | One of 500 or 1000 words | As in the benchmarks | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Benchmark labels and splits | As in the benchmarks | – | standard |
| M12 Evaluation | Top-1, no spread; search split not named | Single value, 21/21 prior LRW | [[6]](#ref-6) (2024): 93.2% LRW, no boundaries, 3 seeds | standard |
| M13 Device and cost | Training time only | – | – | not reported |

## Where the claims outrun the evidence

- Selection on the reported number: Tables 1 and 2 do not name their split, checkpoints are chosen on validation (§4.2), and the Table 2 best (88.36%) equals the Table 3 test value, so the architecture appears tuned on the reported test figure (inference).
- "Superior temporal robustness" (§4.4): with five frames dropped (Table 5) the PD model falls 15.1 points against 13.8 for MS-TCN and its lead shrinks from 3.1 to 1.8 points (inference). The authors themselves attribute the tolerance of both TCN models mainly to variable-length augmentation (§4.4).
- Difficulty categories (§4.4, Fig. 6) come from MS-TCN's own accuracy, so any stronger model gains most where MS-TCN was weakest; "significant" rests on no test (inference).
- PD over FD is 0.35 points on LRW and 0.54 on LRW-1000 (Table 3, Table 4), with no spread reported (inference).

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

- Shared population for all topics: lip-reading, VSR and AVSR decoders named in title or component records; surveys, datasets, perception, neuroimaging, enhancement or separation without recognition, synthesis, talking heads, forgery, synchronisation and keyword spotting removed; versions merged by real title; both versions of the target excluded. Dated by first public month against 2020-09 (arXiv:2009.14233v1; WACV 2021 proceedings 2021-01): prior before 2020-03, [concurrent] 2020-03 to 2021-03, [later] after 2021-03. 610 unique studies: prior 207, [concurrent] 25, [later] 370, date unresolved 8. LRW / LRW-1000 subset: 100 unique (prior 21, [concurrent] 12, [later] 67). Counts are term-search mention counts unless a design count is stated; every prior and [concurrent] hit was classified, 0 unclassified. Same-group priors ([[2]](#ref-2) and the group's earlier end-to-end audiovisual and pose-invariant decoders) are counted as priors.
- M06, word-lipreading-temporal-backend (published table reused). Inclusion rule: the LRW / LRW-1000 subset classified by the temporal back end named (recurrent, temporal convolution, multi-scale TCN, dense temporal convolution, Transformer) and by squeeze-and-excitation. Counts: 7345 unique studies slot-filled for M06, 156 by term search. Prior 21: recurrent 21, temporal convolution 14 (upper bound; the term also matches spatiotemporal front ends), Transformer 4 (mention counts); multi-scale TCN used 1 (same group); dense temporal convolution 0; squeeze-and-excitation 0. Whole population prior 207: dense temporal convolution 0, squeeze-and-excitation 0. [Concurrent] 12: dense temporal convolution 0; squeeze-and-excitation 1, in a front end. Dense temporal convolution over the whole collection (7388 unique): 28 unique hits, the target and 27 studies that cite or reuse it; recall sample of six [later] hits recorded in the audit. Read in full: [[2]](#ref-2), [[5]](#ref-5), [[3]](#ref-3), [[6]](#ref-6). Known-item recall 1.0.
- M12, lrw-word-accuracy (published table reused). Inclusion rule: the same subset classified by run count or dispersion and by best visual-only LRW top-1, labelled by word-boundary input, outside data or distillation and ensemble. Counts: 6960 unique studies slot-filled for M12, 155 by term search. Prior 21: run statistics 0 (1 hit, a normalisation statistic); word-boundary indicator input 2 of 9 boundary hits. [Concurrent] 12: run statistics 0 (2 hits); indicator input 1. Read in full: [[2]](#ref-2), [[4]](#ref-4), [[8]](#ref-8), [[7]](#ref-7), [[6]](#ref-6). Known-item recall 0.75.

## References

Numbered by first citation. BibTeX in the same order and keys: [lip-reading-with-densely-connected-temporal-convolutional-networks.bib](lip-reading-with-densely-connected-temporal-convolutional-networks.bib).

1. <a id="ref-1"></a>Ma, P., Wang, Y., Shen, J., Petridis, S., Pantic, M. “Lip-reading with Densely Connected Temporal Convolutional Networks.” *Proc. IEEE/CVF WACV 2021*, 2021, 2856-2865. doi:[10.1109/WACV48630.2021.00290](https://doi.org/10.1109/WACV48630.2021.00290). arXiv:[2009.14233](https://arxiv.org/abs/2009.14233). Target. [wiki: cvf-ma21-dctcn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-ma21-dctcn/article.md) [wiki: arxiv-2009.14233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.14233/article.md)
2. <a id="ref-2"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *Proc. IEEE ICASSP 2020*, 2020, 6319-6323. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). Same group; MS-TCN, 85.3% LRW and 41.4% LRW-1000; the baseline the target improves on. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
3. <a id="ref-3"></a>Panagos, I. I., Sfikas, G., Nikou, C. “Lightweight Operations for Visual Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2502.04834](https://arxiv.org/abs/2502.04834). FLOPs and parameter counts of LRW systems; Ghost-module DC-TCN and MS-TCN under one recipe. [later] [wiki: arxiv-2502.04834](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.04834/article.md)
4. <a id="ref-4"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs.” *Computer Vision and Image Understanding 176-177*, 2018, 22-32. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Word-boundary indicator input; 11.92% error on LRW (15.67% without boundaries). [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)
5. <a id="ref-5"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-reading.” *Proc. IEEE ICASSP 2022*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Same group; replacing DC-TCN with MS-TCN costs 2.1 points under a recipe with word boundaries. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
6. <a id="ref-6"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). 93.2% / 95.0% LRW without / with word boundaries, three seeds; audio-token targets. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
7. <a id="ref-7"></a>Feng, D., Yang, S., Shan, S., Chen, X. “Learn an Effective Lip Reading Model without Pains.” *arXiv preprint*, 2020. arXiv:[2011.07557](https://arxiv.org/abs/2011.07557). Training-trick study; 85.0% / 88.4% LRW and 48.0% / 55.7% LRW-1000 without / with word boundaries. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learn-an-effective-lip-reading-model-without-pains) [wiki: arxiv-2011.07557](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.07557/article.md)
8. <a id="ref-8"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *Proc. IEEE ICASSP 2021*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). Same group; self-distillation, 87.9% single and 88.5% ensemble on LRW. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-practical-lipreading-with-distilled-and-efficient-models) [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)

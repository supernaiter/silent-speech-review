# Training Strategies for Improved Lip-reading

Pingchuan Ma, Yujiang Wang, Stavros Petridis, Jie Shen, Maja Pantic. ICASSP 2022. [doi:10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706) · [arXiv:2209.01383](https://arxiv.org/abs/2209.01383)

## Verdict

The paper [[1]](#ref-1) changes the training recipe (M03), adding time masking of video frames to the same group's recipe; back end (M06), boundary input (M07) and evaluation (M12) are incidental. M03 is standard: time masking was absent from 251 prior lip-reading decoders (Appendix), but its 2.4-point gain is one leave-one-out row on one dataset with word boundaries on, while the first author's [concurrent] [[2]](#ref-2) tested it over ten runs. The state-of-the-art claim holds like-for-like at the time: 90.4% single without boundaries against 88.36% [[3]](#ref-3), 92.8% with boundaries against 88.64% [[4]](#ref-4) (inference). The abstract's 4.6 points set an unlabelled ensemble (93.4%) against a single model listed at 88.8%, whose source reports 11.92% error, 88.08% accuracy [[5]](#ref-5) (inference). No spread is reported, yet a 0.3-point back-end gap is ranked. Today [[6]](#ref-6) is 2.8 points higher without boundaries and 2.2 with them (inference).

## Against the field, component by component

### M03 Training: time masking in the combined recipe

**Usual approach:** 38 of 42 prior LRW / LRW-1000 decoders trained without mixup and 42 of 42 without time masking of video (term search, every hit classified; Appendix); self-distillation and ensembles came from the same group [[7]](#ref-7).

**State of the art:** [[6]](#ref-6) [later] (2024): 93.2% LRW top-1 without boundaries, single model, three seeds, LRW video with audio-token targets from the pre-trained vq-wav2vec; 2.8 points above the paper's 90.4% (Table 3; inference).

None of the 251 prior lip-reading decoders masks video frames in time; the 5 hits are audio masking, saliency maps or other senses (Appendix). The repeated test is [concurrent]: in [[2]](#ref-2) removing time masking raises LRS2 WER from 29.5 ± 0.4 to 32.6 ± 0.5 over ten runs (Table 5). Here it moves 92.1% to 89.7% (Table 1), error 7.9% to 10.3%, 30% relative (inference), with Nmax tuned on validation (§3). Mixup costs 1.1 points (§4) against a 0.3-point gain at the weaker baseline of [[8]](#ref-8) (Table 4; inference). The claims that combining strategies "has not been explored" (Abstract) and that [[8]](#ref-8) is "the only similar study" (§1) miss [[4]](#ref-4) (prior), whose combination (87.88%) fell below each addition alone (88.64% with distillation, Table 2). Verdict: standard; new to lip reading, shown once.

### M06 Processing: back ends under one recipe

**Usual approach:** a recurrent back end is named in 40 of 42 prior LRW decoders, temporal convolution in 30 (mention counts; Appendix); matched comparisons came before [[9]](#ref-9), [[3]](#ref-3).

**State of the art:** [[6]](#ref-6) [later] (2024): a Transformer at 93.2% without boundaries, 2.8 points above the paper's DC-TCN (inference).

In the full recipe MS-TCN scores 90.0% and BGRU 89.7% (Table 1). With variable-length training alone the TCN led by 2.9 points, 85.30% against 82.40% [[9]](#ref-9) (Table 2; inference). The recipe shrinks that gap tenfold, yet §1 states an ordering. DC-TCN leads MS-TCN by 2.1 points (§4), near the 3.1 points of [[3]](#ref-3). Verdict: standard.

### M07 Auxiliary input: word boundaries at test

**Usual approach:** 38 of 42 prior LRW decoders use no boundary input; 4 feed indicators, among them [[5]](#ref-5), [[8]](#ref-8), [[4]](#ref-4) (term search, every hit classified; Appendix). The paper follows the first two (§2).

**State of the art:** [[6]](#ref-6) [later] (2024): 95.0% with, 93.2% without boundaries, a 1.8-point gain (inference) against 1.7 here (§4).

LRW supplies the boundaries with each clip [[5]](#ref-5); the paper does not name its test-time source (§2). The gain shrinks as recipes improve: 3.75 points in [[5]](#ref-5) (Table 6), 2.8 in [[8]](#ref-8) (Table 3), 1.7 here (inference). Every other Table 1 row keeps the indicator (caption). Verdict: standard.

### M12 Evaluation: like-for-like LRW comparison

**Usual approach:** one top-1 value per system, no run count, in 42 of 42 prior LRW decoders (term search, every hit classified; Appendix).

**State of the art:** [[6]](#ref-6) [later] (2024): 95.0% and 93.2%, three seeds; the paper's single models (92.8%, 90.4%) trail by 2.2 and 2.8 points (inference).

Without boundaries the 91.6% ensemble beats the 88.5% ensemble of [[7]](#ref-7), which Table 3 lists among single models (inference). The [concurrent] [[2]](#ref-2), cited here for pre-training, reports ten-run means and standard deviations; this paper reports none. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW broadcast video | As in LRW | – | standard |
| M02 Training-only supervision | Labels; self-distilled targets | As in [[7]](#ref-7) | – | standard |
| M03 Training and adaptation | Adds time masking to crop, flip, mixup | No mixup 38/42, no time masking 42/42 prior LRW | [[6]](#ref-6) (2024): 93.2% LRW, no boundaries | standard |
| M04 Use-time action | Overt speech, video only | As in LRW | – | standard |
| M05 Sensors | 88x88 mouth crop | As in [[9]](#ref-9) | – | standard |
| M06 Processing and decoding | DC-TCN; MS-TCN, BGRU compared | Recurrent, named in 40/42 prior LRW | [[6]](#ref-6) (2024): 93.2% LRW | standard |
| M07 Lexicon and LM | Word-boundary indicator | No boundary input, 38/42 prior LRW | [[6]](#ref-6) (2024): 95.0% with boundaries | standard |
| M08 Output | One of 500 words | As in LRW | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | LRW labels and splits | As in LRW | – | standard |
| M12 Evaluation | Top-1, no spread | Single value, 42/42 prior LRW | [[6]](#ref-6) (2024): 95.0% / 93.2%, 3 seeds | standard |
| M13 Device and cost | No size or ensemble cost | Not compared | – | standard |

## Where the claims outrun the evidence

- Abstract: 93.4% is an ensemble of all students and the teacher (§1, Table 2); the 4.6 points subtract a single model listed at 88.8% (Table 3), 11.92% error in [[5]](#ref-5) (Table 6).
- "Significantly outperforms" (§1, §4): no test or spread; MS-TCN over BGRU rests on 0.3 points.
- Error analysis (§4, Fig. 2): words are grouped by an earlier baseline's accuracy, so any stronger model gains most where it was weakest (inference); no control backs "difficult words" (§1).
- Self-distillation adds 0.6 to 0.7 points (§4); the authors themselves note it is smaller than in [[7]](#ref-7) (2.6 points).
- No augmentation is ablated without boundaries (Table 1 caption).

## What the field needs next

- M03: leave-one-out ablation without boundaries, several seeds, LRW and LRW-1000.
- M07: boundary-free accuracy as the headline, or detected boundaries at test.
- M12: single models and ensembles in separate rows, with ensemble cost.
- M06: back ends compared with run spread.

## Questions for the authors

1. Are the test-time boundaries the LRW annotations?
2. How many runs and seeds stand behind Tables 1-3?
3. How was the reported checkpoint selected?
4. How is variable-length augmentation combined with boundary indicators?
5. Do LRS2, LRS3 or AVSpeech speakers overlap the LRW test set?
6. Why is [[5]](#ref-5) listed at 88.8%?

## Appendix: literature search

- Shared population for all topics: lip-reading, VSR and AVSR decoders named in title or slot records; surveys, datasets, perception, neuroimaging, enhancement or separation without recognition, synthesis, talking heads, forgery, synchronisation and keyword spotting removed; versions merged by real title; target excluded. Dated by first public month against 2022-04 (ICASSP 2022 proceedings online 2022-04-27): prior before 2021-10, [concurrent] 2021-10 to 2022-10, [later] after 2022-10. 610 unique studies: prior 251, [concurrent] 25, [later] 308, date unresolved 26. LRW / LRW-1000 subset: 100 unique (prior 42, [concurrent] 8, [later] 48, date unresolved 2). Counts are term-search mention counts unless a design count is stated; every prior hit was classified, 0 unclassified. Same-group priors [[7]](#ref-7), [[3]](#ref-3), [[9]](#ref-9) are counted as priors.
- M03, word-lipreading-temporal-augmentation (published table reused). Inclusion rule: the LRW / LRW-1000 subset classified by time masking of video frames, mixup, self-distillation, ensembles of generations, word-boundary indicator input and multi-trick combination studies; audio-only masking, saliency masking and reference-list mentions are not designs. Records: 1526 unique studies slot-filled for M03, 156 by term search (published). Prior 42: time masking of video 0 (2 hits), mixup 4 (all used, 2 same group), self-distillation 1 (same group), ensemble 1 (same group), indicator input 4 of 16 boundary hits (other use 3, not used or mention 9). Whole population prior 251: time masking of video 0 (5 hits). Combination studies prior: [[8]](#ref-8), [[4]](#ref-4). Read in full: [[7]](#ref-7), [[8]](#ref-8), [[4]](#ref-4), [[2]](#ref-2), [[6]](#ref-6). Known-item recall 1.0 (published).
- M06, word-lipreading-temporal-backend (published table reused). Inclusion rule: the same subset classified by the temporal back end named and by matched-recipe comparisons. Records: 7345 unique studies slot-filled for M06, 156 by term search (published). Prior 42: recurrent 40, temporal convolution 30, Transformer 12 (mention counts), DC-TCN 1 (same group). Read in full: [[9]](#ref-9), [[3]](#ref-3), [[6]](#ref-6). Known-item recall 1.0 (published).
- M12, lrw-word-accuracy (published table reused). Inclusion rule: the same subset classified by run count or dispersion and by best visual-only LRW top-1, labelled by word-boundary use, outside data and ensemble. Records: 6960 unique studies slot-filled for M12, 155 by term search (published). Prior 42: run statistics 0 (4 hits, all normalisation or length statistics). [Concurrent] 8: run statistics 1 [[2]](#ref-2). Read in full: [[5]](#ref-5), [[8]](#ref-8), [[7]](#ref-7), [[4]](#ref-4), [[6]](#ref-6). Known-item recall 0.75 (published).
- M07 has no audit of its own; its counts are the word-boundary classification of the M03 topic.

## References

Numbered by first citation. BibTeX in the same order and keys: [training-strategies-for-improved-lip-reading.bib](training-strategies-for-improved-lip-reading.bib).

1. <a id="ref-1"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-reading.” *Proc. IEEE ICASSP 2022*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Target. [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
2. <a id="ref-2"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence 4*, 2022, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Same group; time masking for sentence-level VSR with ten-run ablations; cited by the target for pre-training. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md)
3. <a id="ref-3"></a>Ma, P., Wang, Y., Shen, J., Petridis, S., Pantic, M. “Lip-reading with Densely Connected Temporal Convolutional Networks.” *Proc. IEEE/CVF WACV 2021*, 2021, 2856-2865. doi:[10.1109/WACV48630.2021.00290](https://doi.org/10.1109/WACV48630.2021.00290). arXiv:[2009.14233](https://arxiv.org/abs/2009.14233). Same group; DC-TCN, 88.36% LRW. [wiki: arxiv-2009.14233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.14233/article.md) [wiki: cvf-ma21-dctcn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-ma21-dctcn/article.md)
4. <a id="ref-4"></a>Elashmawy, S., Ramsis, M., Eraqi, H. M., Eldeshnawy, F., Mabrouk, H., Abugabal, O., et al. “Spatio-Temporal Attention Mechanism and Knowledge Distillation for Lip Reading.” *arXiv preprint*, 2021. arXiv:[2108.03543](https://arxiv.org/abs/2108.03543). Combines additions on the Feng et al. pipeline with word boundaries; 88.64% LRW. [wiki: arxiv-2108.03543](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2108.03543/article.md)
5. <a id="ref-5"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs.” *Computer Vision and Image Understanding 176-177*, 2018, 22-32. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Word-boundary indicator input; 11.92% error on LRW. [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)
6. <a id="ref-6"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). 93.2% / 95.0% LRW without / with word boundaries, three seeds. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
7. <a id="ref-7"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *Proc. IEEE ICASSP 2021*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). Same group; self-distillation, 87.9% single and 88.5% ensemble on LRW. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-practical-lipreading-with-distilled-and-efficient-models) [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)
8. <a id="ref-8"></a>Feng, D., Yang, S., Shan, S., Chen, X. “Learn an Effective Lip Reading Model without Pains.” *arXiv preprint*, 2020. arXiv:[2011.07557](https://arxiv.org/abs/2011.07557). Training-trick study; 88.4% LRW with word boundaries. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learn-an-effective-lip-reading-model-without-pains) [wiki: arxiv-2011.07557](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.07557/article.md)
9. <a id="ref-9"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *Proc. IEEE ICASSP 2020*, 2020, 6319-6323. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). Same group; MS-TCN and matched BGRU rows. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)

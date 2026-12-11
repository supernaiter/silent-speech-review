# Training Strategies for Improved Lip-reading

Pingchuan Ma, Yujiang Wang, Stavros Petridis, Jie Shen, Maja Pantic. ICASSP 2022. [doi:10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706) · [arXiv:2209.01383](https://arxiv.org/abs/2209.01383)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW broadcast video | As in LRW |  | ● Standard (LRW lineage.) |
| M02 Teacher signal | Labels; self-distilled targets | As in [@ma2021practical] |  | ● Standard (Self-distillation unchanged from the same group; adds 0.6 to 0.7 points against 2.6 in the earlier paper.) |
| M03 Train / calibrate | Adds time masking to crop, flip, mixup | No mixup 38/42, no time masking 42/42 prior LRW |  | ● Standard (No prior lip-reading decoder masks consecutive frames; earlier designs delete, duplicate or remove frames; the concurrent same-group paper proposed time masking two months earlier; one row here, LRW only, with word boundaries, no spread.) |
| M04 Use-time act | Overt speech, video only | As in LRW |  | ● Standard (LRW lineage.) |
| M05 Sensing | 88x88 mouth crop | As in [@martinez2020tcn] |  | ● Standard (Unchanged.) |
| M06 Decoding | DC-TCN; MS-TCN, BGRU compared | Recurrent, 40/42 prior LRW (mention count) |  | ● Standard (DC-TCN from the same group; MS-TCN over BGRU by 0.3 points, no spread.) |
| M07 Runtime aids | Word-boundary indicator | No boundary input, 38/42 prior LRW |  | ● Standard (Indicator follows earlier LRW work; test-time source not stated; gain near 1.7 to 1.8 points as in later work.) |
| M08 Output | One of 500 words | As in LRW |  | ● Standard (LRW lineage.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline benchmark.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRW labels and splits | As in LRW |  | ● Standard (LRW lineage.) |
| M12 Evaluation | Top-1, no spread | Single value, 42/42 prior LRW |  | ● Standard (Claim holds like-for-like at the time; headline mixes ensemble and single model.) |
| M13 Hardware & limits | No size or ensemble cost | Not stated |  | ✕ Not reported (Ensemble of all students and the teacher; size and inference cost not reported (Table 2).) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the training recipe (M03), adding time masking of video frames to the same group's recipe; back end (M06), boundary input (M07) and evaluation (M12) are incidental. M03 is standard: no prior lip-reading decoder masked consecutive frames (Appendix), but [concurrent] [[2]](#ref-2) proposed it two months earlier with ten-run ablations, and here its 2.4-point gain is one row on one dataset with word boundaries on. The state-of-the-art claim holds like-for-like at the time: 90.4% single without boundaries against 88.36% [[3]](#ref-3), 92.8% with boundaries against an audio-distilled 88.64% [[4]](#ref-4)<!--calc-->. The abstract's 4.6 points set an ensemble, unlabelled in the Abstract, against a single model listed at 88.8%; against its source's 88.08% the single-model gain is 4.7<!--calc-->. No spread is reported, yet a 0.3-point back-end gap is ranked. Today [[5]](#ref-5) is 2.8 and 2.9 points above the paper's single models without self-distillation<!--calc-->.

## Against the field, component by component

### M03 Training: time masking in the combined recipe

**Usual approach:** 38 of 42 prior LRW / LRW-1000 decoders trained without mixup and 42 of 42 without time masking of video (term search, every hit classified; Appendix); self-distillation and ensembles came from the same group [[6]](#ref-6).

**State of the art:** [[5]](#ref-5) [later] (2024): 93.2% without and 95.0% with boundaries, three-seed mean, pre-trained vq-wav2vec audio-token targets; 2.8 and 2.9 points above the paper's 90.4% and 92.1% without self-distillation, 2.1 above its pre-trained 91.1% and 92.9% (Table 3)<!--calc-->.

None of the 251 prior lip-reading decoders masks consecutive video frames (Appendix); the nearest earlier temporal designs delete or duplicate frames [[7]](#ref-7) or remove random frames [[8]](#ref-8). [[2]](#ref-2) proposes time masking for sentence-level VSR; removing it raises LRS2 WER from 29.5 ± 0.4 to 32.6 ± 0.5 over ten runs (Table 5). Here it moves 92.1% to 89.7% (Table 1), error 7.9% to 10.3%, 30% relative<!--calc-->, with Nmax tuned on validation (§3). Mixup costs 1.1 points (§4), against 0.3 in [[9]](#ref-9) (Table 4)<!--calc-->. The claims that combining strategies "has not been explored" (Abstract) and that [[9]](#ref-9) is "the only similar study" (§1) do not cite [[4]](#ref-4) (prior), which had combined three additions on that pipeline and found the combination (87.88%) below each alone (Table 2). Verdict: standard; new on LRW, shown once here.

### M06 Processing: back ends under one recipe

**Usual approach:** a recurrent back end is mentioned in 40 of 42 prior LRW decoders (mention count; Appendix); matched comparisons came before [[10]](#ref-10), [[3]](#ref-3).

**State of the art:** [[5]](#ref-5) [later] (2024): 93.2% with a Transformer and audio-token targets, not a back-end comparison; its Table 1 lists a DC-TCN model at 91.7%.

In the full recipe MS-TCN scores 90.0% and BGRU 89.7% (Table 1). With variable-length training alone the TCN led by 2.9 points, 85.30% against 82.40% [[10]](#ref-10) (Table 2)<!--calc-->. The recipe shrinks that gap tenfold<!--calc-->, yet §1 states an ordering. DC-TCN leads MS-TCN by 2.1 points (§4), near the 3.1 points of [[3]](#ref-3). Verdict: standard.

### M07 Auxiliary input: word boundaries at test

**Usual approach:** 38 of 42 prior LRW decoders use no boundary input; 4 feed indicators, among them [[11]](#ref-11), [[9]](#ref-9), [[4]](#ref-4) (term search, every hit classified; Appendix). The paper follows the first two (§2).

**State of the art:** [[5]](#ref-5) [later] (2024): 95.0% with, 93.2% without boundaries, a 1.8-point gain<!--calc--> against 1.7 here (§4).

LRW supplies the boundaries with each clip [[11]](#ref-11); the paper does not name its test-time source (§2). The gain was 3.75 points in [[11]](#ref-11) (Table 6) and 3.4 at the full recipe of [[9]](#ref-9) (Table 5); since then it holds near 1.7 to 1.8, here and in [[5]](#ref-5)<!--calc-->. Verdict: standard.

### M12 Evaluation: like-for-like LRW comparison

**Usual approach:** one top-1 value per system, no run count, in 42 of 42 prior LRW decoders (term search, every hit classified; Appendix).

**State of the art:** [[5]](#ref-5) [later] (2024): 95.0% and 93.2%, three seeds, outside pre-trained targets; gaps as in M03.

Without boundaries the 91.6% ensemble beats the 88.5% ensemble of [[6]](#ref-6), which Table 3 does not mark as an ensemble<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW broadcast video | As in LRW | – | standard |
| M02 Training-only supervision | Labels; self-distilled targets | As in [[6]](#ref-6) | – | standard |
| M03 Training and adaptation | Adds time masking to crop, flip, mixup | No mixup 38/42, no time masking 42/42 prior LRW | [[5]](#ref-5) (2024): 93.2% LRW, no boundaries | standard |
| M04 Use-time action | Overt speech, video only | As in LRW | – | standard |
| M05 Sensors | 88x88 mouth crop | As in [[10]](#ref-10) | – | standard |
| M06 Processing and decoding | DC-TCN; MS-TCN, BGRU compared | Recurrent, 40/42 prior LRW (mention count) | [[5]](#ref-5) (2024): 93.2%, not a back-end test | standard |
| M07 Lexicon and LM | Word-boundary indicator | No boundary input, 38/42 prior LRW | [[5]](#ref-5) (2024): 95.0% with boundaries | standard |
| M08 Output | One of 500 words | As in LRW | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | LRW labels and splits | As in LRW | – | standard |
| M12 Evaluation | Top-1, no spread | Single value, 42/42 prior LRW | [[5]](#ref-5) (2024): 95.0% / 93.2%, 3 seeds | standard |
| M13 Device and cost | No size or ensemble cost | Not stated | – | not reported |

## Where the claims outrun the evidence

- Abstract: 93.4% is an ensemble, as §1 and Table 3 state; the 4.6 points subtract 88.8% (Table 3), which [[11]](#ref-11) reports as 11.92% error. Single-model gains are 4.7 over 88.08% and 4.4 over [[9]](#ref-9)<!--calc-->.
- "Significantly outperforms" (§1, §4): no test or spread; MS-TCN over BGRU rests on 0.3 points.
- Error analysis (§4, Fig. 2): words are grouped by an earlier baseline's accuracy, so any stronger model gains most where it was weakest<!--calc-->; no control backs "difficult words" (§1).
- Self-distillation adds 0.6 to 0.7 points (§4); the authors themselves note it is smaller than in [[6]](#ref-6) (2.6 points).
- No augmentation is ablated without boundaries (Table 1 caption).

## What the field needs next

- M03: leave-one-out ablation without boundaries, several seeds, LRW and LRW-1000.
- M07: boundary-free accuracy as the headline, or detected boundaries at test.
- M12: single models and ensembles in separate rows, with ensemble cost.

## Questions for the authors

1. Are the test-time boundaries the LRW annotations?
2. How many runs and seeds stand behind Tables 1-3?
3. How was the reported checkpoint selected?
4. How is variable-length augmentation combined with boundary indicators?
5. Do LRS2, LRS3 or AVSpeech speakers overlap the LRW test set?
6. Why is [[11]](#ref-11) listed at 88.8%?

## Appendix: literature search

- Shared population for all topics: lip-reading, VSR and AVSR decoders named in title or component records; surveys, datasets, perception, neuroimaging, enhancement or separation without recognition, synthesis, talking heads, forgery, synchronisation and keyword spotting removed; versions merged by real title; target excluded. Dated by first public month against 2022-04 (ICASSP 2022 proceedings online 2022-04-27): prior before 2021-10, [concurrent] 2021-10 to 2022-10, [later] after 2022-10. 610 unique studies: prior 251, [concurrent] 25, [later] 308, date unresolved 26. LRW / LRW-1000 subset: 100 unique (prior 42, [concurrent] 8, [later] 48, date unresolved 2). Counts are term-search mention counts unless a design count is stated; every prior hit was classified, 0 unclassified. Same-group priors [[6]](#ref-6), [[3]](#ref-3), [[10]](#ref-10) are counted as priors.
- M03, word-lipreading-temporal-augmentation (published table reused). Inclusion rule: the LRW / LRW-1000 subset classified by time masking of video frames, mixup, self-distillation, ensembles of generations, word-boundary indicator input and multi-trick combination studies; audio-only masking, saliency masking and reference-list mentions are not designs. Counts: 1526 unique studies slot-filled for M03, 156 by term search. Prior 42: time masking of video 0 (2 hits), mixup 4 (all used, 2 same group), self-distillation 1 (same group), ensemble 1 (same group), indicator input 4 of 16 boundary hits (other use 3, not used or mention 9). Whole population prior 251: consecutive-frame masking of video 0 (5 hits); the term search does not cover frame deletion, duplication or removal, which [[7]](#ref-7) and [[8]](#ref-8) use. Combination studies prior: [[9]](#ref-9), [[4]](#ref-4). Read in full: [[6]](#ref-6), [[9]](#ref-9), [[4]](#ref-4), [[2]](#ref-2), [[5]](#ref-5). Known-item recall 1.0.
- M06, word-lipreading-temporal-backend (published table reused). Inclusion rule: the same subset classified by the temporal back end named and by matched-recipe comparisons. Counts: 7345 unique studies slot-filled for M06, 156 by term search. Prior 42: recurrent 40, temporal convolution 30 (upper bound; the term also matches spatiotemporal convolution front ends), Transformer 12 (mention counts), DC-TCN 1 (same group). Read in full: [[10]](#ref-10), [[3]](#ref-3), [[5]](#ref-5). Known-item recall 1.0.
- M12, lrw-word-accuracy (published table reused). Inclusion rule: the same subset classified by run count or dispersion and by best visual-only LRW top-1, labelled by word-boundary use, outside data and ensemble. Counts: 6960 unique studies slot-filled for M12, 155 by term search. Prior 42: run statistics 0 (4 hits, all normalisation or length statistics). [Concurrent] 8: run statistics 1 [[2]](#ref-2). Read in full: [[11]](#ref-11), [[9]](#ref-9), [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5). Known-item recall 0.75.
- M07 has no audit of its own; its counts are the word-boundary classification of the M03 topic.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-reading.” *Proc. IEEE ICASSP 2022*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Target. [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
2. <a id="ref-2"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence 4*, 2022, 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Same group; time masking for sentence-level VSR with ten-run ablations; cited by the target for pre-training. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md)
3. <a id="ref-3"></a>Ma, P., Wang, Y., Shen, J., Petridis, S., Pantic, M. “Lip-reading with Densely Connected Temporal Convolutional Networks.” *Proc. IEEE/CVF WACV 2021*, 2021, 2856-2865. doi:[10.1109/WACV48630.2021.00290](https://doi.org/10.1109/WACV48630.2021.00290). arXiv:[2009.14233](https://arxiv.org/abs/2009.14233). Same group; DC-TCN, 88.36% LRW. [wiki: arxiv-2009.14233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.14233/article.md) [wiki: cvf-ma21-dctcn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-ma21-dctcn/article.md)
4. <a id="ref-4"></a>Elashmawy, S., Ramsis, M., Eraqi, H. M., Eldeshnawy, F., Mabrouk, H., Abugabal, O., et al. “Spatio-Temporal Attention Mechanism and Knowledge Distillation for Lip Reading.” *arXiv preprint*, 2021. arXiv:[2108.03543](https://arxiv.org/abs/2108.03543). Combines three additions, including audio-based knowledge distillation, on the Feng et al. pipeline with word boundaries; 88.64% LRW. [wiki: arxiv-2108.03543](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2108.03543/article.md)
5. <a id="ref-5"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). 93.2% / 95.0% LRW without / with word boundaries, three seeds. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
6. <a id="ref-6"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *Proc. IEEE ICASSP 2021*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). Same group; self-distillation, 87.9% single and 88.5% ensemble on LRW. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-practical-lipreading-with-distilled-and-efficient-models) [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)
7. <a id="ref-7"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Frame deletion and duplication as temporal augmentation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
8. <a id="ref-8"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence 44*, 2022, 8717-8727. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Random frame removal as augmentation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md)
9. <a id="ref-9"></a>Feng, D., Yang, S., Shan, S., Chen, X. “Learn an Effective Lip Reading Model without Pains.” *arXiv preprint*, 2020. arXiv:[2011.07557](https://arxiv.org/abs/2011.07557). Training-trick study; 88.4% LRW with word boundaries. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learn-an-effective-lip-reading-model-without-pains) [wiki: arxiv-2011.07557](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.07557/article.md)
10. <a id="ref-10"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *Proc. IEEE ICASSP 2020*, 2020, 6319-6323. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). Same group; MS-TCN and matched BGRU rows. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
11. <a id="ref-11"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs.” *Computer Vision and Image Understanding 176-177*, 2018, 22-32. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Word-boundary indicator input; 11.92% error on LRW. [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)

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
- [`components/M06/word-lipreading-temporal-backend.csv`](../../components/M06/word-lipreading-temporal-backend.csv): M06 topic "word-lipreading-temporal-backend", every candidate paper with its decision (7345 slot-filled, 156 pattern match, usual design in 115, 6 read in full)
- [`components/M12/lrw-word-accuracy.csv`](../../components/M12/lrw-word-accuracy.csv): M12 topic "lrw-word-accuracy", every candidate paper with its decision (6960 slot-filled, 155 pattern match, usual design in 90, 2 read in full)


## More reviews in Lip & face video

- [Decoding lip language using triboelectric sensors with deep learning](../decoding-lip-language-using-triboelectric-sensors-with-deep-learning/) (2022). Triboelectric mouth sensors and a prototype head are standard; a shuffled split with one described participant and no spread reported is behind.
- [Development and evaluation of a deep learning algorithm for German word recognition from lip movements](../development-and-evaluation-of-a-deep-learning-algorithm-for-german-word-recognition-from-lip-movements/) (2022). No shared benchmark: 87% on seen and 63% on unseen speakers for 18 German words on its own unreleased YouTube set. Seven earlier German lip readers existed, and the seen-speaker split is by clip.
- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory and multi-head, multi-depth addressing are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis](../fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis/) (2022). Parallel decoder, learned-feature GAN generator and transformer front end are standard; 9.14x mel speedup is real, but evaluation drops the STOI/ESTOI its Lip2Wav baseline reported.
- [Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction](../learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction/) (2022). Set the LRS3 lip-reading record in 2022 (26.9% WER; 32.5% with 30 h of labels against 33.6% from 31,000 h) through audio-visual masked pre-training; later methods reach 21.5% at the same budget.
- [Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition](../leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition/) (2022). Unimodal self-supervised front ends were new to AVSR but stay standard: one test set, no spread. The AVSR gain is the audio pipeline's; the visual side lacks an ImageNet control.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

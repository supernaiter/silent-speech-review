# Margin-Regularized Structured Semantic Alignment for Brain-Language Correspondence

Wang J, Hu H, Zhang S. arXiv preprint, 2026. [arXiv:2608.16975](https://arxiv.org/abs/2608.16975) · [doi:10.48550/arXiv.2608.16975](https://doi.org/10.48550/arXiv.2608.16975)

## Verdict

The paper [[1]](#ref-1) raises top-10 retrieval among the 250 most frequent words on Armeni listening MEG from 48.0%, its own run of the D-SigLIP loss [[2]](#ref-2), to 48.9% with no spread reported (Table 1); the best figure on these data today is 47.19% participant-averaged balanced top-10 from a [concurrent] decoder [[3]](#ref-3), a scorer the paper does not say it shares. The one changed component, the training loss, is standard: a margin term on a contrastive brain-to-text alignment was used for perceived speech from intracranial EEG in 2025 [[4]](#ref-4), although none of the 8 earlier contrastive decoders from scalp EEG or MEG adds one (Appendix). The SchoffelenRead gain, 8.2% to 10.3% top-10, starts from a baseline far below the 24.67% that a [concurrent] benchmark gives the published D-SigLIP pipeline on the same reading data [[3]](#ref-3), and the row labelled D-SigLIP is not the loss its source defines. The abstract's state-of-the-art claim for both vocabularies is not supported by Table 1: CLIP keeps the better top-1 on SchoffelenRead, the Armeni lead is inside the participant-level error of comparable systems, and the encoder, split and runs are not described.

## Against the field, component by component

### M02 Training objective: margin term on a sigmoid contrastive loss

**Usual approach:** Of 8 earlier decoders of perceived language from scalp EEG or MEG trained by contrastive alignment to pretrained representations, 5 use a softmax loss (CLIP or InfoNCE) [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), 2 a sigmoid loss with repeated words discarded [[2]](#ref-2), [[10]](#ref-10) and 1 does not give the form [[11]](#ref-11) (Appendix). The paper keeps the sigmoid loss, makes text items above a cosine threshold extra positives and adds a softplus margin against negatives ranked above the positive cluster (Sec. 2.2-2.3).

**State of the art:** On the same datasets with 250 candidates, a [concurrent] 2026 decoder reaches 47.19% (Armeni) and 30.19% (SchoffelenRead) participant-averaged balanced top-10 [[3]](#ref-3), against the paper's 48.9% and 10.3% on a scorer not stated as balanced (Table 1).

The margin has a precedent across signals: Neuro2Semantic trained its alignment with "a weighted combination of a contrastive loss objective and a triplet margin loss objective" on intracranial recordings of perceived speech [[4]](#ref-4). Within scalp EEG and MEG, neither a margin nor threshold-defined positives appears in the 8 earlier contrastive decoders (Appendix). The paper credits the threshold positives to its baseline, saying D-SigLIP "introduces multi-positive targets by identifying semantically similar text embeddings" (Sec. 1); the source instead discards repeated words from the loss and rejects positives for all matching pairs because of class imbalance [[2]](#ref-2). The D-SigLIP row of Table 1 is thus a variant with an unstated duplicate rule.

On Armeni, top-10 rises 0.9 points and top-1 0.1 points<!--calc-->; the authors call the method "slightly but consistently" better there (Sec. 3.2). On SchoffelenRead, CLIP and D-SigLIP tie at 8.2% top-10 and CLIP keeps the higher top-1 (4.4% against 2.3%, Table 1). On the same reading data the [concurrent] benchmark scores the published D-SigLIP pipeline at 24.67% and EEGNet at 10.78% balanced top-10 [[3]](#ref-3). Balancing gives rare words the weight of frequent ones, which lowers top-k, so the scorer does not explain a baseline at a third of that value<!--calc-->. Neither δ nor λ is given (Sec. 2.2-3.1).

Verdict: standard. The margin has a cross-signal precedent, and neither gain is separated from run-to-run variation or measured against the baseline at its published strength.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening or reading | Same | – | standard |
| M02 Training-only supervision | T5 targets, sigmoid loss plus margin | Softmax contrastive (of 8) (5) | 47.19% balanced top-10, Armeni, 2026 [[3]](#ref-3) | standard |
| M03 Training and adaptation | Adam, batch 128 | Same | – | standard |
| M04 Use-time action | Perception only | Perception | – | standard |
| M05 Sensors | MEG, two datasets | EEG or MEG | – | standard |
| M06 Processing and decoding | Encoder not described | Convolutional encoders | – | not reported |
| M07 Lexicon and LM | 250 words or full vocabulary | Closed sets | – | standard |
| M08 Output | Ranked words | Ranked candidates | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Dataset transcripts | Transcripts | – | standard |
| M12 Evaluation | Top-1, top-10, median rank | Balanced top-10 | – | not reported |
| M13 Device and cost | Laboratory MEG | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- State of the art (Abstract; Sec. 3.2): on SchoffelenRead CLIP has the higher top-1 under both vocabularies (4.4% against 2.3%; 3.2% against 1.2%, Table 1), which the authors concede by restricting their claim to top-10 and median rank (Sec. 3.2). The Armeni top-10 lead of 0.9 points is below the participant standard errors of 0.93 to 0.97 points that the [concurrent] benchmark reports for comparable systems on Armeni [[3]](#ref-3)<!--calc-->. Table 1 gives one value per cell, with no seeds or test.
- Sentence-level decoding (Sec. 3.3, Fig. 2): the examples are per-word retrievals from 3-s epochs locked to known word onsets (Sec. 3.1), so word order and length come from stimulus timing, not from the decoder. The claim that the model "is not merely memorizing the training data" rests on examples, with no test on words absent from training (Sec. 3.3).
- Representational similarity (Sec. 3.4): the brain embeddings are trained to match the T5 embeddings, so correlated similarity matrices are what the loss optimizes; a permutation null over pairings tests above-chance alignment, which retrieval shows anyway (Table 1). Correlation values are not given in the text, and SchoffelenRead is tested on 15 words (Fig. 4(b)).

## What the field needs next

- M02: train the published D-SigLIP, the threshold variant and the margin on one encoder with at least three seeds, reporting δ, λ and the spread.
- M12: score participant-averaged balanced top-10 among 250 words, the protocol of [[2]](#ref-2) and [[3]](#ref-3), so the numbers line up with the published pipeline at 38.07% (Armeni) and 24.67% (SchoffelenRead).
- M06: test the margin on the published convolutional and transformer encoder, and add a shuffled-signal control.

## Questions for the authors

- What is the brain encoder, and is it the same for all four rows of Table 1?
- Which duplicate rule does the D-SigLIP row use, and what are δ and λ?
- How were the data split; are sentences, sessions or participants disjoint?
- Is top-k balanced across words or computed over word occurrences?
- How many runs stand behind each cell, and is the similarity analysis computed on test segments?

## Appendix: literature search

- M02 noninvasive-perceived-word-training-target. Inclusion rule: the topic population (perception decoders of words, speech segments or sentences from scalp EEG or MEG), restricted for the design count to decoders whose encoder is trained by contrastive alignment to pretrained speech or text representations; a classifier with an auxiliary contrastive term counts when the task is perception; production tasks (imagined, mimed, spoken, read aloud), image viewing, acoustic reconstruction, spellers, reviews and other signals excluded; versions merged. Prior = first public before 2026-02; [concurrent] 2026-02 to 2027-02. Topic counts: slot-filled 31, keyword matches 503 unique studies. Every one of the 693 candidate entries decided: include 8, [concurrent] 16, exclude 646, merged 21, target 2. Objectives among the 8 prior (read at the loss passage): softmax 5, sigmoid with repeated words discarded 2, form not stated 1; duplicate or same-item handling 3; positives from a similarity threshold 0; margin or ranking term 0. Margin check across all signals: 32 entries pair margin, triplet, hinge, ranking or listwise loss terms with EEG or MEG in the main text; the one earlier brain-to-text alignment with a margin term is [[4]](#ref-4) (intracranial EEG, listening). Cited by the target but not in the collection and not counted: Feng et al. 2023 and Wang et al. 2024 (contrastive EEG-to-text on ZuCo reading). Read at the deciding passage: [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[10]](#ref-10), [[11]](#ref-11), [[9]](#ref-9), [[4]](#ref-4), [[3]](#ref-3). Known-item recall 1.0 (2 of 2 decoders cited by the target that are in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [margin-regularized-structured-semantic-alignment-for-brain-language-correspondence.bib](margin-regularized-structured-semantic-alignment-for-brain-language-correspondence.bib).

1. <a id="ref-1"></a>Wang, J., Hu, H., Zhang, S. “Margin-Regularized Structured Semantic Alignment for Brain-Language Correspondence.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2608.16975](https://doi.org/10.48550/arXiv.2608.16975). arXiv:[2608.16975](https://arxiv.org/abs/2608.16975). Target. arXiv v1 2026-08-17. [wiki: arxiv-2608.16975](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.16975/article.md) [wiki: arxiv-2608.16975-mdsiglip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.16975-mdsiglip/article.md)
2. <a id="ref-2"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior; source of the D-SigLIP loss. arXiv v1 2024-12-11. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md)
3. <a id="ref-3"></a>Li, Y., Chen, S., Siok, W. T., Wang, N. “HDND: Hierarchical Dynamic Neural Decoding for Multilingual Word/Character Retrieval from Non-Invasive Brain Recordings.” *arXiv preprint*, 2026. arXiv:[2609.24095](https://arxiv.org/abs/2609.24095). Concurrent; matched benchmark on the same datasets. [concurrent] [wiki: arxiv-2609.24095](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.24095/article.md) [wiki: arxiv-2609.24095-hdnd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.24095-hdnd/article.md)
4. <a id="ref-4"></a>Shams, S., Antonello, R., Mischler, G., Bickel, S., Mehta, A., Mesgarani, N. “Neuro2Semantic: A Transfer Learning Framework for Semantic Reconstruction of Continuous Language from Human Intracranial EEG.” *Interspeech 2025*, 2025. doi:[10.21437/Interspeech.2025-1010](https://doi.org/10.21437/Interspeech.2025-1010). Prior; contrastive plus triplet margin alignment, intracranial EEG. [wiki: isca-shams25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shams25_interspeech/article.md) [wiki: isca-shams25-neuro2sem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shams25-neuro2sem/article.md)
5. <a id="ref-5"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
6. <a id="ref-6"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 2190-2194. doi:[10.1109/ICASSP48485.2024.10448281](https://doi.org/10.1109/ICASSP48485.2024.10448281). arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Prior. [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
7. <a id="ref-7"></a>Sato, M., Tomeoka, K., Horiguchi, I., Arulkumaran, K., Kanai, R., Sasai, S. “Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data.” *arXiv preprint*, 2024. arXiv:[2407.07595](https://arxiv.org/abs/2407.07595). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data) [wiki: arxiv-2407.07595](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.07595/article.md)
8. <a id="ref-8"></a>McGuire, N., Moshfeghi, Y. “Towards Brain Passage Retrieval -- An Investigation of EEG Query Representations.” *SIGIR 2025*, 2025. arXiv:[2412.06695](https://arxiv.org/abs/2412.06695). Prior (arXiv 2024-12-09). [wiki: arxiv-2412.06695](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.06695/article.md)
9. <a id="ref-9"></a>Auster, Q., Shapovalenko, K., Ma, C., Sun, D. “A Penny for Your Thoughts: Decoding Speech from Inexpensive Brain Signals.” *arXiv preprint*, 2025. arXiv:[2511.04691](https://arxiv.org/abs/2511.04691). Prior. [wiki: arxiv-2511.04691](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.04691/article.md)
10. <a id="ref-10"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
11. <a id="ref-11"></a>Lu, J. T., Chiang, J., Chen, C., Tung, A. N., Hu, H. W., Cheng, Y. C. “EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG.” *arXiv preprint*, 2025. arXiv:[2506.00854](https://arxiv.org/abs/2506.00854). Prior. [wiki: arxiv-2506.00854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.00854/article.md)

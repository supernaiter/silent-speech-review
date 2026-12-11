# Assembling the Mind's Mosaic: Towards EEG Semantic Intent Decoding

Jiahe Li, Junru Chen, Fanqi Shen, Jialan Yang, Jada Li, Zhizhang Yuan, Baowen Cheng, Meng Li, Yang Yang. ICLR 2026 (poster), 2026. [arXiv:2601.20447](https://arxiv.org/abs/2601.20447) · [OpenReview](https://openreview.net/forum?id=8OgJ2uhiu8)

## Verdict

No earlier study reports the embedding measures of this paper [[1]](#ref-1); against the one external decoder it re-runs, the [concurrent] Neuro2Semantic [[2]](#ref-2), it leads on sentence similarity on ZuCo sentiment reading (0.6982 against 0.5211, Table 3) but trails on BLEU-1 on the two other ZuCo tasks (0.0556 against 0.0721; 0.0543 against 0.0901, Table 9), and no later study reports these measures. The changed component, decoding each sentence as an unordered set of matched word embeddings for a language model to assemble, is ahead by design: none of 17 earlier open-text brain decoders does this (Appendix). Its benefit is not sized, because every baseline and ablation in Tables 3 and 5 scores below a brain-free output of the most frequent corpus words (Chisco unit accuracy 0.1215, Table 8). The advantage over Neuro2Semantic claimed in Sec. 3.4 holds only in the embedding space the model is trained to match, and clinical unit accuracy drops from 0.6596 to 0.2082 when that space changes (Table 10).

## Against the field, component by component

### M06 Processing and decoding: set-matched word units before the language model

**Usual approach:** 11 of 17 earlier open-text brain decoders generate tokens directly with a sequence-to-sequence or prompted language model [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5); 3 score language-model candidates against brain responses [[6]](#ref-6); 2 pass decoded words to a language model [[7]](#ref-7), [[8]](#ref-8) (Appendix). The paper fills up to 10 slots (Table 13) with unordered word embeddings matched by bipartite assignment (Sec. 2.1) and lets GPT-4o-mini write the sentence (Sec. 3.1).

**State of the art:** no other study reports these measures (Appendix); the [concurrent] Neuro2Semantic (2025) [[2]](#ref-2), built for intracranial recordings of heard speech, scores 0.5211 against 0.6982 when re-run on ZuCo EEG (Table 3).

The closest priors differ: Brain2Word anchors GPT-2 with the top 5 words of a closed 180-word classifier [[7]](#ref-7), and [[8]](#ref-8) scores continuations against one time-locked embedding per word; no earlier brain decoder uses set matching (Appendix). Adding 30k distractor words lowers Chisco unit accuracy only from 0.5617 to 0.4573 (Table 4). The set stage's contribution is not sized: removing it gives 0.0260 on Chisco and a multi-label classifier 0.0044 (Table 5), both below 0.1215 for the 10 most frequent corpus words with no EEG (Table 8). What stands, thanks to the authors' own brain-free baselines (App. C.5), is that the full model clears that floor, 0.5617 against 0.1215. Verdict: ahead, on design.

### M12 Evaluation: measures in the model's own embedding space

**Usual approach:** earlier open-text decoders report text overlap with a brain-free null [[8]](#ref-8), [[6]](#ref-6) or a noise-input test [[5]](#ref-5), [[9]](#ref-9), recommended for EEG-to-text since 2024 [[10]](#ref-10).

**State of the art:** in 2024 [[10]](#ref-10) found that "many EEG-to-text models perform similarly or even better on noise"; no study on these datasets scores a decoder in an embedding space held out from its training.

All scores are cosines in the Doubao space (Sec. 3.1) that the model is trained to match (Sec. 2); Neuro2Semantic was trained toward another embedding model (App. C.3). BLEU and WER appear only "for reference" (App. D.4); there the re-run Neuro2Semantic leads on ZuCo NR and TSR, and Seq-Decode has the lowest WER on NR (0.8646 against 1.0594, Table 9). Unit accuracy matches all 10 slots to the reference words before a 0.8 threshold set on Doubao examples (Algorithm 2; App. D.2), so scoring against random reference words still yields 0.2557 on ZuCo SR (Table 8). This limits the claim that the model "consistently outperforms the baseline" (Sec. 3.4) to the authors' own measures. Verdict: not reported, because the number of random splits and whether test sentences repeat training sentences are not stated (App. A).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Reading, listening and imagined recall (public EEG); clinical sentence task | Reading or listening to sentences and stories | – | standard |
| M02 Training-only supervision | Word units embedded from LLM-written definitions; sentence embedding | Word tokens or pretrained text embeddings as targets | – | standard |
| M03 Training and adaptation | One model per subject and paradigm; random 8:2 trial split | Per-subject or pooled training | – | standard |
| M04 Use-time action | Perception tasks; Chisco recall imagery; clinical task described two ways | Reading or listening | – | standard |
| M05 Sensors | Scalp EEG 105-128 channels; SEEG 132 channels, one participant | Scalp EEG, MEG or fMRI | – | standard |
| M06 Processing and decoding | Up to 10 unordered word embeddings by bipartite matching, open retrieval | Token sequence generated directly, of 17 (11) | SRS 0.6982 vs 0.5211 for a [concurrent] re-run decoder [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | GPT-4o-mini composes a sentence from retrieved units and attributes | Language model generation from brain features | – | standard |
| M08 Output | Sentence plus the retrieved word set | Generated sentence | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | ZuCo, Chisco, ChineseEEG-2; private SEEG, unreleased | Public reading and listening corpora | – | standard |
| M12 Evaluation | Own embedding measures; oracle unit matching | Text overlap or brain-free null; noise-input test | – | not reported |
| M13 Device and cost | Offline | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- **Clinical task.** Sec. 3.1 describes one participant imagining 515 sentences; App. B describes a keypress concept judgment with five categories of 200 sentences each, yet App. H sets chance at 27% because "the five topics are not evenly distributed" (Table 14).
- **Imagined speech.** Chisco reading and imagining phases are averaged as separate subjects (App. A, Table 6), with no imagined-only result.
- **Unseen words.** ZuCo SR reaches 0.7506 unit accuracy (Table 3) although two thirds of the ZuCo 1.0 test vocabulary never occurs in training (Table 6), which fits lenient matching better than word recovery.

## What the field needs next

- M12: noise-input retraining [[10]](#ref-10) and scoring with an embedding model the decoder never saw, beside BLEU and WER.
- M06: a set-versus-sequence ablation on one backbone whose comparators beat the frequent-words floor of Table 8.
- M04: imagined-only Chisco results and sentence-disjoint splits.

## Questions for the authors

- How many random 8:2 splits stand behind each mean, and do test sentences repeat training sentences in Chisco and the clinical data?
- Was the clinical participant imagining sentences or judging concepts, and how many trials were recorded?
- How does unit accuracy change when extra active slots count as errors?

## Appendix: literature search

M06 brain-semantic-text-decoding-intermediate-representation (also used for M12). Inclusion rule: decoders that turn brain signals (scalp EEG, MEG, fMRI, fNIRS, ECoG, sEEG or intracortical) recorded while people read, heard or imagined language into open, generated text that restates the meaning; speech-production, motor and handwriting decoders, closed-set classification or retrieval, image or video captioning, encoding and neuroscience studies, evaluation re-analyses, datasets, reviews and non-brain signals excluded; versions once; prior = first public before 2025-04, [concurrent] 2025-04 to 2026-04 (target first public 2025-10 on OpenReview).

- Counts: 7,345 slot-filled studies for the processing slot; 383 unique studies with keyword matches (532 records), every one screened: 16 prior studies included plus DeWave [[4]](#ref-4) (cited by the target, no record), with 3 further records merged as versions; 5 [concurrent] open-text decoders; 164 [concurrent] or [later] by date; 197 excluded by scope; the target.
- Designs among the 17 prior studies (confirmed, unique studies): token sequence generated directly 11; language-model candidates scored against brain responses 3; decoded word-level units guiding a language model 2; one sentence-level embedding 1. None predicts an unordered set of word units by matching.
- Search for set prediction, bipartite or Hungarian matching, DETR, keyword decoding and semantic units over 4,417 brain-recording papers with source text (main text): 55 papers with keyword matches; none prior with this design.
- Works the target cites: DeWave included; Neuro2Semantic [[2]](#ref-2) and EEG2TEXT-CN [concurrent]; Chisco and ChineseEEG-2 (datasets), Du-IN and tonal speech decoding (speech production) excluded.
- Read at the matching passage: [[7]](#ref-7), [[8]](#ref-8), [[6]](#ref-6), [[2]](#ref-2) [concurrent], [[10]](#ref-10), [[5]](#ref-5), [[9]](#ref-9); [[3]](#ref-3) (Sec. 3).
- Known-item recall: 1.0 (5 of 5).

## References

Numbered by first citation. BibTeX in the same order and keys: [assembling-the-mind-s-mosaic-towards-eeg-semantic-intent-decoding.bib](assembling-the-mind-s-mosaic-towards-eeg-semantic-intent-decoding.bib).

1. <a id="ref-1"></a>Li, J., Chen, J., Shen, F., Yang, J., Li, J., Yuan, Z., et al. “Assembling the Mind's Mosaic: Towards EEG Semantic Intent Decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. doi:[10.48550/arXiv.2601.20447](https://doi.org/10.48550/arXiv.2601.20447). arXiv:[2601.20447](https://arxiv.org/abs/2601.20447). Target. Anonymous OpenReview submission public 8 Oct 2025; arXiv v1 28 Jan 2026; ICLR 2026 poster. [wiki: arxiv-2601.20447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.20447/article.md)
2. <a id="ref-2"></a>Shams, S., Antonello, R., Mischler, G., Bickel, S., Mehta, A., Mesgarani, N. “Neuro2Semantic: A Transfer Learning Framework for Semantic Reconstruction of Continuous Language from Human Intracranial EEG.” *Proc. Interspeech 2025*, 2025, 2920–2924. doi:[10.21437/Interspeech.2025-1010](https://doi.org/10.21437/Interspeech.2025-1010). arXiv:[2506.00381](https://arxiv.org/abs/2506.00381). Concurrent. arXiv v1 31 May 2025. [concurrent] [wiki: isca-shams25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shams25_interspeech/article.md) [wiki: isca-shams25-neuro2sem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shams25-neuro2sem/article.md)
3. <a id="ref-3"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *arXiv (AAAI 2022)*, 2021. arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
4. <a id="ref-4"></a>Duan, Y., Zhou, J., Wang, Z., Wang, Y., Lin, C. “DeWave: Discrete Encoding of EEG Waves for EEG to Text Translation.” *Advances in Neural Information Processing Systems 36*, 2023, 9907–9918. arXiv:[2309.14030](https://arxiv.org/abs/2309.14030). Prior. Cited by the target.
5. <a id="ref-5"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). Prior. [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
6. <a id="ref-6"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26, 858–866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior. bioRxiv preprint 29 Sep 2022. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md)
7. <a id="ref-7"></a>Affolter, N., Egressy, B., Pascual, D., Wattenhofer, R. “Brain2Word: Decoding Brain Activity for Language Generation.” *arXiv*, 2020. arXiv:[2009.04765](https://arxiv.org/abs/2009.04765). Prior. [wiki: arxiv-2009.04765](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.04765/article.md)
8. <a id="ref-8"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *arXiv*, 2023. arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Prior. [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
9. <a id="ref-9"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). Prior. [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
10. <a id="ref-10"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior. arXiv v1 10 May 2024 titled "Are EEG-to-Text Models Working?". [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)

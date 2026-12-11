# Assembling the Mind's Mosaic: Towards EEG Semantic Intent Decoding

Jiahe Li, Junru Chen, Fanqi Shen, Jialan Yang, Jada Li, Zhizhang Yuan, Baowen Cheng, Meng Li, Yang Yang. ICLR 2026 (poster), 2026. [arXiv:2601.20447](https://arxiv.org/abs/2601.20447) · [OpenReview](https://openreview.net/forum?id=8OgJ2uhiu8)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Reading, listening and imagined recall (public EEG); clinical sentence task | Reading or listening to sentences and stories |  | ● Standard (Public corpora plus one clinical participant.) |
| M02 Teacher signal | Word units embedded from LLM-written definitions; sentence embedding | Word tokens or pretrained text embeddings as targets |  | ● Standard (Definition embeddings beat word embeddings (Table 10).) |
| M03 Train / calibrate | One model per subject and paradigm; random 8:2 trial split | Per-subject or pooled training |  | ● Standard (Read and imagine phases treated as separate subjects.) |
| M04 Use-time act | Perception tasks; Chisco recall imagery; clinical task described three ways | Reading or listening |  | ● Standard (Imagined trials not reported separately.) |
| M05 Sensing | Scalp EEG 105-128 channels; SEEG 132 channels, one participant | Scalp EEG, MEG or fMRI |  | ● Standard (Unchanged from the datasets.) |
| M06 Decoding | Up to 10 unordered word embeddings by bipartite matching, open retrieval | Token sequence generated directly, of 17 | 11 of 8,995 | ▲ Ahead (No earlier open-text brain decoder predicts a matched set of word units; adds about 0.07 sentence similarity on Chisco.) |
| M07 Runtime aids | GPT-4o-mini composes a sentence from retrieved units and attributes | Language model generation from brain features |  | ● Standard (Decoded words guided a language model in 2020 [@affolter2020brain2word].) |
| M08 Output | Sentence plus the retrieved word set | Generated sentence |  | ● Standard (The unit set is shown, not tested for interpretability.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline.) |
| M11 Eval reference | ZuCo, Chisco, ChineseEEG-2; private SEEG, unreleased | Public reading and listening corpora |  | ● Standard (Clinical data unreleased.) |
| M12 Evaluation | Embedding similarity primary; brain-free nulls; no noise-input retraining | Text overlap or brain-free null; noise-input test |  | ● Standard (WER near 1; set-free baselines lower on WER.) |
| M13 Hardware & limits | Offline | Laboratory |  | – Not applicable (Offline study.) |

</details>

## Verdict

On the nearest shared measure, BLEU-1 on ZuCo reading without teacher forcing, the paper [[1]](#ref-1) reports 5.4% to 7.5% per task (Table 9)<!--calc-->, below the 13.7% of an earlier BART decoder and the 14.2% that decoder reaches when trained and tested on noise [[2]](#ref-2), though with per-subject random splits rather than pooled sentence-disjoint ones; no later study reports a matched result. Against the [concurrent] Neuro2Semantic [[3]](#ref-3) re-run by the authors, it leads on sentence similarity, BERTScore and WER on all three ZuCo tasks and trails on BLEU-1 on two of them (Tables 3 and 9). The changed component, decoding each sentence as an unordered set of matched word embeddings for a language model to assemble, is ahead by design: none of 17 earlier open-text brain decoders does this (Appendix), and the set stage adds sentence similarity above a brain-free floor (0.6206 against 0.5506 without it on Chisco, Tables 5 and 8). Word recovery is not shown: WER stays near or above 1 and the set-free baselines have lower WER than the full model on every ZuCo task (Table 9).

## Against the field, component by component

### M06 Processing and decoding: set-matched word units before the language model

**Usual approach:** 11 of 17 earlier open-text brain decoders generate tokens directly with a sequence-to-sequence or prompted language model [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6); 3 score language-model candidates against brain responses [[7]](#ref-7); 2 pass decoded words to a language model [[8]](#ref-8), [[9]](#ref-9) (Appendix). The paper fills up to 10 slots (Table 13) with unordered word embeddings matched by bipartite assignment (Sec. 2.1) and lets GPT-4o-mini write the sentence (Sec. 3.1).

**State of the art:** no other study reports this design (Appendix); the [concurrent] Neuro2Semantic (2025) [[3]](#ref-3), built for intracranial recordings and re-run here on ZuCo EEG, scores 0.5211 against 0.6982 sentence similarity on SR (Table 3).

Brain2Word anchors GPT-2 with the top 5 words of a closed 180-word classifier [[8]](#ref-8), and [[9]](#ref-9) scores continuations against one time-locked embedding per word; no earlier brain decoder uses set matching (Appendix). The authors' brain-free baselines (App. C.5) size the set stage at sentence level: without it Chisco similarity is 0.5506 against 0.6206, and the sequential Seq-Decode reaches 0.6171 against 0.6982 on ZuCo SR, both above the frequent-words floor (0.5465 and 0.5681, Table 8). At unit level the comparison is uninformative, because the set-free comparators (0.0260 and 0.0044 on Chisco, Table 5) fall below that floor (0.1215). Verdict: ahead, on design, with a sentence-level gain of about 0.07 on Chisco<!--calc-->.

### M12 Evaluation: embedding scores against word-level measures

**Usual approach:** earlier open-text decoders report text overlap with a brain-free null [[9]](#ref-9), [[7]](#ref-7) or a noise-input test [[6]](#ref-6), [[10]](#ref-10), recommended for EEG-to-text with sentence-disjoint splits since 2024 [[2]](#ref-2).

**State of the art:** in 2024 [[2]](#ref-2) found that "many EEG-to-text models perform similarly or even better on noise", at 13.7% BLEU-1 with EEG and 14.2% with noise on pooled ZuCo.

The paper uses brain-free nulls (Table 8) but no noise-input retraining, and its primary score is cosine similarity in the Doubao space it is trained to match (Sec. 3.1). The lead over Neuro2Semantic survives BERTScore (0.4423 against 0.3865 on NR) and WER, but the set-free baselines beat the full model on WER on all three ZuCo tasks and on Clinical and Chisco (0.8646 against 1.0594 on NR; 0.9344 against 0.9635 on Clinical; Table 9). Unit accuracy matches all 10 slots to the reference words before a 0.8 threshold tuned on Doubao (Algorithm 2; App. D.2), so random reference words still yield 0.2557 on ZuCo SR (Table 8); its fall from 0.6596 to 0.2082 in the Qwen3 space (Table 10) suggests the threshold does not transfer<!--calc-->. So the claim that constraining generation "significantly improves fidelity to the intended meaning" (Sec. 3.4) holds for meaning similarity, not word recovery. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Reading, listening and imagined recall (public EEG); clinical sentence task | Reading or listening to sentences and stories | – | standard |
| M02 Training-only supervision | Word units embedded from LLM-written definitions; sentence embedding | Word tokens or pretrained text embeddings as targets | – | standard |
| M03 Training and adaptation | One model per subject and paradigm; random 8:2 trial split | Per-subject or pooled training | – | standard |
| M04 Use-time action | Perception tasks; Chisco recall imagery; clinical task described three ways | Reading or listening | – | standard |
| M05 Sensors | Scalp EEG 105-128 channels; SEEG 132 channels, one participant | Scalp EEG, MEG or fMRI | – | standard |
| M06 Processing and decoding | Up to 10 unordered word embeddings by bipartite matching, open retrieval | Token sequence generated directly, of 17 (11) | – | ahead |
| M07 Lexicon and LM | GPT-4o-mini composes a sentence from retrieved units and attributes | Language model generation from brain features | – | standard |
| M08 Output | Sentence plus the retrieved word set | Generated sentence | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | ZuCo, Chisco, ChineseEEG-2; private SEEG, unreleased | Public reading and listening corpora | – | standard |
| M12 Evaluation | Embedding similarity primary; brain-free nulls; no noise-input retraining | Text overlap or brain-free null; noise-input test | BLEU-1 13.7% EEG vs 14.2% noise, pooled ZuCo, sentence-disjoint [[2]](#ref-2) | standard |
| M13 Device and cost | Offline | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- **Clinical task.** Sec. 3.1 calls it imagined speech of 515 sentences and, in the next sentence, a memory-judgment task; App. B describes a keypress concept judgment with five categories of 200 sentences each, yet App. H sets chance at 27% because "the five topics are not evenly distributed" (Table 14).
- **Imagined speech.** Chisco reading and imagining phases are averaged as separate subjects (App. A, Table 6), with no imagined-only result.

## What the field needs next

- M12: noise-input retraining with sentence-disjoint splits [[2]](#ref-2), scored with BLEU, WER and an embedding model the decoder never saw.
- M06: unit-level comparators that beat the frequent-words floor of Table 8.
- M04: imagined-only Chisco results.

## Questions for the authors

- How many random 8:2 splits stand behind each mean, and do test sentences repeat training sentences in Chisco and the clinical data?
- Was the clinical participant imagining sentences or judging concepts, and how many trials were recorded?
- How does unit accuracy change when extra active slots count as errors?

## Appendix: literature search

M06 brain-semantic-text-decoding-intermediate-representation (also used for M12). Inclusion rule: decoders that turn brain signals (scalp EEG, MEG, fMRI, fNIRS, ECoG, sEEG or intracortical) recorded while people read, heard or imagined language into open, generated text that restates the meaning; speech-production, motor and handwriting decoders, closed-set classification or retrieval, image or video captioning, encoding and neuroscience studies, evaluation re-analyses, datasets, reviews and non-brain signals excluded; versions once; prior = first public before 2025-04, [concurrent] 2025-04 to 2026-04 (target first public 2025-10 on OpenReview).

- Counts: 7,345 slot-filled studies for the processing slot; 383 unique studies with keyword matches (532 records), every one screened: 16 prior studies included plus DeWave [[5]](#ref-5) (cited by the target, no record), with 3 further records merged as versions; 5 [concurrent] open-text decoders; 164 [concurrent] or [later] by date; 197 excluded by scope; the target.
- Designs among the 17 prior studies (confirmed, unique studies): token sequence generated directly 11; language-model candidates scored against brain responses 3; decoded word-level units guiding a language model 2; one sentence-level embedding 1. None predicts an unordered set of word units by matching.
- Search for set prediction, bipartite or Hungarian matching, DETR, keyword decoding and semantic units over 4,417 brain-recording papers with source text (main text): 55 papers with keyword matches; none prior with this design.
- Works the target cites: DeWave included; Neuro2Semantic [[3]](#ref-3) and EEG2TEXT-CN [concurrent]; Chisco and ChineseEEG-2 (datasets), Du-IN and tonal speech decoding (speech production) excluded.
- Read at the matching passage: [[8]](#ref-8), [[9]](#ref-9), [[7]](#ref-7), [[3]](#ref-3) [concurrent], [[2]](#ref-2), [[6]](#ref-6), [[10]](#ref-10); [[4]](#ref-4) (Sec. 3).
- Known-item recall: 1.0 (5 of 5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Li, J., Chen, J., Shen, F., Yang, J., Li, J., Yuan, Z., et al. “Assembling the Mind's Mosaic: Towards EEG Semantic Intent Decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. doi:[10.48550/arXiv.2601.20447](https://doi.org/10.48550/arXiv.2601.20447). arXiv:[2601.20447](https://arxiv.org/abs/2601.20447). Target. Anonymous OpenReview submission public 8 Oct 2025; arXiv v1 28 Jan 2026; ICLR 2026 poster. [wiki: arxiv-2601.20447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.20447/article.md)
2. <a id="ref-2"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2025. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior. arXiv v1 10 May 2024 titled "Are EEG-to-Text Models Working?". [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
3. <a id="ref-3"></a>Shams, S., Antonello, R., Mischler, G., Bickel, S., Mehta, A., Mesgarani, N. “Neuro2Semantic: A Transfer Learning Framework for Semantic Reconstruction of Continuous Language from Human Intracranial EEG.” *Proc. Interspeech 2025*, 2025, 2920–2924. doi:[10.21437/Interspeech.2025-1010](https://doi.org/10.21437/Interspeech.2025-1010). arXiv:[2506.00381](https://arxiv.org/abs/2506.00381). Concurrent. arXiv v1 31 May 2025. [concurrent] [wiki: isca-shams25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shams25_interspeech/article.md) [wiki: isca-shams25-neuro2sem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shams25-neuro2sem/article.md)
4. <a id="ref-4"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior. arXiv v1 5 Dec 2021. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
5. <a id="ref-5"></a>Duan, Y., Zhou, J., Wang, Z., Wang, Y., Lin, C. “DeWave: Discrete Encoding of EEG Waves for EEG to Text Translation.” *Advances in Neural Information Processing Systems 36*, 2023, 9907–9918. arXiv:[2309.14030](https://arxiv.org/abs/2309.14030). Prior. Cited by the target; the arXiv version is titled "DeWave: Discrete EEG Waves Encoding for Brain Dynamics to Text Translation".
6. <a id="ref-6"></a>Yang, Y., Jo, H., Duan, Y., Zhang, Q., Zhou, J., Hu, X., et al. “MAD: Multi-Alignment MEG-to-Text Decoding.” *arXiv*, 2024. arXiv:[2406.01512](https://arxiv.org/abs/2406.01512). Prior. [wiki: arxiv-2406.01512](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.01512/article.md)
7. <a id="ref-7"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26, 858–866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior. bioRxiv preprint 29 Sep 2022. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md)
8. <a id="ref-8"></a>Affolter, N., Egressy, B., Pascual, D., Wattenhofer, R. “Brain2Word: Decoding Brain Activity for Language Generation.” *arXiv*, 2020. arXiv:[2009.04765](https://arxiv.org/abs/2009.04765). Prior. [wiki: arxiv-2009.04765](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.04765/article.md)
9. <a id="ref-9"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *arXiv*, 2023. arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Prior. [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
10. <a id="ref-10"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). Prior. [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)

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
- [`components/M06/brain-semantic-text-decoding-intermediate-representation.csv`](../../components/M06/brain-semantic-text-decoding-intermediate-representation.csv): M06 topic "brain-semantic-text-decoding-intermediate-representation", every candidate paper with its decision (7345 slot-filled, 383 pattern match, usual design in 11, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities

Xinpei Zhao, Jingyuan Sun, Shaonan Wang, Jing Ye, Xiaohan Zhang, Chengqing Zong. NAACL 2024 (Volume 1: Long Papers), 2024. [DOI 10.18653/v1/2024.naacl-long.211](https://doi.org/10.18653/v1/2024.naacl-long.211) · [arXiv 2403.17516](https://arxiv.org/abs/2403.17516)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive story listening | Perceived speech |  | ● Standard |
| M02 Teacher signal | GPT embeddings of heard words | Stimulus embeddings |  | ● Standard (Tang et al. features.) |
| M03 Train / calibrate | MSE plus masked-fMRI InfoNCE, per subject | No masked-fMRI contrastive term | 10 of 10 | ● Standard (Image-decoder lineage.) |
| M04 Use-time act | Passive listening | Perceived speech |  | ● Standard |
| M05 Sensing | 3T fMRI, 10,000 cortical voxels | fMRI |  | ● Standard |
| M06 Decoding | Embedding scorer on LM beam continuations | Retrieval of fixed sentences | 4 of 8 | ▲ Ahead (New combination; gain in two matched runs.) |
| M07 Runtime aids | Tang et al. fine-tuned GPT | Pretrained language model |  | ● Standard |
| M08 Output | Word sequence, word-rate timing | Word sequence per window |  | ● Standard |
| M09 Confirmation | Offline | Offline |  | – Not applicable |
| M10 Correction | Offline | Offline |  | – Not applicable |
| M11 Eval reference | Time-stamped transcripts | Stimulus transcript |  | ● Standard |
| M12 Evaluation | Story z-scores; one test story | Raw scores, null |  | ✕ Not reported (Settings chosen on test story.) |
| M13 Hardware & limits | Eight GTX 1080 Ti, offline | Offline GPU decoding |  | ● Standard |

</details>

## Verdict

When it appeared (arXiv, 2024-03), MapGuide [[1]](#ref-1) led the one earlier decoder of these recordings as the authors re-ran it, BERTScore story z-scores 13.81, 12.36 and 16.57 for subjects S1 to S3 against 9.53, 7.79 and 15.21 (Table 1) [[2]](#ref-2), but it shares no measure with Tang et al.'s published scores, and the Tang group's own [concurrent] run of that decoder reaches 14.6, 14.6 and 18.7 with more training data; today the best on this scale is that group's ensemble decoder at 21.4, 21.4 and 26.1 [[3]](#ref-3). An independent re-run confirms its BLEU-1 lead over Tang et al. in all three subjects but puts it below BrainLLM on BERTScore and below PredFT [[4]](#ref-4). The decoding route is ahead: none of 8 earlier fMRI decoders with multi-word output scored language-model beam continuations against a regressed text embedding (Appendix), and both matched runs show the gain. The masked-fMRI contrastive term is standard: the same group used it for image decoding [[5]](#ref-5), and its benefit rests on a test-chosen setting (Table 4).

## Against the field, component by component

### M06 Processing and decoding: beam continuations scored by a brain-predicted embedding

**Usual approach:** of 8 earlier fMRI decoders with multi-word output, 4 rank fixed sentences or passages, 3 of them by similarity to a regressed embedding [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8) and one by predicted responses [[9]](#ref-9); 2 condition a pretrained language model on brain features [[10]](#ref-10), [[11]](#ref-11); Brain2Word re-scores GPT-2 tokens by similarity to fMRI-decoded word embeddings [[12]](#ref-12); and Tang et al. keep the GPT continuations that an encoding model scores as most likely [[2]](#ref-2) (Appendix). MapGuide applies an embedding scorer to Tang et al.'s beam continuations (Secs. 3.3, 4.5).

**State of the art:** on raw scores, PredFT (first public 2024-05) reaches BLEU-1 34.95, 32.46 and 33.22 on these recordings against 27.11, 26.40 and 26.41 for MapGuide in the same re-run [[4]](#ref-4); on the z-score scale, the Tang group's ensemble decoder (2024) reaches BERTScore 21.4, 21.4 and 26.1 [[3]](#ref-3), with about 33,000 training samples per subject against 27,449 (Sec. 4.2).

Both parts existed, for fixed sentences and for single tokens; the combination is new (Appendix). In the paper, BLEU-1 z rises by 134%, 50% and 48% in S1 to S3<!--calc-->; in PredFT's independent re-run, BLEU-1 rises by 4.86, 3.35 and 3.33 points and BERTScore by 1.82, 1.45 and 1.34 over Tang et al. [[4]](#ref-4)<!--calc-->. The gain comes from the non-linear mapper: without the contrastive term the S1 BLEU-1 z-score is already 10.61, and a linear mapper gives 1.73 (Table 4). Half (5 of 10) of the [concurrent] and [later] decoders of these recordings condition the language model on brain features instead [[13]](#ref-13), [[14]](#ref-14), [[4]](#ref-4), [[15]](#ref-15) (Appendix). Ahead, as a working combination with a matched gain in two runs; the Tang group's stronger run of Tang et al. used more training data.

### M03 Training and adaptation: contrastive term between fMRI and masked fMRI

**Usual approach:** none of the 10 earlier fMRI decoders of language content adds a self-supervised contrastive term; 4 classify and 4 regress to embeddings (Appendix). Cross-modal contrastive objectives existed in MEG and EEG [[16]](#ref-16), and the same group pre-trained fMRI with a "Double-contrastive Mask Auto-encoder" for image decoding (2023-05) [[5]](#ref-5).

**State of the art:** –; within the paper (2024) the term adds 0.53 BLEU-1 and 2.70 METEOR z-score points in S1 at the chosen setting (Table 4)<!--calc-->.

The authors write: "These results demonstrate the importance of using contrastive learning to produce denoise representations" (Sec. 5.2.1), on the Stage A cosine, which the term moves from 18.34 to at most 19.23 in S1 (Table 3). For text output, Stage B is shown for S1 only (Sec. 5.2.2): 4 of the 5 other contrastive settings score below the no-contrast BLEU-1 z-score of 10.61 and the fifth is level at 10.62 (Table 4)<!--calc-->; without masking the term gives the top METEOR z-score, 11.63. Standard: a carried-over design whose gain depends on a setting chosen on the test story (Sec. 4.5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive story listening | Perceived speech | – | standard |
| M02 Training-only supervision | GPT embeddings of heard words | Stimulus embeddings | – | standard |
| M03 Training and adaptation | MSE plus masked-fMRI InfoNCE, per subject | No masked-fMRI contrastive term (10) | – | standard |
| M04 Use-time action | Passive listening | Perceived speech | – | standard |
| M05 Sensors | 3T fMRI, 10,000 cortical voxels | fMRI | – | standard |
| M06 Processing and decoding | Embedding scorer on LM beam continuations | Retrieval of fixed sentences (4) | BLEU-1 34.95/32.46/33.22 vs 27.11/26.40/26.41 in one re-run [[4]](#ref-4) | ahead |
| M07 Lexicon and LM | Tang et al. fine-tuned GPT | Pretrained language model | – | standard |
| M08 Output | Word sequence, word-rate timing | Word sequence per window | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Time-stamped transcripts | Stimulus transcript | – | standard |
| M12 Evaluation | Story z-scores; one test story | Raw scores, null | – | not reported |
| M13 Device and cost | Eight GTX 1080 Ti, offline | Offline GPU decoding | – | standard |

## Where the claims outrun the evidence

- "Exceeds the previous SOTA by a large margin on all evaluation metrics" (Sec. 6) does not hold for S3: WER z-score 13.02 against 13.01, WER positive rate 90.94 against 94.14, METEOR z-score up 6% (Table 1)<!--calc-->.
- The comparator: Tang et al. show story z-scores only in a figure [[2]](#ref-2), and the paper does not say how its Tang row was produced. With Tang et al.'s code and more training data, Antonello et al. obtain BERTScore z-scores 23% to 87% above that row [[3]](#ref-3)<!--calc-->.
- No held-out story: the Stage A setting comes from the test-story ablation (Sec. 4.5). The lead over Tang et al. survives in S1, the only subject shown, as the unselected no-contrast mapper also leads (Table 4); the contrastive conclusion does not.
- The paper reports only z-scores (Sec. 4.3); its only raw scores come from PredFT's re-run [[4]](#ref-4), where MapGuide's BERTScore is below BrainLLM's in all three subjects (82.66, 82.78, 82.84 against 83.26, 83.40, 83.82). The authors note the single-subject limit (Limitation).

## What the field needs next

- M06: compare embedding and encoding-likelihood scorers at equal data and ensemble size, with repeated runs.
- M12: report raw scores beside z-scores, with settings chosen on a held-out training story.
- M03: test the masked-fMRI term in all subjects with fixed settings.

## Questions for the authors

- Was the Tang et al. row re-run with their code, and what are both systems' raw scores and run-to-run spread?
- What are the Stage B ablation values for S2 and S3 that Fig. 2 pools?

## Appendix: literature search

**M06 fmri-language-decoder-with-pretrained-language-model.** Inclusion rule: fMRI decoders of language stimuli (heard, read or imagined) with multi-word output (generated word sequences, language-model candidates selected by a brain model, or retrieval of sentences or passages); image- and video-evoked captioning, EEG, MEG and intracranial decoders, word-level decoders, encoding-only studies, reviews and datasets excluded; versions merged; decoders the target cites screened by the same rule. Window: prior before 2023-09, [concurrent] 2023-09 to 2024-09, [later] after (arXiv v1 2024-03-26). Counts: 7,345 unique studies slot-filled for M06; 47 unique studies by keyword matches in the topic table, 14 included there; five decoders the target cites are outside the collection and added (Pereira et al. [[6]](#ref-6), Sun et al. 2019 [[7]](#ref-7) and 2021 [[8]](#ref-8), Zou et al. 2021 [[10]](#ref-10), UniCoRN [[11]](#ref-11)). Prior population 8 (confirmed, unique studies): retrieval or ranking of fixed sentences or passages 4 (3 by similarity to a regressed embedding), language model conditioned on brain features 2 (Zou et al. labelled from its abstract), language-model tokens re-scored by similarity to decoded word embeddings 1 (Brain2Word), candidates scored by encoding-model likelihood 1; language-model beam continuations scored against a regressed contextual embedding 0 of 8. Same-group priors: Sun et al. 2019 and 2021, Zou et al. 2021. [Concurrent] 6, [later] 4 through 2025: language model conditioned on brain features 5 of 10, candidates scored by a brain model 3, retrieval 2. Whole-collection keyword search (main text) for language-model search together with predicted or decoded embeddings: 25 matching entries, 5 dated before 2023-09 (one lip-reading study in three versions, Tang et al. in two), none with the design. Read at the matching passage: Tang et al. (Fig. 1b caption, Table 1), Brain2Word (Bridging fMRI to Language Generation), Antonello et al. (Table 1, Sec. 2.4), PredFT (Table 1, Sec. 4.1). Known-item recall 1.0 (1 of 1 cited fMRI decoder in the collection found).

**M03 (topic table filed under M06) fmri-language-decoder-training-objective.** Inclusion rule: decoders of speech or language content from fMRI, alone or with EEG; visual-stimulus decoders, vocal-tract MRI, analyses without a content decoder, reviews and commentaries excluded; versions merged; decoders the target cites added. Design compared: a self-supervised contrastive term between fMRI and a masked copy, versus none. Counts: 95 unique studies by keyword matches in the topic table; 13 included there. Prior population at the target's date 10 (confirmed, unique studies; 9 dated, 1 with unresolved month): classification 4, regression to embeddings 4, encoding-model likelihood 1, generation loss 1; masked-fMRI contrastive term 0 of 10. Same-group lineage: contrastive masked auto-encoding of fMRI for image decoding [[5]](#ref-5) (Abstract, 2023-05), excluded by the stimulus rule. Cross-signal precedent, cross-modal rather than self-supervised: Défossez et al. [[16]](#ref-16) (MEG, EEG).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhao, X., Sun, J., Wang, S., Ye, J., Zhang, X., Zong, C. “MapGuide: A Simple yet Effective Method to Reconstruct Continuous Language from Brain Activities.” *Proceedings of the 2024 Conference of the North American Chapter of the Association for Computational Linguistics: Human Language Technologies (Volume 1: Long Papers)*, 2024, 3822–3832. doi:[10.18653/v1/2024.naacl-long.211](https://doi.org/10.18653/v1/2024.naacl-long.211). arXiv:[2403.17516](https://arxiv.org/abs/2403.17516). arXiv v1 2024-03-26; arXiv v2 2024-04-02 [wiki: arxiv-2403.17516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.17516/article.md)
2. <a id="ref-2"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858–866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). bioRxiv 10.1101/2022.09.29.509744 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
3. <a id="ref-3"></a>Antonello, R. J., Sarma, N., Tang, J., Song, J., Huth, A. G. “How Many Bytes Can You Take Out Of Brain-To-Text Decoding?.” *arXiv preprint*, 2024. arXiv:[2405.14055](https://arxiv.org/abs/2405.14055). [concurrent] [wiki: arxiv-2405.14055](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.14055/article.md)
4. <a id="ref-4"></a>Yin, C., Ye, Z., Li, P. “Language Reconstruction with Brain Predictive Coding from fMRI Data.” *Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2026, 20720–20743. doi:[10.18653/v1/2026.acl-long.949](https://doi.org/10.18653/v1/2026.acl-long.949). arXiv:[2405.11597](https://arxiv.org/abs/2405.11597). arXiv v1 2024-05-19; LeBel results in the 2026 version [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/language-reconstruction-with-brain-predictive-coding-from-fmri-data) [wiki: acl2026-pred-fmri](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acl2026-pred-fmri/article.md)
5. <a id="ref-5"></a>Sun, J., Li, M., Chen, Z., Zhang, Y., Wang, S., Moens, M. “Contrast, Attend and Diffuse to Decode High-Resolution Images from Brain Activities.” *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 2023, 12332–12348. doi:[10.52202/075280-0541](https://doi.org/10.52202/075280-0541). arXiv:[2305.17214](https://arxiv.org/abs/2305.17214).
6. <a id="ref-6"></a>Pereira, F., Lou, B., Pritchett, B., Ritter, S., Gershman, S. J., Kanwisher, N., et al. “Toward a universal decoder of linguistic meaning from brain activation.” *Nature Communications*, 2018, 9, 963. doi:[10.1038/s41467-018-03068-4](https://doi.org/10.1038/s41467-018-03068-4).
7. <a id="ref-7"></a>Sun, J., Wang, S., Zhang, J., Zong, C. “Towards Sentence-Level Brain Decoding with Distributed Representations.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2019, 33, 7047–7054. doi:[10.1609/aaai.v33i01.33017047](https://doi.org/10.1609/aaai.v33i01.33017047).
8. <a id="ref-8"></a>Sun, J., Wang, S., Zhang, J., Zong, C. “Neural Encoding and Decoding With Distributed Sentence Representations.” *IEEE Transactions on Neural Networks and Learning Systems*, 2021, 32(2), 589–603. doi:[10.1109/TNNLS.2020.3027595](https://doi.org/10.1109/TNNLS.2020.3027595).
9. <a id="ref-9"></a>Wehbe, L., Murphy, B., Talukdar, P., Fyshe, A., Ramdas, A., Mitchell, T. “Simultaneously Uncovering the Patterns of Brain Regions Involved in Different Story Reading Subprocesses.” *PLoS ONE*, 2014, 9(11), e112575. doi:[10.1371/journal.pone.0112575](https://doi.org/10.1371/journal.pone.0112575). [wiki: pmc-4245107-storyfmri](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4245107-storyfmri/article.md)
10. <a id="ref-10"></a>Zou, S., Wang, S., Zhang, J., Zong, C. “Towards Brain-to-Text Generation: Neural Decoding with Pre-trained Encoder-Decoder Models.” *NeurIPS 2021 Workshop on AI for Science*, 2021. <https://openreview.net/forum?id=13IJlk221xG>
11. <a id="ref-11"></a>Xi, N., Zhao, S., Wang, H., Liu, C., Qin, B., Liu, T. “UniCoRN: Unified Cognitive Signal ReconstructioN bridging cognitive signals and human language.” *Proceedings of the 61st Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, 2023, 13277–13291. doi:[10.18653/v1/2023.acl-long.741](https://doi.org/10.18653/v1/2023.acl-long.741). arXiv:[2307.05355](https://arxiv.org/abs/2307.05355).
12. <a id="ref-12"></a>Affolter, N., Egressy, B., Pascual, D., Wattenhofer, R. “Brain2Word: Decoding Brain Activity for Language Generation.” *arXiv preprint*, 2020. arXiv:[2009.04765](https://arxiv.org/abs/2009.04765). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain2word-decoding-brain-activity-for-language-generation) [wiki: arxiv-2009.04765](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.04765/article.md)
13. <a id="ref-13"></a>Ye, Z., Ai, Q., Liu, Y., de Rijke, M., Zhang, M., Lioma, C., et al. “Generative language reconstruction from brain recordings.” *Communications Biology*, 2025, 8, 346. doi:[10.1038/s42003-025-07731-7](https://doi.org/10.1038/s42003-025-07731-7). arXiv:[2311.09889](https://arxiv.org/abs/2311.09889). BrainLLM; arXiv v1 2023-11-16; full-story values and the comparison with BP-GPT first in later versions [concurrent] [wiki: arxiv-2311.09889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.09889/article.md)
14. <a id="ref-14"></a>Chen, X., Du, C., Liu, C., Wang, Y., He, H. “Open-vocabulary Auditory Neural Decoding Using fMRI-prompted LLM.” *arXiv preprint*, 2024. arXiv:[2405.07840](https://arxiv.org/abs/2405.07840). arXiv v1 2024-05-13 (author printed as Liu Che); a later version, BP-GPT: Auditory Neural Decoding Using fMRI-prompted LLM, appeared as arXiv 2502.15172 and at ICASSP 2025 (doi:10.1109/ICASSP49660.2025.10890142) [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-auditory-neural-decoding-using-fmri-prompted-llm) [wiki: arxiv-2405.07840](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.07840/article.md)
15. <a id="ref-15"></a>Ye, C., Zhang, Y., Sun, J., Li, C., Zhao, Y., Wang, S. “Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing.” *arXiv preprint*, 2025. arXiv:[2505.10356](https://arxiv.org/abs/2505.10356). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-the-multimodal-mind-generalizable-brain-to-text-translation-via-multimodal-alignment-and-adaptive-routing) [wiki: arxiv-2505.10356](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.10356/article.md)
16. <a id="ref-16"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)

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
- [`components/M06/fmri-language-decoder-training-objective.csv`](../../components/M06/fmri-language-decoder-training-objective.csv): M06 topic "fmri-language-decoder-training-objective", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/fmri-language-decoder-with-pretrained-language-model.csv`](../../components/M06/fmri-language-decoder-with-pretrained-language-model.csv): M06 topic "fmri-language-decoder-with-pretrained-language-model", every candidate paper with its decision (7345 slot-filled, 47 pattern match, usual design in 11, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [An Accurate and Rapidly Calibrating Speech Neuroprosthesis](../an-accurate-and-rapidly-calibrating-speech-neuroprosthesis/) (2024). Lowest online large-vocabulary error of any speech neuroprosthesis, then and now: 2.5% WER, with 248 h of home use, in one participant. Rapid calibration is a cross-study claim.
- [Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models](../brain-to-text-decoding-with-context-aware-neural-representations-and-large-language-models/) (2024). Best Brain-to-Text '24 result when posted (5.77% word error vs 8.93%), now passed (5.01%). Diphone outputs help; most of the lead comes from an LLM merging ten decoders, an earlier idea.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Brain-CLIPLM: Semantic Compression for EEG-to-Text Decoding

Xiaoli Yang, Huiyuan Tian, Yurui Li, Jianyu Zhang, Shijian Li, Gang Pan. Frontiers in Neuroscience, 2026 (first public March 2026). DOI: [10.3389/fnins.2026.1899770](https://doi.org/10.3389/fnins.2026.1899770); arXiv: [2604.16370](https://arxiv.org/abs/2604.16370)

## Verdict

The headline, 67.6% Top-5 sentence retrieval from ZuCo pools of 300 to 407 sentences [[1]](#ref-1), has no matched earlier or later result: the closest prior, ETER, retrieved 37.5% at recall@5 on a keyword-filtered subset [[2]](#ref-2), and the paper's BLEU-1 of 22.4 is 1.1 points above the reprinted 21.3 of the [concurrent] Guiding LLMs [[3]](#ref-3)<!--calc-->. Its decoding target (M06), ordered content-word anchors, is standard: ETER decoded per-word keyword sets from ZuCo EEG over a 100-word vocabulary first [[2]](#ref-2). Its retrieval-augmented LLaMA-2 step (M07) is not reported where it matters: the library is the full task sentence set, also the evaluation pool, and removal of the test sentence is not stated (Secs. 3.3.2, 3.4). Retrieval lifts Top-5 from 52.3% to 67.6% (Table 2), as selecting a retrieved target sentence would<!--calc-->. Without retrieval, the anchor route leads full-sentence decoding by 9.8 points (38.2% against 28.4%), not 39.2<!--calc-->. EEG-derived anchors do beat random ones, 67.6% against 12.3% (Table 4); that the system reconstructs rather than selects sentences is unsupported.

## Against the field, component by component

### M06 Processing: semantic anchors as the decoding target

**Usual approach:** Nine of ten earlier reading-EEG text decoders decode the full sentence directly, with a pretrained sequence-to-sequence decoder [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6) or EEG-conditioned generation (Appendix). The paper decodes three to seven ordered content words from a 100-item vocabulary and lets a language model write the sentence (Sec. 3.3).

**State of the art:** No study, prior or later, scores retrieval on the paper's full task pools; the closest result is ETER (2024), 37.5% recall@5 on sentiment sentences with at least five keyword sets [[2]](#ref-2). SemKey [[7]](#ref-7), BrainMosaic [[8]](#ref-8) and SENSE [[9]](#ref-9) [concurrent] took the same turn.

ETER, the one prior with this design (Appendix), classified ZuCo EEG per word into the 100 most frequent lemmatized content words, retrieved sentences from the predicted sets, and tried a T5 that wrote sentences from keyword lists, largely from pre-training memory (Sec. 4.5) [[2]](#ref-2). The paper credits Zhou et al. only for its frozen text encoder (Sec. 4.3); a 2025 listening decoder also built sentences from word classifiers with language-model rescoring [[10]](#ref-10). Reading-order anchors are new; the target is not. Standard.

Stage 1 reports 67.6% Top-5 keyword accuracy at 100 words (Sec. 4.1) against 24.90% for ETER at the same size (chance 5.07%) [[2]](#ref-2), a factor of 2.7 no ablation explains<!--calc-->; the curve falls to 40.9% at 50 words (Sec. 4.1), and the coverage step is not restricted to training sentences (Sec. 3.2).

### M07 Lexicon and language model: retrieval-augmented generation

**Usual approach:** Seven of ten earlier reading-EEG decoders use a pretrained sequence-to-sequence decoder with no external text; two use a large language model, as in GPT-4 refinement [[11]](#ref-11); none feeds retrieved corpus sentences to one (Appendix). The paper gives LLaMA-2 five TF-IDF neighbours from the full task set (Sec. 3.3.2).

**State of the art:** The [concurrent] retrieval-augmented ZuCo decoder (2026) builds its store from training sentences only, "all test sentences are strictly excluded", and reaches 0.181 cosine similarity against 0.139 for a random baseline [[12]](#ref-12).

If the test sentence is in the library, partly correct anchors retrieve it, the prompt picks "the retrieved sentences most compatible with the recovered anchor sequence" (Sec. 3.3.2), and the ranking scores selection<!--calc-->. Retrieval adds 10.5 points to naive generation and 15.3 to CoT (Table 2), and oracle anchors reach 91.2% (Table 4)<!--calc-->. The authors name the corpus as the main alternative explanation (Sec. 4.4), but random anchors separate EEG anchors from random keys, not reconstruction from selection. Not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading of ZuCo sentences | Reading | – | standard |
| M02 Training-only supervision | Content-word labels, 100 words | Displayed sentence text | – | not reported |
| M03 Training and adaptation | Sentence-disjoint split; leave-one-subject-out | Sentence-disjoint split | – | standard |
| M04 Use-time action | Silent reading, fixation-defined word segments | Reading | – | standard |
| M05 Sensors | ZuCo 105-channel EEG, band features | Research EEG | – | standard |
| M06 Processing and decoding | Ordered keyword anchors, then LLM | Full sentence, decoded directly (9) | ETER recall@5 37.5%, 2024 [[2]](#ref-2) | standard |
| M07 Lexicon and LM | LLaMA-2, TF-IDF retrieval, CoT | Seq2seq decoder, no external text (7) | Test sentences excluded, 0.181 vs 0.139 cosine, 2026 [[12]](#ref-12) | not reported |
| M08 Output | One generated sentence | Sentence text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Displayed ZuCo sentences | Stimulus text | – | standard |
| M12 Evaluation | Top-k retrieval in task pool | BLEU and ROUGE | – | standard |
| M13 Device and cost | Offline, public data | Offline | – | standard |

## Where the claims outrun the evidence

- The arXiv v1 abstract cites "Control analyses, including permutation testing" [[1]](#ref-1); v3 calls the controls "descriptive control-baseline comparisons rather than permutation-based inferential tests" (Sec. 3.4).
- Chance is not tabulated (Sec. 3.4); Top-5 chance over 300 to 407 sentences is 1.2% to 1.7%, so random anchors at 12.3% (Table 4) run seven to ten times above it<!--calc-->.
- The tables report 30 participants on SR v1.0, NR v1.0 and NR v2.0; the tests use 12 on SR v1.0, NR v1.0 and TSR v1.0, whose means are not shown (Sec. 4.2).
- Table 3 values come from the literature, and the authors call Guiding LLMs "a strong protocol-near comparison rather than as a fully identical implementation rerun" (Sec. 4.3); with no reported seeds (Sec. 3.4), 1.1 BLEU-1 points do not rank the systems<!--calc-->.
- Cross-subject results exist at stage 1 only (31.7% Top-5; Sec. 4.1).

## What the field needs next

- M07: rerun Table 2 with each test sentence removed from the library, as the [concurrent] RAG decoder does [[12]](#ref-12).
- M06: give anchors and full-sentence decoding equal access to the library, and compare with retrieval from the anchors alone [[2]](#ref-2).
- M12: tabulate chance per pool and test shuffled-EEG controls by permutation over training seeds.

## Questions for the authors

- Is the test sentence excluded from the TF-IDF library?
- Which sentences defined the keyword vocabulary and its coverage audit?
- Why is Top-5 keyword accuracy at 50 words (40.9%) below that at 100 words (67.6%)?
- Is the identical 67.6% for stage-1 keyword accuracy (Sec. 4.1) and sentence retrieval (Table 1) a coincidence?

## Appendix: literature search

Window: prior = first public before 2025-09; [concurrent] 2025-09 to 2026-09 (target first public 2026-03, arXiv v1); [later] after 2026-09. Both topics use one population: decoders that output sentence-level text, or rank sentences, from scalp EEG recorded while participants read sentences (ZuCo, ChineseEEG and similar reading corpora), including re-evaluations of such decoders and decoders the target cites; versions merged. Candidates: 32 unique studies by keyword match on scalp-EEG reading and EEG-to-text terms, plus 65 records naming ZuCo in their source text; 105 records screened, each included or excluded (versions of the target, datasets, reviews, listening, speech-production, imagined-speech, handwriting and word-classification studies, fMRI), unclassified 0. Prior population: 10 unique studies, 7 in the collection (Wang and Ji 2021 [[4]](#ref-4), a cross-subject split re-evaluation 2023, Liu et al. 2024 [[6]](#ref-6), Jo et al. 2024, El Gedawy et al. 2025 [[11]](#ref-11), a multimodal brain-to-text decoder 2025, EEG2TEXT-CN 2025) and 3 cited by the target from outside it (DeWave 2023 [[5]](#ref-5), CET-MAE 2024, ETER 2024 [[2]](#ref-2)). [Concurrent]: 9 unique studies, including Guiding LLMs [[3]](#ref-3), BrainMosaic [[8]](#ref-8), SemKey [[7]](#ref-7) and the RAG decoder [[12]](#ref-12). SENSE [[9]](#ref-9) decodes image-viewing EEG and the 2025 listening decoder [[10]](#ref-10) uses heard speech; both fall outside the reading population and are named for their design. Same-group priors: 0. Read in full besides the target: [[2]](#ref-2), [[11]](#ref-11), [[12]](#ref-12).

- M06, eeg-reading-text-intermediate-semantic-target. Inclusion rule: the population above; design compared: the decoding target, the full sentence (sequence-to-sequence or EEG-conditioned language-model generation) or an intermediate set of content words or semantic units recovered from EEG and then turned into a sentence. Slot-filled: 7,345 unique studies; keyword match: 32 unique studies. Prior designs (of 10, screened study by study): full sentence 9, intermediate content-word keyword set 1 (ETER [[2]](#ref-2), read). [Concurrent] intermediate targets: BrainMosaic, SemKey. State of the art [[2]](#ref-2). Known-item recall 1.0 (5 of 5).
- M07, eeg-reading-text-retrieval-augmented-generation. Inclusion rule: the population above; design compared: the use-time language prior, a pretrained sequence-to-sequence decoder with no external text, a large language model that generates or refines the sentence, corpus retrieval as the output, or retrieved corpus sentences fed to a language model. Slot-filled: 7,345 unique studies (M06 field); keyword match: 32 unique studies. Prior designs (of 10, screened study by study): pretrained sequence-to-sequence decoder 7, language-model generation or refinement 2 ([[11]](#ref-11), read), corpus retrieval as the output 1 ([[2]](#ref-2), read), retrieval-augmented generation 0. State of the art [[12]](#ref-12) (test sentences excluded from the store). Known-item recall 1.0 (5 of 5).

## References

Numbered by first citation. BibTeX in the same order and keys: [brain-cliplm-semantic-compression-for-eeg-to-text-decoding.bib](brain-cliplm-semantic-compression-for-eeg-to-text-decoding.bib).

1. <a id="ref-1"></a>Yang, X., Tian, H., Li, Y., Zhang, J., Li, S., Pan, G. “Brain-CLIPLM: Semantic Compression for EEG-to-Text Decoding.” *Frontiers in Neuroscience*, 2026, 20, 1899770. doi:[10.3389/fnins.2026.1899770](https://doi.org/10.3389/fnins.2026.1899770). arXiv:[2604.16370](https://arxiv.org/abs/2604.16370). Target. arXiv v1 23 March 2026; v3 17 July 2026; version of record 29 July 2026. [wiki: arxiv-2604.16370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.16370/article.md) [wiki: arxiv-2604.16370-bcliplm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.16370-bcliplm/article.md) [wiki: doi-10.3389-fnins.2026.1899770](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2026.1899770/article.md) [wiki: pmc-13461706-braincliplm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13461706-braincliplm/article.md) [wiki: pmc-13461706-cliplm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13461706-cliplm/article.md)
2. <a id="ref-2"></a>Zhou, J., Duan, Y., Zhao, Z., Chang, Y., Wang, Y., Do, T., et al. “Towards Linguistic Neural Representation Learning and Sentence Retrieval from Electroencephalogram Recordings.” *Proceedings of the 1st International Workshop on Brain-Computer Interfaces (BCI) for Multimedia Understanding*, 2024, 19-28. doi:[10.1145/3688862.3689109](https://doi.org/10.1145/3688862.3689109). arXiv:[2408.04679](https://arxiv.org/abs/2408.04679). Prior; ETER: per-word EEG keyword sets over a 100-word vocabulary, then sentence retrieval.
3. <a id="ref-3"></a>Zheng, H., Wu, Y., Qian, T., Yue, W., Wang, X. “Guiding LLMs to decode text via aligning semantics in EEG signals and language.” *Expert Systems with Applications*, 2026, 299, 130300. doi:[10.1016/j.eswa.2025.130300](https://doi.org/10.1016/j.eswa.2025.130300). Concurrent; the target's protocol-near comparison (Table 3). [concurrent]
4. <a id="ref-4"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior; full-sentence sequence-to-sequence decoding on ZuCo. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
5. <a id="ref-5"></a>Duan, Y., Zhou, J., Wang, Z., Wang, Y., Lin, C. “DeWave: Discrete EEG Waves Encoding for Brain Dynamics to Text Translation.” *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 2023. arXiv:[2309.14030](https://arxiv.org/abs/2309.14030). Prior; full-sentence decoding.
6. <a id="ref-6"></a>Liu, H., Hajialigol, D., Antony, B., Han, A., Wang, X. “EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer.” *2024 IEEE International Conference on Big Data (BigData)*, 2024, 1824-1833. doi:[10.1109/BigData62323.2024.10825980](https://doi.org/10.1109/BigData62323.2024.10825980). arXiv:[2405.02165](https://arxiv.org/abs/2405.02165). Prior; full-sentence decoding. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer) [wiki: arxiv-2405.02165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.02165/article.md)
7. <a id="ref-7"></a>Wang, Y., Wang, H., Guo, Y., Yang, H., Li, X. “Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2603.03312](https://arxiv.org/abs/2603.03312). Concurrent; sentence-level semantic anchors from EEG grounding LLM generation. [concurrent] [wiki: arxiv-2603.03312](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03312/article.md)
8. <a id="ref-8"></a>Li, J., Chen, J., Shen, F., Yang, J., Li, J., Yuan, Z., et al. “Assembling the Mind's Mosaic: Towards EEG Semantic Intent Decoding.” *arXiv preprint*, 2026. arXiv:[2601.20447](https://arxiv.org/abs/2601.20447). Concurrent; sets of semantic units decoded from EEG, then sentence reconstruction. [concurrent] [wiki: arxiv-2601.20447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.20447/article.md)
9. <a id="ref-9"></a>Murhekar, A., Liu, C., Mishra, A., Roychowdhury, S., Gwizdka, J. “SENSE: Efficient EEG-to-Text via Privacy-Preserving Semantic Retrieval.” *arXiv preprint*, 2026. arXiv:[2603.17109](https://arxiv.org/abs/2603.17109). Concurrent; EEG-decoded bag of words conditioning an off-the-shelf LLM. [concurrent] [wiki: arxiv-2603.17109](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.17109/article.md)
10. <a id="ref-10"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). Prior; listening MEG/EEG word classifiers turned into sentences by LLM rescoring. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
11. <a id="ref-11"></a>El Gedawy, M., Nabil, O., Mamdouh, O., Nady, M., Adel, N. A., Fares, A. “Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding.” *arXiv preprint*, 2025. arXiv:[2502.17465](https://arxiv.org/abs/2502.17465). Prior; BART decoding refined by GPT-4. [wiki: arxiv-2502.17465](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.17465/article.md)
12. <a id="ref-12"></a>Collautti, E., Mao, X., Tonin, L., Tortora, S., Puthusserypady, S. “RAG-based EEG-to-Text Translation Using Deep Learning and LLMs.” *arXiv preprint*, 2026. arXiv:[2605.17503](https://arxiv.org/abs/2605.17503). Concurrent; retrieval-augmented ZuCo decoding with test sentences excluded from the store. [concurrent] [wiki: arxiv-2605.17503](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.17503/article.md) [wiki: arxiv-2605.17503-rag](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.17503-rag/article.md)

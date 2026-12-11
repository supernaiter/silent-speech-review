# Brain-CLIPLM: Semantic Compression for EEG-to-Text Decoding

Xiaoli Yang, Huiyuan Tian, Yurui Li, Jianyu Zhang, Shijian Li, Gang Pan. Frontiers in Neuroscience, 2026 (first public March 2026). DOI: [10.3389/fnins.2026.1899770](https://doi.org/10.3389/fnins.2026.1899770); arXiv: [2604.16370](https://arxiv.org/abs/2604.16370)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent reading of ZuCo sentences | Reading |  | ● Standard (As ZuCo.) |
| M02 Teacher signal | Content-word labels, 100 words | Displayed sentence text |  | ✕ Not reported (Vocabulary split unstated.) |
| M03 Train / calibrate | Sentence-disjoint split; leave-one-subject-out | Sentence-disjoint split |  | ● Standard (v1: five-fold CV; v3: sentence split.) |
| M04 Use-time act | Silent reading, fixation-defined word segments | Reading |  | ● Standard (As Wang and Ji.) |
| M05 Sensing | ZuCo 105-channel EEG, band features | Research EEG |  | ● Standard (As Wang and Ji.) |
| M06 Decoding | Ordered keyword anchors, then LLM | Of 15 prior: full sentence decoded directly | 14 of 8,995 | ● Standard (ETER prior keyword target.) |
| M07 Runtime aids | LLaMA-2, TF-IDF retrieval, CoT | Of 15 prior: seq2seq decoder, no external text | 11 of 8,995 | ▲ Ahead (First RAG design; library overlap unstated.) |
| M08 Output | One generated sentence | Sentence text |  | ● Standard (Anchors from a closed vocabulary.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Displayed ZuCo sentences | Stimulus text |  | ● Standard (As ZuCo.) |
| M12 Evaluation | Top-k retrieval in task pool | BLEU and ROUGE |  | ● Standard (Chance untabulated.) |
| M13 Hardware & limits | Offline, public data | Offline |  | ● Standard (No online test.) |

</details>

## Verdict

The headline, 67.6% Top-5 sentence retrieval [[1]](#ref-1), has no matched earlier or later result (ETER reached 37.5% to 55.55% recall@5 on keyword-filtered subsets [[2]](#ref-2)), and the versions disagree on what it measures: v1 reports it for 12 readers and a pool of 200 sentences, v3 for 30 readers and pools of 300 to 400. Its decoding target (M06), ordered content-word anchors, is standard: ETER decoded per-word keyword sets from ZuCo EEG over a 100-word vocabulary first, and GLIM had already recast EEG-to-text as recovering core meaning [[3]](#ref-3). Its retrieval-augmented LLaMA-2 step (M07) is ahead by design, first among 15 earlier reading-EEG decoders, but its library is the full task sentence set, also the evaluation pool, and removal of the test sentence is not stated (Secs. 3.3.2, 3.4). Retrieval lifts Top-5 from 52.3% to 67.6% (Table 2), as selecting a retrieved target sentence would; without retrieval, anchors lead full-sentence decoding by 9.8 points with a plain prompt and 23.9 with CoT (38.2% and 52.3% against 28.4%), not 39.2<!--calc-->. EEG anchors beat random ones, 67.6% against 12.3% (Table 4), but stage-1 accuracy moved from 42.5% (v1) to 67.6% (v3) while the retrieval values stayed fixed.

## Against the field, component by component

### M06 Processing: semantic anchors as the decoding target

**Usual approach:** Fourteen of fifteen earlier reading-EEG text decoders decode the full sentence, with a pretrained sequence-to-sequence decoder [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6) or EEG-conditioned generation (Appendix).

**State of the art:** No study, prior or later, scores retrieval on the paper's pools; the closest is ETER (2024), 37.5% recall@5 on sentiment sentences with at least five keyword sets and 55.55% at best (Wikipedia, at least seven) [[2]](#ref-2). [Concurrent]: BrainMosaic decodes semantic units [[7]](#ref-7), SENSE a bag of words [[8]](#ref-8), SemKey sentence attributes [[9]](#ref-9).

ETER, the one prior with this design (Appendix), classified ZuCo EEG per word into the 100 most frequent content words, retrieved sentences from the predicted sets, and tried a T5 that wrote sentences from keyword lists (Sec. 4.5) [[2]](#ref-2). The paper credits Zhou et al. only for its text encoder (Sec. 4.3) and omits GLIM, which argued from the same capacity mismatch [[3]](#ref-3). Reading-order anchors are new; the target is not. Standard.

Stage 1 reports 67.6% Top-5 keyword accuracy at 100 words in v3 (Sec. 4.1), against 42.5% in v1 [[1]](#ref-1) and 24.90% for ETER at the same size (chance 5.07%) [[2]](#ref-2). Its coverage step is not restricted to training sentences (Sec. 3.2), so the vocabulary source (M02) is unreported.

### M07 Lexicon and language model: retrieval-augmented generation

**Usual approach:** Eleven of fifteen earlier reading-EEG decoders use a pretrained sequence-to-sequence decoder with no external text; three use a large language model, as in GPT-4 refinement [[10]](#ref-10); ETER returns retrieved sentences as its output; none feeds retrieved corpus sentences to a language model (Appendix).

**State of the art:** The [concurrent] retrieval-augmented ZuCo decoder (2026) builds its store from training sentences only, "all test sentences are strictly excluded", and reaches 0.181 cosine similarity against 0.139 for a random baseline [[11]](#ref-11).

Ahead by design: no earlier study feeds retrieved sentences to the generator (0 of 15, Appendix). If the test sentence is in the library, partly correct anchors retrieve it, the prompt picks "the retrieved sentences most compatible with the recovered anchor sequence" (Sec. 3.3.2), and the ranking scores selection<!--calc-->. Retrieval adds 10.5 points to naive generation and 15.3 to CoT (Table 2), and oracle anchors reach 91.2% (Table 4)<!--calc-->. The authors name the corpus as the main alternative (Sec. 4.4), but random anchors do not separate reconstruction from selection.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading of ZuCo sentences | Reading | – | standard |
| M02 Training-only supervision | Content-word labels, 100 words | Displayed sentence text | – | not reported |
| M03 Training and adaptation | Sentence-disjoint split; leave-one-subject-out | Sentence-disjoint split | – | standard |
| M04 Use-time action | Silent reading, fixation-defined word segments | Reading | – | standard |
| M05 Sensors | ZuCo 105-channel EEG, band features | Research EEG | – | standard |
| M06 Processing and decoding | Ordered keyword anchors, then LLM | Of 15 prior: full sentence decoded directly (14) | – | standard |
| M07 Lexicon and LM | LLaMA-2, TF-IDF retrieval, CoT | Of 15 prior: seq2seq decoder, no external text (11) | – | ahead |
| M08 Output | One generated sentence | Sentence text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Displayed ZuCo sentences | Stimulus text | – | standard |
| M12 Evaluation | Top-k retrieval in task pool | BLEU and ROUGE | – | standard |
| M13 Device and cost | Offline, public data | Offline | – | standard |

## Where the claims outrun the evidence

- v1 and v3 give the same retrieval values for different setups: v1, 12 readers, a 128-channel BioSemi recording, 318 training and 40 test sentences, a pool of 200 [[1]](#ref-1); v3, 30 readers, 105 Geodesic channels, an 80/10/10 split, pools of 300 to 400 (Secs. 3.1, 3.4). Stage 1 at 50 words fell from 51.2% to 40.9%, and 28.4%, v1's Wang and Ji row, became the paper's own decoder (Table 1).
- v1 reported a permutation test (13.2% permuted Top-5) [[1]](#ref-1); v3 calls the controls "descriptive control-baseline comparisons rather than permutation-based inferential tests" (Sec. 3.4).
- Sec. 3.4 gives no chance value; v1's 0.5% Top-5 fits no stated pool. Over 300 to 400 sentences Top-5 chance is 1.25% to 1.67%, so random anchors at 12.3% (Table 4) run seven to ten times above it<!--calc-->.
- The tables use 30 participants; the tests use 12 on other tasks, whose means are not shown (Sec. 4.2).
- Table 3 reprints 17.0 BLEU-1 for Wang and Ji, where a prior rerun found 11.6 free-running and 11.8 on random input [[12]](#ref-12); the authors call Guiding LLMs "a strong protocol-near comparison" (Sec. 4.3), and a 1.1-point lead does not rank the systems<!--calc-->.

## What the field needs next

- M07: rerun Table 2 with each test sentence removed from the library, as the [concurrent] RAG decoder does [[11]](#ref-11).
- M06: give anchors and full-sentence decoding equal library access [[2]](#ref-2).
- M12: tabulate chance per pool and test shuffled-EEG controls by permutation over training seeds.

## Questions for the authors

- Is the test sentence excluded from the TF-IDF library?
- Which data set, participants, split and pool produced the sentence-retrieval values that v1 and v3 share?
- Why did stage-1 accuracy at 100 words change from 42.5% (v1) to 67.6% (v3)?

## Appendix: literature search

Window: prior = first public before 2025-09; [concurrent] 2025-09 to 2026-09 (target first public 2026-03, arXiv v1); [later] after 2026-09. Both topics use one population: decoders that output sentence-level text, or rank sentences, from scalp EEG recorded while participants read sentences (ZuCo, ChineseEEG and similar reading corpora), including re-evaluations of such decoders, decoders the target cites and reading-EEG decoders named in the ETER and GLIM papers; versions merged. Candidates: 32 unique studies by keyword match on scalp-EEG reading and EEG-to-text terms, plus 65 records naming ZuCo in the paper itself; 105 records screened, each included or excluded (versions of the target, datasets, reviews, listening, speech-production, imagined-speech, handwriting and word-classification studies, fMRI), unclassified 0. Prior population: 15 unique studies, 7 in the collection (Wang and Ji 2021 [[4]](#ref-4), a cross-subject split re-evaluation 2023, Liu et al. 2024 [[6]](#ref-6), Jo et al. 2024 [[12]](#ref-12), El Gedawy et al. 2025 [[10]](#ref-10), a multimodal brain-to-text decoder 2025, EEG2TEXT-CN 2025) and 8 outside it (C-SCL 2023, DeWave 2023 [[5]](#ref-5), BELT 2023, CET-MAE 2024, ETER 2024 [[2]](#ref-2), BELT-2 2024, SEE 2024, GLIM 2025 [[3]](#ref-3)). [Concurrent]: 9 unique studies in the collection, including BrainMosaic [[7]](#ref-7), SemKey [[9]](#ref-9) and the RAG decoder [[11]](#ref-11), plus Guiding LLMs [[13]](#ref-13). SENSE [[8]](#ref-8) decodes image-viewing EEG and the 2025 listening decoder [[14]](#ref-14) uses heard speech; both fall outside the reading population and are named for their design. Same-group priors: 0. Read in full besides the target: [[2]](#ref-2), [[10]](#ref-10), [[11]](#ref-11).

- M06, eeg-reading-text-intermediate-semantic-target. Inclusion rule: the population above; design compared: the decoding target, the full sentence (sequence-to-sequence or EEG-conditioned language-model generation) or an intermediate set of content words or semantic units recovered from EEG and then turned into a sentence. Slot-filled: 7,345 unique studies; keyword match: 32 unique studies. Prior designs (of 15, screened study by study): full sentence 14, intermediate content-word keyword set 1 (ETER [[2]](#ref-2), read). [Concurrent] intermediate targets: BrainMosaic, SemKey (sentence attributes). State of the art [[2]](#ref-2). Known-item recall 1.0 (5 of 5).
- M07, eeg-reading-text-retrieval-augmented-generation. Inclusion rule: the population above; design compared: the use-time language prior, a pretrained sequence-to-sequence decoder with no external text, a large language model that generates or refines the sentence, corpus retrieval as the output, or retrieved corpus sentences fed to a language model. Slot-filled: 7,345 unique studies (M06 field); keyword match: 32 unique studies. Prior designs (of 15, screened study by study): pretrained sequence-to-sequence decoder 11, language-model generation or refinement 3 ([[10]](#ref-10), read), corpus retrieval as the output 1 ([[2]](#ref-2), read), retrieval-augmented generation 0. State of the art [[11]](#ref-11) (test sentences excluded from the store). Known-item recall 1.0 (5 of 5).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yang, X., Tian, H., Li, Y., Zhang, J., Li, S., Pan, G. “Brain-CLIPLM: Semantic Compression for EEG-to-Text Decoding.” *Frontiers in Neuroscience*, 2026, 20, 1899770. doi:[10.3389/fnins.2026.1899770](https://doi.org/10.3389/fnins.2026.1899770). arXiv:[2604.16370](https://arxiv.org/abs/2604.16370). Target. arXiv v1 23 March 2026; v3 17 July 2026; version of record 29 July 2026. [wiki: arxiv-2604.16370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.16370/article.md) [wiki: arxiv-2604.16370-bcliplm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.16370-bcliplm/article.md) [wiki: doi-10.3389-fnins.2026.1899770](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2026.1899770/article.md) [wiki: pmc-13461706-braincliplm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13461706-braincliplm/article.md) [wiki: pmc-13461706-cliplm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13461706-cliplm/article.md)
2. <a id="ref-2"></a>Zhou, J., Duan, Y., Zhao, Z., Chang, Y., Wang, Y., Do, T., et al. “Towards Linguistic Neural Representation Learning and Sentence Retrieval from Electroencephalogram Recordings.” *Proceedings of the 1st International Workshop on Brain-Computer Interfaces (BCI) for Multimedia Understanding*, 2024, 19-28. doi:[10.1145/3688862.3689109](https://doi.org/10.1145/3688862.3689109). arXiv:[2408.04679](https://arxiv.org/abs/2408.04679). Prior; ETER: per-word EEG keyword sets over a 100-word vocabulary, then sentence retrieval (recall@5 up to 55.55%).
3. <a id="ref-3"></a>Liu, X., Shen, D., Liu, X. “Learning Interpretable Representations Leads to Semantically Faithful EEG-to-Text Generation.” *arXiv preprint*, 2025. arXiv:[2505.17099](https://arxiv.org/abs/2505.17099). Prior; GLIM: EEG-to-text recast as summarizing core meaning, free-running on ZuCo; not cited by the target.
4. <a id="ref-4"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior; full-sentence sequence-to-sequence decoding on ZuCo. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
5. <a id="ref-5"></a>Duan, Y., Zhou, J., Wang, Z., Wang, Y., Lin, C. “DeWave: Discrete EEG Waves Encoding for Brain Dynamics to Text Translation.” *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 2023. arXiv:[2309.14030](https://arxiv.org/abs/2309.14030). Prior; full-sentence decoding.
6. <a id="ref-6"></a>Liu, H., Hajialigol, D., Antony, B., Han, A., Wang, X. “EEG2Text: Open Vocabulary EEG-to-Text Translation with Multi-View Transformer.” *2024 IEEE International Conference on Big Data (BigData)*, 2024, 1824-1833. doi:[10.1109/BigData62323.2024.10825980](https://doi.org/10.1109/BigData62323.2024.10825980). arXiv:[2405.02165](https://arxiv.org/abs/2405.02165). Prior; full-sentence decoding. arXiv preprint title: "EEG2TEXT: Open Vocabulary EEG-to-Text Decoding with EEG Pre-Training and Multi-View Transformer". [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer) [wiki: arxiv-2405.02165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.02165/article.md)
7. <a id="ref-7"></a>Li, J., Chen, J., Shen, F., Yang, J., Li, J., Yuan, Z., et al. “Assembling the Mind's Mosaic: Towards EEG Semantic Intent Decoding.” *arXiv preprint*, 2026. arXiv:[2601.20447](https://arxiv.org/abs/2601.20447). Concurrent; sets of semantic units decoded from EEG, then sentence reconstruction. [concurrent] [wiki: arxiv-2601.20447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.20447/article.md)
8. <a id="ref-8"></a>Murhekar, A., Liu, C., Mishra, A., Roychowdhury, S., Gwizdka, J. “SENSE: Efficient EEG-to-Text via Privacy-Preserving Semantic Retrieval.” *arXiv preprint*, 2026. arXiv:[2603.17109](https://arxiv.org/abs/2603.17109). Concurrent; EEG-decoded bag of words conditioning an off-the-shelf LLM. [concurrent] [wiki: arxiv-2603.17109](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.17109/article.md)
9. <a id="ref-9"></a>Wang, Y., Wang, H., Guo, Y., Yang, H., Li, X. “Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2603.03312](https://arxiv.org/abs/2603.03312). Concurrent; four sentence attributes decoded from EEG ground LLM generation. [concurrent] [wiki: arxiv-2603.03312](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03312/article.md)
10. <a id="ref-10"></a>El Gedawy, M., Nabil, O., Mamdouh, O., Nady, M., Adel, N. A., Fares, A. “Bridging Brain Signals and Language: A Deep Learning Approach to EEG-to-Text Decoding.” *arXiv preprint*, 2025. arXiv:[2502.17465](https://arxiv.org/abs/2502.17465). Prior; BART decoding refined by GPT-4. [wiki: arxiv-2502.17465](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.17465/article.md)
11. <a id="ref-11"></a>Collautti, E., Mao, X., Tonin, L., Tortora, S., Puthusserypady, S. “RAG-based EEG-to-Text Translation Using Deep Learning and LLMs.” *arXiv preprint*, 2026. arXiv:[2605.17503](https://arxiv.org/abs/2605.17503). Concurrent; retrieval-augmented ZuCo decoding with test sentences excluded from the store. [concurrent] [wiki: arxiv-2605.17503](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.17503/article.md) [wiki: arxiv-2605.17503-rag](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.17503-rag/article.md)
12. <a id="ref-12"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior; rerun of the Wang and Ji model without teacher forcing and on random input. [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md)
13. <a id="ref-13"></a>Zheng, H., Wu, Y., Qian, T., Yue, W., Wang, X. “Guiding LLMs to decode text via aligning semantics in EEG signals and language.” *Expert Systems with Applications*, 2026, 299, 130300. doi:[10.1016/j.eswa.2025.130300](https://doi.org/10.1016/j.eswa.2025.130300). Concurrent; the target's protocol-near comparison (Table 3). [concurrent]
14. <a id="ref-14"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). Prior; listening MEG/EEG word classifiers turned into sentences by LLM rescoring. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)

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
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/eeg-reading-text-intermediate-semantic-target.csv`](../../components/M06/eeg-reading-text-intermediate-semantic-target.csv): M06 topic "eeg-reading-text-intermediate-semantic-target", every candidate paper with its decision (7345 slot-filled, 32 pattern match, usual design in 9, 1 read in full)
- [`components/M07/eeg-reading-text-retrieval-augmented-generation.csv`](../../components/M07/eeg-reading-text-retrieval-augmented-generation.csv): M07 topic "eeg-reading-text-retrieval-augmented-generation", every candidate paper with its decision (7345 slot-filled, 32 pattern match, usual design in 7, 3 read in full)


## More reviews in Lip & face video

- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [AVSRBench: A Multi-Condition AVSR Benchmark](../avsrbench-a-multi-condition-avsr-benchmark/) (2026). Zero-shot cross-corpus AVSR testing and a video-call test set are standard after WildVSR; each condition mixes several shifts, without repeated runs.
- [Beyond Intelligibility: Minute-Long Lip-to-Speech](../beyond-intelligibility-minute-long-lip-to-speech/) (2026). Passage-level LLM correction carries the gains; the cascade, one-minute test set and content measures are standard; headline ratios omit AlignDiT.
- [Cascade-Free Mandarin Visual Speech Recognition via Semantic-Guided Cross-Representation Alignment](../cascade-free-mandarin-visual-speech-recognition-via-semantic-guided-cross-representation-alignment/) (2026). Mandarin lip reading at 20.38% CER on CMLR, level with SIFLip but double the 9.1% of a cited, omitted earlier model; the cascade-free design is not shown to beat cascades.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

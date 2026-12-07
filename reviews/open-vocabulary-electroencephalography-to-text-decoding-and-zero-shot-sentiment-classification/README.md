# Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification

Zhenhailong Wang, Heng Ji. AAAI 2022 (first public December 2021). DOI: [10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472); arXiv: [2112.02690](https://arxiv.org/abs/2112.02690)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent reading (ZuCo) | Reading or listening |  | ● Standard (No production.) |
| M02 Teacher signal | Sentence text; external SST labels | Stimulus text labels |  | ● Standard (No EEG-sentiment pairs.) |
| M03 Train / calibrate | Pooled 30 subjects; one seed | Per-subject or pooled |  | ● Standard (Test subjects in training.) |
| M04 Use-time act | Silent reading | Reading or listening |  | ● Standard (Perception only.) |
| M05 Sensing | ZuCo EEG bands, gaze-segmented | Research EEG |  | ● Standard (Word boundaries from gaze.) |
| M06 Decoding | Fine-tuned pretrained BART | Decoder from scratch (n-gram LM at most) | 16 of 23 | ● Standard (Gain teacher-forced only.) |
| M07 Runtime aids | No external LM | Lexicon or n-gram LM |  | ● Standard (Test decoding unstated.) |
| M08 Output | 50,265 BART tokens | Closed output set (no majority) | 10 of 23 | ● Standard (Sub-word or character output 12.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Read sentences; SR labels | Stimulus text |  | ● Standard (–) |
| M12 Evaluation | Teacher-forced; no noise control | Output without reference | 23 of 23 | ▼ Behind (Makin: free-running, noise control.) |
| M13 Hardware & limits | Offline, public data | Offline |  | ● Standard (EEG plus eye tracker.) |

</details>

## Verdict

The paper changed the decoder (M06), a pretrained BART fed by a learned EEG projection, and the output set (M08), BART's 50,265 tokens; both are standard, because the evidence for both is teacher-forced (Tables 3 to 6) [[1]](#ref-1). Its evaluation (M12) is behind: test text was scored with the reference tokens fed to the decoder, an evaluation bug the authors acknowledged in 2024 (p. 1) and Jo et al. traced [[2]](#ref-2), unlike Makin et al.'s free-running test [[3]](#ref-3). A reproduction of the same model on its own split of the paper's best task combination scores BLEU-1 11.6 with EEG and 11.8 when trained and tested on random numbers [[2]](#ref-2), against the reported 40.1 (Table 3). The headline BLEU, the entity matching and the sentiment F1 of 55.6 therefore measure BART continuing the true prefix, not EEG decoding. The first-open-vocabulary claim fails against character decoders tested on unseen sentences [[4]](#ref-4), [[5]](#ref-5).

## Against the field, component by component

### M06 Decoding: pretrained language model as the decoder

**Usual approach:** Before 2021-06, 16 of 23 prior brain-signal text decoders used a CTC decoder (8, seven from one EEG group [[6]](#ref-6)) or a closed-set classifier (8), trained from scratch with at most an n-gram language model [[4]](#ref-4) (Appendix). The paper fine-tunes BART behind a Transformer encoder on EEG features (Sec. 3.1).

**State of the art:** On ZuCo without teacher forcing, SemKey (2026) [later] reaches 29.56% 10-way sentence retrieval (chance 10%); its BLEU-1 of 21.30 (augmented references) is below the 22.01 of a baseline built on the target's design without teacher forcing, which retrieves at chance [[7]](#ref-7).

None of the 23 prior studies fine-tunes a pretrained language model as its decoder (Appendix); Brain2Word only re-weighted GPT-2's next-token scores toward decoded fMRI words [[8]](#ref-8). The design is new, but its benefit is not shown on EEG: the ablation (40.1 against 24.7 BLEU-1 without pretrained weights; Table 3) is teacher-forced, and a rerun gives 41.2 with teacher forcing, 11.6 without, 11.8 on random input (Table 2) [[2]](#ref-2). One seed (Appendix A). Standard.

### M08 Output: open-vocabulary token set

**Usual approach:** No majority before 2021-06: 10 of 23 priors emit a closed set (utterance or sentence classes 8, closed-lexicon words 2) [[3]](#ref-3), 12 emit characters or phones [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5), and Brain2Word steers GPT-2 [[8]](#ref-8) (Appendix).

**State of the art:** SemKey (2026) [later] recovers 2.71% of reference content words from EEG without teacher forcing and 0.04% from noise [[7]](#ref-7).

The claim "this is the first work using open vocabulary setting on brain-to-text decoding" (Section 1) fails against the Appendix: Brain2Char decoded characters on sentences absent from training (word error rates 25% to 120%) [[4]](#ref-4), as did Willett et al. [[5]](#ref-5). The examples (Table 4) and entity scores (Table 5) are teacher-forced; Jo et al.'s teacher-forced output for the movie-review sentence is the same for EEG and random input (Table 3) [[2]](#ref-2). Standard.

### M12 Evaluation: teacher forcing and input controls

**Usual approach:** All 23 priors produce test output without reference tokens (Appendix); Makin et al. fed back the previous predicted word and retrained on Gaussian noise [[3]](#ref-3), and Krishna et al. trained with teacher forcing but decoded by beam search [[6]](#ref-6), [[9]](#ref-9).

**State of the art:** ZuCo evaluation now runs free-running with a noise test and several seeds: SemKey (2026) [later] falls from 2.71% to 0.04% content recall under noise, while the baseline built on the target's design stays at 2.04% on both [[7]](#ref-7).

The authors note "There is an unintentional bug in the original evaluation code" (p. 1), and Jo et al. mark the original evaluation as teacher-forced (Tables 1-2) [[2]](#ref-2); the sentiment pipeline's only path feeds the reference ids (model_sentiment.py:132-133). Behind on the best comparable work: three earlier text decoders, all read [[3]](#ref-3), [[6]](#ref-6), [[9]](#ref-9), decoded from their own predictions, and Makin et al. added a noise control. The split is by unique sentence within each task (Sec. 4.1), as in 2 of 23 priors (Appendix), but ZuCo repeats sentences across tasks and datasets [[7]](#ref-7), so the pooled training set is not shown to exclude test sentences (inference).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading (ZuCo) | Reading or listening | – | standard |
| M02 Training-only supervision | Sentence text; external SST labels | Stimulus text labels | – | standard |
| M03 Training and adaptation | Pooled 30 subjects; one seed | Per-subject or pooled | – | standard |
| M04 Use-time action | Silent reading | Reading or listening | – | standard |
| M05 Sensors | ZuCo EEG bands, gaze-segmented | Research EEG | – | standard |
| M06 Processing and decoding | Fine-tuned pretrained BART | Decoder from scratch (n-gram LM at most) (confirmed 16) | 29.56% 10-way, no TF, 2026 [[7]](#ref-7) | standard |
| M07 Lexicon and LM | No external LM | Lexicon or n-gram LM | – | standard |
| M08 Output | 50,265 BART tokens | Closed output set (no majority) (confirmed 10) | Content recall 2.71% (noise 0.04%), no TF, 2026 [[7]](#ref-7) | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Read sentences; SR labels | Stimulus text | – | standard |
| M12 Evaluation | Teacher-forced; no noise control | Output without reference (confirmed 23) | Noise test, no TF, 2026 [[7]](#ref-7) | behind |
| M13 Device and cost | Offline, public data | Offline | – | standard |

## Where the claims outrun the evidence

- Headline: the rerun falls from 41.2 to 11.6 BLEU-1 without teacher forcing, a 72% relative drop (inference) [[2]](#ref-2).
- "The model can handle data from various subjects and materials" (Sec. 4.2): test subjects are also in training (Sec. 4.1).
- Sentiment: "more robust to noisy data" (Sec. 4.3), yet 54.4% of predictions are neutral against 30.0% true (Table 7); with a decoder trained without pretrained weights the pipeline labels every sentence neutral (precision 10.0, recall 33.3, accuracy 30.0; Tables 6-7; inference).
- Word boundaries come from eye-tracking fixations (Appendix B), a use-time eye-tracker requirement the paper does not discuss.

## What the field needs next

- M12: free-running outputs with random, shuffled-EEG and text-only floors over several seeds.
- M06: credit a pretrained decoder only by its gain over the noise floor, as in [[7]](#ref-7).
- M08: score test words and entities absent from training separately.
- M03 and M05: subject-held-out tests without gaze-defined word boundaries.

## Questions for the authors

- Which decoding produced Tables 3 to 5: teacher-forced argmax or beam search?
- What do the decoder and pipeline score on random or shuffled EEG?
- How many test sentences of the pooled model appear in another task's training set?
- What is the variance over seeds other than 312?
- What are the scores for held-out subjects?

## Appendix: literature search

Prior means first public before 2021-06; [concurrent] 2021-06 to 2022-06 (target first public 2021-12, arXiv v1); [later] after 2022-06. All three topics use one population and one setting: brain-signal language decoders from any recording modality (scalp EEG, MEG, fMRI, fNIRS, ECoG, sEEG, intracortical), whether the language was read, heard, produced, attempted or imagined. Population: 863 folders, 688 unique studies pattern match. Screened: every folder first public up to 2022-06: included 25 (23 prior; 2 [concurrent]: Moses et al. 2021, ECoG word classifier with n-gram Viterbi search, and a dual-channel fMRI image-caption decoder in Human Brain Mapping 2021); 251 excluded (no language-output decoder 168, review or perspective 38, isolated units 22, selection-based spelling 8, acoustic reconstruction 5, dataset or toolkit 5, non-brain signal 4, EEG as auxiliary input to text classifiers 1); 28 folders merged as versions or further reports; the target; 559 folders [later]; unclassified 0. Of the 23 prior studies, 8 come from Krishna et al. and 5 from the Chang laboratory; the wiki holds no earlier decoder by the target's authors. One prior study lies outside the ledger pattern and is added from the known-item check (Suppes et al. 1999, EEG closed-set sentence classification). Target's reference list: Makin et al., Herff et al. 2015 and Willett et al. are in the population; Sun et al. 2019 (fMRI, pairwise matching on unseen sentences) is described only through the target citation [[10]](#ref-10); Brain2Char, Brain2Word and the Krishna et al. series are not cited.

- M06, pretrained-language-model-brain-text-decoder. Inclusion rule: the population above; design compared: the decoding search. Ledger: 7,345 unique studies slot-filled; 688 unique studies pattern match. Prior designs (of 23): CTC sequence decoder 8, closed-set classification 8, phone or phoneme models with Viterbi search 3, attention encoder-decoder trained from scratch 3 (read; Krishna et al. 2019 also counted under CTC), recurrent character classifier 1, pretrained language model steered by decoded words 1 [[8]](#ref-8), pretrained language model fine-tuned as the decoder 0 (confirmed in the 6 sequence decoders read; pattern match for pretrained-language-model terms 3, none a fine-tuned decoder). Usual design: decoder trained from scratch, at most with an n-gram language model, 16 of 23 (screened; 2 read). Full-text scan (pretrained-language-model terms within 200 characters of brain-signal terms, whole wiki, reference lists removed): 6 hits up to 2022 (Brain2Word, the target, 4 encoding or denoising studies without a text decoder); 59 full-text-only folders in all years. Read: [[3]](#ref-3), [[6]](#ref-6), [[9]](#ref-9), [[4]](#ref-4), [[8]](#ref-8), [[5]](#ref-5); state of the art [[7]](#ref-7). Known-item recall 0.89 (missed: Suppes et al. 1999).
- M08, brain-text-output-vocabulary. Inclusion rule: the population above; design compared: the output set and whether it can emit words absent from training. Ledger: 3,268 unique studies slot-filled; 688 unique studies pattern match. Prior output sets (of 23): closed utterance or sentence classes 8, Krishna et al. characters or words 8 (characters confirmed in 1 read, pattern match in 3 more), phones 2 (counted as sub-word, like characters), words from a closed lexicon or sentence set 2, characters from intracranial signals 2, GPT-2 steered by decoded words 1. Usual design: none; closed 10 of 23 (screened; 1 read), characters or phones 12 of 23. Character output on sentences absent from training confirmed in 2 read priors. Read: [[3]](#ref-3), [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8); state of the art [[7]](#ref-7). Known-item recall 0.89.
- M12, brain-text-generation-test-controls. Inclusion rule: the population above; design compared: how test outputs are produced and controlled. Ledger: 6,960 unique studies slot-filled; 688 unique studies pattern match. Prior (of 23): test output without reference tokens 23 (screened by decoder class; 3 autoregressive text decoders read), teacher-forced test output 0, noise-input control 1 (read), permutation or shuffle null 2 and chance level stated 11 (pattern match over the 22 ledger-pattern studies), test on sentences absent from training 2 (read: Brain2Char, Willett et al.). Usual design: test output without reference tokens, 23 of 23. Behind: 3 comparable autoregressive text decoders, all read, meet the condition (Makin et al., Krishna et al. 2019, 2020); best comparable work [[3]](#ref-3). All years, pattern match in the population: teacher forcing 26, noise-input control 20, sentence-disjoint test 18, permutation or shuffle 225. Read: [[3]](#ref-3), [[6]](#ref-6), [[9]](#ref-9), [[4]](#ref-4), [[5]](#ref-5); state of the art [[7]](#ref-7); [later] reproduction [[2]](#ref-2). Known-item recall 0.89.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Target. arXiv v3 (2024-01-08) adds the authors' note on an evaluation-code bug. [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
2. <a id="ref-2"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Later; reproduction of the target with and without teacher forcing and with random inputs. [later] [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md)
3. <a id="ref-3"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). Prior; free-running encoder-decoder with a noise-input control. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md) [wiki: pmc-10560395-makin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
4. <a id="ref-4"></a>Sun, P., Anumanchipalli, G. K., Chang, E. F. “Brain2Char: a deep architecture for decoding text from brain recordings.” *Journal of Neural Engineering*, 2020, 17(6), 066015. doi:[10.1088/1741-2552/abc742](https://doi.org/10.1088/1741-2552/abc742). arXiv:[1909.01401](https://arxiv.org/abs/1909.01401). Prior; character output, unseen-sentence test. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings) [wiki: doi-10.1088-1741-2552-abc742](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abc742/article.md) [wiki: pmc-9591243-brain2char](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9591243-brain2char/article.md)
5. <a id="ref-5"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593(7858), 249-254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). Prior; intracortical character decoding. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-brain-to-text-communication-via-handwriting) [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md) [wiki: pmc-8163299-b2thand](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8163299-b2thand/article.md)
6. <a id="ref-6"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Prior; EEG character CTC and attention models, beam search at inference. [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
7. <a id="ref-7"></a>Wang, Y., Wang, H., Guo, Y., Yang, H., Li, X. “Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2603.03312](https://arxiv.org/abs/2603.03312). Later; state of the art on ZuCo without teacher forcing, with a noise-input test. [later] [wiki: arxiv-2603.03312](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03312/article.md)
8. <a id="ref-8"></a>Affolter, N., Egressy, B., Pascual, D., Wattenhofer, R. “Brain2Word: Decoding Brain Activity for Language Generation.” *arXiv preprint*, 2020. arXiv:[2009.04765](https://arxiv.org/abs/2009.04765). Prior; GPT-2 generation steered by decoded fMRI words. [wiki: arxiv-2009.04765](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.04765/article.md)
9. <a id="ref-9"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “EEG based Continuous Speech Recognition using Transformers.” *arXiv preprint*, 2020. arXiv:[2001.00501](https://arxiv.org/abs/2001.00501). Prior; EEG Transformer encoder-decoder with beam search and an external 4-gram LM. [wiki: arxiv-2001.00501-eegtransformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00501-eegtransformer/article.md)
10. <a id="ref-10"></a>Sun, J., Wang, S., Zhang, J., Zong, C. “Towards Sentence-Level Brain Decoding with Distributed Representations.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2019, 33, 7047-7054. doi:[10.1609/aaai.v33i01.33017047](https://doi.org/10.1609/aaai.v33i01.33017047). Prior; described through the target citation.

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
- [`components/M06/pretrained-language-model-brain-text-decoder.csv`](../../components/M06/pretrained-language-model-brain-text-decoder.csv): M06 topic "pretrained-language-model-brain-text-decoder", every candidate paper with its decision (7345 slot-filled, 688 pattern match, usual design in 16, 8 read in full)
- [`components/M08/brain-text-output-vocabulary.csv`](../../components/M08/brain-text-output-vocabulary.csv): M08 topic "brain-text-output-vocabulary", every candidate paper with its decision (3268 slot-filled, 688 pattern match, usual design in 10, 8 read in full)
- [`components/M12/brain-text-generation-test-controls.csv`](../../components/M12/brain-text-generation-test-controls.csv): M12 topic "brain-text-generation-test-controls", every candidate paper with its decision (6960 slot-filled, 688 pattern match, usual design in 23, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/) (2022). Self-attention (M06) standard: no attention-free baseline. Channel subset (M05) standard: 4 of 33 priors. Evaluation (M12) behind: 11.11% chance for 13 classes, no spread.
- [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/) (2022). Silent NATO code-word spelling (M04), closed-lexicon beam search (M07) and a hand-squeeze stop (M09) are standard; one participant, and >9,000 words only offline.
- [Imagined speech can be decoded from low- and cross-frequency intracranial EEG features](../imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features/) (2022). Adds low-frequency power (precedent: Pei 2011, Ikeda 2014) and phase-amplitude coupling (new) to imagined-speech ECoG decoding (M06); CFC effect unshown: 12 of 144 uncorrected tests.
- [Inner speech recognition through electroencephalographic signals](../inner-speech-recognition-through-electroencephalographic-signals/) (2022). M06 standard: LSTM decoders predate it (3 read; recurrent terms in up to 15 of 55 priors, pattern match). M12 standard; four-class trial counts exceed the inner-speech trials (inference).
- [Speech decoding from a small set of spatially segregated minimally invasive intracranial EEG electrodes with a compact and interpretable neural network](../speech-decoding-from-a-small-set-of-spatially-segregated-minimally-invasive-intracranial-eeg-electro/) (2022). One-shaft MI selection (M05), a frozen log-mel stage (M02) and the group's compact network (M06) are standard; 58% (bioRxiv v1; 55% in the journal) rests on one sEEG patient.
- [Synthesizing Speech from Intracranial Depth Electrodes using an Encoder-Decoder Framework](../synthesizing-speech-from-intracranial-depth-electrodes-using-an-encoder-decoder-framework/) (2022). Attention encoder-decoder for sEEG (M06) is standard: the design preceded it in EEG and video and the baseline is handicapped; evaluation (M12) is behind, with no null for r or MSE.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

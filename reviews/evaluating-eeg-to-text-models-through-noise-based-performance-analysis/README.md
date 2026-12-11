# Evaluating EEG-to-text models through noise-based performance analysis

Hyejeong Jo, Yiqian Yang, Juhyeok Han, Yiqun Duan, Hui Xiong, Won Hee Lee. Scientific Reports 16, 350 (2026; first public as arXiv 2405.06459, 2024-05). [doi:10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x) · [arXiv:2405.06459](https://arxiv.org/abs/2405.06459)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent reading of ZuCo sentences | Reading or listening |  | ● Standard (As ZuCo.) |
| M02 Teacher signal | Displayed sentence text | Stimulus text labels |  | ● Standard (As Wang and Ji.) |
| M03 Train / calibrate | Supervised, SGD, seed 42 | Supervised task only |  | ● Standard (One run per condition.) |
| M04 Use-time act | Silent natural reading | Reading or listening |  | ● Standard (Perception only.) |
| M05 Sensing | ZuCo EEG, 840 word-level features | Research EEG |  | ● Standard (As Wang and Ji.) |
| M06 Decoding | Wang and Ji encoder; BART, PEGASUS, T5 | Pretrained seq2seq decoder |  | ● Standard (One encoder family tested.) |
| M07 Runtime aids | Pretrained decoder, no external LM | Pretrained decoder prior |  | ● Standard (Prior alone yields fluent text.) |
| M08 Output | Sub-word tokens | Open-vocabulary tokens |  | ● Standard (Outputs ignore input.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Displayed sentences | Stimulus text |  | ● Standard (Cross-task overlap unaddressed.) |
| M12 Evaluation | Noise-input crossover, with and without teacher forcing | Output without reference tokens; no noise control | 31 of 36 | ▲ Ahead (Noise matches EEG; one run each.) |
| M13 Hardware & limits | Offline, public data | Offline |  | ● Standard (No online test.) |

</details>

## Verdict

At first public (arXiv, 2024-05) this was the first noise-input test of ZuCo EEG-to-text decoders: BART scored 13.7% BLEU-1 on EEG without teacher forcing against 14.2% when trained and tested on noise, and 39.3% against 39.7% with teacher forcing (Table 1) [[1]](#ref-1), with no earlier noise baseline for a ZuCo text decoder (Appendix); today the best ZuCo decoder that separates the two reaches 2.71% content recall on EEG against 0.04% on noise, a different measure from BLEU-1, on a sentence-disjoint split [[2]](#ref-2). The paper changed one component, the evaluation protocol, and it is ahead: none of the 36 earlier brain-signal language decoders pairs a noise-input control with a teacher-forced versus free-running comparison of one decoder (Appendix). Its central finding holds and was later confirmed: a 2026 study reports the three earlier ZuCo decoders, pooled, scoring identically on EEG and noise without teacher forcing [[2]](#ref-2). It overreaches in three places: it calls the noise baseline novel, crediting only the same group's concurrent MEG work and not a 2020 retrain-on-noise control [[3]](#ref-3), extends its verdict to "current approaches" from one encoder family, and states a threefold inflation that BLEU-1 does not reach for BART on the first task set or for T5. Its per-task split ignores ZuCo's cross-task sentence repeats [[2]](#ref-2).

## Against the field, component by component

### M12 Evaluation: test-output controls

**Usual approach:** 31 of 36 earlier brain-signal language decoders produce test output without reference tokens, by classification, CTC, beam search or free-running decoding [[4]](#ref-4), [[5]](#ref-5), and two of 36 add a no-brain-signal control: an ECoG decoder retrained on Gaussian noise [[3]](#ref-3) and fMRI null sequences decoded without brain data [[6]](#ref-6) (Appendix). The ZuCo line had left that default: Wang and Ji [[7]](#ref-7) and four followers including the same group's DeWave [[8]](#ref-8) report teacher-forced scores, 5 of 36.

**State of the art:** a [later] ZuCo decoder (2026), without teacher forcing, on a sentence-disjoint split and over several seeds, reaches 2.71% content recall on EEG against 0.04% on noise, while the pooled earlier models give 2.04% for both [[2]](#ref-2).

BART trained on EEG scores 13.9% BLEU-1 when its test input is replaced by noise, against 13.7% on EEG, and 39.3% either way with teacher forcing (Table 1): the output does not depend on the test input. Makin et al.'s noise-trained decoder fell to about 100% WER [[3]](#ref-3); here noise- and EEG-trained decoders coincide. The same group's [concurrent] NeuSpeech fed Gaussian noise to a MEG decoder (0.0 BLEU-1) and scored the Wang and Ji model on MEG at 9.21% free-running against 21.66% teacher-forced [[9]](#ref-9); as the authors state (Introduction), this paper extends that design to the EEG benchmark that carried the inflated numbers, correcting two same-group teacher-forced priors (Appendix).

Verdict: ahead, by design. The controls of [[3]](#ref-3) and [[6]](#ref-6) have no teacher-forced arm and [[7]](#ref-7) has no noise arm. Repetition: three decoders, two task sets, four input pairings, four noise types, one training run each, as the authors state (Methods, Training).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading of ZuCo sentences | Reading or listening | – | standard |
| M02 Training-only supervision | Displayed sentence text | Stimulus text labels | – | standard |
| M03 Training and adaptation | Supervised, SGD, seed 42 | Supervised task only | – | standard |
| M04 Use-time action | Silent natural reading | Reading or listening | – | standard |
| M05 Sensors | ZuCo EEG, 840 word-level features | Research EEG | – | standard |
| M06 Processing and decoding | Wang and Ji encoder; BART, PEGASUS, T5 | Pretrained seq2seq decoder | – | standard |
| M07 Lexicon and LM | Pretrained decoder, no external LM | Pretrained decoder prior | – | standard |
| M08 Output | Sub-word tokens | Open-vocabulary tokens | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Displayed sentences | Stimulus text | – | standard |
| M12 Evaluation | Noise-input crossover, with and without teacher forcing | Output without reference tokens; no noise control (31) | Recall 2.71% (noise 0.04%), no TF, 2026 [[2]](#ref-2) | ahead |
| M13 Device and cost | Offline, public data | Offline | – | standard |

## Where the claims outrun the evidence

- Priority (Appendix). The Abstract presents "a novel methodology that compares model performance on EEG data with that on noise inputs", while the Introduction presents it as an extension of the same group's MEG work [[9]](#ref-9); neither cites the earlier no-brain-signal controls [[3]](#ref-3), [[6]](#ref-6). What is new is the crossover with teacher forcing on ZuCo.
- Scope. The Conclusion states that "current approaches fail to extract meaningful information from brain signals", but every run uses Wang and Ji's encoder over 840 word-level features (Methods) and the noise-type tests use BART only (Table 4); raw-wave encoders such as [[8]](#ref-8) were not rerun. Wider support came later [[2]](#ref-2).
- Size of the inflation. The Results report teacher-forced scores "at least three times higher"; for BLEU-1 the ratio is 2.9 for BART and 2.6 for T5 on the first task set and 2.7 for T5 on the second (Table 1, Table 2) <!--calc-->.
- Metric integrity. Pegasus scores 8.5% BLEU-1 with ROUGE-1 precision, recall and F of 0.0 (Table 1); any unigram match earning BLEU-1 also earns ROUGE-1, so that column is a scoring failure, yet it enters the claim of no significant difference across all metrics and models (Table 1 footnote).
- Split. Sentences are split "for each reading task" (Methods) while the task sets combine SR v1.0 and NR v1.0 with TSR v1.0 or NR v2.0, and ZuCo repeats text across reading paradigms and source datasets [[2]](#ref-2). Earlier brain-to-text work tested on sentences absent from training [[10]](#ref-10), [[11]](#ref-11); the paper recommends this (Best practices) without showing its combined split meets it.

## What the field needs next

- M12: a train-on-noise run and a swapped-test-input run for every EEG-to-text result, over several seeds, with signal use claimed only beyond the seed spread.
- M12: ZuCo splits that are sentence-disjoint across the combined tasks, with repeated sentences pooled into training, as in [[2]](#ref-2).
- M06: the same crossover on raw-wave and contrastive encoders such as [[8]](#ref-8).
- M07: the language-prior-only null decoding of [[6]](#ref-6) applied to ZuCo seq2seq decoders.

## Questions for the authors

- How many test sentences in each combined task set occur in training under another reading task?
- Why does Pegasus give 8.5% BLEU-1 with 0.0 ROUGE-1, and do the significance statements change without those rows?
- Do EEG and noise rows still coincide under greedy decoding, without the repetition penalty of 5?

## Appendix: literature search

Window: prior = first public before 2023-11; [concurrent] 2023-11 to 2024-11 (target first public 2024-05, arXiv:2405.06459v1); [later] after 2024-11. The Scientific Reports Tables 1-2 match arXiv v1 Tables 2-3 to rounding.

- M12, eeg-to-text-noise-input-control. Inclusion rule: brain-signal language decoders from any recording modality (scalp EEG, MEG, fMRI, fNIRS, ECoG, sEEG, intracortical) with multi-word output, whether the language was read, heard, produced, attempted or imagined; versions merged; design compared: how test outputs are produced and controlled (teacher-forced versus free-running output, noise-input control, and both on one decoder); data-augmentation noise is not an input control. Slot-filled: 6,960 unique studies; population 863 records, 688 unique studies keyword match. Every record has a decision for this review: include 31, merged as versions 36, exclude 283, [concurrent] 97, [later] 413, target 3. Prior population: 32 unique studies in the collection plus 4 ZuCo decoders cited by the target with no source text (DeWave [[8]](#ref-8), UniCoRN, CSCL, BELT): 36. Design counts (of 36): test output without reference tokens 31 (screened by decoder class; 3 autoregressive text decoders read [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5)); teacher-forced test output 5 (Wang and Ji [[7]](#ref-7) and DeWave confirmed, 3 as cited by the target); no-brain-signal control 2 (noise input [[3]](#ref-3), language-model-only null [[6]](#ref-6), both read; absent in 32, unclassified 2); test on sentences absent from training confirmed in [[10]](#ref-10) and [[11]](#ref-11); no-brain-signal control with a teacher-forced versus free-running comparison 0. Same-group priors: 2 (DeWave, BELT), both teacher-forced. Usual design: output without reference tokens, no noise control, 31 of 36 (confirmed). State of the art [[2]](#ref-2). [Concurrent] same-group work with the design on MEG: [[9]](#ref-9). Read in full besides the target: [[3]](#ref-3), [[6]](#ref-6), [[7]](#ref-7), [[9]](#ref-9), [[2]](#ref-2). Known-item recall over the decoders the target cites that are in the collection: 7 of 7 (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Target. First public as arXiv:2405.06459v1 (2024-05-10), "Are EEG-to-Text Models Working?"; published online 2025-12-01. [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md)
2. <a id="ref-2"></a>Wang, Y., Wang, H., Guo, Y., Yang, H., Li, X. “Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2603.03312](https://arxiv.org/abs/2603.03312). Later; ZuCo without teacher forcing, sentence-disjoint split, several seeds, noise-input test. [later] [wiki: arxiv-2603.03312](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03312/article.md)
3. <a id="ref-3"></a>Makin, J. G., Moses, D. A., Chang, E. F. “Machine translation of cortical activity to text with an encoder-decoder framework.” *Nature Neuroscience*, 2020, 23(4), 575-582. doi:[10.1038/s41593-020-0608-8](https://doi.org/10.1038/s41593-020-0608-8). Prior; free-running ECoG encoder-decoder with a retrain-on-noise control. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/machine-translation-of-cortical-activity-to-text-with-an-encoder-decoder-framework) [wiki: doi-10.1038-s41593-020-0608-8](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-020-0608-8/article.md) [wiki: pmc-10560395-makin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560395-makin/article.md)
4. <a id="ref-4"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). Prior; EEG attention model trained with teacher forcing, beam search at inference. [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
5. <a id="ref-5"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “EEG based Continuous Speech Recognition using Transformers.” *arXiv preprint*, 2020. arXiv:[2001.00501](https://arxiv.org/abs/2001.00501). Prior; EEG Transformer encoder-decoder with beam search and an external 4-gram LM. [wiki: arxiv-2001.00501-eegtransformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00501-eegtransformer/article.md)
6. <a id="ref-6"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26, 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). Prior; fMRI language decoder tested against language-model-only null sequences. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
7. <a id="ref-7"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior; the model the target re-runs; teacher-forced evaluation code. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
8. <a id="ref-8"></a>Duan, Y., Zhou, J., Wang, Z., Wang, Y., Lin, C. “DeWave: Discrete EEG Waves Encoding for Brain Dynamics to Text Translation.” *Advances in Neural Information Processing Systems 36 (NeurIPS 2023)*, 2023. arXiv:[2309.14030](https://arxiv.org/abs/2309.14030). Prior; same-group raw-wave ZuCo decoder, teacher-forced evaluation.
9. <a id="ref-9"></a>Yang, Y., Duan, Y., Zhang, Q., Jo, H., Zhou, J., Lee, W. H., et al. “NeuSpeech: Decode Neural signal as Speech.” *arXiv preprint*, 2024. arXiv:[2403.01748](https://arxiv.org/abs/2403.01748). Concurrent, same group; MEG decoder with a Gaussian-noise input baseline and the Wang and Ji model with and without teacher forcing. [concurrent] [wiki: arxiv-2403.01748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.01748/article.md)
10. <a id="ref-10"></a>Sun, P., Anumanchipalli, G. K., Chang, E. F. “Brain2Char: a deep architecture for decoding text from brain recordings.” *Journal of Neural Engineering*, 2020, 17(6), 066015. doi:[10.1088/1741-2552/abc742](https://doi.org/10.1088/1741-2552/abc742). arXiv:[1909.01401](https://arxiv.org/abs/1909.01401). Prior; character output, unseen-sentence test. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings) [wiki: doi-10.1088-1741-2552-abc742](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-abc742/article.md) [wiki: pmc-9591243-brain2char](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9591243-brain2char/article.md)
11. <a id="ref-11"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593(7858), 249-254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). Prior; intracortical character decoding tested on sentences never trained on. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-brain-to-text-communication-via-handwriting) [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md) [wiki: pmc-8163299-b2thand](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8163299-b2thand/article.md)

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
- [`components/M12/eeg-to-text-noise-input-control.csv`](../../components/M12/eeg-to-text-noise-input-control.csv): M12 topic "eeg-to-text-noise-input-control", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

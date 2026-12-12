# Semantic reconstruction of continuous language from MEG signals

Wang B, Xu X, Zhang L, Xiao B, Wu X, Chen J. ICASSP 2024, 2024. [doi:10.1109/ICASSP48485.2024.10448281](https://doi.org/10.1109/ICASSP48485.2024.10448281) [arXiv:2309.07701](https://arxiv.org/abs/2309.07701)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to audiobooks | Listening |  | ● Standard (Perception task; healthy native listeners.) |
| M02 Teacher signal | GPT embeddings in word time slots | Text labels |  | ● Standard (Contrastive brain-to-representation objective as in Défossez et al.; text-model target instead of speech features.) |
| M03 Train / calibrate | 3 listeners pooled, subject layer | Per-subject or pooled |  | ● Standard (Subject layer from Défossez et al.; its benefit rests on test-session stopping and no repeated runs.) |
| M04 Use-time act | Perception only | Perception |  | – Not applicable (Offline listening study.) |
| M05 Sensing | 275-channel MEG, 4 Hz low-pass | Laboratory MEG or EEG |  | ● Standard (Dataset as released; 4-Hz band chosen in a pilot study.) |
| M06 Decoding | Conv module, subject layer, contrastive | Recogniser on text labels | 2 of 2 | ● Standard (Module, subject layer and contrastive training from Défossez et al. 2022; gain over ridge baselines not matched in stopping rule.) |
| M07 Runtime aids | GPT continuations ranked against MEG embeddings; true word times | Fixed sentence set | 2 of 2 | ● Standard (Route of Tang et al. (fMRI) moved to MEG with true instead of predicted word times; first such result for listened MEG or EEG; 20.8% of windows significant; model stopped on test loss.) |
| M08 Output | Open-vocabulary word sequences | Fixed-set text |  | ● Standard (Output form of Tang et al. (fMRI); first for listened MEG or EEG.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Transcript with word onsets and offsets | Stimulus transcripts |  | ● Standard (Word timing from the dataset annotation, also used at test.) |
| M12 Evaluation | Held-out session and nulls; test-loss stopping; no repeats | Test text seen in training | 2 of 2 | ● Standard (Null protocol of Tang et al.; test-session stopping and no repeated runs leave the 0.004 lead and the subject-layer conclusion unsupported.) |
| M13 Hardware & limits | Laboratory MEG, offline | Laboratory |  | – Not applicable (Offline study.) |

</details>

## Verdict

In September 2023 this paper [[1]](#ref-1) gave the first open-vocabulary text for held-out speech from listened MEG or EEG (an earlier EEG decoder did so for reading [[2]](#ref-2)), where the 2 earlier listened-EEG text decoders recognise 9 sentences seen in training [[3]](#ref-3), [[4]](#ref-4) (Appendix), but it leads brain-free text by 0.004 BERTScore (0.816 against 0.812, Table 2), against 0.018 to 0.022 for the fMRI decoder it adapts [[5]](#ref-5); today a [later] MEG decoder reports 0.81 against 0.79 for noise inputs (0.77 for random words) on another dataset, with word onsets given [[6]](#ref-6)<!--calc-->. Counting precedents from any signal, every changed component is standard: the search is Tang et al.'s fMRI route with true word times, the decoder builds on Défossez et al. [[7]](#ref-7), the null is Tang et al.'s. The comparison with fMRI in the abstract fails, because the paper's own null (0.812) exceeds the 0.810 it quotes for fMRI (Sec. 4.2). Early stopping on the test session with no repeated runs (Sec. 3.3) selected the model behind both the 0.004 lead and the subject-layer claim, and decoding without known word timings, which the authors flag (Sec. 4.2), is not shown.

## Against the field, component by component

### M07 Lexicon and language model: the fMRI language-model search moved to MEG

**Usual approach:** Both earlier listened-speech text decoders from scalp EEG or MEG recognise a fixed 9-sentence set, by CTC without [[3]](#ref-3) or with an external language model [[4]](#ref-4) (Appendix); language models in heard-speech decoding date to ECoG [[8]](#ref-8). Here GPT proposes continuations over 3,660 words, ranked against embeddings reconstructed from MEG (Sec. 2.2, 3.3).

**State of the art:** Jayalath et al. (2025, [later]) reach BERTScore 0.81 against 0.79 for noise inputs and 0.77 for random selection (one listener, 250-word set, word onsets given); higher scores of earlier MEG preprints do not beat random words [[6]](#ref-6).

The route is Tang et al.'s, where "a language model (LM) proposes continuations for each sequence and the encoding model scores the likelihood" [[5]](#ref-5), with the GPT from their weights (Sec. 3.2); here true word onsets and offsets are given (Sec. 2.2) where Tang et al. predict word times. Counting fMRI as for the other components, the verdict is standard; what is new is a result, text for unseen listened speech from MEG, which no earlier EEG or MEG text decoder produced (Appendix), and a narrow one: 20.8% of windows beat the null, against 72–82% of time-points in fMRI [[5]](#ref-5). All 24 test trials of the 3 listeners beat their nulls (Table 2), unlikely from an epoch choice alone<!--calc-->, but the 0.004 lead comes from a model stopped on test loss with no repeated runs (Sec. 3.3). Of 12 such decoders to November 2025, one other scores language-model candidates against MEG [[6]](#ref-6) (Appendix).

### M06 Processing and decoding: contrastive reconstruction of word embeddings

**Usual approach:** The 2 earlier listened-speech text decoders train a recogniser on text labels (Appendix); this paper regresses GPT embeddings from MEG contrastively, on the module of Défossez et al. [[7]](#ref-7) (Sec. 2.1).

**State of the art:** d'Ascoli et al. (2025, [later]) retrieve words against T5 embeddings from these same recordings among others, up to 37% top-10 with 250 candidate words [[9]](#ref-9).

Défossez et al. train "five blocks of three convolutional layers" on a subject layer contrastively [[7]](#ref-7); only the GPT target is new. Verdict: standard. The gain over linear decoding, 30.0 against 17.2 top-10 at 3 s (Table 1), is unmatched: the network stops on test loss, the ridge model on cross-validation (Sec. 3.3). Each word's embedding fills its time slot (Sec. 3.2), so segment correlations can carry word timing as well as meaning, with no control keeping the timing but swapping words; a [later] analysis found that timing cues alone reproduce most of the gains of d'Ascoli et al. [[10]](#ref-10).

### M12 Evaluation: test-session stopping and the subject-layer claim

**Usual approach:** Both earlier listened-speech text decoders test on training sentences with no brain-free control (Appendix); this paper holds out a session with 500 language-model-only nulls per trial (Sec. 3.4.2), as Tang et al. did [[5]](#ref-5).

**State of the art:** Jayalath et al. (2025, [later]) give standard errors, noise and random baselines, and a validation session [[6]](#ref-6).

Training stops when loss stalls "in the testing set" (Sec. 3.3), and no table gives repeated runs, whereas the module's source reports spread over three initialisations [[7]](#ref-7). The abstract's claim that it leverages "both subject-specific and subject-shared information" rests on 0.816 against 0.815 BERTScore without the subject layer (Table 2) and top-10 gains of 3.7 and 5.6 points at 3 s, while rank accuracy at 3 s favours the subject-specific network, 90.7 against 90.3, level at 5 and 10 s (Table 1)<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to audiobooks | Listening | – | standard |
| M02 Training-only supervision | GPT embeddings in word time slots | Text labels | – | standard |
| M03 Training and adaptation | 3 listeners pooled, subject layer | Per-subject or pooled | – | standard |
| M04 Use-time action | Perception only | Perception | – | not applicable |
| M05 Sensors | 275-channel MEG, 4 Hz low-pass | Laboratory MEG or EEG | – | standard |
| M06 Processing and decoding | Conv module, subject layer, contrastive | Text labels, of 2 prior (2) | – | standard |
| M07 Lexicon and LM | GPT continuations ranked against MEG embeddings; true word times | Fixed sentence set, of 2 prior (2) | – | standard |
| M08 Output | Open-vocabulary word sequences | Fixed-set text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Transcript with word onsets and offsets | Stimulus transcripts | – | standard |
| M12 Evaluation | Held-out session and nulls; test-loss stopping; no repeats | Seen test text, no null, of 2 prior (2) | – | standard |
| M13 Device and cost | Laboratory MEG, offline | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- "Higher than" the fMRI work's 0.810 (Sec. 4.2): Tang et al.'s null is 0.7899 and their listeners score 0.8077 to 0.8116 [[5]](#ref-5), so the margin here is about a fifth of theirs<!--calc-->.
- Lower window accuracy is put down to spatial resolution (Sec. 4.2), untested, while hours per listener (about 10 against 16 [[5]](#ref-5)) and corpus also differ.

## What the field needs next

- M07: word times predicted from MEG, with nulls on the same times.
- M12: a validation session for stopping, several seeds, per-listener BERTScore.
- M06: other words' embeddings in the true word slots, to bound what timing explains.

## Questions for the authors

- Which data chose the 4-Hz band (a pilot study, Sec. 3.2) and the 0.25-s shift?
- How many runs stand behind each row of Tables 1 and 2?

## Appendix: literature search

Window: prior = first public before 14 Mar 2023; [concurrent] 14 Mar 2023 to 14 Mar 2024; [later] after (target arXiv:2309.07701v1, 14 Sep 2023).

- M07 listened-speech-noninvasive-text-decoding-language-model. Inclusion rule: decoders of listened speech from scalp EEG or MEG whose output is generated language or acoustic speech; closed-set classification or retrieval, envelope reconstruction, attention and match-mismatch tasks, reading, production, silent or imagined speech, intracranial and fMRI recordings, datasets, reviews and neurophysiology excluded; versions merged by title; every work the target cites screened by the same rule. Slot-filled 7,345 unique studies scanned; keyword matches 95 unique studies (main text); 352 records, all decided. Krishna et al. (arXiv 2001.00501) excluded here as production (spoken sentences, Sec. 3); Wang and Ji (EEG, open-vocabulary text, December 2021) [[2]](#ref-2) excluded as reading. Prior: 3 unique studies, 2 with text output [[3]](#ref-3), [[4]](#ref-4), both on 9 sentences seen in training. Designs among the 2: no external language model 1, external language model in the beam 1, language-model continuations scored against brain-derived word features 0 (confirmed). Cross-signal priors of the same route: Tang et al. (fMRI, bioRxiv 2022-09) [[5]](#ref-5); language model in heard-speech decoding: [[8]](#ref-8). [concurrent]: 2 studies (one text decoder, March 2024). Topic-table labels to November 2025: language-model candidates scored against brain features 2 of 12 text decoders (this paper and [[6]](#ref-6)). Whole-collection keyword check (main text; beam search, language model, EEG or MEG, listening terms): 64 records; the 9 unique studies first public before the target, read at the matching passage, include none from scalp EEG or MEG that scores language-model continuations against brain features, and one from fMRI [[5]](#ref-5). Read at the deciding passages: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8), [[2]](#ref-2), [[6]](#ref-6). Known-item recall 1.0 (4 of 4).
- M06 listened-speech-noninvasive-text-decoding-route. Inclusion rule: the same population and window as M07. Slot-filled 7,345 unique studies scanned; keyword matches 95 unique studies (main text). Designs among the 2 prior text decoders: recogniser trained on text labels 2, contrastive reconstruction of language-model embeddings 0; outside the population, the brain module and subject layer: [[7]](#ref-7) (listened MEG and EEG, segment retrieval, prior). State of the art: [[9]](#ref-9). Read at the deciding passages: [[7]](#ref-7), [[3]](#ref-3), [[4]](#ref-4), [[9]](#ref-9). Known-item recall 1.0 (4 of 4).
- M12 listened-speech-text-generation-test-controls. Inclusion rule: the same population and window as M07. Slot-filled 7,345 unique studies scanned; keyword matches 95 unique studies (main text); 356 records, all decided. Designs among the 2 prior text decoders: test text present in training without a brain-free control 2, held-out text with a language-model-only null 0, repeated runs 0; cross-signal prior of the null: [[5]](#ref-5). Read at the deciding passages: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7), [[10]](#ref-10), [[6]](#ref-6). Known-item recall 1.0 (4 of 4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 2190-2194. doi:[10.1109/ICASSP48485.2024.10448281](https://doi.org/10.1109/ICASSP48485.2024.10448281). arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). Target. First public as arXiv:2309.07701v1 (14 Sep 2023). [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
2. <a id="ref-2"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022. arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
3. <a id="ref-3"></a>Krishna, G., Han, Y., Tran, C., Carnahan, M., Tewfik, A. H. “State-of-the-art Speech Recognition using EEG and Towards Decoding of Speech Spectrum From EEG.” *arXiv preprint*, 2019. arXiv:[1908.05743](https://arxiv.org/abs/1908.05743). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/state-of-the-art-speech-recognition-using-eeg-and-towards-decoding-of-speech-spectrum-from-eeg) [wiki: arxiv-1908.05743-eegasr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.05743-eegasr/article.md)
4. <a id="ref-4"></a>Krishna, G., Tran, C., Carnahan, M., Tewfik, A. H. “Understanding effect of speech perception in EEG based speech recognition systems.” *arXiv preprint*, 2020. arXiv:[2006.01261](https://arxiv.org/abs/2006.01261). [wiki: arxiv-2006.01261-eegsep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2006.01261-eegsep/article.md)
5. <a id="ref-5"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). First public on bioRxiv (doi:10.1101/2022.09.29.509744); cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md)
6. <a id="ref-6"></a>Jayalath, D., Landau, G., Parker Jones, O. “Unlocking Non-Invasive Brain-to-Text.” *arXiv preprint*, 2025. arXiv:[2505.13446](https://arxiv.org/abs/2505.13446). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/unlocking-non-invasive-brain-to-text) [wiki: arxiv-2505.13446](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.13446/article.md)
7. <a id="ref-7"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Cited by the target as [22] (arXiv version). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
8. <a id="ref-8"></a>Moses, D. A., Mesgarani, N., Leonard, M. K., Chang, E. F. “Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity.” *Journal of Neural Engineering*, 2016, 13(5), 056004. doi:[10.1088/1741-2560/13/5/056004](https://doi.org/10.1088/1741-2560/13/5/056004). Cited by the target as [2]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human) [wiki: pmc-5031534-nsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5031534-nsr/article.md)
9. <a id="ref-9"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md)
10. <a id="ref-10"></a>Jayalath, D., Parker Jones, O. “Removing Timing Shortcuts Improves Non-Invasive Brain-to-Text.” *arXiv preprint*, 2026. arXiv:[2609.40359](https://arxiv.org/abs/2609.40359). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/removing-timing-shortcuts-improves-non-invasive-brain-to-text) [wiki: arxiv-2609.40359-b2t-shortcuts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.40359-b2t-shortcuts/article.md)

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
- [`components/M06/listened-speech-noninvasive-text-decoding-route.csv`](../../components/M06/listened-speech-noninvasive-text-decoding-route.csv): M06 topic "listened-speech-noninvasive-text-decoding-route", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M07/listened-speech-noninvasive-text-decoding-language-model.csv`](../../components/M07/listened-speech-noninvasive-text-decoding-language-model.csv): M07 topic "listened-speech-noninvasive-text-decoding-language-model", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/listened-speech-text-generation-test-controls.csv`](../../components/M12/listened-speech-text-generation-test-controls.csv): M12 topic "listened-speech-text-generation-test-controls", every candidate paper with its decision (7345 slot-filled, 95 pattern match, usual design in 2, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

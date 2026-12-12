# A Continuous Silent Speech Recognition System for AlterEgo, a Silent Speech Interface

Eric J. Wadkins. Master of Engineering thesis, Massachusetts Institute of Technology, 2019. [hdl:1721.1/123121](https://hdl.handle.net/1721.1/123121)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Self-recorded digit and 20-word sentence sets | Recorded sentence data |  | ● Standard |
| M02 Teacher signal | Word sequences without alignment | Word or phoneme labels |  | ● Standard |
| M03 Train / calibrate | Per user and session | Per-speaker training |  | ● Standard |
| M04 Use-time act | Described as without visible movement; not measured | Mouthed articulation |  | ✕ Not reported |
| M05 Sensing | Eight face and neck electrodes, 250 Hz | Facial and neck sEMG |  | ● Standard |
| M06 Decoding | CNN over 1-s windows with CTC | Hidden Markov models, of 15 classified earlier | 11 of 8,995 | ● Standard |
| M07 Runtime aids | Bigram and trigram rescoring of the n-best list | n-gram model or grammar |  | ● Standard |
| M08 Output | Text | Text |  | ● Standard |
| M09 Confirmation | No real-time results | Offline scoring |  | – Not applicable |
| M10 Correction | None | None |  | – Not applicable |
| M11 Eval reference | Prompted sentences | Prompted sentences |  | ● Standard |
| M12 Evaluation | Unseen test sentences; language model counted on them | Held-out sentences and independent language model |  | ✕ Not reported |
| M13 Hardware & limits | User count not stated; ALS and MS data only in a concurrent paper | One to ten speakers |  | ✕ Not reported |

</details>

## Verdict

The headline has no shared measure with earlier or later work: 14.8-16.4% error without and 10.7-11.4% with a language model on unseen 3-6-word sentences from a 20-word vocabulary, tested in the training session [[1]](#ref-1), against 8.9% word error on mouthed phrases over a 2200-word vocabulary before it [[2]](#ref-2) and 12.2% on open-vocabulary mouthed EMG today [[3]](#ref-3). The one changed component, CTC sentence decoding, is standard: CTC decoded silent lip video in 2016 [[4]](#ref-4) and audible murmurs from a microphone plus one EMG channel in 2017 [[5]](#ref-5), and 11 of 15 classified earlier sentence recognizers used hidden Markov models (Appendix). Its gain is internal: CTC beats the thesis's own word classifier on all four datasets. The language model affects the 10.7%, whose n-gram counts must include the 50 test sentences to yield its gain (Secs. 3.2.3, 4.3), while test-set evaluation during training affects every reported value. Articulation without visible movement is asserted rather than measured, and the number of users goes unstated (Sec. 3.2.3), so generalization stays open, as the author concedes (Sec. 5.3).

## Against the field, component by component

### M06 Decoding: sentence decoding objective

**Usual approach:** Of 21 earlier silent sentence or phrase recognizers on non-video sensors, alone or with lip video (Appendix), 15 can be classified: 11 decode with hidden Markov models, as in the mouthed-EMG systems of Deng et al. [[6]](#ref-6) and Meltzner et al. [[2]](#ref-2), 2 classify whole phrases and 1 uses CTC [[5]](#ref-5); the thesis replaces both the hidden Markov model and its lineage's trigger-segmented word classifier (92.01% on isolated digits [[7]](#ref-7)) with a CNN over 1-s windows trained with CTC.

**State of the art:** The best silent-EMG sentence result in 2024 is 12.2% word error on the open-vocabulary Gaddy benchmark with CTC and language-model rescoring [[3]](#ref-3); mouthed speech on an open vocabulary shares no scale with 14.8-16.4% on 20 words.

The within-paper comparison is label-matched. CTC lowers the error from 17.3% to 11.5% on the 10-word set and from 26.2% to 14.8% on the 20-word set (Table 5.1), 43.5% relative on the latter <!--calc-->. At 102.4 words per minute the 20-word set exceeds the classifier's stated 40-word ceiling (Sec. 5.1), so that gap partly measures a baseline out of range.

The objective is a transplant. Elmahdy and Morsy's CTC model decodes murmurs at 12 dB mainly from a close-talk microphone (9.44% word error alone, 8.44% with one EMG channel) [[5]](#ref-5),, and hidden Markov models decoded continuous silent EMG at 11.2% mean word error for six speakers [[6]](#ref-6). The thesis is the earliest in this population to train CTC on EMG alone (Appendix), a candidate first demonstration, but without the repetition across users or sessions that ahead requires. Verdict: standard.

### M12 Evaluation: language model and selection on the test sentences

**Usual approach:** Meltzner et al. label the grammar built from their corpus-generation rules (5.8% word error) an upper bound and adopt one at 6.8% [[2]](#ref-2), and Deng et al. reserve a 199-sentence validation set [[6]](#ref-6).

**State of the art:** The best current result, from 2024, selects models on a validation split and scores sentences absent from training [[3]](#ref-3); the thesis meets the second (150 training and 50 test sentences, Sec. 3.2.3).

The language model halves a hypothesis's probability for each bigram or trigram absent from counts over "the sentences in the dataset of interest" (Sec. 4.3). Because the sentences were built to share very few bigrams (Sec. 3.2.3), counts from the training sentences alone would penalize correct test transcripts, so we infer that the 4.1-point gain comes from the 50 test sentences being counted; the 10.7% is then an upper bound of the kind Meltzner et al. label as such. The thesis also evaluates test sets during training (Sec. 3.3) without saying how the reported epoch was chosen, and its two "final" values without the language model, 14.8% (Table 5.1) and 16.4% (Sec. 4.3), suggest a choice among epochs. This undoes 10.7% as a held-out result and the claim that the language model cuts error by 4-15% (Sec. 4.3); no reported figure is free of test-set monitoring, and 16.4% is the conservative one.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Self-recorded digit and 20-word sentence sets | Recorded sentence data | – | standard |
| M02 Training-only supervision | Word sequences without alignment | Word or phoneme labels | – | standard |
| M03 Training and adaptation | Per user and session | Per-speaker training | – | standard |
| M04 Use-time action | Described as without visible movement; not measured | Mouthed articulation | – | not reported |
| M05 Sensors | Eight face and neck electrodes, 250 Hz | Facial and neck sEMG | – | standard |
| M06 Processing and decoding | CNN over 1-s windows with CTC | Hidden Markov models, of 15 classified earlier (11) | – | standard |
| M07 Lexicon and LM | Bigram and trigram rescoring of the n-best list | n-gram model or grammar | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | No real-time results | Offline scoring | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted sentences | Prompted sentences | – | standard |
| M12 Evaluation | Unseen test sentences; language model counted on them | Held-out sentences and independent language model | – | not reported |
| M13 Device and cost | User count not stated; ALS and MS data only in a concurrent paper | One to ten speakers | – | not reported |

## Where the claims outrun the evidence

- The 20-word result has two value pairs: 14.8% and 10.7% (Sec. 4.2.3, Table 5.1) and 16.4% and 11.4% (Sec. 4.3). The 345.8 bits per minute uses 10.7%; 14.8% gives 316.3 <!--calc-->.
- "this action does not result in any sound or visible movement" (Sec. 1.2.2) rests on instructions, although the thesis notes that lip-movement EMG overlaps the band of internal articulation (Sec. 3.1.1).
- ALS and MS users are said to have transcribed a small vocabulary accurately (Sec. 1.1), with no data given; patient data appear in the [concurrent] same-group study, which classifies 15 whole sentences [[8]](#ref-8).

## What the field needs next

- M04: record video or audio with the electrodes and score trials with and without detectable movement.
- M12: count n-grams without the test sentences, select checkpoints on a validation block, and test several users and sessions.
- M06: compare CTC and an HMM decoder on the same recordings.

## Questions for the authors

- How many users and sessions does each dataset have?
- What is the 20-word error with the test sentences removed from the n-gram counts?
- Which epoch produced each value in Table 5.1, and how was it chosen?
- How were the 10-word set's samples split, given the stated aim of transcribing unseen sentences (Sec. 3.2.2)?

## Appendix: literature search

- **M06 wearable-silent-sentence-decoding.** Inclusion rule: sentence or phrase recognition from silently articulated speech (mouthed, murmured or described as internal articulation) with body-worn or contact non-video sensors, alone or with lip video; one decoder label per earlier study from its method passage (hidden Markov model decoding, CTC, attention sequence-to-sequence, whole-phrase classification); dated against the thesis's DSpace deposit (2019-12; thesis dated June 2019): prior before 2019-06, [concurrent] 2019-06 to 2020-06; lip video, imagined speech, overt-only and synthesis-only studies and isolated-word classifiers are excluded; versions count once. Keyword matches: 54 unique studies (slot-filled 7,345). Population: the 71 candidates of the topic table merged by title, plus three additions (Elmahdy and Morsy 2017 from a CTC keyword check over the collection; Wand and Schultz 2011, cited by the thesis; Meltzner et al. 2018). Earlier included studies: 21; with source text 15: hidden Markov model decoding 11, whole-phrase classification 2, CTC 1 (Elmahdy and Morsy 2017, audible murmur with a microphone; boundary case), decoder not named 1; no source text 6. [concurrent]: 1 (Kapur et al. 2020, same group, whole-sentence classification, no source text) [[8]](#ref-8); [later]: 24. Excluded among the target's citations: AlterEgo 2018 (isolated words), Jorgensen et al. 2003 (isolated words), Anumanchipalli et al. 2019 (ECoG, overt), Brumberg et al. 2010 (review), EMG-UKA corpus (dataset); also excluded: Toth et al. 2009 (synthesis only), Wand and Schultz 2014 (audible EMG only). Tier: confirmed. Read at the method or result passage: [[7]](#ref-7), [[5]](#ref-5), [[2]](#ref-2), [[6]](#ref-6), [[4]](#ref-4); state of the art [[3]](#ref-3). Known-item recall of the keyword population: 0.5 (1 of 2 sentence recognizers cited by the thesis and in the collection; Wand and Schultz 2011 added).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wadkins, E. J. “A Continuous Silent Speech Recognition System for AlterEgo, a Silent Speech Interface.” *Massachusetts Institute of Technology*, 2019. <https://hdl.handle.net/1721.1/123121> Target. MEng thesis dated June 2019, deposited in DSpace@MIT. [wiki: oa-W2992647453](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2992647453/article.md)
2. <a id="ref-2"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Development of sEMG sensors and algorithms for silent speech recognition.” *Journal of Neural Engineering*, 2018, 15(4), 046031. doi:[10.1088/1741-2552/aac965](https://doi.org/10.1088/1741-2552/aac965). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition) [wiki: doi-10.1088-1741-2552-aac965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aac965/article.md)
3. <a id="ref-3"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition) [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
4. <a id="ref-4"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
5. <a id="ref-5"></a>Elmahdy, M. S., Morsy, A. A. “Subvocal Speech Recognition via Close-Talk Microphone and Surface Electromyogram Using Deep Learning.” *Proceedings of the 2017 Federated Conference on Computer Science and Information Systems (FedCSIS)*, 2017, 165-168. doi:[10.15439/2017F153](https://doi.org/10.15439/2017F153). [wiki: doi-10.15439-2017f153](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.15439-2017f153/article.md)
6. <a id="ref-6"></a>Deng, Y., Heaton, J. T., Meltzner, G. S. “Towards a Practical Silent Speech Recognition System.” *Interspeech 2014*, 2014, 1164-1168. doi:[10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-a-practical-silent-speech-recognition-system) [wiki: isca-deng14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b_interspeech/article.md) [wiki: isca-deng14b-practicalssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b-practicalssi/article.md)
7. <a id="ref-7"></a>Kapur, A., Kapur, S., Maes, P. “AlterEgo: A Personalized Wearable Silent Speech Interface.” *Proceedings of the 23rd International Conference on Intelligent User Interfaces (IUI '18)*, 2018, 43-53. doi:[10.1145/3172944.3172977](https://doi.org/10.1145/3172944.3172977). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/alterego-a-personalized-wearable-silent-speech-interface)
8. <a id="ref-8"></a>Kapur, A., Sarawgi, U., Wadkins, E., Wu, M., Hollenstein, N., Maes, P. “Non-Invasive Silent Speech Recognition in Multiple Sclerosis with Dysphonia.” *Proceedings of the Machine Learning for Health NeurIPS Workshop, PMLR 116*, 2020, 25-38. <https://proceedings.mlr.press/v116/kapur20a.html> Same group; ML4H workshop December 2019. [concurrent]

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
- [`components/M06/wearable-silent-sentence-decoding.csv`](../../components/M06/wearable-silent-sentence-decoding.csv): M06 topic "wearable-silent-sentence-decoding", every candidate paper with its decision (7345 slot-filled, 54 pattern match, usual design in 30, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG](../a-novel-deep-learning-architecture-for-decoding-imagined-speech-from-eeg/) (2019). 71.8% on imagined 'in' vs 'cooperate', below the 77.6% best prior; later work tops 90%. Splitting channels into voted samples is new, but no test shows it helps.
- [A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method](../a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method/) (2019). Needs-oriented prompt text is behind: designed, phoneme-balanced patient corpora with recognition results predate it. The claimed SSR gain has no test set or numbers.
- [Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity](../classification-of-articulator-movements-and-movement-direction-from-se/) (2019). HD-ECoG articulator and tongue-direction classes and patch sweep are standard; the ca. 1 cm² area picks and scores positions on the same trials (evaluation behind).
- [Decoding Imagined Speech using Wavelet Features and Deep Neural Networks](../decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks/) (2019). Channel-as-sample DNN with a vote is standard: no ablation, shared with the group's [concurrent] ref. [10]. Evaluation is behind: no chance, spread or separate selection data.
- [Decoding speech from spike-based neural population recordings in secondary auditory cortex of non-human primates](../decoding-speech-from-spike-based-neural-population-recordings-in-secondary-auditory-cortex-of-no/) (2019). First speech audio reconstructed from monkey auditory-cortex spikes (a ferret study came earlier), but the five test words are replayed training tokens, so its edge over human ECoG is unshown.
- [Deep learning as a tool for neural data analysis: Speech classification and cross-frequency coupling in human sensorimotor cortex](../deep-learning-as-a-tool-for-neural-data-analysis-speech-classification-and-cross-frequency-coupl/) (2019). First ECoG classifier of a 54-57-syllable set (38.3% in the preprint, 55.1% published); its "deep" networks have one hidden layer, and revisions lifted the baseline more than the network.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

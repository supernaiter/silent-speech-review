# Imagined Speech Classification Using Six Phonetically Distributed Words

Yash V. Varshney and Azizuddin Khan. Frontiers in Signal Processing 2:760643, 2022. [doi:10.3389/frsip.2022.760643](https://doi.org/10.3389/frsip.2022.760643)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagery after an overt utterance | Cued imagery trials |  | ● Standard (Overt then imagined.) |
| M02 Teacher signal | Word labels | Class labels |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Per-subject SVM and random forest | Per-subject models |  | ● Standard (Fixed hyperparameters.) |
| M04 Use-time act | Six imagined English monosyllables | Closed word set |  | ● Standard (No EMG check.) |
| M05 Sensing | 64-channel EEG; six-electrode subset | Multichannel wet EEG |  | ● Standard (Subset shares the average reference.) |
| M06 Decoding | Wavelet features, PCA, RBF SVM | Shallow classifier, hand-crafted features |  | ● Standard (Feature set from earlier work.) |
| M07 Runtime aids | Six CID W-22 monosyllables spread over place, manner and vowel | Task-, command- or use-defined set | 12 of 21 | ● Standard (9 of 21 earlier decoders (4 distinct sets) built sets for a phonological or length contrast.) |
| M08 Output | Word class | Class label |  | ● Standard (Six classes.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue identity; self-report screening | Cue identity |  | ● Standard (Data only on request.) |
| M12 Evaluation | Per-subject 5-fold CV; cross-dataset comparison | Per-subject k-fold CV |  | ● Standard (Cross-dataset gap confounded.) |
| M13 Hardware & limits | Offline | Offline |  | – Not applicable (–) |

</details>

## Verdict

On the only shared measure, the six UNL-CONICET words under per-subject 5-fold cross-validation, the paper's pipeline [[1]](#ref-1) scored 18.14% against 45.00% for Lee et al. [[2]](#ref-2) and 31.40% for their Siamese network [[3]](#ref-3); 45.00% is still the best per-subject figure, the 60.42% and 72.36% listed in a [later] review being subject-independent [[4]](#ref-4). The headline 28.61% on the new recordings (SVM, 64 channels, chance 16.67%) has no comparator. The one changed component, a phonetically spread word set, is standard: 9 of 21 earlier imagined-word decoders, drawing on four distinct word sets, already used sets built for a phonological or length contrast [[5]](#ref-5), [[6]](#ref-6), against 12 of 21, on 11 distinct sets, with command or use-defined sets (Appendix). The main conclusion, that phonetically distributed words carry more distinctive information than direction words, is not supported: it rests on 25.02% versus 18.14% across two recordings that differ in participants, language, montage, paradigm and trial screening, untested (§ Comparison With Another Dataset).

## Against the field, component by component

### M07 Vocabulary: how the word set was built

**Usual approach:** 12 of 21 earlier scalp-EEG imagined-word decoders used a set fixed by the task or use, such as directions or commands (Appendix) [[7]](#ref-7). The paper spreads consonant place and manner and vowel position across six CID W-22 monosyllables (Tables 1-2).

**State of the art:** The only like-for-like comparison of word sets is [later] (2026): under one nested cross-validation, within-category word pairs sit near chance on most sets; the best is 62.7% on the BCI 2020 command phrases, then 60.3% on Nguyen et al.'s short words, 55.7% on KaraOne and 50.1% on UNL-CONICET, and the authors attribute the two highest to repetitions within a trial, not to word choice [[8]](#ref-8).

The Introduction states that "no study is performed for the imagined words with different phonological structures". Cited work disagrees: KaraOne's words pat, pot, knew and gnaw sit with seven phonemic prompts [[9]](#ref-9) that Saha et al. classified through phonological categories [[5]](#ref-5); Nguyen et al. chose short and long words to probe "the length and the different sounds" [[6]](#ref-6); Chengaiyan et al. built consonant-vowel-consonant words around their vowels [[10]](#ref-10). New is the direction, maximal spread across one-syllable words, which has merit: cross-category gains track duration differences [[8]](#ref-8), and equal syllable count removes that cue. Verdict: standard. The paper records one set per participant, and its phonetic reading of the errors rests on subject 2 alone, pairwise 68.63% (give and him) to 82.0% (there and could) (Tables 5-6).

### M12 Evaluation: the cross-dataset comparison

**Usual approach:** Per-subject k-fold cross-validation over trials, as here (§ Results), produced the earlier six-word results, including 45.00% on the UNL-CONICET words [[2]](#ref-2).

**State of the art:** Word sets are compared under one protocol with several decoders in the [later] nested benchmark (2026) [[8]](#ref-8); the paper uses one shallow decoder.

The 6.88-point gap between 25.02% on six own electrodes and 18.14%<!--calc--> confounds the word set with participants and stimulus language (Indian speakers of several native languages imagining English words versus another cohort imagining Spanish words, § Subjects), trials kept on self-report (§ EEG Recording), and an overt utterance of the same word one second before every imagined window, with no EMG check (§ Experiment Paradigm). The six-electrode condition keeps the 64-channel common average reference unless it was redone, which is not stated (§ Pre-processing). The authors' explanation, multisyllabic words with shared phonemes (§ Discussion and Conclusion), stays confounded with these. The baseline is also weak: its 18.14% matches the original wavelet SVM result on these words, 18.26%, and Cooney et al.'s reproduction, 18.36-18.71% [[7]](#ref-7), while a metric-learning decoder reached 45.00% on the same words [[2]](#ref-2), a decoder gap about four times the claimed word-set gap<!--calc-->. Verdict: standard protocol; the comparison does not support the conclusion.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagery after an overt utterance | Cued imagery trials | – | standard |
| M02 Training-only supervision | Word labels | Class labels | – | standard |
| M03 Training and adaptation | Per-subject SVM and random forest | Per-subject models | – | standard |
| M04 Use-time action | Six imagined English monosyllables | Closed word set | – | standard |
| M05 Sensors | 64-channel EEG; six-electrode subset | Multichannel wet EEG | – | standard |
| M06 Processing and decoding | Wavelet features, PCA, RBF SVM | Shallow classifier, hand-crafted features | – | standard |
| M07 Lexicon and LM | Six CID W-22 monosyllables spread over place, manner and vowel | Task-, command- or use-defined set (12) | [later] one nested protocol, word pairs: best 62.7% (BCI 2020 commands); 55.7% KaraOne; 50.1% UNL-CONICET [[8]](#ref-8) | standard |
| M08 Output | Word class | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cue identity; self-report screening | Cue identity | – | standard |
| M12 Evaluation | Per-subject 5-fold CV; cross-dataset comparison | Per-subject k-fold CV | Same UNL-CONICET words, per-subject 5-fold CV: 45.00% [[2]](#ref-2) | standard |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- The Introduction says the study "shows that phonetic differences in the imagined words vary the brain activities effectively", yet the six-word ANOVAs on left and right temporal ERPs were not significant (p = 0.231 and p = 0.389), and the pairwise t-tests report no correction (§ EEG Analysis).
- The native-language effect (above 28.6% versus below 27.3%) rests on subgroups of 15 participants with no test (§ Results).
- Epochs run "from 0 to +1 s centered on the stimulus onset" without naming the event (§ Pre-processing); the authors concede imagery onset is hard to obtain (§ Discussion and Conclusion).
- PCA keeping 95% of the variance is applied before training, and fitting inside each fold is not stated (§ Feature Extraction).

## What the field needs next

- M07: record phonetically distributed and direction words in one session from the same participants.
- M12: score this dataset and UNL-CONICET under one nested protocol with several decoders [[8]](#ref-8).
- M11: deposit the data, called openly accessible in the Abstract but only promised in the Data Availability Statement.

## Questions for the authors

- Which event defines the onset of the imagined epochs?
- Was PCA fit on training folds only?
- Was the six-electrode condition re-referenced among the six electrodes?

## Appendix: literature search

M07, topic neural word decoder vocabulary selection (topic table extended, earlier keys kept). Inclusion rule for this review: scalp-EEG decoders that classify imagined, covert or inner speech into a closed set of two or more whole words (classes may be the vowels carried by whole words), first public before 2021-09 (prior; target first public 2022-03; [concurrent] 2021-09 to 2022-09), from the collection by title and keyword search plus every word decoder the target cites; versions merged by real title. Vowel-, syllable- or phoneme-only class sets, speech detection, intracranial, MEG, fMRI and fNIRS-only studies, reviews and dataset descriptions without a decoder are excluded. Topic table counts for its own population: slot-filled 119 unique, keyword matches 127 unique (main text). This review: 169 candidates decided, 29 prior decoders included, 21 with source text labelled per study: task-, command- or use-defined set 12 of 21; set built for a phonological or length contrast 9 of 21; 8 cited decoders without source text unclassified. Usual design: task-, command- or use-defined set, 12 of 21 (confirmed). Distinct word sets behind the counts: 4 for the 9 contrast-built decoders (KaraOne, ASU short and long words, a short and long word pair, CVC words), 11 for the 12 task-defined ones (UNL-CONICET reused three times). Read at the matching passages: [[6]](#ref-6), [[5]](#ref-5), [[9]](#ref-9), [[10]](#ref-10), [[7]](#ref-7), [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4), [[8]](#ref-8). Known-item recall: 0.8 for the search (4 of 5 cited word decoders with source text; Nguyen et al. added from the reference list), 1.0 after the reference list.

M12, cross-dataset comparison: no topic table; the protocol is taken from the paper (Results; Comparison With Another Dataset) and the six-word results on the UNL-CONICET words from [[7]](#ref-7) and [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Varshney, Y. V., Khan, A. “Imagined Speech Classification Using Six Phonetically Distributed Words.” *Frontiers in Signal Processing*, 2022, 2, 760643. doi:[10.3389/frsip.2022.760643](https://doi.org/10.3389/frsip.2022.760643). Target. Published 25 March 2022 (received 23 August 2021). [wiki: doi-10.3389-frsip.2022.760643](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-frsip.2022.760643/article.md)
2. <a id="ref-2"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Prior; best per-subject six-word result on the UNL-CONICET words. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
3. <a id="ref-3"></a>Lee, D., Lee, M., Lee, S. “Classification of Imagined Speech Using Siamese Neural Network.” *2020 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2020. doi:[10.1109/SMC42975.2020.9282982](https://doi.org/10.1109/SMC42975.2020.9282982). arXiv:[2008.12487](https://arxiv.org/abs/2008.12487). Prior; six UNL-CONICET words, 31.40%. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/classification-of-imagined-speech-using-siamese-neural-network) [wiki: arxiv-2008.12487](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.12487/article.md)
4. <a id="ref-4"></a>Alzahrani, S., Banjar, H., Mirza, R. “Systematic Review of EEG-Based Imagined Speech Classification Methods.” *Sensors*, 2024, 24, 8168. doi:[10.3390/s24248168](https://doi.org/10.3390/s24248168). Later review; tabulates subject-independent results on the UNL-CONICET words. [later] [wiki: doi-10.3390-s24248168](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s24248168/article.md) [wiki: pmc-11679664-srcls](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11679664-srcls/article.md) [wiki: pmc-11679664-eegrev](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11679664-eegrev/article.md)
5. <a id="ref-5"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; KaraOne tokens through phonological categories. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
6. <a id="ref-6"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; short and long words chosen for length and sound. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
7. <a id="ref-7"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). Prior; quotes the original wavelet SVM result on the UNL-CONICET words (18.26%) and reproduces it (18.36-18.71%). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-hyperparameter-optimization-in-machine-and-deep-learning-methods-for-decoding-imagined) [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md) [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md)
8. <a id="ref-8"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; common nested protocol across public datasets. [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
9. <a id="ref-9"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG.” *arXiv preprint*, 2020. arXiv:[2003.09374](https://arxiv.org/abs/2003.09374). Prior; describes the KaraOne prompts; classifies ASU short and long words. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-novel-deep-learning-architecture-for-decoding-imagined-speech-from-eeg) [wiki: arxiv-2003.09374](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.09374/article.md)
10. <a id="ref-10"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14, 1-19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). Prior; CVC word set built around vowels. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals) [wiki: doi-10.1007-s11571-019-09558-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s11571-019-09558-5/article.md) [wiki: pmc-6974026-vowelcvc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6974026-vowelcvc/article.md)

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
- [`components/M07/neural-word-decoder-vocabulary-selection.csv`](../../components/M07/neural-word-decoder-vocabulary-selection.csv): M07 topic "neural-word-decoder-vocabulary-selection", every candidate paper with its decision (119 slot-filled, 127 pattern match, usual design in 21, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [CNN Architectures and Feature Extraction Methods for EEG Imaginary Speech Recognition](../cnn-architectures-and-feature-extraction-methods-for-eeg-imaginary-speech-recognition/) (2022). 37.6% on 11 KARA ONE prompts, below the 53-57% earlier whole-trial results; windows of one recording sit in both training and test, so the gains it claims are not shown.
- [Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human](../decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human/) (2022). First word classification from single neurons in the supramarginal gyrus (about 90% and 76% over two five-word sets), but the words were spoken aloud with no acoustic or silent control.
- [EEG-Based Multiword Imagined Speech Classification for Persian Words](../eeg-based-multiword-imagined-speech-classification-for-persian-words/) (2022). No shared measure: 32% for six Persian words plus rest on private EEG, up to 88% when each class comes from a different recording, a recording-time confound the paper's own results reveal.
- [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/) (2022). Self-attention standard: no attention-free baseline. Channel subset standard: 4 of 33 priors. Evaluation behind: 11.11% chance for 13 classes, no spread.
- [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/) (2022). Silent NATO code-word spelling, closed-lexicon beam search and a hand-squeeze stop are standard; one participant, and >9,000 words only offline.
- [Imagined speech can be decoded from low- and cross-frequency intracranial EEG features](../imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features/) (2022). Adds low-frequency power (precedent: Pei 2011, Ikeda 2014) and phase-amplitude coupling (new) to imagined-speech ECoG decoding; CFC effect unshown: 12 of 144 uncorrected tests.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

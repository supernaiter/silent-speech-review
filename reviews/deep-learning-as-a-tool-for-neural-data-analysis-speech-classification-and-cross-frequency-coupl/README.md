# Deep learning as a tool for neural data analysis: Speech classification and cross-frequency coupling in human sensorimotor cortex

Livezey, Bouchard, Chang · PLOS Computational Biology 15(9): e1007091 · 2019 · [doi:10.1371/journal.pcbi.1007091](https://doi.org/10.1371/journal.pcbi.1007091) · [arXiv:1803.09807](https://arxiv.org/abs/1803.09807)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | CV syllables read aloud | Prompted overt units |  | ● Standard (The group's syllable task.) |
| M02 Teacher signal | Class labels | Class labels |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Per participant | Per-participant models |  | ● Standard (The authors name cross-participant transfer as future work.) |
| M04 Use-time act | Overt | Overt speech |  | ● Standard (No silent or attempted condition.) |
| M05 Sensing | 256-channel HD-ECoG, vSMC | Clinical or HD-ECoG grids |  | ● Standard (The group's recording setup.) |
| M06 Decoding | One-hidden-layer network (282-632 units) from a 400-configuration search, high-gamma input | Trained non-network decoder | 17 of 22 | ▲ Ahead (Ahead by design: 0 of 22 earlier intracranial decoders classify speech units with a network; depth not shown to matter.) |
| M07 Runtime aids | None (closed set) | None for isolated units |  | – Not applicable (Closed set of syllables.) |
| M08 Output | 54-57 syllables | Small closed unit sets |  | ● Standard (Larger than earlier unit sets; the group's task.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Online use named as future work.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No feedback loop.) |
| M11 Eval reference | Acoustic CV-transition alignment | Acoustic onset alignment |  | ● Standard (Requires audible speech.) |
| M12 Evaluation | 10 random stratified folds, signed-rank tests | Within-participant cross-validation |  | ● Standard (Version drift and capacity estimate discussed in the text.) |
| M13 Hardware & limits | Offline, epilepsy monitoring | Offline epilepsy-monitoring studies |  | ● Standard (No implant for long-term use.) |

</details>

## Verdict

When it appeared in March 2018 [[1]](#ref-1), this was the first classifier of a 54-57-syllable set from ECoG, at 38.3% for the best of four participants against 23.6% for logistic regression (arXiv v1); earlier many-class unit classifiers used other sets, 38 phonemes at 16-21% [[2]](#ref-2) and 24 consonants at 36.1% [[3]](#ref-3) (1.3 against 0.75 bits per symbol, v1 Table 1), and the one [later] use of the same recordings pools participants under another protocol [[4]](#ref-4), so no matched successor exists (Appendix). The changed component, the classifier (M06), is ahead by design: none of 22 earlier intracranial speech decoders classifies speech units with a neural network; the two earlier shallow networks detected speech [[5]](#ref-5) or regressed pitch [[6]](#ref-6) (Appendix). "Deep" overstates it: each selected network has one hidden layer (S1 Appendix), so depth was never shown to help. Revisions between preprint and journal, including preprocessing, moved the baseline more than the classifier: logistic regression on the best participant rose by 21.0 points, twice the final 10.5-point lead of the network<!--calc-->. The 3.92 bits per syllable are a plug-in maximum over small confusion matrices, and "lower bands add nothing" covers band amplitudes only [[7]](#ref-7) [later].

## Against the field, component by component

### M06 Classifier: one-hidden-layer network against linear decoders

**Usual approach:** Of 22 intracranial speech decoders first public before 2017-09, 17 use a trained non-network decoder (Appendix), such as LDA on phonemes in words [[3]](#ref-3) or, from the same group and cortex, regularized linear decoders of vowel acoustics [[8]](#ref-8) and an HMM vowel decoder on vSMC ECoG [[9]](#ref-9); the paper uses a fully connected network chosen from 400 random-search configurations (Materials and methods).

**State of the art:** A [later] network trained on the same public recordings pooled across participants, with a temporal split, reports syllable accuracy under another protocol (2026) [[4]](#ref-4), so no matched value exists; a network on 26 silently attempted code words reaches a median 54.2% (2022) [[7]](#ref-7) [later], an unmatched task.

The baseline is fair, to the authors' credit: logistic regression had the same search and beat a linear SVM (10.4%) and LDA (16.0%) (28.0%; Materials and methods). The lead holds in three of four participants (gains over chance 5.9x, 1.6x, 4.3x; 0.8x, not significant, for Subject 2) and for the best exceeds the fold spread, 55.1 ± 2.3% against 44.6 ± 3.2% (Table 1). Networks had been tried: a one-hidden-layer network beat linear regression for pitch in 7 of 8 subjects [[6]](#ref-6), and for speech detection an SVM beat a three-layer perceptron, 95.25% against 92.90% [[5]](#ref-5). No earlier design used a network to classify speech units (Appendix): ahead by design, repeated across participants, depth untested.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | CV syllables read aloud | Prompted overt units | – | standard |
| M02 Training-only supervision | Class labels | Class labels | – | standard |
| M03 Training and adaptation | Per participant | Per-participant models | – | standard |
| M04 Use-time action | Overt | Overt speech | – | standard |
| M05 Sensors | 256-channel HD-ECoG, vSMC | Clinical or HD-ECoG grids | – | standard |
| M06 Processing and decoding | One-hidden-layer network (282-632 units) from a 400-configuration search, high-gamma input | Trained non-network decoder (17) | – | ahead |
| M07 Lexicon and LM | None (closed set) | None for isolated units | – | not applicable |
| M08 Output | 54-57 syllables | Small closed unit sets | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Acoustic CV-transition alignment | Acoustic onset alignment | – | standard |
| M12 Evaluation | 10 random stratified folds, signed-rank tests | Within-participant cross-validation | – | standard |
| M13 Device and cost | Offline, epilepsy monitoring | Offline epilepsy-monitoring studies | – | standard |

## Where the claims outrun the evidence

- Depth. The text never states depth; S1 Table allows one or two hidden layers, and the selected high-gamma networks of all four participants have one, of 282 to 632 units (S1 Appendix); only 5 of 61 configurations, all for lower bands, have more, and one alpha-band network has three, outside the stated range.
- Swapped labels. The Results text assigns 55.1% to logistic regression and 44.6% to deep networks "respectively", the reverse of Table 1, likewise for consonants; the stated 24.0% gain is 23.5% from Table 1<!--calc-->.
- Version drift. The best participant scored 38.3% against 23.6% in arXiv v1 and 55.1% against 44.6% in the journal, after changes that include 400 Hz downsampling before re-referencing and new band edges (Signal processing, Table 1). Logistic regression gained 89% relative, the network 44%<!--calc-->. The journal drops the v1 claim that networks scale better with data (4.9x against 2.5x over chance per 1,000 samples), reporting the slopes as not significantly different.
- Channel capacity. The exact 3.92 bits per syllable maximize plug-in mutual information over a confusion matrix (Eq. 6), which is biased upward; if computed per fold (the paper does not say), Subject 1 has about 257 test trials, about 4.5 per class<!--calc-->. The reported approximation gives 2.25 against 0.75 for Mugler et al. (Table 1), yet the Discussion turns the exact value into 75 words per minute.
- Lower bands. The authors limit "only H γ activity ... need be acquired" to "the CV task examined here" (Discussion), but it rests on amplitude envelopes; raw low-frequency signals (0.3-16.67 Hz) beat high gamma in a [later] study, and the combination beat both [[7]](#ref-7).
- Coupling. Active electrodes lie above the amplitude where the fitted correlation-amplitude line crosses zero (Eq. 8-9), so with a positive slope their fitted beta-high-gamma correlation is positive by construction; the effect appears in Subjects 1 and 4 only (Fig. 6C).

## What the field needs next

- M06: compare zero, one and several hidden layers under one search on the public recordings.
- M06: add raw low-frequency voltage, not only band amplitudes, to high gamma on the same syllables, as in [[7]](#ref-7) [later].
- M12: split folds by recording block and report shuffle-corrected channel capacity.
- M09: run the network online, the next step the authors name (Discussion).

## Questions for the authors

- Which change raised logistic regression on Subject 1 from 23.6% to 44.6% between arXiv v1 and the journal?
- Is the exact channel capacity computed per fold or from the pooled confusion matrix?
- What does the option `pm_aug_range: 10` in the S1 Appendix configurations do, and did logistic regression use it?

## Appendix: literature search

Prior means first public before 2017-09; [concurrent] 2017-09 to 2018-09; target first public 2018-03 (arXiv:1803.09807v1, 2018-03-26; journal 2019-09-16). Numbers at first public are taken from v1.

- M06, intracranial-speech-unit-nonlinear-network-classifier. Inclusion rule: human studies that decode produced, attempted or imagined speech content or speech activity from intracranial recordings (ECoG, micro-ECoG, sEEG, intracortical arrays); design of interest: nonlinear neural network (one or more hidden layers) against linear, probabilistic or template decoders; listening-only, mapping-only, review and non-speech BCI papers excluded; a study counts under the decoder used for its reported result, and as "network used" when a network is one of several compared; versions and theses reporting the same experiments count once. Counts: 7,345 unique studies slot-filled for M06; 345 unique studies pattern match on the record text (intracranial signal with phoneme, syllable, vowel, consonant or word terms), 496 candidate records, each decided. Prior population: 22 unique studies: 16 from the classifier-family topic table, extended from 2017-04 to 2017-09 (one 2017 thesis merged with two counted studies), plus 6 EMBC decoders labelled from their abstracts (Blakely 2008, Zhang 2012, Bouchard and Chang 2014, Jiang 2016 [[9]](#ref-9), Pailla 2016, Herff 2016; three from the target's group). Per-study labels: trained non-network decoder 17 of 22 (one a nonlinear kernel SVM), template 2, power threshold 1, family not named 2; neural-network classifier of speech units 0 of 22; shallow network used at all 2 of 22 (a three-layer perceptron [[5]](#ref-5), a one-hidden-layer network [[6]](#ref-6)). [concurrent]: 7 intracranial speech decoders (Ramsey, Mugler, Ibayashi, Conant, Salari, Stavisky, Chartier), 1 with a network, an LSTM regressing articulator kinematics, not classifying units [[10]](#ref-10). Later syllable-set search: studies naming consonant-vowel syllables with ECoG and studies citing the target; two later studies use the public recordings, one detecting speech onset and one classifying syllables with a network pooled across participants, temporal 80/20 split [[4]](#ref-4). Read: [[3]](#ref-3), [[8]](#ref-8), [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7). Known-item recall 1.0 (9 of 9 target-cited intracranial decoders in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Livezey, J. A., Bouchard, K. E., Chang, E. F. “Deep learning as a tool for neural data analysis: Speech classification and cross-frequency coupling in human sensorimotor cortex.” *PLOS Computational Biology*, 2019, 15(9), e1007091. doi:[10.1371/journal.pcbi.1007091](https://doi.org/10.1371/journal.pcbi.1007091). arXiv:[1803.09807](https://arxiv.org/abs/1803.09807). Target. Version of record 2019-09-16; first public as arXiv:1803.09807v1 on 2018-03-26. [wiki: doi-10.1371-journal.pcbi.1007091](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pcbi.1007091/article.md) [wiki: pmc-6762206-dlspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6762206-dlspeech/article.md)
2. <a id="ref-2"></a>Brumberg, J. S., Wright, E. J., Andreasen, D. S., Guenther, F. H., Kennedy, P. R. “Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex.” *Frontiers in Neuroscience*, 2011, 5, 65. doi:[10.3389/fnins.2011.00065](https://doi.org/10.3389/fnins.2011.00065). Prior; 38 phonemes, intracortical. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i) [wiki: pmc-3096823-phonintent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phonintent/article.md) [wiki: pmc-3096823-phoneme-intracortical](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phoneme-intracortical/article.md) [wiki: doi-10.3389-fnins.2011.00065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2011.00065/article.md)
3. <a id="ref-3"></a>Mugler, E. M., Patton, J. L., Flint, R. D., Wright, Z. A., Schuele, S. U., Rosenow, J., et al. “Direct classification of all American English phonemes using signals from functional speech motor cortex.” *Journal of Neural Engineering*, 2014, 11(3), 035015. doi:[10.1088/1741-2560/11/3/035015](https://doi.org/10.1088/1741-2560/11/3/035015). Prior; LDA, phonemes within spoken words, ECoG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/direct-classification-of-all-american-english-phonemes-using-signals-from-functional-speech-motor-co) [wiki: pmc-4097188-mugler](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4097188-mugler/article.md) [wiki: doi-10.1088-1741-2560-11-3-035015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-11-3-035015/article.md)
4. <a id="ref-4"></a>Mao, X., Krishna, N. H., Ryoo, A. H., Perich, M. G., Lajoie, G. “Leveraging unlabelled data for generalizable neural population decoding.” *arXiv preprint*, 2026. arXiv:[2607.14086](https://arxiv.org/abs/2607.14086). Later; network on the same public CV recordings, pooled across participants, temporal split. [later]
5. <a id="ref-5"></a>Kanas, V. G., Mporas, I., Benz, H. L., Sgarbas, K. N., Bezerianos, A., Crone, N. E. “Joint spatial-spectral feature space clustering for speech activity detection from ECoG signals.” *IEEE Transactions on Biomedical Engineering*, 2014, 61(4), 1241-1250. doi:[10.1109/TBME.2014.2298897](https://doi.org/10.1109/TBME.2014.2298897). Prior; MLP compared with SVM for speech activity detection. [wiki: pmc-4005607-speechad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4005607-speechad/article.md)
6. <a id="ref-6"></a>Chakrabarti, S. “Characterization and decoding of speech representations from the electrocorticogram.” *PhD dissertation, Old Dominion University*, 2015. doi:[10.25777/he41-jj63](https://doi.org/10.25777/he41-jj63). Prior; one-hidden-layer network regressing speech power and pitch from ECoG gamma. [wiki: doi-10.25777-he41-jj63](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.25777-he41-jj63/article.md)
7. <a id="ref-7"></a>Metzger, S. L., Liu, J. R., Moses, D. A., Dougherty, M. E., Seaton, M. P., Littlejohn, K. T., et al. “Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis.” *Nature Communications*, 2022, 13, 6510. doi:[10.1038/s41467-022-33611-3](https://doi.org/10.1038/s41467-022-33611-3). Later; 26 silently attempted code words; HGA, LFS and HGA+LFS compared. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa) [wiki: doi-10.1038-s41467-022-33611-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33611-3/article.md)
8. <a id="ref-8"></a>Bouchard, K. E., Chang, E. F. “Control of spoken vowel acoustics and the influence of phonetic context in human speech sensorimotor cortex.” *Journal of Neuroscience*, 2014, 34(38), 12662-12677. doi:[10.1523/JNEUROSCI.1219-14.2014](https://doi.org/10.1523/JNEUROSCI.1219-14.2014). Prior, same group; regularized linear decoders of vowel acoustics. [wiki: pmc-4166154-vowelvsmc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4166154-vowelvsmc/article.md)
9. <a id="ref-9"></a>Jiang, W., Pailla, T., Dichter, B., Chang, E. F., Gilja, V. “Decoding speech using the timing of neural signal modulation.” *2016 38th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2016, 1532-1535. doi:[10.1109/EMBC.2016.7591002](https://doi.org/10.1109/EMBC.2016.7591002). Prior, same group; HMM vowel decoder.
10. <a id="ref-10"></a>Chartier, J., Anumanchipalli, G. K., Johnson, K., Chang, E. F. “Encoding of articulatory kinematic trajectories in human speech sensorimotor cortex.” *Neuron*, 2018, 98(5), 1042-1054. doi:[10.1016/j.neuron.2018.04.031](https://doi.org/10.1016/j.neuron.2018.04.031). Concurrent, same group; LSTM regression of articulator kinematics. [concurrent] [wiki: pmc-5992088-articulkin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5992088-articulkin/article.md)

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
- [`components/M06/intracranial-speech-unit-nonlinear-network-classifier.csv`](../../components/M06/intracranial-speech-unit-nonlinear-network-classifier.csv): M06 topic "intracranial-speech-unit-nonlinear-network-classifier", every candidate paper with its decision (7345 slot-filled, 345 pattern match, usual design in 17, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Continuous Silent Speech Recognition System for AlterEgo, a Silent Speech Interface](../a-continuous-silent-speech-recognition-system-for-alterego-a-silent-speech-interface/) (2019). No shared measure: 14.8-16.4% error on unseen sentences (20-word vocabulary) from silent EMG; CTC beats the thesis's own classifier, but 10.7% likely relies on test sentences in its language model.
- [A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG](../a-novel-deep-learning-architecture-for-decoding-imagined-speech-from-eeg/) (2019). 71.8% on imagined 'in' vs 'cooperate', below the 77.6% best prior; later work tops 90%. Splitting channels into voted samples is new, but no test shows it helps.
- [A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method](../a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method/) (2019). Needs-oriented prompt text is behind: designed, phoneme-balanced patient corpora with recognition results predate it. The claimed SSR gain has no test set or numbers.
- [Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity](../classification-of-articulator-movements-and-movement-direction-from-se/) (2019). HD-ECoG articulator and tongue-direction classes and patch sweep are standard; the ca. 1 cm² area picks and scores positions on the same trials (evaluation behind).
- [Decoding Imagined Speech using Wavelet Features and Deep Neural Networks](../decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks/) (2019). Channel-as-sample DNN with a vote is standard: no ablation, shared with the group's [concurrent] ref. [10]. Evaluation is behind: no chance, spread or separate selection data.
- [Decoding speech from spike-based neural population recordings in secondary auditory cortex of non-human primates](../decoding-speech-from-spike-based-neural-population-recordings-in-secondary-auditory-cortex-of-no/) (2019). First speech audio reconstructed from monkey auditory-cortex spikes (a ferret study came earlier), but the five test words are replayed training tokens, so its edge over human ECoG is unshown.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

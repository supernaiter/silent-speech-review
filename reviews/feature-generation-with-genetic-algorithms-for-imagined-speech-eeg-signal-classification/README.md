# Feature Generation with Genetic Algorithms for Imagined Speech Electroencephalogram Signal Classification

Edgar Lara-Arellano, Andras Takacs, Saul Tovar-Arriaga, Juvenal Rodríguez-Reséndiz. Eng (MDPI) 6(4):75, 2025. [doi:10.3390/eng6040075](https://doi.org/10.3390/eng6040075)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Imagine a word heard from a speaker, 8 s, eyes closed | Cued imagery trials |  | ● Standard (Auditory cue precedes imagery.) |
| M02 Teacher signal | Class labels only | Class labels |  | ● Standard (No training-only signal.) |
| M03 Train / calibrate | One model on windows pooled over 10 participants | Per-participant models |  | ● Standard (No per-participant results.) |
| M04 Use-time act | Two words (Si, No) of nine EEGIS classes | Small closed word sets |  | ● Standard (About 77 trials in all.) |
| M05 Sensing | 14-channel Emotiv EPOC+; GA keeps 8 channels | Fixed, a-priori or filter-ranked channels; accuracy-scored search in 2 of 46 | 44 of 44 | ● Standard (Wrapper channel search shown 2016 and 2024.) |
| M06 Decoding | 214 hand-crafted features x 14 channels; GA feature mask; kNN | Fixed or filter-ranked features; accuracy-scored selection in 2 of 46 | 44 of 44 | ● Standard (No gain shown over the unselected set.) |
| M07 Runtime aids | None | None |  | – Not applicable (Isolated words.) |
| M08 Output | One of two word labels | Class label |  | ● Standard (Binary output.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No feedback.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No correction.) |
| M11 Eval reference | Cue identity | Cue identity |  | ● Standard (No behavioural check of imagery.) |
| M12 Evaluation | One random 80/20 split of overlapping windows; GA fitness on it | Test trials kept out of training | 4 of 4 | ▼ Behind (Window and selection leakage.) |
| M13 Hardware & limits | Offline; seconds per instance | Offline |  | – Not applicable (Latency conceded by the authors.) |

</details>

## Verdict

The headline, 96% for two imagined Spanish words (Sí, No) with eight Emotiv electrodes [[1]](#ref-1), shares no measure with earlier work: the best earlier yes-versus-no figure is 85.2% from data pooled over participants with an unreported split [[2]](#ref-2), [[3]](#ref-3), and on unseen trials 63.2% offline and 69.3% online [[4]](#ref-4); no later study reports on this subset. Both changed components are standard: accuracy-scored channel selection (M05) was done on the same 14-channel headset with imagined Spanish words in 2016 [[5]](#ref-5) and again in 2024 [[6]](#ref-6), and the genetic search over 214 features per channel (M06) is never compared with the unselected set. The evaluation (M12) is behind and undoes the headline: no grouping by trial and no validation split are described, so overlapping windows of one trial can sit on both sides of the split, and the search appears to be scored on the windows later reported. The claimed superiority (Abstract; Table 4) rests on that figure and on comparators with other protocols.

## Against the field, component by component

### M06 Features and decoder: genetic feature search

**Usual approach:** 44 of 46 earlier imagined-speech EEG decoders with text in the collection fix their features or rank them by a filter or embedded criterion without scoring subsets by accuracy (Appendix). The paper encodes 214 features per channel in a 228-bit genome (§ 2.5) and keeps the mask with the best kNN accuracy.

**State of the art:** none on these data; the best earlier yes-versus-no figures on unseen trials (2017-2018) are 63.2% offline and 69.3% online [[4]](#ref-4).

The closest precedent is Rahimipour Anaraki et al. (2020), who chose the top n of a filter-ranked list by classifier accuracy [[7]](#ref-7); no earlier study in the collection runs a genetic or other metaheuristic search over features (Appendix). The paper gives no evidence that this departure helps: Table 3 reports only selected sets, with no accuracy for all 214 features on 14 channels or for a filter ranking. Verdict: standard. A new search shown without an unselected baseline, and scored on leaked windows, earns no `ahead`.

### M05 Sensors: electrode subset chosen by the search

**Usual approach:** 44 of 46 earlier decoders with text use a fixed montage, an anatomical subset or a filter ranking (Appendix); here the genome keeps eight of 14 Emotiv channels (§ 3, Fig. 9).

**State of the art:** in 2024 a backward wrapper kept 19 of 64 channels at 75.2% on five imagined words or phrases, against 71.2% with all [[6]](#ref-6); the [concurrent] Rekrut et al. halved 64-channel montages on three datasets without significant loss [[8]](#ref-8).

The closest prior, uncited by the paper, is Torres-García et al.: a multi-objective wrapper scored by random-forest error on the 14-channel Emotiv EPOC, 27 participants, five imagined Spanish words [[5]](#ref-5). Rekrut et al. report 6 to 8 channels kept with a best accuracy of 90% [[8]](#ref-8), Alsaleh an average of 68.18% with seven channels against 70% with all [[3]](#ref-3). Verdict: standard; the method predates the paper on this headset and language.

### M12 Evaluation: window leakage and selection on the test split

**Usual approach:** all four earlier decoders the paper cites and the collection holds keep test trials, or test participants, out of training (Appendix). Min et al. cut trials into overlapping segments but train and test on separate trials [[9]](#ref-9); Panachakel et al. keep each trial on one side of every fold to avoid leakage [[10]](#ref-10); Saha et al. test on held-out subjects [[11]](#ref-11).

**State of the art:** for yes versus no, 69.3% online on a separate session (2017-2018) [[4]](#ref-4); a [later] Emotiv study with four imagined commands and rest repeats the single random 80/20 split [[12]](#ref-12).

Each 8-s trial yields 12 windows that overlap their neighbours by 48 of 128 samples (§ 2.1), so the 444 Sí and 480 No windows come from about 37 and 40 trials over 10 participants<!--calc-->. An ungrouped split over windows leaves nearly every test window with siblings from its trial in training<!--calc-->. No validation split is described (§ 2.1, § 2.5), and the search's best fitness, above 96% after 20 generations (Fig. 8a), equals the test accuracy of Table 3, so the search was scored on the windows later reported<!--calc-->. Verdict: behind, against the best comparable work: all four comparators keep test trials out of training.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Imagine a word heard from a speaker, 8 s, eyes closed | Cued imagery trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | One model on windows pooled over 10 participants | Per-participant models | – | standard |
| M04 Use-time action | Two words (Si, No) of nine EEGIS classes | Small closed word sets | – | standard |
| M05 Sensors | 14-channel Emotiv EPOC+; GA keeps 8 channels | Fixed, a-priori or filter-ranked channels; accuracy-scored search in 2 of 46 (44) | – | standard |
| M06 Processing and decoding | 214 hand-crafted features x 14 channels; GA feature mask; kNN | Fixed or filter-ranked features; accuracy-scored selection in 2 of 46 (44) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of two word labels | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | One random 80/20 split of overlapping windows; GA fitness on it | Test trials kept out of training (4) | – | behind |
| M13 Device and cost | Offline; seconds per instance | Offline | – | not applicable |

## Where the claims outrun the evidence

- Table 4 sets 96% on two words beside 35.7% to 87% on five vowels and 63.16% to 73.4% on two- and four-word tasks; class counts, chance levels and protocols differ. It quotes ref. 11 at 73.4% on four words, not at its 85.2% yes-versus-no decision result [[3]](#ref-3).
- Fig. 10a gives 1.0 and 0.88 per-class recall, about 94% accuracy<!--calc-->, while Table 3 gives 0.96; Table 3's F1 of 0.94 does not follow from its precision 0.95 and recall 0.97<!--calc-->.
- Eq. (3) defines precision as TP/(TP + TN); § 2.5.1 counts the search space as 228 factorial.
- The authors name vocabulary, latency and drying saline electrodes as limits (§ 4), not the evaluation.

## What the field needs next

- M12: re-score with folds grouped by trial and by participant, the search run inside training folds only.
- M06: report the unselected 214-feature set and a filter ranking on those folds.
- M05: compare the eight electrodes with Torres-García et al.'s sets on all nine EEGIS classes.

## Questions for the authors

- Could windows of one trial fall in both training and test sets?
- Was the fitness measured on the split that produced Table 3?
- Which k produced Table 3: 7 (§ 3) or 9 (validation)?
- What accuracy does each participant reach?

## Appendix: literature search

**M06 imagined-speech-eeg-metaheuristic-feature-and-channel-selection (also M05, M12): accuracy-scored selection of features or channels, and separation of test trials.** Inclusion rule: scalp-EEG decoders of imagined, covert or inner speech content first public before 2024-10 (target first public 2025-04; [concurrent] 2024-10 to 2025-10), taken from the 167-study population of imagined-speech EEG records (slot-filled 7,345 unique; keyword matches 167 unique), a second pass over the whole collection for texts with imagined-speech, EEG and selection terms (12 decoders added), and every imagined-speech decoder the target cites; reviews, datasets without a decoding result, neural analyses without a decoder, subject identification, speech-activity detection, synthetic data, MEG, fNIRS and intracranial recordings excluded; versions merged by title.

- Population: 59 prior studies (53 in the collection, 46 of them with text; 6 outside it: five cited by the target, refs. 8, 10, 11, 21, 22, and Torres-García et al. 2016 [[5]](#ref-5)). Every candidate row carries an include or exclude decision.
- Design counts (confirmed, from the methods of each study): channels or features chosen by a search scored on classifier accuracy, 3 of 59 (Torres-García et al. 2016, channels; Rahimipour Anaraki et al. 2020 [[7]](#ref-7), top n of a filter ranking; Shah et al. 2024 [[6]](#ref-6), forward and backward wrapper on channels); among the 46 with text, 2 of 46; genetic or other metaheuristic search over features, 0 of 46; no accuracy-scored search 44 of 46; unclassified 12 of 59.
- Keyword matches for genetic, swarm, grey wolf, wrapper and sequential search were read at the matching passage. Recall sample: 10 no-match priors checked at their selection passages, none with an accuracy-scored search. Known-item recall 1.0, 2 of 2 (Rekrut et al. 2025 [[8]](#ref-8) and the target).
- M12 design count: test trials or test participants kept out of training, 4 of 4 decoders cited by the target with text (Min et al. 2016, Sereshkeh 2017 as reported in [[4]](#ref-4), Panachakel et al. 2019 [[10]](#ref-10), Saha et al. 2019 [[11]](#ref-11)). The denominator is the set of decoders the target cites as its comparators.
- Read at the passages holding the cited designs and values: [[9]](#ref-9), [[4]](#ref-4), [[10]](#ref-10), [[11]](#ref-11), [[3]](#ref-3), [[8]](#ref-8), [[12]](#ref-12), [[7]](#ref-7), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lara-Arellano, E., Takacs, A., Tovar-Arriaga, S., Rodríguez-Reséndiz, J. “Feature Generation with Genetic Algorithms for Imagined Speech Electroencephalogram Signal Classification.” *Eng*, 2025, 6(4), 75. doi:[10.3390/eng6040075](https://doi.org/10.3390/eng6040075). Target [wiki: doi-10.3390-eng6040075](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-eng6040075/article.md)
2. <a id="ref-2"></a>Balaji, A., Haldar, A., Patil, K., Ruthvik, T. S., CA, V., Jartarkar, M., et al. “EEG-based classification of bilingual unspoken speech using ANN.” *2017 39th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2017, 1022–1025. doi:[10.1109/EMBC.2017.8037000](https://doi.org/10.1109/EMBC.2017.8037000).
3. <a id="ref-3"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *University of Sheffield*, 2019. <http://etheses.whiterose.ac.uk/24588/> PhD thesis [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)
4. <a id="ref-4"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> PhD thesis; includes the yes-versus-no studies published in 2017 [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
5. <a id="ref-5"></a>Torres-García, A. A., Reyes-García, C. A., Villaseñor-Pineda, L., García-Aguilar, G. “Implementing a fuzzy inference system in a multi-objective EEG channel selection model for imagined speech classification.” *Expert Systems with Applications*, 2016, 59, 1–12. doi:[10.1016/j.eswa.2016.04.011](https://doi.org/10.1016/j.eswa.2016.04.011).
6. <a id="ref-6"></a>Shah, U., Alzubaidi, M., Mohsen, F., Alam, T., Househ, M. “Ensemble-based feature engineering mechanism to decode imagined speech from brain signals.” *Informatics in Medicine Unlocked*, 2024, 47, 101491. doi:[10.1016/j.imu.2024.101491](https://doi.org/10.1016/j.imu.2024.101491). [wiki: doi-10.1016-j.imu.2024.101491](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.imu.2024.101491/article.md)
7. <a id="ref-7"></a>Rahimipour Anaraki, J., Moon, J., Chau, T. “Revisiting the Application of Feature Selection Methods to Speech Imagery BCI Datasets.” *arXiv preprint*, 2020. arXiv:[2008.07660](https://arxiv.org/abs/2008.07660). [wiki: arxiv-2008.07660](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.07660/article.md)
8. <a id="ref-8"></a>Rekrut, M., Ihl, J., Jungbluth, T., Krüger, A. “How low can you go: evaluating electrode reduction methods for EEG-based speech imagery BCIs.” *Frontiers in Neuroergonomics*, 2025, 6, 1578586. doi:[10.3389/fnrgo.2025.1578586](https://doi.org/10.3389/fnrgo.2025.1578586). [concurrent] [wiki: pmc-12263900-elecred](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12263900-elecred/article.md) [wiki: doi-10.3389-fnrgo.2025.1578586](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnrgo.2025.1578586/article.md)
9. <a id="ref-9"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md)
10. <a id="ref-10"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “Decoding Imagined Speech using Wavelet Features and Deep Neural Networks.” *2019 IEEE 16th India Council International Conference (INDICON)*, 2019. doi:[10.1109/INDICON47234.2019.9028925](https://doi.org/10.1109/INDICON47234.2019.9028925). arXiv:[2003.10433](https://arxiv.org/abs/2003.10433). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks) [wiki: arxiv-2003.10433](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.10433/article.md)
11. <a id="ref-11"></a>Saha, P., Fels, S., Abdul-Mageed, M. “Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts.” *ICASSP 2019 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2019, 2762–2766. doi:[10.1109/ICASSP.2019.8682330](https://doi.org/10.1109/ICASSP.2019.8682330). arXiv:[1904.04358](https://arxiv.org/abs/1904.04358). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-learning-the-eeg-manifold-for-phonological-categorization-from-active-thoughts) [wiki: arxiv-1904.04358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04358/article.md)
12. <a id="ref-12"></a>Adedotun, H., Akah, P., Ali, N. O. “A Lightweight Real-Time EEG-Based Brain-Computer Interface for Imagined Speech-Controlled Robotics via Machine Learning.” *Emerging Science Innovation*, 2026, 6, 32–49. doi:[10.46604/emsi.2026.15979](https://doi.org/10.46604/emsi.2026.15979). [later] [wiki: emsi-15979-lightweight](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/emsi-15979-lightweight/article.md)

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
- [`components/M06/imagined-speech-eeg-metaheuristic-feature-and-channel-selection.csv`](../../components/M06/imagined-speech-eeg-metaheuristic-feature-and-channel-selection.csv): M06 topic "imagined-speech-eeg-metaheuristic-feature-and-channel-selection", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 34, 7 read in full)


## More reviews in Other sensors

- [Electrode Setup for Electromyography-Based Silent Speech Interfaces: A Pilot Study](../electrode-setup-for-electromyography-based-silent-speech-interfaces-a-pilot-study/) (2025). Level with the group's earlier phone accuracy (48.42% vs best 50.54%), but channels are ranked singly on one speaker and the final eight-channel set is not tested in this paper.
- [Exploring Language Dependency in Ultrasound-to-Speech Synthesis](../exploring-language-dependency-in-ultrasound-to-speech-synthesis/) (2025). The only second-language test of an ultrasound-to-speech system: English mel error was 5-43% higher, but English was the speakers' non-native language and no listening test was run.
- [An in-sensor communication electronic textile for imperceptible and ultrarobust silent speech](../an-in-sensor-communication-electronic-textile-for-imperceptible-and-ultrarobust-silent-speech/) (2026). No shared benchmark with earlier neck-worn or radio-frequency speech sensors (98.7% on five phrases); its surface-wave textile is new, but no aphasic user was tested.
- [Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces](../metric-based-few-shot-learning-framework-for-user-defined-vocabulary-registration-in-electromyograph/) (2026). First EMG-speech result for enrolling unseen silent words from one example (82.85%, 20 words); the scheme existed on lip video since 2017, and the best setup still trains on each new user.
- [Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication](../optimal-sensor-set-for-meg-based-spontaneous-and-intended-speech-decoding-toward-practical-commu/) (2026). Below the best matched result on its own data (64.9% vs 67.19%, uncued intended yes/no). The 7-8-sensor gain is a selection-curve peak with no independent held-out score; no movement control.
- [Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control](../personalizing-myoelectric-silent-speech-interfaces-via-cross-speaker-training-and-voice-timbre-contr/) (2026). First causal silent-EMG voice synthesis with a selectable voice (32 ms, 17 speakers); silent-speech error rates stay at 60.1-68.6% and the cross-speaker gain is set against from-scratch models.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

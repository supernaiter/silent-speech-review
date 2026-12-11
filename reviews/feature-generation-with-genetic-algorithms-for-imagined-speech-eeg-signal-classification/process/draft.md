# Feature Generation with Genetic Algorithms for Imagined Speech Electroencephalogram Signal Classification

Edgar Lara-Arellano, Andras Takacs, Saul Tovar-Arriaga, Juvenal Rodríguez-Reséndiz. Eng (MDPI) 6(4):75, 2025. [doi:10.3390/eng6040075](https://doi.org/10.3390/eng6040075)

## Verdict

The headline, 96% accuracy for two imagined Spanish words (Sí, No) with eight Emotiv electrodes [[1]](#ref-1), shares no measure with earlier work: the closest yes-versus-no imagined-speech EEG results, 63.2% offline and 69.3% online [[2]](#ref-2), were scored on unseen trials, and no later study reports on this subset, so the 96% stands unreplicated today. Both changed components are standard: accuracy-scored electrode selection (M05) was done in 2016 on the same 14-channel headset with imagined Spanish words [[3]](#ref-3), and the genetic search over 214 features per channel (M06) is never compared with the unselected set. The evaluation (M12) is behind and undoes the headline: overlapping one-second windows cut from the same trials are split at random, and the same split scores the genetic search. The claimed superiority over the state of the art (Abstract; Table 4) rests on that figure and on five-vowel and four-word comparators.

## Against the field, component by component

### M06 Features and decoder: genetic feature search

**Usual approach:** all 34 earlier imagined-speech EEG decoders with text in the collection fix their features or rank them by a filter or embedded criterion; none scores feature subsets by classifier accuracy (Appendix). The paper instead encodes 214 features per channel in a 228-bit genome (§ 2.5) and keeps the mask with the best kNN accuracy.

**State of the art:** no study reports on these data; the best earlier yes-versus-no figures (2017-2018) are 63.2% offline and 69.3% online [[2]](#ref-2).

Data-driven feature selection was not new to the task: Min et al. selected features by sparse regression [[4]](#ref-4). The paper adds a wrapper search but no evidence that it helps: Table 3 reports only selected sets, with no accuracy for all 214 features on all 14 channels or for a filter ranking. § 3 even gives k = 7 as optimal and then validates with k = 9. Verdict: standard; a different optimizer for an existing step, with its benefit unmeasured.

### M05 Sensors: electrode subset chosen by the search

**Usual approach:** none of the 34 earlier decoders with text searches channel subsets by classifier accuracy; they use a fixed montage, an anatomical subset or a filter ranking (Appendix). The paper lets the genome switch 14 Emotiv channels and keeps eight (§ 3, Fig. 9).

**State of the art:** in 2025 the [concurrent] study of Rekrut et al. halved 64-channel montages on three speech-imagery datasets by wrapper reduction without a significant loss [[5]](#ref-5).

The closest prior, uncited by the paper, is Torres-García et al.: a multi-objective wrapper on a 14-electrode Emotiv EPOC, 27 participants, five imagined Spanish words [[3]](#ref-3), keeping seven channels at 68.18% against 70% with all channels, as reported by Alsaleh [[6]](#ref-6). Verdict: standard; accuracy-scored channel selection on this headset and language predates the paper, and here the eight channels are picked on the windows later scored.

### M12 Evaluation: window leakage and selection on the test split

**Usual approach:** all four earlier decoders the paper cites and the collection holds keep test trials, or test participants, out of training (Appendix). Min et al. also cut trials into overlapping segments but train and test on segments of separate trials [[4]](#ref-4); Panachakel et al. keep each trial on one side of every fold to avoid data leakage [[7]](#ref-7); Saha et al. report leave-one-subject-out results [[8]](#ref-8).

**State of the art:** a [later] 2026 Emotiv study reports 98.10% on five imagined commands [[9]](#ref-9), also from one random 80/20 split, so no figure on unseen trials exists for this setting.

Each 8-s trial yields 12 windows that overlap their neighbours by 48 of 128 samples (§ 2.1), so the 444 Sí and 480 No windows come from about 37 and 40 trials over 10 participants<!--calc-->. With a random 80/20 split of windows, nearly every test window has sibling windows from its trial in training<!--calc-->. The genetic search then maximizes accuracy on that split for 100 generations, and the "separate experiment" of § 3 re-splits the same 924 windows. The authors cite computational cost for the single split (§ 2.1), which does not apply to grouping the final check by trial. Verdict: behind, against the best comparable work: all four comparators meet the condition.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Imagine a word heard from a speaker, 8 s, eyes closed | Cued imagery trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | One model on windows pooled over 10 participants | Per-participant models | – | standard |
| M04 Use-time action | Two words (Si, No) of nine EEGIS classes | Small closed word sets | – | standard |
| M05 Sensors | 14-channel Emotiv EPOC+; GA keeps 8 channels | No accuracy-scored channel search (34) | – | standard |
| M06 Processing and decoding | 214 hand-crafted features x 14 channels; GA feature mask; kNN | No accuracy-scored feature search (34) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of two word labels | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | One random 80/20 split of overlapping windows; GA fitness on it | Test trials kept out of training and selection (4) | – | behind |
| M13 Device and cost | Offline; seconds per instance | Offline | – | not applicable |

## Where the claims outrun the evidence

- Table 4 sets 96% on two words beside 35.7% to 87% on five vowels and 63.16% to 73.4% on two- and four-word tasks; class counts, chance levels and protocols differ, so the table cannot show superiority.
- The kNN confusion matrix (Fig. 10a) gives 1.0 and 0.88 per-class recall, about 94% accuracy for the stated class balance<!--calc-->, while Table 3 gives 0.96 accuracy and 0.97 recall.
- Eq. (3) defines precision as TP/(TP + TN); § 2.5.1 counts the search space as 228 factorial, not two to the power 228.
- The authors name the limited vocabulary, seconds of latency per instance and drying saline electrodes as limits (§ 4), but not the evaluation.

## What the field needs next

- M12: re-score with folds grouped by trial and by participant, the genetic search run inside training folds only.
- M06: report the unselected 214-feature set and a filter ranking under the same folds.
- M05: compare the eight chosen electrodes with Torres-García et al.'s channel sets on all nine EEGIS classes.

## Questions for the authors

- Could windows of one trial fall in both training and test sets?
- Was the fitness measured on the split that produced Table 3?
- Which k produced Table 3, 7 or 9?
- What accuracy does each participant reach?

## Appendix: literature search

**M06 imagined-speech-eeg-metaheuristic-feature-and-channel-selection (also M05, M12): accuracy-scored selection of features or channels, and separation of test trials.** Inclusion rule: scalp-EEG decoders of imagined, covert or inner speech content first public before 2024-10 (target first public 2025-04; [concurrent] 2024-10 to 2025-10), taken from the 167-study population of imagined-speech EEG records (slot-filled 7,345 unique; keyword matches 167 unique) plus every imagined-speech decoder the target cites; reviews, datasets without a decoding result, neural analyses without a decoder, subject identification, speech-activity detection, synthetic data and intracranial recordings excluded; versions merged by title.

- Population: 47 prior studies (41 in the collection, 34 of them with text; 6 outside it: five cited by the target, refs. 8, 10, 11, 21, 22, and Torres-García et al. 2016 [[3]](#ref-3)). Every candidate row carries an include or exclude decision.
- Design counts (confirmed, from the methods of each study): channels or features chosen by a search scored on classifier accuracy, 1 of 47 (Torres-García et al. 2016, channels); among the 34 with text, 0 of 34; filter or embedded ranking 3 of 34 (Min et al. 2016 [[4]](#ref-4), Panachakel et al. 2020, Deng et al. 2010); no accuracy-scored search 34 of 34; unclassified 12 of 47.
- Keyword matches over the 34 texts for genetic, swarm, grey wolf, wrapper and sequential search were each read at the matching passage (introductions and model tuning only). Recall sample: 10 no-match priors checked at their selection passages, none with an accuracy-scored search. Known-item recall 2 of 2 (Rekrut et al. 2025 [[5]](#ref-5) and the target).
- M12 design count: test trials or test participants kept out of training and selection, 4 of 4 decoders cited by the target with text (Min et al. 2016, Sereshkeh 2017 as reported in [[2]](#ref-2), Panachakel et al. 2019 [[7]](#ref-7), Saha et al. 2019 [[8]](#ref-8)).
- Read at the passages holding the cited designs and values: [[4]](#ref-4), [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8), [[6]](#ref-6), [[5]](#ref-5), [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [feature-generation-with-genetic-algorithms-for-imagined-speech-eeg-signal-classification.bib](feature-generation-with-genetic-algorithms-for-imagined-speech-eeg-signal-classification.bib).

1. <a id="ref-1"></a>Lara-Arellano, E., Takacs, A., Tovar-Arriaga, S., Rodríguez-Reséndiz, J. “Feature Generation with Genetic Algorithms for Imagined Speech Electroencephalogram Signal Classification.” *Eng*, 2025, 6(4), 75. doi:[10.3390/eng6040075](https://doi.org/10.3390/eng6040075). Target [wiki: doi-10.3390-eng6040075](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-eng6040075/article.md)
2. <a id="ref-2"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> PhD thesis; includes the yes-versus-no studies published in 2017 [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
3. <a id="ref-3"></a>Torres-García, A. A., Reyes-García, C. A., Villaseñor-Pineda, L., García-Aguilar, G. “Implementing a fuzzy inference system in a multi-objective EEG channel selection model for imagined speech classification.” *Expert Systems with Applications*, 2016, 59, 1–12. doi:[10.1016/j.eswa.2016.04.011](https://doi.org/10.1016/j.eswa.2016.04.011).
4. <a id="ref-4"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md)
5. <a id="ref-5"></a>Rekrut, M., Ihl, J., Jungbluth, T., Krüger, A. “How low can you go: evaluating electrode reduction methods for EEG-based speech imagery BCIs.” *Frontiers in Neuroergonomics*, 2025, 6, 1578586. doi:[10.3389/fnrgo.2025.1578586](https://doi.org/10.3389/fnrgo.2025.1578586). [concurrent] [wiki: pmc-12263900-elecred](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12263900-elecred/article.md) [wiki: doi-10.3389-fnrgo.2025.1578586](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnrgo.2025.1578586/article.md)
6. <a id="ref-6"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *University of Sheffield*, 2019. <http://etheses.whiterose.ac.uk/24588/> PhD thesis [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)
7. <a id="ref-7"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “Decoding Imagined Speech using Wavelet Features and Deep Neural Networks.” *2019 IEEE 16th India Council International Conference (INDICON)*, 2019. doi:[10.1109/INDICON47234.2019.9028925](https://doi.org/10.1109/INDICON47234.2019.9028925). arXiv:[2003.10433](https://arxiv.org/abs/2003.10433). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks) [wiki: arxiv-2003.10433](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.10433/article.md)
8. <a id="ref-8"></a>Saha, P., Fels, S., Abdul-Mageed, M. “Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts.” *ICASSP 2019 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2019, 2762–2766. doi:[10.1109/ICASSP.2019.8682330](https://doi.org/10.1109/ICASSP.2019.8682330). arXiv:[1904.04358](https://arxiv.org/abs/1904.04358). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-learning-the-eeg-manifold-for-phonological-categorization-from-active-thoughts) [wiki: arxiv-1904.04358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04358/article.md)
9. <a id="ref-9"></a>Adedotun, H., Akah, P., Ali, N. O. “A Lightweight Real-Time EEG-Based Brain-Computer Interface for Imagined Speech-Controlled Robotics via Machine Learning.” *Emerging Science Innovation*, 2026, 6, 32–49. doi:[10.46604/emsi.2026.15979](https://doi.org/10.46604/emsi.2026.15979). [later] [wiki: emsi-15979-lightweight](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/emsi-15979-lightweight/article.md)

# Linguistic representation of vowels in speech imagery EEG

Tsuneo Nitta, Junsei Horikawa, Yurie Iribe, Ryo Taguchi, Kouichi Katsurada, Shuji Shinohara, Goh Kawai. Frontiers in Human Neuroscience 17:1163578, 2023. [doi:10.3389/fnhum.2023.1163578](https://doi.org/10.3389/fnhum.2023.1163578)

## Verdict

The headline 72.6% on five imagined Japanese vowels with each of five participants held out (chance 20%, Table 2) [[1]](#ref-1) lies above the best earlier held-out-participant five-vowel result, 62.76% over 50 participants [[2]](#ref-2), but shares no measure with it, since the scored 56–72 ms chunks were placed manually (§2.4) and filtered by a vowel-specific search over all samples (§2.5); the [later] pooled cross-participant five-vowel test is at chance [[3]](#ref-3). The main change, reference construction (M11), locates vowel segments by eye where all 11 earlier vowel decoders with available methods cut the cued period by a fixed rule (Appendix); it is behind, because the labels come from the signal they are meant to explain, unblinded. The decoder (M06) is standard: no run separates its line spectra, search or CNN from the hand-selected input. Evaluation (M12) is behind: the held-out participant's data enter the labelling and the eigen-space search, so the subject-independent result (§3.2) is not established.

## Against the field, component by component

### M11 Reference construction: hand-labelled syllable chunks

**Usual approach:** All 11 earlier imagined-vowel decoders from scalp EEG with available methods cut the cued imagery period by a fixed rule (Appendix): whole 4 s trials [[4]](#ref-4), 30 fixed segments per 3 s trial [[5]](#ref-5), 64-sample windows overlapping by 85% [[2]](#ref-2). The paper instead marks 7–9-frame consonant-vowel chunks in pooled line spectra (§2.4), labelled by two of the authors (Author contributions).

**State of the art:** On cue-timed windows, the best held-out-participant five-vowel result is 62.76% (2021) [[2]](#ref-2).

The motive is fair: imagined speech has "no reference time signal" (§2.4). But each trial was cued, and the labeller picks, among the "many pseudo-short syllables" the authors themselves see in each interval (§2.4), the chunks that look like the cued one. With no blinding, second labeller or discard count reported, the class enters the input before any classifier runs. Verdict: behind; all 11 priors fix the segment by protocol, three read, yardstick the best comparable work [[2]](#ref-2).

### M06 Decoder: line spectra, eigen-space search and CNN

**Usual approach:** The 11 earlier vowel decoders compute features over the cued period or fixed windows, with classifiers from an extreme learning machine [[5]](#ref-5) to CNNs [[4]](#ref-4), [[2]](#ref-2); none uses linear-prediction line spectra (0 of 11, Appendix).

**State of the art:** 36.8% within participants on whole trials (2024, [later]) [[3]](#ref-3); 62.76% across held-out participants (2021) [[2]](#ref-2).

The only comparison is CNN (72.6%) against subspace classifier (62.8%) on identical selected inputs (Table 2). No ablation in Table 2 or §3.2 isolates the line spectra, the band or the eigen-space search from the hand selection. The formant-like peaks P1 and P2 (§3.1) come from chunks chosen for similarity to per-vowel eigenvectors (§2.5), so the search builds in part of the separation. Verdict: standard; the input is new among vowel decoders, its contribution is not shown.

### M12 Evaluation: held-out participant with shared labelling and search

**Usual approach:** Of 11 earlier vowel decoders, 9 test on trial folds within participants, 1 holds participants out [[2]](#ref-2), and 3 keep test data out of every fitted step [[5]](#ref-5), [[4]](#ref-4), [[6]](#ref-6) (Appendix).

**State of the art:** Held-out-participant accuracy on five imagined vowels is 62.76% (50 participants) and 50.08% (15 participants), training only on the other participants (2021, §4.3) [[2]](#ref-2).

The jack-knife (§3.2) holds one participant out of the CNN only: the test participant's chunks come from the same hand labelling, and the eigen-vector sets are recomposed "from all samples" with the maximum-similarity spectrum selected per vowel (§2.5). Neither is said to be redone per fold. This undoes the named conclusion, subject-independent recognition at 72.6% (§3.2, §4): its margin over the subspace classifier and over the prior 62.76% can come from label-informed selection. The counts also fail: 285 per participant, yet "1425 × 4 = 5700 samples for training" (§3.2), five times the 1140 four participants provide<!--calc-->. Verdict: behind; met by the 3 read priors above, yardstick the best comparable work [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagery of 57 Japanese CV syllables | Cued imagery | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | One model trained on four participants, none on the test participant | Per-participant models | – | standard |
| M04 Use-time action | 57 CV syllables, five repetitions; 285 vowel samples per participant | Cued imagined vowels | – | standard |
| M05 Sensors | 21-channel EEG at 512 Hz, 80–180 Hz band | Scalp EEG | – | standard |
| M06 Processing and decoding | Line spectra, PCA and subspace search, CNN | Features over cue-timed period or fixed windows, of 11 prior (11) | Held-out participant 62.76% [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None (closed set) | No lexicon | – | standard |
| M08 Output | One of five vowel labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Chunks of 56–72 ms placed manually in pooled spectra | Cue-timed period cut by a fixed rule, of 11 prior (11) | Held-out participant on cue-timed windows 62.76% [[2]](#ref-2) | behind |
| M12 Evaluation | Leave-one-participant-out after labelling and search on all | Trial folds within recorded participants, of 11 prior (9) | Held-out participant 62.76% [[2]](#ref-2) | behind |
| M13 Device and cost | Offline laboratory analysis | Offline | – | standard |

## Where the claims outrun the evidence

- No shuffled-label or random-chunk control shows that the P1-P2 vowel ordering (Fig. 10) survives without the selection of §2.4-2.5.
- Scalp EEG at 80–180 Hz (§2.2) overlaps with muscle activity, and no EMG reference or mouthed control is described (§2.1, §2.2).
- "No differences in speech imagery between male and females" (§4) rests on one woman (§2.1); the paper also gives 5 men and 1 woman (§1) against 4 and 1 (§2.1).

## What the field needs next

- M11: labelling blind to the cue, with inter-labeller agreement, against a cue-timed window baseline on the same recordings.
- M12: labelling and eigen-space search redone inside each fold without the held-out participant, with shuffled-label controls.
- M05: EMG channels before 80–180 Hz scalp power is credited to imagery.

## Questions for the authors

- Did the labellers know the cued syllable, and how many chunks were discarded?
- Were the eigen-vector sets rebuilt per fold without the test participant, and how is a test sample's frame chosen without its label?
- Which CNN settings and seeds were used, and is the training set 1140 or 5700 samples<!--calc-->?

## Appendix: literature search

Population for all three topics: decoders that classify imagined or covert vowels (two or more vowel classes) from scalp EEG, first public before 2022-11 (target first public 2023-05), from the works the target cites and the collection by title and vowel-task search; versions merged by real title; intracranial, MEG, animal and perception-only recordings, reviews, synthetic data and studies without vowel classes excluded; 2022-11 to 2023-11 is [concurrent]. 18 prior unique studies: 11 with available methods (Min 2016 [[5]](#ref-5), Yoshimura 2016 [[6]](#ref-6), Nguyen 2018, Saha 2019, arXiv 1911.04255, Chengaiyan 2020, Cooney 2020 [[4]](#ref-4), Singh and Gumaste 2020, Rahimipour Anaraki 2020, Sarmiento 2021 [[2]](#ref-2), Simistira Liwicki 2022) and 7 without source text, unclassified (Kamalakkannan 2014, Matsumoto and Hori 2014, Lee and Sim 2015, Rojas and Ramos 2016, Pressel Coretto 2017, Cooney 2019, Tamm 2020). Cited by the target and excluded: Zhao 2021 (consonant initials), Wang 2012 (perceived phonemes), intracranial and review papers. [concurrent]: 1 (a 2023 multivariate-decomposition decoder). [later]: Carvalho 2024 [[3]](#ref-3) and 3 others. Known-item recall 1.0 (4 of 4 cited or same-task vowel decoders with source text).

M06, unl-conicet-imagined-speech-classification. Inclusion rule: the population above; design compared, the classifier input unit (whole cue-timed trials or fixed windows, against hand-selected sub-trial chunks) and the feature family. Collection counts for the topic: 7,345 studies with the slot filled (slot-filled, unique studies). Design counts (of 11): features from the cue-timed period or fixed windows 11; hand-selected chunks 0; linear-prediction line spectra 0. Read: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3). Known-item recall 1.0.

M12, imagined-speech-class-order-and-test-split. Inclusion rule: the population above; design compared, the unit separating test from training data and whether test data enter a label-using step. Collection counts: 6,960 studies with the slot filled (slot-filled, unique studies). Design counts (of 11): trial folds or splits within the recorded participants 9; all participants pooled 1; held-out participant 1; test data stated to stay out of fitted steps 3; label-informed placement or selection on test data 0. Read: [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4), [[6]](#ref-6), [[3]](#ref-3).

M11, imagined-speech-eeg-segment-labelling. Inclusion rule: the population above; design compared, how the classified segment is located within the imagery period, by the cue protocol with a fixed rule or by inspecting the recorded EEG; audio-derived labels of overt or perceived speech and visual artifact rejection are not segment labelling. Collection counts: 234 studies with the slot filled (slot-filled, unique studies); 104 unique studies by keyword match on imagined or covert speech with vowels or syllables, plus 41 records by labelling terms in the main text; every one of the 179 records decided, 0 unclassified. Design counts (of 11): segment fixed by the cue protocol and cut by a fixed rule 11; segments located by inspecting the EEG 0. Labelling-term check over all main texts that mention imagined, covert, inner or unspoken speech and EEG: 50 hits, 3 with the design, all versions of the target; the rest label audio or overt speech, annotate behaviour or text, or select artifact components by eye. Read: [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [linguistic-representation-of-vowels-in-speech-imagery-eeg.bib](linguistic-representation-of-vowels-in-speech-imagery-eeg.bib).

1. <a id="ref-1"></a>Nitta, T., Horikawa, J., Iribe, Y., Taguchi, R., Katsurada, K., Shinohara, S., et al. “Linguistic representation of vowels in speech imagery EEG.” *Frontiers in Human Neuroscience*, 2023, 17, 1163578. doi:[10.3389/fnhum.2023.1163578](https://doi.org/10.3389/fnhum.2023.1163578). Target; received 2023-02-10, accepted 2023-04-27, published 2023-05-18 [wiki: doi-10.3389-fnhum.2023.1163578](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2023.1163578/article.md) [wiki: pmc-10237317-vowelimagery](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10237317-vowelimagery/article.md) [wiki: pmc-10237317-vowelimg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10237317-vowelimg/article.md)
2. <a id="ref-2"></a>Sarmiento, L. C., Villamizar, S., López, O., Claros Collazos, A., Sarmiento, J., Bacca Rodríguez, J. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recognition-of-eeg-signals-from-imagined-vowels-using-deep-learning-methods) [wiki: doi-10.3390-s21196503](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21196503/article.md) [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md)
3. <a id="ref-3"></a>Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Comstock, L., Lainscsek, C. “Decoding imagined speech with delay differential analysis.” *Frontiers in Human Neuroscience*, 2024, 18, 1398065. doi:[10.3389/fnhum.2024.1398065](https://doi.org/10.3389/fnhum.2024.1398065). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-with-delay-differential-analysis) [wiki: doi-10.3389-fnhum.2024.1398065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2024.1398065/article.md) [wiki: pmc-11140152-dda-imagined-speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-dda-imagined-speech/article.md) [wiki: pmc-11140152-delaydiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-delaydiff/article.md)
4. <a id="ref-4"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-hyperparameter-optimization-in-machine-and-deep-learning-methods-for-decoding-imagined) [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md) [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md)
5. <a id="ref-5"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md) [wiki: pmc-5206788-kumar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-kumar/article.md)
6. <a id="ref-6"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)

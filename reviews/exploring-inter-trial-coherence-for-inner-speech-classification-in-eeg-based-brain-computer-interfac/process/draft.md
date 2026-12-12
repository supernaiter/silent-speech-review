# Exploring inter-trial coherence for inner speech classification in EEG-based brain–computer interface

Diego Lopez-Bernal, David Balderas, Pedro Ponce, Arturo Molina. Journal of Neural Engineering 21(2):026048, 2024. DOI: [10.1088/1741-2552/ad3f50](https://doi.org/10.1088/1741-2552/ad3f50)

## Verdict

At first public in April 2024 the paper's 59.55% (SVM) and 56.08% (kNN) four-word accuracy on the Thinking Out Loud recordings [[1]](#ref-1) [[2]](#ref-2) had no shared measure with earlier work: the best earlier figure under a stated trial partition was 36.12% (BiLSTM, four folds per subject, sessions pooled [[3]](#ref-3)), Wei et al. reported 99.24% with no partition unit [[4]](#ref-4), and today nested cross-validation puts seven decoders at 23.0% to 25.2% balanced accuracy against 25% chance [[5]](#ref-5) [later], while the best per-participant figure under random folds is 90.23% [[6]](#ref-6) [later]. The changed component, per-word phase templates at the points of highest inter-trial coherence (ITC), is standard: new on these recordings (0 of 3 priors, Appendix), but no result separates the feature from how its templates are built. As described in Secs. 2.3.2 to 2.4, each word's templates are averaged over the roughly 20 trials of a session before the 5-fold evaluation, with no statement that test trials are left out, so each test trial helps form its own class template. That gap undoes the main conclusion, "significantly superior results" over the two same-dataset works (Sec. 5), which also compares within-session scores against pooled-session ones and lists 31.30% as the best of Gasparini et al., who report 36.1% (their Table 3).

## Against the field, component by component

### M06 Features: per-word phase templates at high-ITC points

**Usual approach:** Of the three earlier decoders on these recordings (Appendix), two run hand-crafted features through a shallow classifier [[3]](#ref-3) [[4]](#ref-4) and two run networks on the signals [[7]](#ref-7) [[3]](#ref-3); none uses phase consistency across trials. The paper keeps SVM and kNN but uses per-word, per-session circular-mean phases at the 15 highest-ITC points of each channel and scores each trial by its phase errors to them, 5760 features (Secs. 2.3.2, 2.3.3).

**State of the art:** On these recordings the best per-participant figure is 90.23% (2026, 5-fold random folds) [[6]](#ref-6) [later]; under nested cross-validation (2026) seven decoders reach 23.0% to 25.2% [[5]](#ref-5) [later].

The feature is supervised by construction: a word's template comes only from trials with that label. If it includes the test trials, as the order of Secs. 2.3.2 to 2.4 implies, a test trial supplies about one twentieth of its own word's circular mean<!--calc-->, pulling that template toward it, and the per-trial choice of the 15 lowest-error points among 60 (Sec. 2.3.3) then records which template lies closest. With 5760 features against about 50 samples per class (Sec. 4), such small biases suffice for an SVM. It stays standard until templates fitted inside the folds reproduce the gain.

### M12 Evaluation: where templates and settings come from

**Usual approach:** Of the three earlier decoders on these recordings, one states per-subject trial folds in which each test trial is scored from its own label-free features, with the three sessions pooled and 118 to 142 test trials per fold [[3]](#ref-3); one states no partition unit [[4]](#ref-4); one is unclassified. The paper runs 5-fold cross-validation within each session, about 16 test trials per fold<!--calc-->, and fixes the templates, the ITC points, the 1.5 s to 3.5 s window (Sec. 2.3.2) and k = 9 (Sec. 3) on the same trials, with no statement of fitting inside the training folds.

**State of the art:** Nested cross-validation on these recordings (2026) gives 23.0% to 25.2% balanced accuracy for seven decoders, chance 25% [[5]](#ref-5) [later].

The verdict is not reported, and this is the evaluation gap that changes a conclusion: the claimed 33.35-point gain over spectral power with SVM (Sec. 5) sets within-session scores with class templates against pooled-session scores with label-free features. No significance test supports "significantly".

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued inner speech, four words | Cued inner speech | – | standard |
| M02 Training-only supervision | Word labels only | Class labels only | – | standard |
| M03 Training and adaptation | One model per subject and session | Per-participant training | – | standard |
| M04 Use-time action | Offline, four words, 10 subjects | Offline cued inner speech, closed set | – | standard |
| M05 Sensors | 128-channel EEG, ICA | Scalp EEG, recorded channels | – | standard |
| M06 Processing and decoding | Per-word phase templates at high-ITC points; SVM, kNN | Of 3 prior on Thinking Out Loud: hand-crafted features with a shallow classifier (2) | 23.0-25.2% balanced accuracy, nested CV, chance 25% [[5]](#ref-5) [later] | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of four word labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | 5-fold within session; template fitting unstated | Of 3 prior on Thinking Out Loud: per-subject trial folds, label-free per-trial features (1) | 23.0-25.2% balanced accuracy, nested CV [[5]](#ref-5) [later] | not reported |
| M13 Device and cost | Offline; no code | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- Against the best number Gasparini et al. report, 36.1% (their Table 3), the gap is 23.45 points<!--calc-->, not 33.35, and the protocols still differ.
- Sec. 2.3.2 gives about 20 trials per word and session; Sec. 4 gives 50 samples per class, although classifiers are trained per session with about 16 per class in each training fold<!--calc-->.
- The squared correlation of 0.0163 between word features (Sec. 4) does not show overfitting; a train-test gap or a label-shuffle control would.
- The authors themselves state the overfitting risk (Sec. 4), call cross-dataset comparisons unfair and say the method is not yet meant for online use (Sec. 5).

## What the field needs next

- M12: refit the ITC points, templates, window and k inside the training folds of a nested scheme and report beside [[5]](#ref-5).
- M06: a label-shuffle control (permuted-label templates must give 25%) and an ablation with label-free per-trial phase at fixed points.
- M03 and M04: train on two sessions and test on the third, since the templates are session-specific.

## Questions for the authors

- Were the ITC maps, the top-15 points and the circular-mean templates computed from training-fold trials only, and is the code available?
- On which data were k = 9 and the SVM settings chosen?
- What accuracy does the pipeline give with shuffled labels?
- Why does Table 4 list 31.30% for Gasparini et al. rather than 36.1%?

## Appendix: literature search

Window: prior = first public before 2023-10-16; [concurrent] 2023-10-16 to 2024-10-16; [later] after 2024-10-16 (target first public 2024-04-16, accepted manuscript online; version of record 2024-04-26).

- M06, thinking-out-loud-inner-speech-decoder-family (topic table, append-only). Inclusion rule: decoders evaluated on the four-word Thinking Out Loud recordings (OpenNeuro ds003626), any decoder and condition subset, versions merged by title; dataset descriptors, reviews, analyses without a word classifier and decoders on other recordings excluded. Slot-filled: 7,345 unique studies; keyword match: 23 unique studies, plus a main-text search for the dataset name; every candidate included or excluded. Prior designs at the target's date (of 3, labelled study by study): hand-crafted features with a shallow classifier 2 ([[3]](#ref-3), [[4]](#ref-4)); network on the signals 2 ([[7]](#ref-7), from the target's Table 4, and [[3]](#ref-3)); phase consistency across trials or per-word templates 0. [Concurrent]: [[8]](#ref-8), hybrid small-world network, partition unit not stated. [Later]: Tasin et al. 2024, Radwan et al. 2025, [[6]](#ref-6), [[5]](#ref-5) and five others; two theses of 2026 are date unresolved. Same group: no earlier decoder. Read at the deciding passage: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6). Known-item recall 1.0 (1 of 1 same-dataset decoder cited by the target and held in the collection; van den Berg et al. 2021 has no record). The other decoders in the target's reference list use other recordings and are excluded by the rule.
- M12, thinking-out-loud-inner-speech-partition-unit (topic table, append-only). Inclusion rule: the population above; design compared: the stated train/test partition unit and whether every quantity fitted with labels is stated to come from training trials only. Slot-filled: 6,960 unique studies; keyword match: 23 unique studies. Prior designs (of 3): per-subject trial folds with label-free per-trial features 1 ([[3]](#ref-3)); partition unit not stated 1 ([[4]](#ref-4), 99.24%); unclassified 1 ([[7]](#ref-7)); class templates built from trials that later serve as test trials 0. Read: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [exploring-inter-trial-coherence-for-inner-speech-classification-in-eeg-based-brain-computer-interfac.bib](exploring-inter-trial-coherence-for-inner-speech-classification-in-eeg-based-brain-computer-interfac.bib).

1. <a id="ref-1"></a>Lopez-Bernal, D., Balderas, D., Ponce, P., Molina, A. “Exploring inter-trial coherence for inner speech classification in EEG-based brain–computer interface.” *Journal of Neural Engineering*, 2024, 21, 026048. doi:[10.1088/1741-2552/ad3f50](https://doi.org/10.1088/1741-2552/ad3f50). Target; version of record 26 April 2024, accepted manuscript online 16 April 2024. [wiki: doi-10.1088-1741-2552-ad3f50](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad3f50/article.md)
2. <a id="ref-2"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; dataset descriptor of the Thinking Out Loud recordings (bioRxiv 2021-04); cited by the target. [wiki: pmc-8844234-thinkoutloud](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkoutloud/article.md) [wiki: pmc-8844234-innerspeechds](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-innerspeechds/article.md) [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md) [wiki: biorxiv-2021.04.19.440473](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2021.04.19.440473/article.md)
3. <a id="ref-3"></a>Gasparini, F., Cazzaniga, E., Saibene, A. “Inner speech recognition through electroencephalographic signals.” *arXiv preprint*, 2022. arXiv:[2210.06472](https://arxiv.org/abs/2210.06472). Prior; BiLSTM 36.1% on raw data from all channels (Table 3), per-subject four folds with sessions pooled; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-recognition-through-electroencephalographic-signals) [wiki: arxiv-2210.06472](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2210.06472/article.md)
4. <a id="ref-4"></a>Wei, X., Surjana, A. I., Söffker, D. “Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM).” *Research Square preprint*, 2022. doi:[10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1). Prior; SVM on intrinsic mode functions, four Thinking Out Loud words, 99.24% (Table 6), partition unit not stated; not cited by the target. [wiki: doi-10.21203-rs.3.rs-2287259-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-2287259-v1/article.md)
5. <a id="ref-5"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; subject-specific nested cross-validation benchmark including Thinking Out Loud (Table 4, balanced accuracy). [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
6. <a id="ref-6"></a>Elnoor M. Abdalla, H., Basri, H., Aris, I., Yusof Khan, A. H. K., Natarajan, S., Adha, M. S., et al. “EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model.” *Open Research Africa*, 2026, 8, 26. doi:[10.12688/openresafrica.16257.3](https://doi.org/10.12688/openresafrica.16257.3). Later; dual-branch phase-locking and CSP network; Thinking Out Loud added in version 3 (5 October 2026), 90.23% per participant, 5-fold. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-based-inner-speech-decoding-using-phase-locking-and-spatial-features-with-a-dual-branch-deep-lea) [wiki: doi-10.12688-openresafrica-16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica-16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.1/article.md) [wiki: openresafrica-16257-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-3/article.md) [wiki: openresafrica-16257-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-innerspeech/article.md) [wiki: ora-16257-phaseinner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-16257-phaseinner/article.md) [wiki: ora-8-26-dualbranch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-8-26-dualbranch/article.md)
7. <a id="ref-7"></a>van den Berg, B., van Donkelaar, S., Alimardani, M. “Inner Speech Classification using EEG Signals: A Deep Learning Approach.” *2021 IEEE 2nd International Conference on Human-Machine Systems (ICHMS)*, 2021, 1-4. doi:[10.1109/ICHMS53169.2021.9582457](https://doi.org/10.1109/ICHMS53169.2021.9582457). Prior; EEGNet on the four Thinking Out Loud words, 29.67% as listed in the target's Table 4; cited by the target.
8. <a id="ref-8"></a>Sun, S. “A hybrid neural network based on the small-world network for inner speech recognition.” *Applied and Computational Engineering*, 2024, 42. doi:[10.54254/2755-2721/42/20230786](https://doi.org/10.54254/2755-2721/42/20230786). Concurrent; hybrid small-world network on Thinking Out Loud, partition unit not stated. [concurrent] [wiki: doi-10.54254-2755-2721-42-20230786](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.54254-2755-2721-42-20230786/article.md)

# Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG

Frederik Møllskov Trier, Xiaopeng Mao, Sadasivan Puthusserypady. arXiv preprint, 2026. [arXiv:2609.29820](https://arxiv.org/abs/2609.29820)

## Verdict

At first public (September 2026) the paper's 49.03% three-class accuracy on held-out subjects [[1]](#ref-1) was the first figure of its kind on the Kumar et al. envisioned-speech recordings, where earlier work reported 85.20% for the same three categories [[2]](#ref-2) and about 97% for ten-item classes [[3]](#ref-3) without a stated subject-wise split; it remains the only held-out-subject result on this task without labelled calibration (Appendix), the nearest being 78.86% on 30 classes after fine-tuning on 20% of each test subject's trials [[4]](#ref-4) [concurrent]. The paper changes the evaluation, moving this benchmark from pooled splits to subject-wise folds (standard for the field, new for the dataset), and the features, where log band power beats statistical features by 11 points under identical folds (standard). The main claim, that pooled-split figures here say little about new users, holds. The word "strictly" is weaker than it reads: each test subject is z-scored with its own statistics, and subject identity across the class directories rests on an unchecked re-indexing. "Imagined speech" also outruns a task of eyes-closed imagery of shown letters, digits and pictures, and the alpha-band dominance points to visual imagery.

## Against the field, component by component

### M12 Evaluation: subject-wise folds on a benchmark used with pooled splits

**Usual approach:** Both earlier decoders on these recordings in the Appendix population split pooled trials without grouping by subject, 80:20 [[5]](#ref-5) or a plain train/test split [[6]](#ref-6) (2 of 2, Appendix); the target notes that earlier work leaves the split unstated (§I). The paper groups five folds by subject and votes 1 s window decisions into one decision per 10 s trial (§II-F).

**State of the art:** As of 2026, none of the four studies in the Appendix population other than the target reports a held-out-subject result on the three-class task (Appendix). The closest is 78.86% on all 30 items with calibration on each test subject (2026) [[4]](#ref-4) [concurrent], a different granularity and protocol.

The design is not new to imagined-speech EEG: [[7]](#ref-7) tested on a subject held out of 15 and reported 50.08% on five vowels. On the same recordings a transformer fell from 94.14% under a random split to 43.39% under grouped folds [[4]](#ref-4) [concurrent], which supports the paper's premise. Verdict: standard; the contribution is a reference number, not a new design.

### M06 Features: log band power with a random forest

**Usual approach:** Both earlier decoders on these recordings in the Appendix population feed band-filtered windows into a CNN-LSTM [[5]](#ref-5), [[6]](#ref-6) (2 of 2, Appendix); the dataset paper used statistical time-domain features with a random forest [[2]](#ref-2). The paper uses log power in five bands on each of 14 channels with a 200-tree random forest (§II-E, II-F).

**State of the art:** As of 2026, none of the studies in the Appendix population tests another feature set on held-out subjects for this task (Appendix), so the 49.03% stands alone.

The 49.03% against 37.97% comparison is label-matched: same subjects, folds, voting and classifier (Table I), a gain of 11.06 points or 29% relative<!--calc-->, significant over subject means (p = 0.018, §III). Band power with a shallow classifier is a textbook EEG representation: standard. The useful finding is the band ranking: on held-out subjects alpha alone gives 46.67% (Table III), whereas under a pooled split alpha and theta contributed least [[5]](#ref-5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagery of a shown letter, digit or picture, no user training | Cued imagery | – | standard |
| M02 Training-only supervision | Category labels from the prompts | Class labels | – | standard |
| M03 Training and adaptation | Pooled training on the subjects of four folds; no calibration on the test subject | Per-subject or pooled training | – | standard |
| M04 Use-time action | View an item, then 10 s of eyes-closed imagery; offline | Cued imagined speech | – | standard |
| M05 Sensors | 14-channel consumer headset, 128 Hz, minimal artifact removal | Scalp EEG | – | standard |
| M06 Processing and decoding | Log band power, five bands on 14 channels, 200-tree random forest, majority vote over 1 s windows | Band-filtered windows into a CNN-LSTM (2 of 2 prior on the dataset) (0) | – | standard |
| M07 Lexicon and LM | None (closed set of three categories) | No lexicon | – | standard |
| M08 Output | One category label per 10 s trial | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompt category | Prompt identity | – | standard |
| M12 Evaluation | Subject-wise five-fold cross-validation, trial-level vote | Pooled train/test split with no held-out subjects (2 of 2 prior on the dataset) (0) | – | standard |
| M13 Device and cost | Offline analysis with a consumer headset | Offline analysis | – | standard |

## Where the claims outrun the evidence

- **Speech or visual imagery.** Each trial shows an item and then asks for 10 s of eyes-closed imagination (§II-B), and the classes are categories of visual items. The authors themselves raise occipital involvement and tie alpha to the closed-eyes task (§IV). Without a speech-specific control this is category decoding of envisioned items.
- **"Strictly" subject-independent.** Features are z-scored per subject with that subject's own mean and standard deviation (§II-C, Eq. 1), so a new user must first supply unlabelled trials covering all classes.
- **Subject identity.** Digit directories run 0–24 with two indices missing while the others run 0–22, and all were re-indexed as indexing errors (§II-C). Since each class is one directory, subject-wise grouping depends on this alignment, which the paper does not check (§II-C).
- **Band selection on test folds.** Bands were added by accuracy on the scoring folds (§II-G), so the 52.83% four-band figure (Table III) is optimistic; the authors find no set significantly different from the full model (§III).

## What the field needs next

- **M12:** re-run the published CNN-LSTM and transformer decoders on these recordings under the same released subject-wise folds.
- **M03 / M12:** report the pipeline with normalization statistics from training subjects only.
- **M04:** separate speech imagery from visual imagery of the same items before citing the benchmark as imagined speech.

## Questions for the authors

- How was it established that re-indexed directory k is the same person in all three conditions?
- Are a test subject's z-score statistics computed over all its windows, all classes included?
- What does the spectral pipeline score at the ten-item level?

## Appendix: literature search

- **M12 kumar-envisioned-speech-eeg-evaluation-protocol.** Inclusion rule: decoders evaluated on the Kumar et al. envisioned-speech EEG recordings (23 participants, 14-channel Emotiv EPOC+, ten characters, ten digits, ten everyday objects) at any class granularity; design compared: held-out-subject test versus pooled split, calibration recorded separately; reviews, citing-only papers and other envisioned-speech corpora excluded; versions merged. Counts: slot-filled 6,960 unique studies; keyword matches: 4 unique studies in study summaries and 22 further records in the main text; 26 records merged into 15 studies, 4 included (target, 2 prior, 1 [concurrent]), 11 excluded. Usual design among prior decoders: pooled train/test split with no held-out subjects, 2 of 2 (confirmed). Cited by the target but outside the population: the dataset paper [[2]](#ref-2), ThoughtViz (Tirupattur et al. 2018) and [[3]](#ref-3). Read in full or at the deciding passage: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[4]](#ref-4). Known-item recall: 1.0 (1 of 1 cited decoder on the dataset present in the population).
- **M06 kumar-envisioned-speech-eeg-features.** Inclusion rule: same population; design compared: log band power with a shallow classifier, statistical time-domain features with a shallow classifier, or band-filtered signal windows into a deep network. Counts: slot-filled 7,345 unique studies; same 4 included studies. Usual design among prior decoders: band-filtered windows into a CNN-LSTM, 2 of 2 (confirmed); band power with a shallow classifier 0 of 2. Read: as above. Known-item recall: 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-imagined-speech-a-strictly-subject-independent-approach-using-eeg.bib](decoding-imagined-speech-a-strictly-subject-independent-approach-using-eeg.bib).

1. <a id="ref-1"></a>Trier, F. M., Mao, X., Puthusserypady, S. “Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.29820](https://doi.org/10.48550/arXiv.2609.29820). arXiv:[2609.29820](https://arxiv.org/abs/2609.29820). Target. [wiki: arxiv-2609-29820-strictimg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-29820-strictimg/article.md) [wiki: arxiv-2609-29820-kumarsi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-29820-kumarsi/article.md) [wiki: arxiv-2609.29820](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.29820/article.md) [wiki: arxiv-2609.29820-siisr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.29820-siisr/article.md)
2. <a id="ref-2"></a>Kumar, P., Saini, R., Roy, P. P., Sahu, P. K., Dogra, D. P. “Envisioned speech recognition using EEG sensors.” *Personal and Ubiquitous Computing*, 2018, 22(1), 185–199. doi:[10.1007/s00779-017-1083-4](https://doi.org/10.1007/s00779-017-1083-4). Prior; the dataset and its random-forest baseline; cited by the target (ref. 4).
3. <a id="ref-3"></a>Gallo, I., Corchs, S. “Thinking is Like Processing a Sequence of Spatial and Temporal Words.” *2024 International Joint Conference on Neural Networks (IJCNN)*, 2024, 1–8. doi:[10.1109/IJCNN60899.2024.10650922](https://doi.org/10.1109/IJCNN60899.2024.10650922). Prior; transformer on the same dataset; cited by the target (ref. 7).
4. <a id="ref-4"></a>Elwasify, F., Shaaban, E., Abdelmoneem, R. M. “EEG imagined speech neuro-signal preprocessing and deep learning classification.” *Scientific Reports*, 2026, 16, 10604. doi:[10.1038/s41598-026-39395-6](https://doi.org/10.1038/s41598-026-39395-6). Concurrent; same dataset, 30 classes, random split, grouped k-fold and leave-one-subject-out with calibration. [concurrent] [wiki: doi-10.1038-s41598-026-39395-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-026-39395-6/article.md) [wiki: pmc-13039726-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13039726-eeg/article.md) [wiki: pmc-13039726-imdl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13039726-imdl/article.md)
5. <a id="ref-5"></a>Tripathi, A. “Analysis of EEG frequency bands for Envisioned Speech Recognition.” *arXiv preprint*, 2022. doi:[10.48550/arXiv.2203.15250](https://doi.org/10.48550/arXiv.2203.15250). arXiv:[2203.15250](https://arxiv.org/abs/2203.15250). Prior; same dataset, 80:20 split, ten-class per category; cited by the target (ref. 6). [wiki: arxiv-2203.15250-eegbands](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.15250-eegbands/article.md)
6. <a id="ref-6"></a>Altharmani, S. F., Althobaiti, M. M. “Speech Decoding from EEG Signals.” *International Journal of Advanced Computer Science and Applications*, 2025, 16(4). doi:[10.14569/IJACSA.2025.0160485](https://doi.org/10.14569/IJACSA.2025.0160485). Prior; same dataset, three-class task, train/test split without held-out subjects. [wiki: ijacsa-160485-eeg-decode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ijacsa-160485-eeg-decode/article.md)
7. <a id="ref-7"></a>Sarmiento, L. C., Villamizar, S., López, O., Collazos, A. C., Sarmiento, J., Rodríguez, J. B. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). Prior; held-out-subject testing on five imagined vowels. [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md)

# Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG

Frederik Møllskov Trier, Xiaopeng Mao, Sadasivan Puthusserypady. arXiv preprint, 2026. [arXiv:2609.29820](https://arxiv.org/abs/2609.29820)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagery of a shown letter, digit or picture, no user training | Cued imagery |  | ● Standard (Dataset protocol of the source recordings.) |
| M02 Teacher signal | Category labels from the prompts | Class labels |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Pooled training on the subjects of four folds; no calibration on the test subject | Per-subject or pooled training |  | ● Standard (Test subjects are z-scored with their own feature statistics (§II-C).) |
| M04 Use-time act | View an item, then 10 s of eyes-closed imagery; offline | Cued imagined speech |  | ● Standard (The task mixes visual and verbal imagery; no speech-specific control.) |
| M05 Sensing | 14-channel consumer headset, 128 Hz, minimal artifact removal | Scalp EEG |  | ● Standard (Authors concede minimal artifact removal and no channel selection (Sec. IV).) |
| M06 Decoding | Log band power, five bands on 14 channels, 200-tree random forest, majority vote over 1 s windows | Band-filtered windows into a CNN-LSTM (2 of 2 prior in the population; wider set varied) | 2 of 2 | ● Standard (Beats a re-windowed, unfiltered statistical baseline by 11 points; filtering and features change together.) |
| M07 Runtime aids | None (closed set of three categories) | No lexicon |  | ● Standard (Closed-set classification.) |
| M08 Output | One category label per 10 s trial | Class label |  | ● Standard (Coarse level only; the ten-item level is not tested.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompt category | Prompt identity |  | ● Standard (Labels from the shown item.) |
| M12 Evaluation | Subject-wise five-fold cross-validation, trial-level vote | Pooled train/test split with no held-out subjects (2 of 2 prior on the dataset) | 2 of 2 | ● Standard (First held-out-subject figure on this dataset; the design is established elsewhere. Subject re-indexing conflicts with a concurrent reading of the same data.) |
| M13 Hardware & limits | Offline analysis with a consumer headset | Offline analysis |  | ● Standard (No online use.) |

</details>

## Verdict

At first public (September 2026) the paper's 49.03% three-class accuracy on held-out subjects [[1]](#ref-1) was the first figure of its kind on the Kumar et al. envisioned-speech recordings, where earlier work reported 85.20% for the same three categories [[2]](#ref-2) and about 97% for ten-item classes [[3]](#ref-3) without a stated subject-wise split; it remains the only held-out-subject result on this task without labelled calibration (Appendix), the nearest being 78.86% on 30 classes after calibration on 20% of each test subject's data [[4]](#ref-4) [concurrent]. The paper changes the evaluation, moving this benchmark from unstated or pooled splits to subject-wise folds (standard for the field, new for the dataset), and the features plus filtering, which together beat statistical features by 11 points under identical folds (standard). The main claim, that earlier figures say little about new users, holds. The word "strictly" is weaker than it reads: each test subject is z-scored with its own statistics, and its re-indexing of subjects across the class directories conflicts with a [concurrent] study of these recordings [[4]](#ref-4). "Imagined speech" also outruns a task of eyes-closed imagery of shown items, where alpha dominates.

## Against the field, component by component

### M12 Evaluation: subject-wise folds on a benchmark used with pooled splits

**Usual approach:** Both earlier decoders on these recordings in the Appendix population split pooled trials without grouping by subject, 80:20 [[5]](#ref-5) or a plain train/test split [[6]](#ref-6) (2 of 2, Appendix), as does [[7]](#ref-7); the target notes that earlier work leaves the split unstated (§I).

**State of the art:** As of 2026, no study in the Appendix population besides the target tests held-out subjects on the three-class task (Appendix); the closest is 78.86% on 30 items over 20 subjects with calibration (2026) [[4]](#ref-4) [concurrent].

The design is not new: [[8]](#ref-8) tested held-out subjects on five imagined vowels (50.08%). On the same recordings a transformer fell from 94.14% under a random split to 43.39% when windows were grouped (subjects still in both sets) and to 28.41% on held-out subjects even after calibration [[4]](#ref-4) [concurrent], which supports the paper's premise. Verdict: standard; the contribution is a reference number.

### M06 Features: log band power with a random forest

**Usual approach:** Both earlier decoders on these recordings in the Appendix population feed band-filtered windows into a CNN-LSTM [[5]](#ref-5), [[6]](#ref-6) (2 of 2, Appendix); outside it, designs range from a random forest [[2]](#ref-2) to GRU encoders [[7]](#ref-7) and a transformer [[3]](#ref-3). The paper uses log power in five bands on each of 14 channels with a 200-tree random forest (§II-E, II-F).

**State of the art:** As of 2026, no other feature set has been tested on held-out subjects for this task (Appendix).

The 49.03% against 37.97% comparison shares subjects, folds, voting and classifier (Table I), a gain of 11.06 points or 29% relative<!--calc-->, significant over subject means (p = 0.018, §III), but not filtering: only the spectral pipeline is notch- and band-pass-filtered (§II-D, §II-E), so the claim that frequency-domain features transfer better (§V) is not isolated. Band power with a shallow classifier is textbook: standard. The useful finding is the band ranking: on held-out subjects alpha alone gives 46.67% (Table III), whereas for ten-item classes under a pooled split alpha and theta contributed least [[5]](#ref-5); task and split both differ.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagery of a shown letter, digit or picture, no user training | Cued imagery | – | standard |
| M02 Training-only supervision | Category labels from the prompts | Class labels | – | standard |
| M03 Training and adaptation | Pooled training on the subjects of four folds; no calibration on the test subject | Per-subject or pooled training | – | standard |
| M04 Use-time action | View an item, then 10 s of eyes-closed imagery; offline | Cued imagined speech | – | standard |
| M05 Sensors | 14-channel consumer headset, 128 Hz, minimal artifact removal | Scalp EEG | – | standard |
| M06 Processing and decoding | Log band power, five bands on 14 channels, 200-tree random forest, majority vote over 1 s windows | Band-filtered windows into a CNN-LSTM (2 of 2 prior in the population; wider set varied) (2) | – | standard |
| M07 Lexicon and LM | None (closed set of three categories) | No lexicon | – | standard |
| M08 Output | One category label per 10 s trial | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompt category | Prompt identity | – | standard |
| M12 Evaluation | Subject-wise five-fold cross-validation, trial-level vote | Pooled train/test split with no held-out subjects (2 of 2 prior on the dataset) (2) | – | standard |
| M13 Device and cost | Offline analysis with a consumer headset | Offline analysis | – | standard |

## Where the claims outrun the evidence

- **Speech or visual imagery.** Each trial shows an item and then asks for 10 s of eyes-closed imagination (§II-B), and the classes are categories of visual items. The authors tie alpha to the closed-eyes task (§IV).
- **"Strictly" subject-independent.** Features are z-scored per subject with that subject's own mean and standard deviation (§II-C, Eq. 1), so a new user must first supply unlabelled recordings for these statistics.
- **Subject identity.** Digit directories run 0–24 with two indices missing while the others run 0–22, and all were re-indexed as indexing errors (§II-C). The [concurrent] study of the same recordings instead reads directory numbers as people, counting 25 participants, 20 with all 30 classes and one (ID 15) with 29 [[4]](#ref-4); one reading mislabels subjects, and under the wrong one the subject-wise folds leak (§II-C).
- **Band selection on test folds.** Bands were added by accuracy on the scoring folds (§II-G), so the 52.83% four-band figure (Table III) is optimistic; the authors find no set significantly different from the full model (§III).

## What the field needs next

- **M12:** re-run the published deep decoders on these recordings under the same released subject-wise folds.
- **M03 / M06:** report normalization from training subjects only, and statistical features on the band-passed signal.
- **M04:** separate speech imagery from visual imagery of the same items before citing the benchmark as imagined speech.

## Questions for the authors

- How was it established that re-indexed directory k is the same person in all three conditions, and how does the count of 690 recordings fit a subject with 29 classes?
- Are a test subject's z-score statistics computed over all its windows, all classes included?

## Appendix: literature search

- **M12 kumar-envisioned-speech-eeg-evaluation-protocol.** Inclusion rule: decoders evaluated on the Kumar et al. envisioned-speech EEG recordings (23 participants, 14-channel Emotiv EPOC+, ten characters, ten digits, ten everyday objects) at any class granularity; design compared: held-out-subject test versus pooled split, calibration recorded separately; reviews, citing-only papers and other envisioned-speech corpora excluded; versions merged. Counts: slot-filled 6,960 unique studies; keyword matches: 4 unique studies in study summaries and 22 further records in the main text; 26 records merged into 15 studies, 4 included (target, 2 prior, 1 [concurrent]), 11 excluded. Usual design among prior decoders: pooled train/test split with no held-out subjects, 2 of 2 (confirmed). Earlier decoders on the dataset outside the population: the dataset paper [[2]](#ref-2), ThoughtViz (Tirupattur et al. 2018), [[7]](#ref-7) (pooled, 25% test, read at the split passage), Kumar and Scheme 2021 (ICASSP) and [[3]](#ref-3). Read in full or at the deciding passage: [[5]](#ref-5), [[6]](#ref-6), [[8]](#ref-8), [[4]](#ref-4). Known-item recall: 1.0 (1 of 1 cited decoder on the dataset present in the population).
- **M06 kumar-envisioned-speech-eeg-features.** Inclusion rule: same population; design compared: log band power with a shallow classifier, statistical time-domain features with a shallow classifier, or band-filtered signal windows into a deep network. Counts: slot-filled 7,345 unique studies; same 4 included studies. Usual design among prior decoders: band-filtered windows into a CNN-LSTM, 2 of 2 (confirmed); band power with a shallow classifier 0 of 2. Read: as above. Known-item recall: 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Trier, F. M., Mao, X., Puthusserypady, S. “Decoding Imagined Speech: A Strictly Subject-Independent Approach Using EEG.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.29820](https://doi.org/10.48550/arXiv.2609.29820). arXiv:[2609.29820](https://arxiv.org/abs/2609.29820). Target. [wiki: arxiv-2609-29820-strictimg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-29820-strictimg/article.md) [wiki: arxiv-2609-29820-kumarsi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-29820-kumarsi/article.md) [wiki: arxiv-2609.29820](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.29820/article.md) [wiki: arxiv-2609.29820-siisr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.29820-siisr/article.md)
2. <a id="ref-2"></a>Kumar, P., Saini, R., Roy, P. P., Sahu, P. K., Dogra, D. P. “Envisioned speech recognition using EEG sensors.” *Personal and Ubiquitous Computing*, 2018, 22(1), 185–199. doi:[10.1007/s00779-017-1083-4](https://doi.org/10.1007/s00779-017-1083-4). Prior; the dataset and its random-forest baseline; cited by the target (ref. 4).
3. <a id="ref-3"></a>Gallo, I., Corchs, S. “Thinking is Like Processing a Sequence of Spatial and Temporal Words.” *2024 International Joint Conference on Neural Networks (IJCNN)*, 2024, 1–8. doi:[10.1109/IJCNN60899.2024.10650922](https://doi.org/10.1109/IJCNN60899.2024.10650922). Prior; transformer on the same dataset; cited by the target (ref. 7).
4. <a id="ref-4"></a>Elwasify, F., Shaaban, E., Abdelmoneem, R. M. “EEG imagined speech neuro-signal preprocessing and deep learning classification.” *Scientific Reports*, 2026, 16, 10604. doi:[10.1038/s41598-026-39395-6](https://doi.org/10.1038/s41598-026-39395-6). Concurrent; same dataset, 30 classes, random split, grouped k-fold and leave-one-subject-out with calibration. [concurrent] [wiki: doi-10.1038-s41598-026-39395-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-026-39395-6/article.md) [wiki: pmc-13039726-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13039726-eeg/article.md) [wiki: pmc-13039726-imdl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13039726-imdl/article.md)
5. <a id="ref-5"></a>Tripathi, A. “Analysis of EEG frequency bands for Envisioned Speech Recognition.” *arXiv preprint*, 2022. doi:[10.48550/arXiv.2203.15250](https://doi.org/10.48550/arXiv.2203.15250). arXiv:[2203.15250](https://arxiv.org/abs/2203.15250). Prior; same dataset, 80:20 split, ten-class per category; cited by the target (ref. 6). [wiki: arxiv-2203.15250-eegbands](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.15250-eegbands/article.md)
6. <a id="ref-6"></a>Altharmani, S. F., Althobaiti, M. M. “Speech Decoding from EEG Signals.” *International Journal of Advanced Computer Science and Applications*, 2025, 16(4). doi:[10.14569/IJACSA.2025.0160485](https://doi.org/10.14569/IJACSA.2025.0160485). Prior; same dataset, three-class task, train/test split without held-out subjects. [wiki: ijacsa-160485-eeg-decode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ijacsa-160485-eeg-decode/article.md)
7. <a id="ref-7"></a>Jolly, B. L. K., Aggrawal, P., Nath, S. S., Gupta, V., Grover, M. S., Shah, R. R. “Universal EEG Encoder for Learning Diverse Intelligent Tasks.” *2019 IEEE Fifth International Conference on Multimedia Big Data (BigMM)*, 2019. doi:[10.48550/arXiv.1911.12152](https://doi.org/10.48550/arXiv.1911.12152). arXiv:[1911.12152](https://arxiv.org/abs/1911.12152). Prior; same dataset, pooled split with 25% test data; cited by a prior.
8. <a id="ref-8"></a>Sarmiento, L. C., Villamizar, S., López, O., Collazos, A. C., Sarmiento, J., Rodríguez, J. B. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). Prior; held-out-subject testing on five imagined vowels. [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/kumar-envisioned-speech-eeg-features.csv`](../../components/M06/kumar-envisioned-speech-eeg-features.csv): M06 topic "kumar-envisioned-speech-eeg-features", every candidate paper with its decision (7345 slot-filled, 4 pattern match, usual design in 2, 5 read in full)
- [`components/M12/kumar-envisioned-speech-eeg-evaluation-protocol.csv`](../../components/M12/kumar-envisioned-speech-eeg-evaluation-protocol.csv): M12 topic "kumar-envisioned-speech-eeg-evaluation-protocol", every candidate paper with its decision (6960 slot-filled, 4 pattern match, usual design in 2, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

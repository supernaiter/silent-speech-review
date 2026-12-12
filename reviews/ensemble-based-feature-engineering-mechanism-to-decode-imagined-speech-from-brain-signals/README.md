# Ensemble-based feature engineering mechanism to decode imagined speech from brain signals

Shah, Alzubaidi, Mohsen, Alam, Househ. *Informatics in Medicine Unlocked* 47, 101491, 2024. [doi:10.1016/j.imu.2024.101491](https://doi.org/10.1016/j.imu.2024.101491)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagined speech | Cued imagined speech |  | ● Standard (–) |
| M02 Teacher signal | Class labels only | Class labels only |  | ● Standard (–) |
| M03 Train / calibrate | Fold scope not stated | – |  | ✕ Not reported (Sec. 2.1 describes 6000 trials across 15 subjects; the subject scope of the folds is not given.) |
| M04 Use-time act | Offline, 5 classes, 15 subjects | Offline closed set |  | ● Standard (–) |
| M05 Sensing | 19 of 64 channels by backward wrapper | No accuracy-scored channel search (of 45 other studies with text) | 44 of 45 | ● Standard (Accuracy-scored channel search existed in Torres-García et al. 2016 and Rahimipour Anaraki et al. 2020; 19 channels match all 64 under 10-fold CV (71.80% vs 71.50%).) |
| M06 Decoding | Gamma band, temporal features, kernel PCA, 1-NN | Hand-crafted features, shallow classifier |  | ● Standard (SVM at 20% (chance) on the same features; kernel, component count and scaling not given.) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (–) |
| M08 Output | Class label | Class label |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | Cue labels | Cue labels |  | ● Standard (–) |
| M12 Evaluation | 10-fold CV after selection outside the folds; trials not named | Selection separation not stated (5 of 11 data-driven selectors, 18 studies to 2021-04) | 5 of 18 | ✕ Not reported (Band, channels and PCA size chosen on unnamed data, classifier on validation data, before the folds; fold scope not stated.) |
| M13 Hardware & limits | Research EEG, offline | Research EEG |  | – Not applicable (–) |

</details>

## Verdict

At first public in April 2024, the 72% ten-fold accuracy on the five imagined words and phrases of the 2020 BCI Competition Track 3 [[1]](#ref-1) had no shared measure with earlier work: the two figures the paper compares against score other trial sets, 59.47% on the released validation trials [[2]](#ref-2) and 48.10% with per-subject 5-fold cross-validation [[3]](#ref-3), and the only figure on the competition's own test trials, 82.6% for the best entry [[4]](#ref-4), is still the best there and is not scored by the paper. Both changed components are standard: the backward wrapper keeping 19 of 64 channels follows earlier accuracy-scored channel searches [[5]](#ref-5) [[6]](#ref-6), and the gamma-band nearest-neighbour decoder is a shallow pipeline the paper calls common (Sec. 4). The 19 channels match all 64 under cross-validation (71.80% vs 71.50%, Table 5), so the wrapper buys a smaller montage, not accuracy. The claimed 18% lead (Abstract) compares results on different trial sets and is unsupported. Evaluation is not reported where it matters: the choices are made once, outside the 10 folds, on trials the paper does not identify, and the fold scope is not stated; gamma is not separated from muscle activity.

## Against the field, component by component

### M05 Sensors: channel subset chosen by a wrapper

**Usual approach:** 44 of the 45 other imagined-speech EEG decoders with text in the topic table (first public before 2024-10) choose no channels by a search scored on classifier accuracy (Appendix). The paper's wrappers are scored on accuracy (Sec. 2.2.4).

**State of the art:** Rekrut et al. (2025) [later] remove half of 64 channels without significant accuracy loss on three speech-imagery datasets, these recordings among them, on the competition's predefined train/test split [[7]](#ref-7).

Two earlier studies already scored channel subsets on accuracy (Appendix): Torres-García et al., whose selection kept seven channels at 68.18% against 70% with all, as summarised by Alsaleh [[5]](#ref-5) [[8]](#ref-8), and Rahimipour Anaraki et al., who pick top-n channels of filter rankings by classifier accuracy, mostly on speech-mode tasks [[6]](#ref-6). The wrapper is standard. As the authors say (Sec. 3.4), its gain is a smaller montage: 0.3 points in Table 5, inside either montage's fold range<!--calc-->. The 70% cut exceeds Rekrut et al.'s 50%, but without a stated separation from the scored trials<!--calc-->.

### M06 Decoder: band sweep, hand-crafted features, nearest neighbour

**Usual approach:** Hand-crafted features with SVM or LDA by the paper's account (Sec. 4); its two comparators here are deep networks [[2]](#ref-2) [[3]](#ref-3).

**State of the art:** 82.6% on the released test trials (2022) [[4]](#ref-4), which the paper does not score.

Standard; two results weaken it. The SVM scores 20%, chance for five classes, on features where kNN reaches 71.2% (Table 3); with no scaling or hyperparameters given, this suggests an untuned baseline. And k = 1 wins, with accuracy falling as k grows (Sec. 4): if the folds pool trials at random, one neighbour can profit from same-subject, same-block neighbours, so the unstated fold scope (M03) matters.

### M12 Evaluation: selection outside the folds

**Usual approach:** Of the 18 neural speech decoders with a channel subset in the topic table (first public before 2021-04), 11 select channels from data; of those, 4 keep selection off the scored data, 2 state selection on it and 5 do not say (Appendix).

**State of the art:** Selection nested in training data, as in Martin's inner-loop feature selection (2017) [[9]](#ref-9); in the paper's own setting, Rahimipour Anaraki et al. pick channels by accuracy on their 30% test split [[6]](#ref-6).

Not reported. The paper picks band (Table 1), channels (Table 2) and kernel PCA size (Sec. 2.2) on accuracy over data it does not name, and the classifier on "validation data" (Sec. 4), then cross-validates the fixed choice (Sec. 2.2). If the 10 folds include the trials that guided these choices, the 72% is optimistic; the 3.4-point gap between the selection run (Table 2) and Table 5 is consistent with that, though the two use different splits<!--calc-->. Table 4 fails regardless: its three figures score different trial sets.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagined speech | Cued imagined speech | – | standard |
| M02 Training-only supervision | Class labels only | Class labels only | – | standard |
| M03 Training and adaptation | Fold scope not stated | – | – | not reported |
| M04 Use-time action | Offline, 5 classes, 15 subjects | Offline closed set | – | standard |
| M05 Sensors | 19 of 64 channels by backward wrapper | No accuracy-scored channel search (of 45 other studies with text) (44) | Half of 64 channels removed, predefined competition split [[7]](#ref-7) [later] | standard |
| M06 Processing and decoding | Gamma band, temporal features, kernel PCA, 1-NN | Hand-crafted features, shallow classifier | – | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | Class label | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cue labels | Cue labels | – | standard |
| M12 Evaluation | 10-fold CV after selection outside the folds; trials not named | Selection separation not stated (5 of 11 data-driven selectors, 18 studies to 2021-04) (5) | 82.6%, released test trials [[4]](#ref-4) | not reported |
| M13 Device and cost | Research EEG, offline | Research EEG | – | not applicable |

## Where the claims outrun the evidence

- The 18% lead (Abstract) is the mean of a 12.5-point gap over 59.5% and a 23.9-point gap over 48.1% (Table 4), both studies scored on other trial sets<!--calc-->. The data source the paper cites (Sec. 2.1) reports 82.6% on the competition's test trials [[4]](#ref-4), so the Conclusion's record claim for 73% (Sec. 5) is unsupported.
- The headline moves between 73% (Abstract), 72% (Table 4), 71.80% (Table 5) and 71.2% (Table 3); Sec. 3.4 and Table 5 disagree on two extremes (76.6% vs 77.00%, 69.5% vs 66.80%).
- Gamma is 30–100 Hz (Sec. 2.2.1), with no artifact rejection or EMG reference, so muscle activity cannot be excluded; inner-speech recordings built for this question add an EMG control for mouth movement [[10]](#ref-10).

## What the field needs next

- M12: fix every choice on each subject's training trials and score once on the released test trials against 20% chance.
- M05: run the wrapper inside every training fold and report how often each channel is kept [[7]](#ref-7).
- M06: repeat the band comparison after muscle-artifact removal.

## Questions for the authors

- Were the 10 folds drawn within each subject or over trials pooled across the 15 subjects, and which released trials entered them?
- On which trials were band, feature set, channels, kernel PCA size, classifier and k chosen, and what does the final pipeline score on the released test trials?

## Appendix: literature search

Window: prior = first public before 2023-10-04; [concurrent] 2023-10-04 to 2024-10-04; [later] after 2024-10-04 (online journal record of 4 April 2024; no preprint version).

- M12, bci2020-imagined-speech-benchmark. Inclusion rule: classification results on the 2020 International BCI Competition Track 3 imagined-speech data (15 subjects, five words or phrases, 64-channel EEG), including the organisers' review, classified by the trials scored and the subject scope of training; versions once; Lee et al. 2021, cited by the paper and missed by the keyword pattern, added. Slot-filled: 6,960 unique studies; keyword matches: 16 unique studies, each candidate included or excluded. Prior Track 3 results (of 3, labelled study by study): released validation trials as test 1 [[2]](#ref-2); per-subject 5-fold over the released trials 1 [[3]](#ref-3); released test trials 1 (competition entries [[4]](#ref-4)). The other candidates are this paper, later work from 2024-11 on, or versions. Known-item recall of the keyword pattern: 2 of 3 for these items (0.33 for the topic table's earlier seed set).
- M12, neural-speech-channel-selection-validation. Inclusion rule: neural speech decoders (EEG, MEG, ECoG, intracortical) that decode from a channel subset or rank channels by decoding accuracy; perception-only decoding, reviews, artifact-only channel removal and non-neural sensors excluded; design compared: whether channel selection is kept off the scored data. Slot-filled: 6,960 unique studies; keyword matches: 37 unique studies. Prior designs (18 studies first public before 2021-04, all prior here): a-priori anatomical subset 6; no data-driven selection for the multivariate decoder 1; data-driven selection kept off scored data 4, on scored data stated 2, not stated 5. This paper: selection made once outside the folds, on trials not named. Read at the deciding passage: [[9]](#ref-9). Known-item recall: 1 of 1 (0.8 for the table's earlier seed set).
- M06 table used for M05, imagined-speech-eeg-metaheuristic-feature-and-channel-selection. Inclusion rule: scalp-EEG decoders of imagined, covert or inner speech content; design compared: channels or features chosen by a search scored on classifier accuracy versus fixed, a-priori or filter and embedded choices; reviews, datasets without a decoder, intracranial and synthetic data excluded. Slot-filled: 7,345 unique studies; keyword matches: 167 unique studies. Prior designs (window before 2024-10, 59 studies, 46 with text): accuracy-scored search 3 of 59 (Torres-García et al. 2016, Rahimipour Anaraki et al. 2020, this paper), 2 of them earlier than this paper; no accuracy-scored search 44 of the 45 other studies with text; unclassified 12. Between this paper's prior window and 2024-10 the table lists no accuracy-scored search other than this paper's. Read: [[6]](#ref-6), [[8]](#ref-8) (for Torres-García et al.), [[7]](#ref-7) [later]. Known-item recall: 2 of 2 (1.0 for the table's earlier seed set).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Shah, U., Alzubaidi, M., Mohsen, F., Alam, T., Househ, M. “Ensemble-based feature engineering mechanism to decode imagined speech from brain signals.” *Informatics in Medicine Unlocked*, 2024, 47, 101491. doi:[10.1016/j.imu.2024.101491](https://doi.org/10.1016/j.imu.2024.101491). Target. Open-access journal article, online record 4 April 2024; no preprint version. [wiki: doi-10.1016-j.imu.2024.101491](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.imu.2024.101491/article.md)
2. <a id="ref-2"></a>Lee, B., Lee, D., Kwon, B., Jeong, J., Lee, S. “Speech Imagery Classification using Length-Wise Training based on Deep Learning.” *arXiv preprint (9th IEEE International Winter Conference on Brain-Computer Interface, 2021)*, 2020. arXiv:[2012.03632](https://arxiv.org/abs/2012.03632). Prior; cited by the target as ref. 20; released validation trials scored as test; 59.47% (Table II). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-imagery-classification-using-length-wise-training-based-on-deep-learning) [wiki: arxiv-2012.03632](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.03632/article.md)
3. <a id="ref-3"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Prior; cited by the target as ref. 3; per-subject 5-fold cross-validation, 48.10%. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
4. <a id="ref-4"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Prior; cited by the target as ref. 17 for the dataset; Track 3 entries scored on the released test trials, best 82.6%. [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md) [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md)
5. <a id="ref-5"></a>Torres-García, A. A., Reyes-García, C. A., Villaseñor-Pineda, L., García-Aguilar, G. “Implementing a fuzzy inference system in a multi-objective EEG channel selection model for imagined speech classification.” *Expert Systems with Applications*, 2016, 59, 1-12. doi:[10.1016/j.eswa.2016.04.011](https://doi.org/10.1016/j.eswa.2016.04.011). Prior; cited by the target as ref. 8; accuracy-scored multi-objective channel selection.
6. <a id="ref-6"></a>Rahimipour Anaraki, J., Moon, J., Chau, T. “Revisiting the Application of Feature Selection Methods to Speech Imagery BCI Datasets.” *arXiv preprint*, 2020. arXiv:[2008.07660](https://arxiv.org/abs/2008.07660). Prior; not cited by the target; top-n channels of Relief, mRMR and Laplacian-score rankings chosen by classifier accuracy (SVM, kNN, DT, LDA, RNN). [wiki: arxiv-2008.07660](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.07660/article.md)
7. <a id="ref-7"></a>Rekrut, M., Ihl, J., Jungbluth, T., Krüger, A. “How low can you go: evaluating electrode reduction methods for EEG-based speech imagery BCIs.” *Frontiers in Neuroergonomics*, 2025. doi:[10.3389/fnrgo.2025.1578586](https://doi.org/10.3389/fnrgo.2025.1578586). Later; electrode reduction on three 64-channel speech-imagery datasets including Track 3 on the competition's predefined train/test split. [later] [wiki: pmc-12263900-elecred](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12263900-elecred/article.md)
8. <a id="ref-8"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *PhD thesis, University of Sheffield*, 2019. <https://etheses.whiterose.ac.uk/24588/> Prior; cited by the target as refs. 13 and 34; summarises Torres-García et al. 2016 (seven channels, 68.18% vs 70% with all). [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)
9. <a id="ref-9"></a>Martin, S. “Understanding and Decoding Imagined Speech using Electrocorticographic Recordings in Humans.” *EPFL doctoral thesis 7740*, 2017. doi:[10.5075/epfl-thesis-7740](https://doi.org/10.5075/epfl-thesis-7740). Prior; ECoG; forward feature selection inside an inner cross-validation loop. [wiki: doi-10.5075-epfl-thesis-7740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5075-epfl-thesis-7740/article.md)
10. <a id="ref-10"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; inner-speech EEG dataset with an EMG control for mouth movement. [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md)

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
- [`components/M06/imagined-speech-eeg-metaheuristic-feature-and-channel-selection.csv`](../../components/M06/imagined-speech-eeg-metaheuristic-feature-and-channel-selection.csv): M06 topic "imagined-speech-eeg-metaheuristic-feature-and-channel-selection", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 34, 7 read in full)
- [`components/M12/bci2020-imagined-speech-benchmark.csv`](../../components/M12/bci2020-imagined-speech-benchmark.csv): M12 topic "bci2020-imagined-speech-benchmark", every candidate paper with its decision (6960 slot-filled, 16 pattern match, usual design in 10, 2 read in full)
- [`components/M12/neural-speech-channel-selection-validation.csv`](../../components/M12/neural-speech-channel-selection-validation.csv): M12 topic "neural-speech-channel-selection-validation", every candidate paper with its decision (6960 slot-filled, 37 pattern match, usual design in 5, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

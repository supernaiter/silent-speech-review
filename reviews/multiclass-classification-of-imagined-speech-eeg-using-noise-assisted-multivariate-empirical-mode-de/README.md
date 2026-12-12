# Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network

Hyeong-jun Park, Boreom Lee. Frontiers in Human Neuroscience 17:1186594, 2023. [doi:10.3389/fnhum.2023.1186594](https://doi.org/10.3389/fnhum.2023.1186594)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagery of a heard vowel | Cued imagery |  | ● Standard (–) |
| M02 Teacher signal | Class labels only | Class labels only |  | ● Standard (–) |
| M03 Train / calibrate | Per-participant models | Per-participant training |  | ● Standard (–) |
| M04 Use-time act | Five vowels plus a mute rest cue, 50 trials per class, one day | Cued imagined speech, closed set |  | ● Standard (–) |
| M05 Sensing | 64-channel scalp EEG, 250 Hz; no EMG reference | Scalp EEG |  | ● Standard (–) |
| M06 Decoding | NA-MEMD into 8 IMFs, six statistics per IMF and channel, four-branch multi-receptive-field CNN | No EMD decomposition, of 70 prior | 66 of 70 | ● Standard (–) |
| M07 Runtime aids | None (closed set) | No lexicon |  | – Not applicable (–) |
| M08 Output | Six-class label per 1-s segment | Class label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Cued class label | Cue as reference |  | ● Standard (–) |
| M12 Evaluation | 10 x 10-fold CV within participant on trial-level folds; paired t-tests | Within-participant k-fold cross-validation |  | ● Standard (–) |
| M13 Hardware & limits | Offline; preprocessing too slow for real time (Sec. 5) | Offline laboratory analysis |  | ● Standard (–) |

</details>

## Verdict

At publication in August 2023 the 73.09% mean six-class accuracy (five imagined vowels plus a mute rest cue, nine participants, chance 16.67%) [[1]](#ref-1) had no matched comparison, and it has none today, because no other study reports these recordings or this class set; the nearest earlier imagined-vowel decoder, also a multivariate EMD before a CNN, reports 85.66% on five vowels from 50 subjects under a random 70/30 split of 85%-overlapping windows [[2]](#ref-2). Both changed parts of the decoder (M06) are standard: 4 of 70 classified earlier imagined-speech EEG decoders already decomposed EEG by EMD, 2 of them multivariate, and 1 of 70 already used a multi-scale CNN (Appendix). Its controls share trials, folds and features, yet no headline comparison in Tables 1–3 isolates the factor it names: band layout, network capacity and input type are each confounded. The six-class figure also mixes vowel discrimination with an imagery-versus-rest contrast that the one confusion matrix shown separates well (Sec. 3.3).

## Against the field, component by component

### M06 Decomposition: noise-assisted multivariate EMD features

**Usual approach:** 66 of 70 classified earlier imagined-speech EEG decoders use no empirical mode decomposition (Appendix); the 4 that do are a Hilbert spectrum of intrinsic mode functions [[3]](#ref-3), EMD with an SVM [[4]](#ref-4), and two multivariate EMDs [[2]](#ref-2) [[5]](#ref-5). The paper adds noise channels to a multivariate EMD (Sec. 2.3).

**State of the art:** The closest multivariate-EMD decoder (2021) reaches 85.66% (50 subjects) and 65.62% (15 subjects) on five imagined vowels, chance 20% [[2]](#ref-2), on 85%-overlapping windows split 70/30 at random; if windows rather than trials were split, one trial feeds both sides, unlike this paper's trial-level folds (Sec. 2.3).

The claim in Sec. 4 that "no other studies have used NA-MEMD and MRF-CNN for imagined speech EEG signals" holds for the noise-assisted variant (Appendix), but multivariate EMD on imagined-speech EEG precedes it [[2]](#ref-2) [[5]](#ref-5), as does the same group's multivariate EMD on heard vowels [[6]](#ref-6); none is cited. The gain over wavelet packets is measured cleanly, 73.09% against 64.59% (Table 1), +8.50 points or 13.2% relative<!--calc-->. But a 3-level packet tree at 250 Hz gives eight equal bands of about 15.6 Hz, so delta to alpha share one band, while, if NA-MEMD acts as the dyadic filter bank its cited source describes, the lower IMFs subdivide that band, and the lowest IMF alone gives 56.36% (Table 4)<!--calc-->. The control tests band layout as much as decomposition. Verdict: standard.

### M06 Classifier: multi-receptive-field CNN on statistical features

**Usual approach:** 69 of 70 classified earlier decoders are single-scale, and hand-crafted features with a shallow classifier remained the most common family, 36 of 55 to March 2022 (Appendix). The paper concatenates four CNN branches with different first-kernel lengths (Sec. 2.4).

**State of the art:** The one earlier multi-scale imagined-speech classifier (2021) reports 54.31% on eight imagined words [[7]](#ref-7), a different task; multi-receptive-field fusion also entered imagined-speech EEG-to-voice generation in January 2023 [[8]](#ref-8).

The paper cites Li et al. [[7]](#ref-7) (Sec. 1) but not [[8]](#ref-8). Its 73.09% against 62.49–64.46% for single branches (Table 2) is credited to receptive-field range (Sec. 3.1), but four branches carry about four times one branch's parameters, and no four-branch control with one kernel size is run. Single branches have fold standard deviations up to 15.59 points against at most 6.27 for the four-branch network (Table 2), which any ensemble would reduce<!--calc-->. On identical features an RBF SVM trails by only 4.44 points (68.65%, Table 1) and is level or ahead for participants 2 (64.33% against 64.17%) and 9 (67.86% against 66.16%)<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagery of a heard vowel | Cued imagery | – | standard |
| M02 Training-only supervision | Class labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-participant models | Per-participant training | – | standard |
| M04 Use-time action | Five vowels plus a mute rest cue, 50 trials per class, one day | Cued imagined speech, closed set | – | standard |
| M05 Sensors | 64-channel scalp EEG, 250 Hz; no EMG reference | Scalp EEG | – | standard |
| M06 Processing and decoding | NA-MEMD into 8 IMFs, six statistics per IMF and channel, four-branch multi-receptive-field CNN | No EMD decomposition, of 70 prior (66) | – | standard |
| M07 Lexicon and LM | None (closed set) | No lexicon | – | not applicable |
| M08 Output | Six-class label per 1-s segment | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cued class label | Cue as reference | – | standard |
| M12 Evaluation | 10 x 10-fold CV within participant on trial-level folds; paired t-tests | Within-participant k-fold cross-validation | – | standard |
| M13 Device and cost | Offline; preprocessing too slow for real time (Sec. 5) | Offline laboratory analysis | – | standard |

## Where the claims outrun the evidence

- "Statistical features are more effective than simply giving raw EEG as input" (Sec. 4) rests on Table 3: the network on features scores 73.09%, EEGNet, DeepConvNet and ShallowConvNet on raw EEG 47.09%, 51.47% and 41.09%. No network sees both inputs, and the raw-EEG baselines' settings are not given (Sec. 2.4).
- In the one confusion matrix shown (participant 7, Sec. 3.3) every classifier separates the mute cue well; five-vowel accuracy is reported for no one, so 73.09% overstates vowel discrimination.
- "Gamma and delta" (Sec. 4) labels IMFs by order without frequency ranges (Sec. 3.2), and with only visual trial rejection (Sec. 2.3) high-IMF information is not separated from muscle activity.
- Participants: ten in the Abstract, nine in Sec. 2.1 and Tables 1–4.
- The authors concede slow preprocessing and untested BCI tasks (Sec. 5).

## What the field needs next

- M06: each network on raw EEG and on IMF statistics, plus a four-branch network with one kernel size.
- M06: NA-MEMD against a filter bank with matched band edges, with IMF frequency ranges reported.
- M05: EMG reference channels before high-frequency IMFs are credited to imagery.
- M12: five-vowel accuracy, a separate-day test, and released recordings.

## Questions for the authors

- Nine or ten participants?
- Which NA-MEMD settings (noise channels, noise power, directions, stopping rule), and which frequency ranges do IMFs 2–9 span?
- What are the kernel sizes of branches 2–4?
- Do the paired t-tests pair participants or folds, with what correction?
- How were the end-to-end baselines configured?

## Appendix: literature search

Shared population. Inclusion rule: scalp-EEG decoders of imagined, covert or inner speech into a closed set (vowels, syllables, words, commands), first public before 2023-02-10 (target online 2023-08-10; [concurrent] to 2024-02-10). Built from the 55 prior studies screened in the decoder-architecture topic table below, 13 decoders of 2020-09 to 2023-01 from 445 scalp-EEG imagined-speech records of the collection, and 8 decoders the target cites that the collection lacks. Reviews, dataset descriptors, perceived or overt speech, synthetic data, subject identification, speech-activity detection, analyses without a decoder, MEG and intracranial recordings excluded; versions merged by title; papers of one group counted separately. Two uncited decoders the collection lacks are added from their own records: Dash et al. 2022 [[5]](#ref-5) (multivariate EMD, abstract) and Kamble et al. 2021 (imagined words, unclassified). Result: 78 prior decoders, 70 classified, 8 unclassified (no text and no feature description). Screened and excluded: Ko et al. 2021 (multi-scale CNN without an imagined-speech evaluation in its available version). [concurrent]: Nitta et al. 2023 [[9]](#ref-9), a CNN on five imagined vowels, 72.6% over 5 subjects, no rest class. Same-group priors: Min et al. 2016 [[10]](#ref-10) (same five-vowel and mute paradigm), Qureshi et al. 2017; Kim et al. 2014 [[6]](#ref-6) lies outside the population (heard vowels).

M06, topic imagined-speech-eeg-hilbert-huang-time-frequency-features. Inclusion rule: the shared population; design is EMD, EEMD, MEMD or NA-MEMD into intrinsic mode functions as the feature basis, and whether it is multivariate; a decomposition named only in related work or references does not count. Topic table: slot-filled 7,345 unique studies, keyword matches 180 unique studies. Usual design (confirmed, study by study): no EMD, 66 of 70; EMD family 4 of 70 (Deng 2010, Sarmiento 2021, Wei 2022, Dash 2022); multivariate 2 of 70 (Sarmiento 2021, Dash 2022). Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4). Known-item recall 2 of 2 (1.0). Recall sample: 20 prior decoders without a design hit, searched for mode decomposition, IMF, Hilbert, multi-scale, kernel size and receptive field; all matches were related work or unrelated uses.

M06, topic cnn-recurrent-hybrid-imagined-speech-eeg. Inclusion rule: the shared population; design is parallel convolution branches or layers with different kernel sizes in the study's own decoder; designs named only in related work do not count. Topic table: slot-filled 7,345 unique studies, keyword matches 167 unique studies; its stored usual design for a 2022 target, hand-crafted features with a shallow classifier, 36 of 55 (keyword-match tier; 33 of 53 in its entry for a 2024 target); known-item recall in this review 0 of 1 (Li et al. 2021 absent from the collection; the table's 0.33 belongs to an earlier target). This review: single-scale 69 of 70; multi-scale 1 of 70 (Li et al. 2021 [[7]](#ref-7), abstract). Outside the population: multi-receptive-field fusion in an EEG-to-voice generator [[8]](#ref-8). Read in full: [[2]](#ref-2); read at the matching passage: [[8]](#ref-8).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Park, H., Lee, B. “Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network.” *Frontiers in Human Neuroscience*, 2023, 17, 1186594. doi:[10.3389/fnhum.2023.1186594](https://doi.org/10.3389/fnhum.2023.1186594). Target. Published online 10 August 2023; received 15 March 2023, accepted 21 July 2023. [wiki: doi-10.3389-fnhum.2023.1186594](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2023.1186594/article.md) [wiki: pmc-10461632-namemd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10461632-namemd/article.md) [wiki: pmc-10461632-noiseassist](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10461632-noiseassist/article.md)
2. <a id="ref-2"></a>Sarmiento, L. C., Villamizar, S., López, O., Collazos, A. C., Sarmiento, J., Rodríguez, J. B. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). Prior; APIT-MEMD before CNNs, five imagined vowels; not cited by the target. [wiki: doi-10.3390-s21196503](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21196503/article.md) [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md)
3. <a id="ref-3"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; EMD and Hilbert spectrum; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-classification-of-imagined-syllable-rhythm-using-hilbert-spectrum-methods) [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
4. <a id="ref-4"></a>Wei, X., Surjana, A. I., Söffker, D. “Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM).” *Research Square preprint*, 2022. doi:[10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1). Prior; EMD into intrinsic mode functions, then SVM. [wiki: doi-10.21203-rs.3.rs-2287259-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-2287259-v1/article.md)
5. <a id="ref-5"></a>Dash, S., Tripathy, R. K., Panda, G., Pachori, R. B. “Automated Recognition of Imagined Commands From EEG Signals Using Multivariate Fast and Adaptive Empirical Mode Decomposition Based Method.” *IEEE Sensors Letters*, 2022, 6(2), 1-4. doi:[10.1109/LSENS.2022.3142349](https://doi.org/10.1109/LSENS.2022.3142349). Prior; multivariate EMD for imagined commands; not cited by the target.
6. <a id="ref-6"></a>Kim, J., Lee, S., Lee, B. “EEG classification in a single-trial basis for vowel speech perception using multivariate empirical mode decomposition.” *Journal of Neural Engineering*, 2014, 11(3), 036010. doi:[10.1088/1741-2560/11/3/036010](https://doi.org/10.1088/1741-2560/11/3/036010). Prior, same group; MEMD on heard vowels; not cited by the target.
7. <a id="ref-7"></a>Li, F., Chao, W., Li, Y., Fu, B., Ji, Y., Wu, H., et al. “Decoding imagined speech from EEG signals using hybrid-scale spatial-temporal dilated convolution network.” *Journal of Neural Engineering*, 2021, 18(4), 0460c4. doi:[10.1088/1741-2552/ac13c0](https://doi.org/10.1088/1741-2552/ac13c0). Prior; hybrid-scale temporal convolution; cited by the target.
8. <a id="ref-8"></a>Lee, Y., Lee, S., Kim, S., Lee, S. “Towards Voice Reconstruction from EEG during Imagined Speech.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2023, 37(5), 6030-6038. doi:[10.1609/aaai.v37i5.25745](https://doi.org/10.1609/aaai.v37i5.25745). arXiv:[2301.07173](https://arxiv.org/abs/2301.07173). Prior (arXiv January 2023); multi-receptive-field fusion in an EEG-to-voice generator. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech) [wiki: arxiv-2301.07173](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.07173/article.md) [wiki: arxiv-2301-07173-neurotalk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301-07173-neurotalk/article.md) [wiki: doi-10.1609-aaai.v37i5.25745](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v37i5.25745/article.md)
9. <a id="ref-9"></a>Nitta, T., Horikawa, J., Iribe, Y., Taguchi, R., Katsurada, K., Shinohara, S., et al. “Linguistic representation of vowels in speech imagery EEG.” *Frontiers in Human Neuroscience*, 2023, 17, 1163578. doi:[10.3389/fnhum.2023.1163578](https://doi.org/10.3389/fnhum.2023.1163578). Concurrent; CNN on five imagined vowels, 5 subjects. [concurrent] [wiki: doi-10.3389-fnhum.2023.1163578](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2023.1163578/article.md) [wiki: pmc-10237317-vowelimagery](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10237317-vowelimagery/article.md) [wiki: pmc-10237317-vowelimg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10237317-vowelimg/article.md)
10. <a id="ref-10"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). Prior, same group; same five-vowel and mute paradigm; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md) [wiki: pmc-5206788-kumar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-kumar/article.md)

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
- [`components/M06/cnn-recurrent-hybrid-imagined-speech-eeg.csv`](../../components/M06/cnn-recurrent-hybrid-imagined-speech-eeg.csv): M06 topic "cnn-recurrent-hybrid-imagined-speech-eeg", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 33, 8 read in full)
- [`components/M06/imagined-speech-eeg-hilbert-huang-time-frequency-features.csv`](../../components/M06/imagined-speech-eeg-hilbert-huang-time-frequency-features.csv): M06 topic "imagined-speech-eeg-hilbert-huang-time-frequency-features", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Surface EMG

- [Knowledge Distilled Ensemble Model for sEMG-based Silent Speech Interface](../knowledge-distilled-ensemble-model-for-semg-based-silent-speech-interface/) (2023). Ensemble-to-student distillation is standard: same-modality distillation predates it; 85.9% is one unseeded split of unstated unit, and 7x smaller is against six models.
- [A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition](../a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition/) (2024). Standard throughout: the LLM merge of ten seeded EMG decoders follows acoustic N-best LLM correction; crossCon and LibriSpeech gains are validation-only. Headline 12.2% is a selected ensemble.
- [Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion](../diff-ets-learning-a-diffusion-probabilistic-model-for-electromyography-to-speech-conversion/) (2024). Below the best on intelligibility (32.1% vs 25.74% WER, silent EMG benchmark), but the first EMG synthesizer to raise rated naturalness with diffusion (MOS 3.70 vs 3.19), at an intelligibility cost.
- [Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data](../scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data/) (2024). Scaling curve from one participant without seeds (training, behind); EOG/EMG fed to the EEG encoder as a contamination test (evaluation, standard); headline top-10 from the unaugmented model.
- [A novel silent speech recognition approach based on parallel inception convolutional neural network and Mel frequency spectral coefficient](../a-novel-silent-speech-recognition-approach-based-on-parallel-inception-convolutional-neural-network/) (2022). New best on its own 101-class corpus (90.76% vs the group's 88.44% of 2021), but PICNN and MFSC were already in that paper, the speech is voiced and the pooled split is not cross-subject.
- [Sequence-to-Sequence Voice Reconstruction for Silent Speech in a Tonal Language](../sequence-to-sequence-voice-reconstruction-for-silent-speech-in-a-tonal-language/) (2022). Duration-regulated seq2seq with toneme loss voices silent Mandarin EMG; gains rest on the auxiliary loss, not the architecture, and prompt grouping in the utterance split is unreported.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

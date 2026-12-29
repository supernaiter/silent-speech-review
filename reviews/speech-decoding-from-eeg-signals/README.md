# Speech Decoding from EEG Signals

Salma Fahad Altharmani, Maha M. Althobaiti. International Journal of Advanced Computer Science and Applications 16(4):849–860, 2025. [doi:10.14569/IJACSA.2025.0160485](https://doi.org/10.14569/IJACSA.2025.0160485)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Picture cue, 10 s imagination, eyes closed | Cued imagination trials |  | ● Standard (Dataset protocol.) |
| M02 Teacher signal | Class labels only | Class labels |  | ● Standard (No training-only signal.) |
| M03 Train / calibrate | Pooled participants per category | Pooled or per-subject |  | ● Standard (Training pool not detailed.) |
| M04 Use-time act | Imagined digits, characters, objects | Imagined words or commands |  | ● Standard (One 10 s recording per class.) |
| M05 Sensing | Emotiv EPOC+, 14 channels, 128 Hz | EEG headsets |  | ● Standard (From the public dataset.) |
| M06 Decoding | 1D-CNN-LSTM on band-filtered windows; XGBoost baseline | CNN with LSTM or GRU, among 6 earlier decoders | 3 of 6 | ● Standard (Windows of Kumar and Scheme; bands of Tripathi.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed-set labels.) |
| M08 Output | One of 10 labels per category | Class label |  | ● Standard (No text or audio.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No online use.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No online use.) |
| M11 Eval reference | Cue identity | Cue identity |  | ● Standard (From the dataset.) |
| M12 Evaluation | Split after windowing; ratio and unit not stated | Windowed split, unit not stated | 1 of 1 | ✕ Not reported (Generalization claim untested.) |
| M13 Hardware & limits | Offline; no timing | Offline |  | ✕ Not reported (Real-time claimed, not timed.) |

</details>

## Verdict

The paper's best macro F1 of 0.92 (digits), 0.93 (characters) and 0.94 (objects) on the Kumar envisioned-speech recordings [[1]](#ref-1) [[2]](#ref-2) shares no measure with earlier work: the read priors report accuracy, 85.93% to 87.51% for Tripathi [[3]](#ref-3) and 85.1% to 90.1% for Kumar and Scheme [[4]](#ref-4) as Tripathi lists them, NetTraST reports 96.6% to 97.3% [[5]](#ref-5) on a random split of overlapping windows as given in [[6]](#ref-6), and today's best on that split is 99.17% to 99.40% [[6]](#ref-6); the paper's own accuracy curves end near 90%, 92% and 97% (§ IV.B–D) and its split is not stated. The decoder (M06) is standard: it repeats Kumar and Scheme's 32-sample, stride-8 windows and Tripathi's band-wise CNN-LSTM, alpha (7–15 Hz) and beta (15–31 Hz) edges and delta finding [[3]](#ref-3), citing neither; CNN-plus-recurrent decoders lead the 6 earlier studies here (Appendix). The delta-band strategy credited with noise robustness moves the CNN-LSTM by at most 0.01 F1 and matters only for the XGBoost baseline (Table III)<!--calc-->. The evaluation (M12) is not reported where it decides the main claim: neither split ratio nor held-out unit is given although each class is one 10 s recording per participant (§ III.A, § IV), so the claims of generalization and of being "certain to perform better" than Kumar et al.'s 67.03%, the mean of their three ten-class random-forest accuracies (§ IV.F)<!--calc-->, rest on no matched test.

## Against the field, component by component

### M06 Processing and decoding: band-filtered windows into a CNN-LSTM

**Usual approach:** CNN and recurrent layers, in 3 of the 6 earlier decoders on these recordings: Jolly et al. (CNN, GRU) [[7]](#ref-7), Kumar and Scheme [[4]](#ref-4) and Tripathi [[3]](#ref-3) (CNN, LSTM), as Tripathi's Table IV lists them (Appendix).

**State of the art:** NetTraST (2024), 97.3%, 97.2% and 96.6% accuracy for characters, digits and objects on a random split of overlapping windows, as reported in [[6]](#ref-6) [[5]](#ref-5); today a CNN-Bi-LSTM after ICA and frequency-domain filtering, 99.40%, 99.17% and 99.29% on that split (2026) [[6]](#ref-6). The paper's macro F1 is a different measure on an unstated split.

Tripathi fed the windows of Kumar and Scheme, filtered into five bands, to a 1D-CNN-LSTM, found delta the most informative band, and reached 0.8433, 0.8511 and 0.8396 accuracy with delta alone for digits, characters and images (Tables I–III) [[3]](#ref-3). Its own Table III places the effect elsewhere than its text: for the CNN-LSTM, windows alone give 0.92, 0.92 and 0.93, and delta adds 0.00, 0.01 and 0.01<!--calc-->; the large delta gains belong to XGBoost, from 0.52 to 0.77 on digits and 0.19 to 0.76 on characters. Verdict: standard.

### M12 Evaluation: what is held out

**Usual approach:** the one earlier decoder here with methods available splits windowed data 80:20 without naming the unit [[3]](#ref-3); 5 are unclassified (Appendix). The paper gives neither ratio nor unit (§ IV).

**State of the art:** no ten-class score per category with whole recordings or subjects held out and no calibration exists on these recordings (Appendix); on 30 classes, Elwasify et al. (2026) measure the overlap effect, NetTraST falling from 94.14% on a random window split to 43.39% under GroupKFold [[6]](#ref-6).

The confusion matrices count 689 correct test instances of digit 0 and 700 of "tiger" (§ IV.B, § IV.D) against 23 recordings per class, so the scored units are windows, roughly a fifth of the 157 per recording<!--calc-->. Whether windows of one recording fall on both sides is not stated; with windows overlapping by 75%, a random split puts the neighbours of every test window in training<!--calc-->. Imagined-speech EEG decoders on other recordings keep test trials out: Park and Lee split trials before segmentation and reach 73.09% over six classes [[8]](#ref-8), Carvalho et al. test on held-out trials [[9]](#ref-9), and Panachakel and Ganesan window only training trials [[10]](#ref-10). The missing unit undoes the paper's conclusions that the model "is far more able to generalize" and is "certain to perform better than Kumar et al.'s 67.03%" (§ IV.F). Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Picture cue, 10 s imagination, eyes closed | Cued imagination trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Pooled participants per category | Pooled or per-subject | – | standard |
| M04 Use-time action | Imagined digits, characters, objects | Imagined words or commands | – | standard |
| M05 Sensors | Emotiv EPOC+, 14 channels, 128 Hz | EEG headsets | – | standard |
| M06 Processing and decoding | 1D-CNN-LSTM on band-filtered windows; XGBoost baseline | CNN with LSTM or GRU, among 6 earlier decoders (3) | [[5]](#ref-5) (2024): 97.3/97.2/96.6%, random window split as reported in [[6]](#ref-6); [[6]](#ref-6) (2026): 99.40/99.17/99.29%, same split | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of 10 labels per category | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | Split after windowing; ratio and unit not stated | Windowed split, unit not stated (1) | – | not reported |
| M13 Device and cost | Offline; no timing | Offline | – | not reported |

## Where the claims outrun the evidence

- The delta-band preprocessing "significantly enhances noise robustness" (§ II.A); no noise condition is tested.
- Transfer learning, data enhancement and real-time operation are claimed (§ II.A) but absent from § III–IV.
- The title speaks of speech decoding; participants imagine a shown object, digit or letter with eyes closed (§ III.A), not shown to involve inner speech.
- "Outperformed state-of-the-art standalone classifiers such as XGBoost" (§ V): XGBoost is the paper's own baseline; no earlier decoder is re-run under its split.
- § IV.A reports gains "in precision, recall, F1-score, and accuracy", but Table III gives macro F1 only, and the digits F1 of 0.92 exceeds the 90% accuracy curve (§ IV.B).
- The authors concede still participants and call for 50 or more (§ IV.F).

## What the field needs next

- M12: scores with whole recordings or participants held out, beside the window split, to measure how much accuracy is recording identity.
- M06: Tripathi's CNN-LSTM, NetTraST and this model under one split and metric.

## Questions for the authors

- What fraction was held out, and was the unit a window, a recording or a participant? Which data do Table III and Figs. 7–12 report?
- Were filters and scaling fitted on data that includes test windows?
- Which number of LSTM time steps N was used (§ III.D.4), and on which data was it chosen?
- How many runs stand behind each cell of Table III?

## Appendix: literature search

- **M06 / kumar-envisioned-speech-eeg-decoder.** Inclusion rule: decoders evaluated on the Kumar et al. (2018) envisioned-speech EEG recordings (Emotiv EPOC+, 14 channels, 128 Hz, 23 participants, ten digits, ten characters and ten objects, one 10 s imagination period per class per participant), first public before 2024-10 (prior to the target's 2025-04 issue); 2024-10 to 2025-10 is [concurrent], after that [later]; versions of one study count once; works that only cite the dataset, other Emotiv or Arabic envisioned-speech recordings, reviews and subject-identification studies are excluded; decoders on these recordings cited by the target or by a read prior are included with the design that the citing work gives. Collection counts: 7,345 studies with the slot filled; 10 unique studies from the record keyword pattern and 72 further entries from the main-text keyword pattern; all 99 candidate entries given an include or exclude decision. Prior population: 6 decoders (Kumar et al. 2018 [[2]](#ref-2), Tirupattur et al. 2018, Jolly et al. 2019 [[7]](#ref-7), Kumar and Scheme 2021 [[4]](#ref-4), Tripathi 2022 [[3]](#ref-3), Gallo and Corchs 2024 [[5]](#ref-5)); designs of the five without available text are taken from Tripathi 2022, Table IV, or for Gallo and Corchs from [[6]](#ref-6), Sec. 2. Design counts (confirmed): CNN and recurrent layers 3 of 6 (order as Tripathi's Table IV lists them); CNN and LSTM 2 of 6; random forest 1; CNN alone 1; CNN-transformer 1. Band-by-band filtering of 32-sample windows before a CNN-LSTM: 1 of 6 (Tripathi 2022), 5 unclassified. Usual design: CNN and recurrent layers, 3 of 6. [concurrent]: none. [later]: Elwasify et al. 2026 [[6]](#ref-6), Trier et al. 2026 [[11]](#ref-11). Works the target cites, decided: Kumar et al. 2018 included; Haresh and Begum 2025, Abdulghani et al. 2023, Alharbi and Alotaibi 2024, Bisla and Anand 2024, Priyanka and Sadasivam 2020 and Krishna et al. 2019 excluded (other recordings); Herff et al. 2015 and Anumanchipalli et al. 2019 excluded (intracranial); Panachakel and Ramakrishnan 2021 excluded (review); the target's first reference excluded (not a decoder on these recordings). Known-item recall 1.0 (3 seeds). Read in full or at the matching passage: [[3]](#ref-3), [[6]](#ref-6).
- **M12 / kumar-envisioned-speech-eeg-test-partition.** Inclusion rule: the same population and dates; design compared is the unit that separates test from training data (windows of one recording on both sides; whole recordings held out; held-out subjects); a split given only as a percentage of the windowed data counts as unit not stated. Collection counts: 6,960 studies with the slot filled; the same 99 candidate entries. Design counts (confirmed): unit not stated 1 of 1 prior decoder with methods available (Tripathi 2022, 80:20); whole recordings or subjects held out 0 of 1; 5 unclassified. Usual design: split of the windowed data with the unit not stated, 1 of 1. The target: split after windowing, ratio and unit not stated. Deciding priors outside the dataset population, imagined-speech EEG classifiers that keep test trials out of training: Park and Lee 2023 [[8]](#ref-8), Carvalho et al. 2024 [[9]](#ref-9), Panachakel and Ganesan 2021 [[10]](#ref-10). [later]: subject-wise cross-validation on the coarse three-class task [[11]](#ref-11). Known-item recall 1.0 (3 seeds). Read in full or at the matching passage: [[3]](#ref-3), [[11]](#ref-11), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Altharmani, S. F., Althobaiti, M. M. “Speech decoding from EEG signals.” *International Journal of Advanced Computer Science and Applications*, 2025, 16(4), 849–860. doi:[10.14569/IJACSA.2025.0160485](https://doi.org/10.14569/IJACSA.2025.0160485). Target; IJACSA Vol. 16, No. 4, April 2025 [wiki: ijacsa-160485-eeg-decode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ijacsa-160485-eeg-decode/article.md)
2. <a id="ref-2"></a>Kumar, P., Saini, R., Roy, P. P., Sahu, P. K., Dogra, D. P. “Envisioned speech recognition using EEG sensors.” *Personal and Ubiquitous Computing*, 2018, 22(1), 185–199. doi:[10.1007/s00779-017-1083-4](https://doi.org/10.1007/s00779-017-1083-4).
3. <a id="ref-3"></a>Tripathi, A. “Analysis of EEG frequency bands for envisioned speech recognition.” *arXiv*, 2022. arXiv:[2203.15250](https://arxiv.org/abs/2203.15250). [wiki: arxiv-2203.15250-eegbands](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.15250-eegbands/article.md)
4. <a id="ref-4"></a>Kumar, P., Scheme, E. “A deep spatio-temporal model for EEG-based imagined speech recognition.” *ICASSP 2021 - 2021 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 995–999. doi:[10.1109/ICASSP39728.2021.9413989](https://doi.org/10.1109/ICASSP39728.2021.9413989).
5. <a id="ref-5"></a>Gallo, I., Corchs, S. “Thinking is like processing a sequence of spatial and temporal words.” *2024 International Joint Conference on Neural Networks (IJCNN)*, 2024. doi:[10.1109/IJCNN60899.2024.10650922](https://doi.org/10.1109/IJCNN60899.2024.10650922).
6. <a id="ref-6"></a>Elwasify, F., Shaaban, E., Abdelmoneem, R. M. “EEG imagined speech neuro-signal preprocessing and deep learning classification.” *Scientific Reports*, 2026, 16, 10604. doi:[10.1038/s41598-026-39395-6](https://doi.org/10.1038/s41598-026-39395-6). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-imagined-speech-neuro-signal-preprocessing-and-deep-learning-classification) [wiki: doi-10.1038-s41598-026-39395-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-026-39395-6/article.md) [wiki: pmc-13039726-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13039726-eeg/article.md) [wiki: pmc-13039726-imdl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13039726-imdl/article.md)
7. <a id="ref-7"></a>Jolly, B. L. K., Aggrawal, P., Nath, S. S., Gupta, V., Grover, M. S., Shah, R. R. “Universal EEG encoder for learning diverse intelligent tasks.” *2019 IEEE Fifth International Conference on Multimedia Big Data (BigMM)*, 2019, 213–218. doi:[10.1109/BigMM.2019.00-23](https://doi.org/10.1109/BigMM.2019.00-23).
8. <a id="ref-8"></a>Park, H., Lee, B. “Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network.” *Frontiers in Human Neuroscience*, 2023, 17, 1186594. doi:[10.3389/fnhum.2023.1186594](https://doi.org/10.3389/fnhum.2023.1186594). [wiki: doi-10.3389-fnhum.2023.1186594](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2023.1186594/article.md) [wiki: pmc-10461632-namemd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10461632-namemd/article.md) [wiki: pmc-10461632-noiseassist](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10461632-noiseassist/article.md)
9. <a id="ref-9"></a>Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Comstock, L., Lainscsek, C. “Decoding imagined speech with delay differential analysis.” *Frontiers in Human Neuroscience*, 2024, 18, 1398065. doi:[10.3389/fnhum.2024.1398065](https://doi.org/10.3389/fnhum.2024.1398065). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-with-delay-differential-analysis) [wiki: doi-10.3389-fnhum.2024.1398065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2024.1398065/article.md) [wiki: pmc-11140152-delaydiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-delaydiff/article.md) [wiki: pmc-11140152-dda-imagined-speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-dda-imagined-speech/article.md)
10. <a id="ref-10"></a>Panachakel, J. T., Ganesan, R. A. “Decoding imagined speech from EEG using transfer learning.” *IEEE Access*, 2021, 9, 135371–135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
11. <a id="ref-11"></a>Trier, F. M., Mao, X., Puthusserypady, S. “Decoding imagined speech: a strictly subject-independent approach using EEG.” *arXiv*, 2026. arXiv:[2609.29820](https://arxiv.org/abs/2609.29820). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-a-strictly-subject-independent-approach-using-eeg) [wiki: arxiv-2609.29820](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.29820/article.md) [wiki: arxiv-2609-29820-kumarsi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-29820-kumarsi/article.md) [wiki: arxiv-2609-29820-strictimg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-29820-strictimg/article.md) [wiki: arxiv-2609.29820-siisr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.29820-siisr/article.md)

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
- [`components/M06/kumar-envisioned-speech-eeg-decoder.csv`](../../components/M06/kumar-envisioned-speech-eeg-decoder.csv): M06 topic "kumar-envisioned-speech-eeg-decoder", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/kumar-envisioned-speech-eeg-test-partition.csv`](../../components/M12/kumar-envisioned-speech-eeg-test-partition.csv): M12 topic "kumar-envisioned-speech-eeg-test-partition", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

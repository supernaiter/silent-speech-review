# EEG imagined speech neuro-signal preprocessing and deep learning classification

Fatma Elwasify, Eman Shaaban, Randa M. Abdelmoneem. Scientific Reports 16:10604, 2026. [doi:10.1038/s41598-026-39395-6](https://doi.org/10.1038/s41598-026-39395-6)

## Verdict

On the Kumar envisioned-speech recordings scored by random splits of overlapping 250 ms windows, the paper's 99.40%, 99.17% and 99.29% (10 characters, digits, objects) [[1]](#ref-1) [[2]](#ref-2) topped the best prior 97.3%, 97.2% and 96.6% of NetTraST [[3]](#ref-3), and no later 10- or 30-class number exists (Appendix); the only score with the test subject kept out of training is a [concurrent] 49.03% on three classes at 33% chance [[4]](#ref-4). The lead comes from the preprocessing (M06), which lifts the paper's own one-layer CNN-LSTM from 74.99% to 97.91% on 30 classes (Table 3, Table 5); on the window-split benchmark that component is ahead, while the decoder is the usual CNN-LSTM of this dataset (Appendix). The evaluation (M12) is behind and undoes the main conclusion: the dataset holds one 10 s recording per class per participant [[5]](#ref-5), and all three protocols, LOSO with calibration included, put windows of each test recording into training (§ 3.4.2), so the scores can be reached by recognising the recording rather than the imagined word. "Leakage-free cross-subject evaluation" and robust 30-class decoding (Conclusion) are therefore not shown.

## Against the field, component by component

### M06 Processing: ICA-assisted frequency-domain filtering on a CNN-LSTM

**Usual approach:** a CNN-LSTM on band-filtered overlapping windows: 3 of the 6 earlier decoders on these recordings use a CNN-LSTM, and both with source text filter fixed bands of overlapping 32-sample windows without ICA [[5]](#ref-5), [[6]](#ref-6) (Appendix). The paper keeps both and adds ICA, zero-phase FFT-domain filtering of the same 4–15 Hz band and train-only z-scoring (§ 3.2).

**State of the art:** NetTraST (2024) at 97.3%, 97.2% and 96.6% per 10-class category under the same window protocol, as the paper reports it (§ 2, Table 11) [[3]](#ref-3); the paper's own numbers remain the highest on these recordings (Appendix).

The credited gain has label-matched sides: in the authors' re-run on 30 classes under the same split protocol and five runs each, NetTraST reaches 94.14% ± 3.53 against 99.38% ± 0.08 (Table 6), a 5.24-point lead beyond NetTraST's run spread. Preprocessing carries almost all of it: the one-layer CNN-LSTM goes from 74.99% with the time-domain band-reject to 97.91% with the new pipeline, an error rate cut from 25.0% to 2.1%, about twelvefold, and the deeper variants add at most 1.5 points<!--calc-->. With the band unchanged (§ 3.2, § 4.1), the jump comes from ICA, the FFT filter or the normalization, which the paper ablates only together. Verdict: ahead by result on the window-split benchmark, a benchmark that does not isolate imagined speech (M12).

### M12 Evaluation: what is held out

**Usual approach:** both earlier decoders on these recordings with source text split windowed data without naming the unit, Tripathi 80:20 [[5]](#ref-5) and Altharmani and Althobaiti after the same 32-sample, stride-8 windowing [[6]](#ref-6) (Appendix).

**State of the art:** [concurrent] subject-wise cross-validation with no data of the test subject in training, 49.03% trial-wise on the coarse three-class task (2026, chance 33%) [[4]](#ref-4); no 10- or 30-class score under such a split exists (Appendix).

Each class is one 10 s recording per participant (§ 3.1) [[5]](#ref-5). The random split draws from windows overlapping by 75%<!--calc-->; GroupKFold uses "sample-level grouping" (§ 3.4.2), so the rest of each test window's recording stays in training. LOSO fine-tunes on 20% of the held-out subject's data, stratified by class, and tests on the other 80% (§ 3.4.2); with one recording per class, the calibration windows of a class come from the recording whose remaining windows are scored. The 78.86% under LOSO (Table 8) is thus a within-recording score, and the 95.25% under GroupKFold (Table 7) is not free of temporal leakage. Earlier studies keep test trials out of training: Park and Lee split trials before segmentation [[7]](#ref-7), Carvalho et al. test on held-out trials [[8]](#ref-8), and the 2020 BCI Competition scores a separate test set [[9]](#ref-9). Verdict: behind the best comparable work, which those 3 earlier studies meet; Park and Lee reach 73.09% over six classes this way.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Picture cue, 10 s imagination, eyes closed | Cued imagination trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Pooled subjects; LOSO with 20% calibration | Pooled or per-subject | – | standard |
| M04 Use-time action | Imagined characters, digits, objects | Imagined words or commands | – | standard |
| M05 Sensors | Emotiv EPOC+, 14 channels, 128 Hz | EEG headsets | – | standard |
| M06 Processing and decoding | ICA + zero-phase FFT band-reject + z-scoring; CNN-2-Bi-LSTM | CNN-LSTM on band-filtered windows (3) | [[3]](#ref-3) (2024): 97.3/97.2/96.6% per 10-class category, window split | ahead |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of 10, 20 or 30 labels | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | Random window split; GroupKFold over windows; LOSO with calibration | Window split, unit not stated (2) | [[4]](#ref-4) (2026, [concurrent]): 49.03%, 3 classes, held-out subjects | behind |
| M13 Device and cost | Offline; cloud GPUs | Offline | – | standard |

## Where the claims outrun the evidence

- The authors call the random-split result "an upper-bound performance reference" (§ 1) and concede that "subject leakage persists" under GroupKFold (§ 3.4.2); the Conclusion's "leakage-free" goes beyond both.
- Table 7 gives CNN-2-Bi-LSTM a GroupKFold balanced accuracy and macro F1 of 94.14 ± 3.53, NetTraST's random-split values from Table 6.
- Table 5 lists CNN-3-LSTM at 99.90% balanced accuracy beside 99.10% accuracy on 30 classes.
- § 4.1 credits CNN-2-Bi-LSTM with gains of 11.9, 11.62 and 12.97 points over CNN-1-LSTM; Table 4 gives these as CNN-1-LSTM's own gains from the new preprocessing.
- The real-time claim rests on 2.06 s to classify the whole test set offline (§ 4.1).

## What the field needs next

- M12: LOSO without test-subject calibration at 10 and 30 classes, plus a control giving each recording a random class; if window-split accuracy stays high, the protocol measures recording identity.
- M04: several separated repetitions per class, so whole trials can be held out.
- M06: ICA, FFT filter and normalization ablated one at a time under a subject-held-out split.

## Questions for the authors

- Was ICA fitted per recording, per subject or pooled, before or after the split?
- Were LOSO calibration windows the first 20% of each recording or drawn across it?
- How were the full-band and time-domain runs normalized?
- What is LOSO accuracy without calibration?

## Appendix: literature search

- **M06 / kumar-envisioned-speech-eeg-decoder.** Inclusion rule: decoders evaluated on the Kumar et al. (2018) envisioned-speech EEG recordings (Emotiv EPOC+, 14 channels, 128 Hz, 23 participants, 10 characters, 10 digits and 10 objects, one 10 s imagination period per class per participant), first public before 2025-10 (prior); 2025-10 to 2026-09 is [concurrent]; versions of one study count once; works that only cite the dataset, other Emotiv or Arabic envisioned-speech recordings, reviews and subject-identification studies are excluded; decoders on these recordings that the target cites are included, with their design taken from the target's description. Collection counts: 7,345 studies with the slot filled; 10 unique studies from the record keyword pattern and 72 further entries from the main-text keyword pattern; all 85 candidate entries given an include or exclude decision. Prior population: 6 decoders (2 with source text: Tripathi 2022 [[5]](#ref-5), Altharmani and Althobaiti 2025 [[6]](#ref-6); 4 cited by the target without source text: Kumar et al. 2018 [[2]](#ref-2), Tirupattur et al. 2018, Kumar and Scheme 2021, Gallo and Corchs 2024 [[3]](#ref-3)). Design counts (confirmed): CNN-LSTM 3 of 6; random forest 1; CNN 1; CNN-transformer 1. Preprocessing: fixed band filter on overlapping 32-sample windows without ICA 2 of 2 with source text; ICA 0 of 2; 4 unclassified. Usual design: CNN-LSTM decoder, 3 of 6. [concurrent]: Trier et al. 2026 (random forest on spectral band power) [[4]](#ref-4). No [later] decoder on these recordings. Known-item recall 1.0 (3 seeds). Read in full: [[5]](#ref-5), [[6]](#ref-6).
- **M12 / kumar-envisioned-speech-eeg-test-partition.** Inclusion rule: the same population; design compared is the unit that separates test from training data (windows of one recording on both sides; whole recordings held out; held-out subjects with no data of the test subject in training or calibration); a split given only as a percentage of the windowed data counts as unit not stated. Collection counts: 6,960 studies with the slot filled; same 85 candidate entries. Design counts (confirmed, 2 prior decoders with source text): unit not stated 2 of 2; whole recordings or subjects held out 0 of 2; 4 unclassified. Usual design: split of the windowed data with the unit not stated, 2 of 2. [concurrent]: subject-wise cross-validation without test-subject data, coarse three-class task [[4]](#ref-4). Known-item recall 1.0 (3 seeds). Deciding priors outside the dataset population, imagined-speech EEG classifiers that keep test trials out of training: Park and Lee 2023 [[7]](#ref-7), Carvalho et al. 2024 [[8]](#ref-8), Jeong et al. 2022 [[9]](#ref-9). Read in full or at the matching passage: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [eeg-imagined-speech-neuro-signal-preprocessing-and-deep-learning-classification.bib](eeg-imagined-speech-neuro-signal-preprocessing-and-deep-learning-classification.bib).

1. <a id="ref-1"></a>Elwasify, F., Shaaban, E., Abdelmoneem, R. M. “EEG imagined speech neuro-signal preprocessing and deep learning classification.” *Scientific Reports*, 2026, 16, 10604. doi:[10.1038/s41598-026-39395-6](https://doi.org/10.1038/s41598-026-39395-6). Target; received 2025-05-20, accepted 2026-02-04, published 2026-03-30 (PMC13039726) [wiki: doi-10.1038-s41598-026-39395-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-026-39395-6/article.md) [wiki: pmc-13039726-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13039726-eeg/article.md) [wiki: pmc-13039726-imdl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13039726-imdl/article.md)
2. <a id="ref-2"></a>Kumar, P., Saini, R., Roy, P. P., Sahu, P. K., Dogra, D. P. “Envisioned speech recognition using EEG sensors.” *Personal and Ubiquitous Computing*, 2018, 22(2), 185–199. doi:[10.1007/s00779-017-1083-4](https://doi.org/10.1007/s00779-017-1083-4).
3. <a id="ref-3"></a>Gallo, I., Corchs, S. “Thinking is like processing a sequence of spatial and temporal words.” *2024 International Joint Conference on Neural Networks (IJCNN)*, 2024. doi:[10.1109/IJCNN60899.2024.10650922](https://doi.org/10.1109/IJCNN60899.2024.10650922).
4. <a id="ref-4"></a>Trier, F. M., Mao, X., Puthusserypady, S. “Decoding imagined speech: a strictly subject-independent approach using EEG.” *arXiv*, 2026. arXiv:[2609.29820](https://arxiv.org/abs/2609.29820). [concurrent] [wiki: arxiv-2609.29820](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.29820/article.md) [wiki: arxiv-2609-29820-kumarsi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-29820-kumarsi/article.md) [wiki: arxiv-2609-29820-strictimg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-29820-strictimg/article.md) [wiki: arxiv-2609.29820-siisr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.29820-siisr/article.md)
5. <a id="ref-5"></a>Tripathi, A. “Analysis of EEG frequency bands for envisioned speech recognition.” *arXiv*, 2022. arXiv:[2203.15250](https://arxiv.org/abs/2203.15250). [wiki: arxiv-2203.15250-eegbands](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.15250-eegbands/article.md)
6. <a id="ref-6"></a>Altharmani, S. F., Althobaiti, M. M. “Speech decoding from EEG signals.” *International Journal of Advanced Computer Science and Applications*, 2025, 16(4). doi:[10.14569/IJACSA.2025.0160485](https://doi.org/10.14569/IJACSA.2025.0160485). [wiki: ijacsa-160485-eeg-decode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ijacsa-160485-eeg-decode/article.md)
7. <a id="ref-7"></a>Park, H., Lee, B. “Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network.” *Frontiers in Human Neuroscience*, 2023, 17, 1186594. doi:[10.3389/fnhum.2023.1186594](https://doi.org/10.3389/fnhum.2023.1186594). [wiki: doi-10.3389-fnhum.2023.1186594](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2023.1186594/article.md) [wiki: pmc-10461632-namemd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10461632-namemd/article.md) [wiki: pmc-10461632-noiseassist](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10461632-noiseassist/article.md)
8. <a id="ref-8"></a>Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Comstock, L., Lainscsek, C. “Decoding imagined speech with delay differential analysis.” *Frontiers in Human Neuroscience*, 2024, 18, 1398065. doi:[10.3389/fnhum.2024.1398065](https://doi.org/10.3389/fnhum.2024.1398065). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-with-delay-differential-analysis) [wiki: doi-10.3389-fnhum.2024.1398065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2024.1398065/article.md) [wiki: pmc-11140152-delaydiff](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-delaydiff/article.md) [wiki: pmc-11140152-dda-imagined-speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11140152-dda-imagined-speech/article.md)
9. <a id="ref-9"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md)

# Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features

Yasser F. Alharbi, Yousef A. Alotaibi. Life (Basel) 14(11):1501, 2024 (first public November 2024). [doi:10.3390/life14111501](https://doi.org/10.3390/life14111501)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued imagination, 5 words | Cued imagery |  | ● Standard (–) |
| M02 Teacher signal | Class labels | Class-label supervision |  | ● Standard (–) |
| M03 Train / calibrate | Adam, lr 0.0001, batch 32 | Per-subject supervised training |  | ✕ Not reported (Epochs, stopping rule, validation data unstated.) |
| M04 Use-time act | Cued imagined words | Cued imagined speech |  | ● Standard (–) |
| M05 Sensing | 15 frontal of 64 electrodes | Full montage named, of 53 prior | 31 of 53 | ● Standard (Anatomical subsets in 5 prior; not compared with 64 channels.) |
| M06 Decoding | 3D CNN on topographic-map sequence + LSTM/BiLSTM | Shallow classifier, of 53 prior | 33 of 53 | ● Standard (CNN+recurrent decoders precede it [@saha2019manifold] [@tripathi2022bands]; no CNN-only ablation.) |
| M07 Runtime aids | Closed 5-word set, no language model | No lexicon |  | ● Standard (–) |
| M08 Output | Softmax class probabilities | Class label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Cue labels of Track 3 | Cue as reference |  | ● Standard (–) |
| M12 Evaluation | One 80/20 split; repetitions, validation, chance, spread not stated | Stated rotated or released test partition, of 3 prior Track 3 decoders | 3 of 3 | ▼ Behind (Own Table 9 shows 48.10% five-class above 44.7%.) |
| M13 Hardware & limits | Offline; GPU training 2.0 to 7.7 h | Offline |  | ● Standard (No latency or online test.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06): a 3D CNN over sixteen topographic maps per trial, then an LSTM, stacked LSTM or BiLSTM. M06 is standard: CNN-plus-recurrent decoders for imagined-speech EEG precede it [[2]](#ref-2) [[3]](#ref-3), there is no CNN-only control, and the authors' [concurrent] CNN on stacked maps of the same dataset reports 76% word-pair and 59.7% three-class against 77.8% and 59.5% here (Table 9) [[4]](#ref-4). On five classes, 44.7% is below the one like-for-like earlier result, 48.10% [[5]](#ref-5), and far below the 82.6% competition test score [[6]](#ref-6), so the claimed significant improvement over leading methods does not hold. Evaluation (M12) is behind the three earlier Track 3 decoder papers: one 80/20 split per subject with repetitions, seeds and split procedure undescribed, and no validation data, chance level or spread. The 15 frontal electrodes (M05) are a standard a-priori choice, untested against the full montage (Sec. 2.2, 5).

## Against the field, component by component

### M06 Decoder: 3D CNN on topographic-map sequences plus a recurrent layer

**Usual approach:** The most common single design is a shallow classifier on hand-crafted features (33 of 53 prior studies, pattern match, upper bound, Appendix). A CNN followed by a recurrent layer appears in four prior studies: three Saha et al. 2019 reports of one lineage [[2]](#ref-2) [[7]](#ref-7) [[8]](#ref-8) and a 1D CNN-LSTM [[3]](#ref-3). Topographic-map input: 0 of 53 (Appendix), but a CNN on topomaps of speech-perception EEG precedes it [[9]](#ref-9), and 3D convolution plus recurrence is the lip-reading design [[10]](#ref-10).

**State of the art:** The best score on the released Track 3 test trials is 82.6% (2022, five classes, chance 20%) [[6]](#ref-6), 37.9 points above the target's 44.7% (inference); the [later] CNN-SNN reaches 80.13% with the validation subset as test [[11]](#ref-11).

Earlier work measured the recurrent addition: CNN alone 64.48% against CNN+LSTM 65.89% (KARA ONE, mean of binary phonological tasks, Table 2) [[7]](#ref-7), and 71.0% against 87.1% on envisioned characters [[12]](#ref-12), as tabulated by Tripathi (Table IV) [[3]](#ref-3). The target has no such ablation. Like for like (Track 3, five classes, subject-dependent, 56/14 trials per class), 44.7% trails Lee et al. 2021 [[5]](#ref-5) by 3.4 points (7.1% relative) (inference); with the released validation trials as test, Lee et al. 2020 report 59.47% and EEGNet 58.27% [[13]](#ref-13). Verdict: standard.

### M05 Sensors: 15 frontal electrodes of 64

**Usual approach:** A full 62-, 64- or 128-channel montage is named in 31 of 53 prior studies and data-driven selection in 9; an a-priori anatomical subset is used in 5 (pattern match, classified, Appendix), for example frontal and temporal electrodes only [[14]](#ref-14), as in the target's refs. 27-28.

**State of the art:** On Track 3, 19 backward-selected channels reach 75.2% against 71.2% for all 64 (kNN, 10-fold, 2024) [[15]](#ref-15).

The authors concede fifteen frontal electrodes "could reduce spatial information capture" (Sec. 5). On another dataset, frontal-only input scores 74.02% against 85.93% for all 14 channels (digits, Table I) [[3]](#ref-3). The paper has no such test. Verdict: standard.

### M12 Evaluation: split, chance and the benchmark claim

**Usual approach:** All three earlier Track 3 decoder papers state a rotated or released test partition: per-subject 5-fold [[5]](#ref-5), released validation trials [[13]](#ref-13) or 10-fold [[15]](#ref-15) (Appendix). The paper chose one 80/20 split "over k-fold cross-validation because the dataset size was small" (Sec. 2.2).

**State of the art:** 82.6% on the released test trials (2022) [[6]](#ref-6), cited by the paper (ref. 14) but absent from Table 9.

Verdict: behind; best comparable work: Lee et al. 2021. Trial leakage is unlikely (one map sequence per trial; fixed scaling by 255, Sec. 2.2); test-set selection is the risk: no validation data, epochs or stopping rule (Sec. 2.2, 3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagination, 5 words | Cued imagery | – | standard |
| M02 Training-only supervision | Class labels | Class-label supervision | – | standard |
| M03 Training and adaptation | Adam, lr 0.0001, batch 32 | Per-subject supervised training | – | not reported |
| M04 Use-time action | Cued imagined words | Cued imagined speech | – | standard |
| M05 Sensors | 15 frontal of 64 electrodes | Full montage named, of 53 prior (pattern match 31) | 75.2%, 19 selected vs 71.2% all 64 channels, Track 3 (2024) [[15]](#ref-15) | standard |
| M06 Processing and decoding | 3D CNN on topographic-map sequence + LSTM/BiLSTM | Shallow classifier, of 53 prior (pattern match 33) | 82.6%, 5 classes, test trials (2022) [[6]](#ref-6) | standard |
| M07 Lexicon and LM | Closed 5-word set, no language model | No lexicon | – | standard |
| M08 Output | Softmax class probabilities | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue labels of Track 3 | Cue as reference | – | standard |
| M12 Evaluation | One 80/20 split; repetitions, validation, chance, spread not stated | Stated rotated or released test partition, of 3 prior Track 3 decoders (confirmed 3) | 82.6%, test trials (2022) [[6]](#ref-6) | behind |
| M13 Device and cost | Offline; GPU training 2.0 to 7.7 h | Offline | – | standard |

## Where the claims outrun the evidence

- "a significant improvement in performance, as measured by average accuracy, in comparison to other leading methods" (Sec. 4) has no statistical test, and Table 9 lists 48.10% five-class on the same data [[5]](#ref-5). The authors concede that protocols differ (Sec. 4).
- Table 4 and Table 5 give identical LSTM and StackLSTM columns for Thank You–Yes and Help Me–Yes in all 15 subjects (inference: copy error).
- The 77.8% "average accuracy" is the best of 30 pair-by-model means (Table 2); BiLSTM averages 75.1% over ten pairs (inference).
- Every per-subject cell in Tables 6 and 7, and 443 of 450 in Tables 2 to 5, is a multiple of 1/700, 1/420 or 1/280, ten times the Table 1 test size: each appears to average ten undescribed evaluations (inference).
- No chance level is given (Sec. 3). For one evaluation of 28 trials (Table 1), the one-sided binomial 5% bound is 67.9%; 19 of 150 BiLSTM cells fall below it (inference).
- Sec. 3.1 says BiLSTM leads "in all cases"; LSTM is higher on Thank You–Hello and Help Me–Hello (Tables 4 and 5); Sec. 4 says "nearly all".

## What the field needs next

- M06: CNN-only and recurrent-only models on the same sequences and folds.
- M12: released Track 3 test trials, or per-subject k-fold with nested validation, spread and chance.
- M05: the decoder on all 64 channels and on a non-frontal subset.

## Questions for the authors

- Do per-subject values average ten runs, epochs or splits, and how was stopping chosen without validation data?
- Why are the LSTM and StackLSTM columns identical for Thank You–Yes and Help Me–Yes?
- Was the split stratified by class?

## Appendix: literature search

- M06, cnn-recurrent-hybrid-imagined-speech-eeg. Inclusion rule: decoders that classify imagined, covert or inner speech from scalp EEG into a closed set, first public before 2024-05; design compared is CNN plus recurrent layer versus CNN-only, recurrent-only or shallow classifier, and topographic-map input; reviews, non-decoders, synthetic data, related-work mentions and visualization-only maps excluded. Ledger counts: slot-filled 7,345; pattern match 167 unique, of which 53 prior (51 to 2023, 2 dated 2024-02 and 2024-04; the other 2024 studies are 2024-07 or later). Shallow classifier 33, CNN 16, recurrent 11 (pattern match, upper bound). CNN plus recurrent: 4 prior studies (1 by pattern [[8]](#ref-8); known items [[2]](#ref-2) [[7]](#ref-7) [[3]](#ref-3)); topographic-map input 0; 3D CNN on EEG 0. Full-text pattern for topographic-map input over the whole wiki: 30 folders outside the ledger pattern, all in the recall sample; one CNN on topomaps (speech perception) [[9]](#ref-9), none on imagined speech. Read in full: [[2]](#ref-2), [[7]](#ref-7), [[3]](#ref-3), [[13]](#ref-13), [[6]](#ref-6). Known-item recall 0.33.
- M05, imagined-speech-eeg-a-priori-electrode-subset. Inclusion rule: same population; design compared is full montage, data-driven channel selection or a-priori anatomical subset; plotting-only subsets excluded. Pattern match 167 unique, 53 prior. Full montage named 31; data-driven selection 9; a-priori anatomical subset 5 of 15 pattern hits classified on reading, plus [[3]](#ref-3) outside the pattern. Read: [[14]](#ref-14), [[3]](#ref-3), [[15]](#ref-15).
- M12, bci2020-imagined-speech-benchmark (published table, appended). Inclusion rule: studies reporting Track 3 results, classified by the test data scored. Pattern match 16 unique. Decoder papers before 2024-05: 3, all read and classified [[13]](#ref-13) [[5]](#ref-5) [[15]](#ref-15); the organisers' review [[6]](#ref-6) gives the state of the art. Single split with no stated repetition: 0 of 3. Known-item recall 0.33 over the published seeds; 0.5 over the two Track 3 decoder seeds ([[5]](#ref-5) missed).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Alharbi, Y. F., Alotaibi, Y. A. “Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features.” *Life (Basel)*, 2024, 14(11), 1501. doi:[10.3390/life14111501](https://doi.org/10.3390/life14111501). Target. [wiki: pmc-11595501-eegdl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-eegdl/article.md) [wiki: doi-10.3390-life14111501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-life14111501/article.md) [wiki: pmc-11595501-hybdl-imgspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-hybdl-imgspeech/article.md) [wiki: pmc-11595501-hybriddl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-hybriddl/article.md)
2. <a id="ref-2"></a>Saha, P., Fels, S., Abdul-Mageed, M. “Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts.” *ICASSP 2019 - 2019 IEEE International Conference on Acoustics, Speech and Signal Processing*, 2019, 2762-2766. doi:[10.1109/ICASSP.2019.8682330](https://doi.org/10.1109/ICASSP.2019.8682330). arXiv:[1904.04358](https://arxiv.org/abs/1904.04358). Prior; deciding prior for M06 (CNN for spatial and LSTM for temporal features on imagined-speech EEG). [wiki: arxiv-1904.04358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04358/article.md)
3. <a id="ref-3"></a>Tripathi, A. “Analysis of EEG frequency bands for Envisioned Speech Recognition.” *arXiv preprint*, 2022. arXiv:[2203.15250](https://arxiv.org/abs/2203.15250). Prior; 1D CNN-LSTM and frontal-only versus all-channel comparison (M05, M06). [wiki: arxiv-2203.15250-eegbands](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2203.15250-eegbands/article.md)
4. <a id="ref-4"></a>Alharbi, Y. F., Alotaibi, Y. A. “Imagined Speech Recognition and the Role of Brain Areas Based on Topographical Maps of EEG Signal.” *2024 47th International Conference on Telecommunications and Signal Processing (TSP)*, 2024, 274-279. doi:[10.1109/TSP63128.2024.10605970](https://doi.org/10.1109/TSP63128.2024.10605970). Concurrent; same authors; described through the target's ref. 16 and Table 9. [concurrent]
5. <a id="ref-5"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Prior; cited by the target (ref. 42); Track 3 five-class result under per-subject 5-fold cross-validation (M06, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
6. <a id="ref-6"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Prior; cited by the target (ref. 14); best Track 3 result on the released test trials (M06, M12). [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md) [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md)
7. <a id="ref-7"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; deciding prior for M06 (CNN-only versus CNN+LSTM ablation). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md)
8. <a id="ref-8"></a>Saha, P., Fels, S. “Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG.” *arXiv preprint*, 2019. arXiv:[1904.04352](https://arxiv.org/abs/1904.04352). Prior; same group and lineage as saha2019manifold (CNN and LSTM networks on channel covariance matrices, M06). [wiki: arxiv-1904.04352](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04352/article.md)
9. <a id="ref-9"></a>Moinuddin, K. A., Havugimana, F., Al-Fahad, R., Bidelman, G. M., Yeasin, M. “Unraveling Spatial-Spectral Dynamics of Speech Categorization Speed Using Convolutional Neural Networks.” *Brain Sciences*, 2023, 13(1), 75. doi:[10.3390/brainsci13010075](https://doi.org/10.3390/brainsci13010075). Prior; CNN on EEG band-power topomaps, speech perception (M06). [wiki: pmc-9856675-spatspec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9856675-spatspec/article.md)
10. <a id="ref-10"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; spatiotemporal convolutions plus a recurrent network on lip video (M06, cross-signal precedent). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
11. <a id="ref-11"></a>Shalhoub, F., Al Mawla, M., Chaccour, K., López-Espejo, I., Fares, H. “EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture.” *arXiv preprint*, 2026. arXiv:[2607.03844](https://arxiv.org/abs/2607.03844). Later; Track 3 result on the public validation subset (M06). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-based-imagined-speech-decoding-using-a-hybrid-cnn-snn-architecture) [wiki: arxiv-2607-03844-cnnsnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-03844-cnnsnn/article.md) [wiki: arxiv-2607.03844](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.03844/article.md) [wiki: arxiv-2607.03844-cnnsnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.03844-cnnsnn/article.md)
12. <a id="ref-12"></a>Kumar, P., Scheme, E. “A Deep Spatio-Temporal Model for EEG-Based Imagined Speech Recognition.” *ICASSP 2021 - 2021 IEEE International Conference on Acoustics, Speech and Signal Processing*, 2021, 995-999. doi:[10.1109/ICASSP39728.2021.9413989](https://doi.org/10.1109/ICASSP39728.2021.9413989). Prior; CNN versus CNN+LSTM values described through Tripathi 2022, Table IV.
13. <a id="ref-13"></a>Lee, B., Lee, D., Kwon, B., Jeong, J., Lee, S. “Speech Imagery Classification using Length-Wise Training based on Deep Learning.” *arXiv preprint*, 2020. arXiv:[2012.03632](https://arxiv.org/abs/2012.03632). Prior; Track 3 five-class result with 5-fold training folds, scored on the released validation trials (M06, M12). [wiki: arxiv-2012.03632](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.03632/article.md)
14. <a id="ref-14"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14, 1-19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). Prior; frontal and temporal electrodes only (M05). [wiki: doi-10.1007-s11571-019-09558-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s11571-019-09558-5/article.md)
15. <a id="ref-15"></a>Shah, U., Alzubaidi, M., Mohsen, F., Alam, T., Househ, M. “Ensemble-based feature engineering mechanism to decode imagined speech from brain signals.” *Informatics in Medicine Unlocked*, 2024, 47, 101491. doi:[10.1016/j.imu.2024.101491](https://doi.org/10.1016/j.imu.2024.101491). Prior; Track 3 data, 10-fold cross-validation, channel selection (M05, M12). [wiki: doi-10.1016-j.imu.2024.101491](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.imu.2024.101491/article.md)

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
- [`components/M05/imagined-speech-eeg-a-priori-electrode-subset.csv`](../../components/M05/imagined-speech-eeg-a-priori-electrode-subset.csv): M05 topic "imagined-speech-eeg-a-priori-electrode-subset", every candidate paper with its decision (7329 slot-filled, 167 pattern match, usual design in 31, 3 read in full)
- [`components/M06/cnn-recurrent-hybrid-imagined-speech-eeg.csv`](../../components/M06/cnn-recurrent-hybrid-imagined-speech-eeg.csv): M06 topic "cnn-recurrent-hybrid-imagined-speech-eeg", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 33, 8 read in full)
- [`components/M12/bci2020-imagined-speech-benchmark.csv`](../../components/M12/bci2020-imagined-speech-benchmark.csv): M12 topic "bci2020-imagined-speech-benchmark", every candidate paper with its decision (6960 slot-filled, 16 pattern match, usual design in 10, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores (M07) and cross-language pretraining (M03) are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding (M06) and autoencoder guidance (M02) are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [An Accurate and Rapidly Calibrating Speech Neuroprosthesis](../an-accurate-and-rapidly-calibrating-speech-neuroprosthesis/) (2024). Reaches 2.5% online large-vocabulary WER and 248 h of home use in one participant; rapid calibration is a cross-study claim and the 97.5% conversation accuracy matches the Copy Task figure.
- [Feasibility of decoding covert speech in ECoG with a Transformer trained on overt speech](../feasibility-of-decoding-covert-speech-in-ecog-with-a-transformer-trained-on-overt-speech/) (2024). Overt-to-covert ECoG transfer (M03) and an 8-sentence closed set (M04) are standard; overt-trained TER 46.3% is 3.6 points under its shuffled control, and shared on-screen text is uncontrolled.
- [Online speech synthesis using a chronically implanted brain–computer interface in an individual with ALS](../online-speech-synthesis-using-a-chronically-implanted-brain-computer-interface-in-an-individual-with/) (2024). Closed-loop word synthesis (M06) from a chronic ECoG implant in ALS (M13) holds on six keywords at 80% listener accuracy; standard designs, one participant, stability untested.
- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG (M06) is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

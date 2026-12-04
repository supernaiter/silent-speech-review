# Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features

Yasser F. Alharbi, Yousef A. Alotaibi. Life (Basel) 14(11):1501, 2024 (first public November 2024). [doi:10.3390/life14111501](https://doi.org/10.3390/life14111501)

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06): a 3D CNN over sixteen topographic maps per trial, then an LSTM, stacked LSTM or BiLSTM. M06 is standard: Saha et al. used a spatial CNN plus temporal LSTM on imagined-speech EEG in 2019 [[2]](#ref-2), the paper has no CNN-only control, and the authors' own earlier CNN on the same maps scored 76% word-pair and 59.7% three-class against 77.8% and 59.5% here (Table 9). On five classes, the one task matching earlier Track 3 work, 44.7% is below 48.10% [[3]](#ref-3) and 59.47% [[4]](#ref-4) under per-subject cross-validation and far below the 82.6% competition test score [[5]](#ref-5), so the claimed significant improvement over leading methods does not hold. Evaluation (M12) is behind the three earlier Track 3 studies: one unrepeated 80/20 split per subject, no validation data, chance level or spread. The 15 frontal electrodes (M05) are a standard a-priori choice, untested against the full montage (Sec. 2.2, 5).

## Against the field, component by component

### M06 Decoder: 3D CNN on topographic-map sequences plus a recurrent layer

**Usual approach:** Prior imagined-speech EEG decoders mostly feed hand-crafted features to a shallow classifier (25 of 51 prior studies, pattern match, upper bound, Appendix); a CNN followed by a recurrent layer appears in 3 prior studies, all Saha et al. 2019 on KARA ONE [[2]](#ref-2) [[6]](#ref-6) [[7]](#ref-7). The departure is a 3D CNN over a sequence of topographic images: 0 of 51 prior studies use topographic maps as decoder input (Appendix), though the authors' own TSP 2024 CNN on stacked maps (its ref. 16) does.

**State of the art:** On the same five words, the best score on the released Track 3 test trials is 82.6% (2022, chance 20%) [[5]](#ref-5), 37.9 points above the target's 44.7% (inference); the [later] CNN-SNN's 80.13% uses the validation subset as test [[8]](#ref-8).

Saha et al. assigned spatial structure to a CNN and temporal features to an LSTM (Sec. 2.3) [[2]](#ref-2) and measured the recurrent addition: CNN alone 64.48% against CNN+LSTM 65.89% (Table 2) [[6]](#ref-6). The target has no such ablation; its only CNN-only reference is its own earlier study, +1.8 points word-pair and −0.2 points three-class, on unshared splits (inference). Like for like (Track 3, five classes, subject-dependent), 44.7% trails the 2021 study [[3]](#ref-3) by 3.4 points (7.1% relative) and the 2020 result by 14.8 points (24.8% relative), and the generic EEGNet run in 2020 (58.27%) [[4]](#ref-4) (inference). Verdict: standard; the topographic-sequence input is new in the population but untested by any control.

### M05 Sensors: 15 frontal electrodes of 64

**Usual approach:** A full 62-, 64- or 128-channel montage is named in 24 of 51 prior studies, data-driven channel selection in 8 and an a-priori anatomical subset in 0 (pattern match, upper bound, Appendix).

**State of the art:** Data-driven selection, for example CSP-based channel selection (2020) [[9]](#ref-9), picks channels from the data; the paper fixes them by anatomy.

The authors concede that fifteen frontal electrodes "could reduce spatial information capture" (Sec. 5); with no 64-channel run, the montage's share of the gap to earlier Track 3 results is unknown. Verdict: standard.

### M12 Evaluation: split, chance and the benchmark claim

**Usual approach:** All 3 earlier Track 3 studies rotate per-subject 5-fold cross-validation [[4]](#ref-4) [[3]](#ref-3) or score the released test trials [[5]](#ref-5) (Appendix). The paper chose one 80/20 split "over k-fold cross-validation because the dataset size was small" (Sec. 2.2).

**State of the art:** 82.6% on the released test trials (2022) [[5]](#ref-5), cited by the paper (ref. 14) but absent from Table 9.

Verdict: behind (best comparable work): all three earlier studies meet a rotated or held-out test condition the target lacks. Trial leakage is unlikely (one map sequence per trial; fixed division by 255 before the split, Sec. 2.2); test-set selection is the risk, with no validation data, epochs or stopping rule (Sec. 2.2, 3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagination, 5 words | Cued imagery | – | standard |
| M02 Training-only supervision | Class labels | Class-label supervision | – | standard |
| M03 Training and adaptation | Adam, lr 0.0001, batch 32 | Per-subject supervised training | – | not reported |
| M04 Use-time action | Cued imagined words | Cued imagined speech | – | standard |
| M05 Sensors | 15 frontal of 64 electrodes | Full montage named, of 51 prior (pattern match 24) | – | standard |
| M06 Processing and decoding | 3D CNN on topographic-map sequence + LSTM/BiLSTM | Shallow classifier, of 51 prior (pattern match 25) | 82.6%, 5 classes, test trials (2022) [[5]](#ref-5) | standard |
| M07 Lexicon and LM | Closed 5-word set, no language model | No lexicon | – | standard |
| M08 Output | Softmax class probabilities | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue labels of Track 3 | Cue as reference | – | standard |
| M12 Evaluation | One 80/20 split; no validation, chance or spread | k-fold or test trials, of 3 prior Track 3 (pattern match 3) | 82.6%, test trials (2022) [[5]](#ref-5) | behind |
| M13 Device and cost | Offline; GPU training 2.0 to 7.7 h | Offline | – | standard |

## Where the claims outrun the evidence

- "A significant improvement in performance ... in comparison to other leading methods" (Sec. 4) has no statistical test, and Table 9 itself lists Lee et al. at 48.10% five-class on the same data [[3]](#ref-3). The authors concede that protocols differ (Sec. 4).
- The abstract's 77.8% "average accuracy" is the best of 30 pair-by-model means (Table 2, Hello–Stop; Tables 3 to 5); the BiLSTM's mean over all ten pairs is 75.1% (inference).
- Every per-subject cell in Tables 6 and 7, and 445 of 450 in Tables 2–5, is a multiple of 1/700, 1/420 or 1/280, ten times the Table 1 test size: each appears to average ten undescribed evaluations (inference).
- No chance level is given (Sec. 3). With 28 test trials per subject and pair (Table 1), 67.9% is the one-sided binomial 5% bound; 19 of 150 BiLSTM subject-pair cells fall below it (inference).
- BiLSTM does not lead on every pair as Sec. 3.1 claims: LSTM is higher on Thank You–Hello and Help Me–Hello (Tables 4 and 5).

## What the field needs next

- M06: CNN-only and recurrent-only models on the same sequences and folds.
- M12: Track 3 results on the released test trials, or per-subject k-fold with nested validation, with spread and chance.
- M05: the same decoder on all 64 channels and on a matched non-frontal subset.

## Questions for the authors

- Do per-subject values average ten runs, epochs or splits, and how was the stopping point chosen without validation data?
- Was the 80/20 split stratified by class, and were the competition's released test trials used anywhere?
- Which word pair produced the 76% of your TSP 2024 study?

## Appendix: literature search

- M06, cnn-recurrent-hybrid-imagined-speech-eeg. Inclusion rule: decoders that classify imagined, covert or inner speech from scalp EEG into a closed set, first public before 2024-05; design compared is CNN plus recurrent layer versus CNN-only, recurrent-only or shallow classifier, and topographic-map sequence input; reviews, synthetic data, fMRI-only 3D CNNs, related-work mentions and visualization-only maps excluded. Ledger counts: slot-filled 7,345; pattern match 167 unique studies, of which 51 prior (reviews excluded; 19 dated 2024 not counted). Usual design: hand-crafted features with a shallow classifier, 25 of 51 (pattern match, upper bound); CNN 11, recurrent 7. CNN plus recurrent decoder: 3 prior (1 by pattern [[7]](#ref-7), 2 known items [[2]](#ref-2) [[6]](#ref-6)); topographic-map input 0; 3D CNN on EEG 0. Read in full: [[2]](#ref-2), [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5). Known-item recall 0.33.
- M05, imagined-speech-eeg-a-priori-electrode-subset. Inclusion rule: same population; design compared is full montage, data-driven channel selection or a-priori anatomical subset; plotting-only subsets excluded. Ledger counts: slot-filled 7,329; pattern match 167 unique, 51 prior. Full 62/64/128-channel montage named 24 of 51; data-driven selection 8; a-priori region subset 0 (pattern match, upper bound). Read: [[9]](#ref-9).
- M12, bci2020-imagined-speech-benchmark (published table, appended). Inclusion rule: studies reporting Track 3 results, classified by the test data scored. Ledger counts: slot-filled 6,960; pattern match 16 unique. Prior to the target: 3 studies, all read [[4]](#ref-4) [[3]](#ref-3) [[5]](#ref-5); per-subject 5-fold rotation 2, released test trials 1; single unrepeated split 0. Known-item recall 0.33.

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-imagined-speech-from-eeg-data-a-hybrid-deep-learning-approach.bib](decoding-imagined-speech-from-eeg-data-a-hybrid-deep-learning-approach.bib).

1. <a id="ref-1"></a>Alharbi, Y. F., Alotaibi, Y. A. “Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features.” *Life (Basel)*, 2024, 14(11), 1501. doi:[10.3390/life14111501](https://doi.org/10.3390/life14111501). Target. [wiki: pmc-11595501-eegdl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-eegdl/article.md) [wiki: doi-10.3390-life14111501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-life14111501/article.md) [wiki: pmc-11595501-hybdl-imgspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-hybdl-imgspeech/article.md) [wiki: pmc-11595501-hybriddl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-hybriddl/article.md)
2. <a id="ref-2"></a>Saha, P., Fels, S., Abdul-Mageed, M. “Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts.” *ICASSP 2019 - 2019 IEEE International Conference on Acoustics, Speech and Signal Processing*, 2019, 2762-2766. doi:[10.1109/ICASSP.2019.8682330](https://doi.org/10.1109/ICASSP.2019.8682330). arXiv:[1904.04358](https://arxiv.org/abs/1904.04358). Prior; deciding prior for M06 (CNN for spatial and LSTM for temporal features on imagined-speech EEG). [wiki: arxiv-1904.04358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04358/article.md)
3. <a id="ref-3"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Prior; cited by the target (ref. 42); Track 3 five-class result under per-subject 5-fold cross-validation (M06, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
4. <a id="ref-4"></a>Lee, B., Lee, D., Kwon, B., Jeong, J., Lee, S. “Speech Imagery Classification using Length-Wise Training based on Deep Learning.” *arXiv preprint*, 2020. arXiv:[2012.03632](https://arxiv.org/abs/2012.03632). Prior; Track 3 five-class result under per-subject 5-fold cross-validation (M06, M12). [wiki: arxiv-2012.03632](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.03632/article.md)
5. <a id="ref-5"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Prior; cited by the target (ref. 14); best Track 3 result on the released test trials (M06, M12). [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md) [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md)
6. <a id="ref-6"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; deciding prior for M06 (CNN-only versus CNN+LSTM ablation). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md)
7. <a id="ref-7"></a>Saha, P., Fels, S. “Hierarchical Deep Feature Learning For Decoding Imagined Speech From EEG.” *arXiv preprint*, 2019. arXiv:[1904.04352](https://arxiv.org/abs/1904.04352). Prior; CNN and LSTM networks on imagined-speech EEG (M06 tally). [wiki: arxiv-1904.04352](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.04352/article.md)
8. <a id="ref-8"></a>Shalhoub, F., Al Mawla, M., Chaccour, K., López-Espejo, I., Fares, H. “EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture.” *arXiv preprint*, 2026. arXiv:[2607.03844](https://arxiv.org/abs/2607.03844). Later; Track 3 result on the public validation subset (M06). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-based-imagined-speech-decoding-using-a-hybrid-cnn-snn-architecture) [wiki: arxiv-2607-03844-cnnsnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-03844-cnnsnn/article.md) [wiki: arxiv-2607.03844](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.03844/article.md) [wiki: arxiv-2607.03844-cnnsnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.03844-cnnsnn/article.md)
9. <a id="ref-9"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG.” *arXiv preprint*, 2020. arXiv:[2003.09374](https://arxiv.org/abs/2003.09374). Prior; CSP-based channel selection (M05). [wiki: arxiv-2003.09374](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.09374/article.md)

# Decoding imagined speech: role of electrode localization and subject-specific classification

K. Vaishnavi, G. Sudha Sadasivam. *Scientific Reports* 16:35960, 2026 (first public 10 August 2026). [doi:10.1038/s41598-026-66298-3](https://doi.org/10.1038/s41598-026-66298-3)

## Verdict

The headline 92.02% over eight imagined words [[1]](#ref-1) has no comparable result before or since: the recordings are new, and its test samples can share a recording with training data; the closest earlier design, four commands each imagined in one 60 s recording with whole recordings held out, reached 92.50% [[2]](#ref-2), and six imagined classes on held-out trials reached 73.09% [[3]](#ref-3) <!--calc-->. Evaluation (M12) is behind and undoes the conclusions: each word was imagined in continuous 60 s blocks, the public data hold single time samples with no trial index [[4]](#ref-4), and the split names no unit, so test samples can sit beside training samples of the same block <!--calc-->; 3 of 5 cited earlier decoders with available methods hold whole units out (Appendix). The electrode ranking (M05) is standard, as data-driven channel selection precedes it [[5]](#ref-5), and its gain is measured on the data that ranked it. The decoder (M06) is standard, and its lead over the LSTM and Bi-LSTM baselines comes with different window sizes.

## Against the field, component by component

### M12 Evaluation: what is held out

**Usual approach:** 3 of the 5 cited earlier imagined-speech EEG decoders with available methods keep whole units out: a block [[6]](#ref-6), 80 test recordings against 320 for training [[2]](#ref-2), or trials in 10-fold cross-validation [[5]](#ref-5); one splits overlapping windows [[7]](#ref-7), one names no unit [[8]](#ref-8) (Appendix). The paper's 70/15/15 split and five folds (Tables 2 and 3) name no unit.

**State of the art:** Park and Lee (2023), with training and test trials separated before processing, reach 73.09% on six imagined classes (chance 16.67%) [[3]](#ref-3).

Each trial is a 60 s recording between 5 s rests (Fig. 2a); the number per word is not given. The extra-trees classifier "treats each feature vector as an independent instance", LIME explains "the 1500th instance", and the authors' Subject 9 file ([concurrent] with the paper) has one row of 19 channel values and a word label per sample, each word in one contiguous run [[4]](#ref-4). Any split over such rows, or over 20-sample windows overlapping by 19 samples, leaves each test point's neighbours in training <!--calc-->. Nguyen et al. showed the effect: accuracy "dropped to the chance level" when words were recorded in random order, and a blocked vowel protocol gave 99.3%, "erroneously optimistic" [[9]](#ref-9). Verdict: behind the best comparable work; three cited earlier decoders hold whole units out, and the best one read, Park and Lee, holds trials out.

### M05 Sensors: eight of nineteen channels by Gini importance

**Usual approach:** 4 of the 5 cited earlier decoders fix the electrodes before decoding: the device montage (16 channels [[6]](#ref-6), 64 [[7]](#ref-7)) or an anatomical subset (near Broca's and Wernicke's areas [[2]](#ref-2); 15 frontal electrodes [[8]](#ref-8)); one selects channels from data [[5]](#ref-5) (Appendix). The paper keeps the eight with the highest mean Gini importance.

**State of the art:** Shah et al. (2024): 19 of 64 channels chosen by backward wrapping give 75.2% against 71.2% with all 64 on five imagined words [[5]](#ref-5); neither study states that selection excluded the test folds.

Table 4 scores run from 0.050162 (P4) to 0.056378 (FP1) around a uniform 0.0526, and ranks 8 and 9 differ by 0.0003 <!--calc-->. Its subject 3 and 4 columns are identical in all 19 rows, as are those of subjects 7 and 8, yet Table 5 gives subjects 3 and 4 different accuracies (0.906 and 0.926 with eight channels) <!--calc-->. The ranking pools all subjects and is not said to use training folds only, so the 5.77-point gain of eight channels over nineteen (0.9208 against 0.8631) is scored on the data that chose them <!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Word shown as a visual cue, imagined for 60 s per recording | Cued imagined-speech trials | – | standard |
| M02 Training-only supervision | Word labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-subject training (extra trees; LSTM with attention) | Per-subject training | – | standard |
| M04 Use-time action | Eight imagined words, offline | Imagined words or commands, offline | – | standard |
| M05 Sensors | 8 of 19 channels by mean Gini importance | Electrodes fixed before decoding (4) | [[5]](#ref-5) (2024): 75.2% with 19 of 64 channels vs 71.2%, five imagined words | standard |
| M06 Processing and decoding | LSTM with sliding windows and attention; extra trees on band features | Classical classifiers or CNN/LSTM | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of eight word labels | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Cued word identity | Cue as ground truth | – | standard |
| M12 Evaluation | 70/15/15 and 5-fold over samples and stride-1 windows of 60 s one-word recordings | Whole trials, blocks or recordings held out (3) | [[3]](#ref-3) (2023): 73.09%, six classes, held-out trials | behind |
| M13 Device and cost | 21-channel clinical EEG system, offline | Laboratory EEG, offline | – | not reported |

## Where the claims outrun the evidence

- **Anatomy.** T3 and T6 "capture the neural activity from Broca's and Wernicke's areas" (Localization of electrodes), but the paper lists T6 among right-hemisphere electrodes and runs no source analysis; FZ, CZ and PZ, called references, are ranked 13th to 15th in Table 4.
- **Device.** The "effective low cost AAC device" rests on that ranking; the verbal-speech channels (Table 1) have no accuracies.
- **Decoder.** LSTM-SWA (92.02%) beats LSTM-SW (71.04%) and Bi-LSTM (65.66%) with windows of 20, 10 and 50 samples and other layer counts (Fig. 8), so attention is not isolated.
- **Gamma band.** It rests on statistics and PCA loadings of subject 9 alone (Fig. 5).
- The authors recommend subject-specific models and federated learning for a general classifier (§ Conclusions); no cross-subject test is run.

## What the field needs next

- **M12:** several separated recordings per word in interleaved order, with whole recordings held out, and a control that scores recordings with shuffled word labels.
- **M05:** ranking inside the training folds only, against random eight-channel subsets.
- **M06:** attention ablated at an equal window size.

## Questions for the authors

- How many 60 s recordings per word did each participant give, and in what order?
- Are the 70/15/15 split and the five folds drawn over samples, windows or recordings?
- Was the Gini ranking computed on training data only, and which classifier produced Table 5?
- Why are the subject 3 and 4, and subject 7 and 8, columns of Table 4 identical?
- What is the accuracy when whole recordings are held out?

## Appendix: literature search

- **M12 imagined-speech-eeg-recording-and-test-unit.** Inclusion rule: scalp-EEG decoders of imagined, covert or inner speech items that the target cites (refs. 9-12, 15, 16, 18, 20-22, 24-27, 32-34, 36), all first public before 2026-02-10 (prior; target first public 2026-08-10); versions merged by title; simulations on synthetic EEG (ref. 15), intracranial recordings (ref. 22), connectivity analyses without a decoder (ref. 13), reviews and non-speech work excluded; cited decoders absent from the collection counted as unclassified. Design compared: the unit that separates test from training data. Collection counts: 6,960 unique studies with the slot filled; title keyword matches 8 unique keys (17 records), merging into 5 included studies and 2 excluded works (a simulation and an intracranial study). Design counts (confirmed, 5 prior studies with available text): whole trials, blocks or recordings held out 3 ([[6]](#ref-6), [[2]](#ref-2), [[5]](#ref-5)); windows of one trial on both sides 1 [[7]](#ref-7); unit not stated 1 [[8]](#ref-8); 11 cited decoders unclassified. Usual design: whole units held out, 3 of 5. Deciding priors outside the population, read: [[9]](#ref-9), [[3]](#ref-3) (state of the art). Same-group earlier work: none in the collection or the target's reference list. Known-item recall 1.0 (5 of 5 cited decoders in the collection).
- **M05 imagined-speech-eeg-electrode-subset-selection.** Inclusion rule: the same population; design compared: the electrode set fed to the decoder (full device montage, a-priori anatomical subset, data-driven selection) and whether data-driven selection is kept off the scored data. Collection counts: 7,329 unique studies with the slot filled; the same 17 records. Design counts (confirmed, 5 prior studies): full device montage 2; a-priori subset 2; data-driven selection 1 ([[5]](#ref-5), separation from the scored data not stated); 11 unclassified. Usual design: electrodes fixed before decoding, 4 of 5. Read: all five, [[5]](#ref-5) also as state of the art. Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-imagined-speech-role-of-electrode-localization-and-subject-specific-classification.bib](decoding-imagined-speech-role-of-electrode-localization-and-subject-specific-classification.bib).

1. <a id="ref-1"></a>Vaishnavi, K., Sadasivam, G. S. “Decoding imagined speech: role of electrode localization and subject-specific classification.” *Scientific Reports*, 2026, 16, 35960. doi:[10.1038/s41598-026-66298-3](https://doi.org/10.1038/s41598-026-66298-3). Target; accelerated article preview published 2026-08-10 (received 2026-03-07, accepted 2026-08-06); Version of Record 16:35960 with the same numbers. [wiki: scirep-66298-elecloc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/scirep-66298-elecloc/article.md) [wiki: srep-66298-electrode-is](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/srep-66298-electrode-is/article.md)
2. <a id="ref-2"></a>Abdulghani, M. M., Walters, W. L., Abed, K. H. “Imagined Speech Classification Using EEG and Deep Learning.” *Bioengineering*, 2023, 10(6), 649. doi:[10.3390/bioengineering10060649](https://doi.org/10.3390/bioengineering10060649). Prior; four imagined commands, one 60 s recording per example, whole recordings held out; cited by the target (ref. 34). Preprint v1 posted 2023-04-19. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-classification-using-eeg-and-deep-learning) [wiki: bioeng-10-00649-imagined-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bioeng-10-00649-imagined-eeg/article.md) [wiki: doi-10.3390-bioengineering10060649](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-bioengineering10060649/article.md) [wiki: pmc-10295790-eegwst](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10295790-eegwst/article.md) [wiki: pmc-10295790-imagedl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10295790-imagedl/article.md)
3. <a id="ref-3"></a>Park, H., Lee, B. “Multiclass classification of imagined speech EEG using noise-assisted multivariate empirical mode decomposition and multireceptive field convolutional neural network.” *Frontiers in Human Neuroscience*, 2023, 17, 1186594. doi:[10.3389/fnhum.2023.1186594](https://doi.org/10.3389/fnhum.2023.1186594). Prior; six imagined classes with training and test trials separated before processing; not cited by the target. [wiki: doi-10.3389-fnhum.2023.1186594](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2023.1186594/article.md) [wiki: pmc-10461632-namemd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10461632-namemd/article.md) [wiki: pmc-10461632-noiseassist](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10461632-noiseassist/article.md)
4. <a id="ref-4"></a>Vaishnavi, K., Sadasivam, G. S. “Imagined speech.” *Zenodo dataset*, 2026. doi:[10.5281/zenodo.21619002](https://doi.org/10.5281/zenodo.21619002). The target's public data: per-sample rows of 19 channel values and a word label for each of ten subjects. [concurrent]
5. <a id="ref-5"></a>Shah, U., Alzubaidi, M., Mohsen, F., Alam, T., Househ, M. “Ensemble-based feature engineering mechanism to decode imagined speech from brain signals.” *Informatics in Medicine Unlocked*, 2024, 47, 101491. doi:[10.1016/j.imu.2024.101491](https://doi.org/10.1016/j.imu.2024.101491). Prior; data-driven channel selection on five imagined words; cited by the target (ref. 12). [wiki: doi-10.1016-j.imu.2024.101491](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.imu.2024.101491/article.md)
6. <a id="ref-6"></a>LaRocco, J., Tahmina, Q., Lecian, S., Moore, J., Helbig, C., Gupta, S. “Evaluation of an English language phoneme-based imagined speech brain computer interface with low-cost electroencephalography.” *Frontiers in Neuroinformatics*, 2023, 17, 1306277. doi:[10.3389/fninf.2023.1306277](https://doi.org/10.3389/fninf.2023.1306277). Prior; 16-channel low-cost headset, phonemes in random order, a block held out; cited by the target (ref. 9). [wiki: doi-10.3389-fninf.2023.1306277](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fninf.2023.1306277/article.md) [wiki: pmc-10773705-phoneme44](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10773705-phoneme44/article.md)
7. <a id="ref-7"></a>Ko, B., Kim, J., Lee, S. “Imagined Speech State Classification for Robust Brain-Computer Interface.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2412.12215](https://doi.org/10.48550/arXiv.2412.12215). arXiv:[2412.12215](https://arxiv.org/abs/2412.12215). Prior; 64-channel cap, overlapping windows split after segmentation; cited by the target (ref. 27, conference version 2025). [wiki: arxiv-2412.12215](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.12215/article.md)
8. <a id="ref-8"></a>Alharbi, Y. F., Alotaibi, Y. A. “Decoding Imagined Speech from EEG Data: A Hybrid Deep Learning Approach to Capturing Spatial and Temporal Features.” *Life*, 2024, 14(11), 1501. doi:[10.3390/life14111501](https://doi.org/10.3390/life14111501). Prior; 15 frontal electrodes; cited by the target (ref. 26). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-data-a-hybrid-deep-learning-approach) [wiki: pmc-11595501-hybriddl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-hybriddl/article.md) [wiki: pmc-11595501-eegdl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-eegdl/article.md) [wiki: pmc-11595501-hybdl-imgspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11595501-hybdl-imgspeech/article.md) [wiki: doi-10.3390-life14111501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-life14111501/article.md)
9. <a id="ref-9"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; reproduces the blocked-recording effect; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)

# Imagined Speech Classification Using Six Phonetically Distributed Words

Yash V. Varshney and Azizuddin Khan. Frontiers in Signal Processing 2:760643, 2022. [doi:10.3389/frsip.2022.760643](https://doi.org/10.3389/frsip.2022.760643)

## Verdict

The headline, 28.61% six-word accuracy on new recordings (SVM, 64 channels, per-subject 5-fold cross-validation, chance 16.67%) [[1]](#ref-1), had no earlier result on the same data, while the closest prior six-word figure under the same protocol, on the UNL-CONICET words, was already 45.00% [[2]](#ref-2), still the best today. The one changed component, a word set spread over consonant place and manner and vowel position, is standard: 9 of 21 earlier imagined-word decoders already used sets built for a phonological or length contrast [[3]](#ref-3), [[4]](#ref-4), against 12 of 21 with command or use-defined sets (Appendix). The main conclusion, that phonetically distributed words carry more distinctive information than direction words, is not supported: it rests on 25.02% versus 18.14% across two recordings that differ in participants, language, laboratory, montage, paradigm and trial screening, with no spread or test (§ Comparison With Another Dataset). The same UNL-CONICET words gave 45.00% with a stronger decoder [[2]](#ref-2), so the 18.14% measures the shared feature set more than the words.

## Against the field, component by component

### M07 Vocabulary: how the word set was built

**Usual approach:** 12 of 21 earlier scalp-EEG imagined-word decoders used a set fixed by the task or use, such as directions or commands (Appendix) [[5]](#ref-5). The paper takes six monosyllables from CID W-22 List 1 and spreads consonant place and manner and vowel height and advancement across them (§ Selection of Words; Tables 1-2).

**State of the art:** The only like-for-like comparison of word sets is [later] (2026): under one nested cross-validation, within-category word pairs reach at best 55.7% balanced accuracy on the KaraOne words and 60.3% on Nguyen et al.'s short words, but 50.1% on the UNL-CONICET words, where guessing gives 50%<!--calc--> [[6]](#ref-6).

The Introduction states that "no study is performed for the imagined words with different phonological structures". Cited work says otherwise: KaraOne's words pat, pot, knew and gnaw sit with seven phonemic prompts [[7]](#ref-7) that Saha et al. classified through phonological categories [[3]](#ref-3); Nguyen et al. chose short and long words to probe "the length and the different sounds" [[4]](#ref-4); Chengaiyan et al. built consonant-vowel-consonant words around their vowels [[8]](#ref-8). New is the direction, maximal spread across one-syllable words, which has merit: cross-category gains track duration differences [[6]](#ref-6), and equal syllable count removes that cue. Verdict: standard. The paper records one set per participant, and its phonetic reading of the errors rests on subject 2 alone, pairwise 68.63% (give and him) to 82.0% (there and could) (Tables 5-6).

### M12 Evaluation: the cross-dataset comparison

**Usual approach:** Per-subject k-fold cross-validation over trials, as here (§ Results), produced the earlier six-word results, including 45.00% on the UNL-CONICET words [[2]](#ref-2).

**State of the art:** Word sets are compared under one protocol with several decoders in the [later] nested benchmark (2026) [[6]](#ref-6); the paper uses one shallow decoder.

The 6.88-point gap between 25.02% on six of its own electrodes and 18.14% on the UNL-CONICET words<!--calc--> confounds the word set with participants (non-native English speakers in India versus Spanish words, § Subjects), trials kept on self-report (§ EEG Recording), and an overt utterance of the same word one second before every imagined window, with no EMG check (§ Experiment Paradigm). The six-electrode condition keeps the 64-channel common average reference unless it was redone, which is not stated (§ Pre-processing). The authors' explanation, multisyllabic words with shared phonemes (§ Discussion and Conclusion), stays confounded with these. The baseline is also weak: its 18.14% matches Cooney et al.'s reproduction of the original wavelet SVM, 18.26% [[5]](#ref-5), while a metric-learning decoder reached 45.00% on the same words [[2]](#ref-2), a decoder gap about four times the claimed word-set gap<!--calc-->. Verdict: standard protocol; the comparison does not support the conclusion.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued imagery after an overt utterance | Cued imagery trials | – | standard |
| M02 Training-only supervision | Word labels | Class labels | – | standard |
| M03 Training and adaptation | Per-subject SVM and random forest | Per-subject models | – | standard |
| M04 Use-time action | Six imagined English monosyllables | Closed word set | – | standard |
| M05 Sensors | 64-channel EEG; six-electrode subset | Multichannel wet EEG | – | standard |
| M06 Processing and decoding | Wavelet features, PCA, RBF SVM | Shallow classifier, hand-crafted features | – | standard |
| M07 Lexicon and LM | Six CID W-22 monosyllables spread over place, manner and vowel | Task-, command- or use-defined set (12) | [later] one nested protocol, word pairs: 55.7% KaraOne vs 50.1% UNL-CONICET [[6]](#ref-6) | standard |
| M08 Output | Word class | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cue identity; self-report screening | Cue identity | – | standard |
| M12 Evaluation | Per-subject 5-fold CV; cross-dataset comparison | Per-subject k-fold CV | Same UNL-CONICET words, per-subject 5-fold CV: 45.00% [[2]](#ref-2) | standard |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- The Introduction says the study "shows that phonetic differences in the imagined words vary the brain activities effectively", yet the six-word ANOVAs on left and right temporal ERPs were not significant (p = 0.231 and p = 0.389), and the pairwise t-tests report no correction (§ EEG Analysis).
- The native-language effect (above 28.6% versus below 27.3%) rests on subgroups of 15 participants with no test (§ Results).
- Epochs run "from 0 to +1 s centered on the stimulus onset" without naming the event (§ Pre-processing); at word display the classes differ in written form. The authors concede that imagery onset and offset are hard to obtain (§ Discussion and Conclusion).
- PCA keeping 95% of the variance is applied before training, and fitting inside each fold is not stated (§ Feature Extraction).

## What the field needs next

- M07: record phonetically distributed and direction words in one session from the same participants.
- M12: score this dataset and UNL-CONICET under one nested protocol with several decoders [[6]](#ref-6).
- M04: add EMG and a block without the overt utterance.
- M11: deposit the data, called openly accessible in the Abstract but only promised in the Data Availability Statement.

## Questions for the authors

- Which event defines the onset of the imagined epochs?
- Was PCA fit on training folds only?
- Was the six-electrode condition re-referenced among the six electrodes?

## Appendix: literature search

M07, topic neural word decoder vocabulary selection (topic table extended, earlier keys kept). Inclusion rule for this review: scalp-EEG decoders that classify imagined, covert or inner speech into a closed set of two or more whole words (classes may be the vowels carried by whole words), first public before 2021-09 (prior; target first public 2022-03; [concurrent] 2021-09 to 2022-09), from the collection by title and keyword search plus every word decoder the target cites; versions merged by real title. Vowel-, syllable- or phoneme-only class sets, speech detection, intracranial, MEG, fMRI and fNIRS-only studies, reviews and dataset descriptions without a decoder are excluded. Topic table counts for its own population: slot-filled 119 unique, keyword matches 127 unique (main text). This review: 169 candidates decided, 29 prior decoders included, 21 with source text labelled per study: task-, command- or use-defined set 12 of 21; set built for a phonological or length contrast 9 of 21; 8 cited decoders without source text unclassified. Usual design: task-, command- or use-defined set, 12 of 21 (confirmed). Read at the matching passages: [[4]](#ref-4), [[3]](#ref-3), [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5), [[2]](#ref-2), [[6]](#ref-6). Known-item recall: 0.8 for the search (4 of 5 cited word decoders with source text; Nguyen et al. added from the reference list), 1.0 after the reference list.

M12, cross-dataset comparison: no topic table; the protocol is taken from the paper (Results; Comparison With Another Dataset) and the six-word results on the UNL-CONICET words from [[5]](#ref-5) and [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [imagined-speech-classification-using-six-phonetically-distributed-words.bib](imagined-speech-classification-using-six-phonetically-distributed-words.bib).

1. <a id="ref-1"></a>Varshney, Y. V., Khan, A. “Imagined Speech Classification Using Six Phonetically Distributed Words.” *Frontiers in Signal Processing*, 2022, 2, 760643. doi:[10.3389/frsip.2022.760643](https://doi.org/10.3389/frsip.2022.760643). Target. Published 25 March 2022 (received 23 August 2021). [wiki: doi-10.3389-frsip.2022.760643](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-frsip.2022.760643/article.md)
2. <a id="ref-2"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Prior; best six-word result on the UNL-CONICET recordings. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)
3. <a id="ref-3"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Interspeech 2019*, 2019, 141-145. doi:[10.21437/Interspeech.2019-3041](https://doi.org/10.21437/Interspeech.2019-3041). arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; KaraOne tokens through phonological categories. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
4. <a id="ref-4"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; short and long words chosen for length and sound. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
5. <a id="ref-5"></a>Cooney, C., Korik, A., Folli, R., Coyle, D. “Evaluation of Hyperparameter Optimization in Machine and Deep Learning Methods for Decoding Imagined Speech EEG.” *Sensors*, 2020, 20(16), 4629. doi:[10.3390/s20164629](https://doi.org/10.3390/s20164629). Prior; reproduces the original wavelet SVM result on the UNL-CONICET words. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-hyperparameter-optimization-in-machine-and-deep-learning-methods-for-decoding-imagined) [wiki: doi-10.3390-s20164629](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s20164629/article.md) [wiki: pmc-7472624-hpopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hpopt/article.md) [wiki: pmc-7472624-hyperopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7472624-hyperopt/article.md)
6. <a id="ref-6"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; common nested protocol across public datasets. [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
7. <a id="ref-7"></a>Panachakel, J. T., Ramakrishnan, A. G., Ananthapadmanabha, T. V. “A Novel Deep Learning Architecture for Decoding Imagined Speech from EEG.” *arXiv preprint*, 2020. arXiv:[2003.09374](https://arxiv.org/abs/2003.09374). Prior; describes the KaraOne prompts; classifies ASU short and long words. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-novel-deep-learning-architecture-for-decoding-imagined-speech-from-eeg) [wiki: arxiv-2003.09374](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.09374/article.md)
8. <a id="ref-8"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant-vowel-consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14, 1-19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). Prior; CVC word set built around vowels. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/identification-of-vowels-in-consonant-vowel-consonant-words-from-speech-imagery-based-eeg-signals) [wiki: doi-10.1007-s11571-019-09558-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s11571-019-09558-5/article.md) [wiki: pmc-6974026-vowelcvc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6974026-vowelcvc/article.md)

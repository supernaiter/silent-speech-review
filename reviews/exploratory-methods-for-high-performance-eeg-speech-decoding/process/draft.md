# Exploratory methods for high-performance EEG speech decoding

Lindy Comstock, Claudia Lainscsek, Vinícius R. Carvalho, Eduardo M. A. M. Mendes, Aria Fallah, Terrence J. Sejnowski. bioRxiv preprint, 2021. [doi:10.1101/2021.11.16.468876](https://doi.org/10.1101/2021.11.16.468876)

## Verdict

No earlier study shares the paper's measure: its 70-100% per-consonant accuracy on four heard consonants is the best of three conditions with the channel chosen per participant [[1]](#ref-1), the closest earlier single-trial decoder of four heard speech sounds reached a mean AUC of 0.729 on held-out trials [[2]](#ref-2), and a later leakage-audited test in unseen listeners sits at 21.474% for five heard vowels against 20% chance [[3]](#ref-3). Recording under TMS (M05) is ahead by design, absent from all 14 earlier heard-speech decoders (Appendix), but its benefit is not shown, and the group's own later analysis of the paradigm finds weak to moderate evidence [[4]](#ref-4). The delay differential analysis features (M06) are new to heard speech but standard, lacking a same-trial comparison. Evaluation (M12) is behind and undoes the headline: the first analysis is scored on its own selection data, and the later figures report the best of 61 channels and of three conditions without a chance test. The claimed lead over imagined-speech EEG (20%-54%) and intracranial decoding (47%) compares a four-way listening task with 11-token and 50-word production tasks, so it does not stand.

## Against the field, component by component

### M05 Measurement: TMS during the decoded recording

**Usual approach:** all 14 earlier closed-set decoders of heard speech from scalp EEG or MEG record during plain listening (Appendix) [[5]](#ref-5), [[2]](#ref-2); the paper fires two pulses over the lip or tongue motor area before each consonant, with unstimulated catch trials.

**State of the art:** the only later test is the group's 2024 reanalysis of this paradigm, with weak to moderate Bayesian evidence for the site effect [[4]](#ref-4) [later]; no other decoder in the population stimulates (Appendix).

M05 is ahead by design (0 of 14, Appendix). The authors themselves "cannot state with certainty whether the hypotheses regarding TMS target/phoneme pairs are upheld" (Section V), and the sham condition "also performs well in select participants"; the conclusion's "good evidence" for more uniform responses rests on Fig. 6 without a test.

### M06 Decoding: delay differential analysis features

**Usual approach:** the 14 earlier studies use linear signal features, waveform or phase templates in 7 and ERP or spectral features with a trained classifier in 7, and nonlinear dynamical features in none (Appendix); the paper classifies per-channel coefficients and fit error of a three-term delay model, one-against-all.

**State of the art:** no study in the population, through 2026, compares these features with ERP or spectral features on the same heard-speech trials (Appendix); the 2024 follow-up keeps DDA without that control [[4]](#ref-4) [later].

Sparsity, noise insensitivity and speed (Section IV) are argued, not measured: no feature baseline on the same splits, no runtime, and selection (M12) is confounded with the features (Section V). M06 is standard.

### M12 Evaluation: selection and test data

**Usual approach:** the three earlier heard-speech decoders read for this point select inside the training data and score held-out data: tuning within the training set and testing on the next 50 trials per stimulus [[2]](#ref-2), nested cross-validation excluding the test participant [[5]](#ref-5), prediction on unseen test data [[6]](#ref-6).

**State of the art:** a 2026 leakage-audited leave-one-subject-out benchmark finds 21.474% balanced accuracy on five heard vowels, chance 20% [[3]](#ref-3) [later].

The first analysis "identified the optimal model using cross-validation and tested this model on all available data" (Section V), so the 100% cells of Fig. 3 are in-sample. The leave-out analyses select on 5 trials of one channel plus 5 of a neighbour, then report the best of 61 channels per participant and, in the headline, the best of three conditions per phoneme, with about 20 trials per cell, untested against chance. Three earlier comparable studies meet the held-out condition the paper misses, the closest in task [[2]](#ref-2) with a far lower figure; M12 is behind against the best comparable work, and the "clear advantage" of Section VI falls with it.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Heard CV syllables, button-press identification | Passive or attentive listening | – | standard |
| M02 Training-only supervision | Consonant labels | Stimulus labels | – | standard |
| M03 Training and adaptation | Per-participant models; generalized model picks the channel per participant | Test listener's own trials | – | standard |
| M04 Use-time action | Listening with TMS or catch trials, offline | Listening, offline | – | standard |
| M05 Sensors | Two TMS pulses (lip or tongue area) or none; 61 EEG channels | Listening only, no stimulation (14) | Weak to moderate evidence for the site effect [[4]](#ref-4) [later] | ahead |
| M06 Processing and decoding | DDA coefficients per channel, one-against-all | Linear signal features (templates or ERP/spectral features) (14) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Consonant label | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Presented consonant | Stimulus identity | – | standard |
| M12 Evaluation | In-sample first analysis; best channel and condition reported; no chance test | Selection inside training data, held-out test trials | Five heard vowels, unseen listeners: 21.474%, chance 20% [[3]](#ref-3) [later] | behind |
| M13 Device and cost | Speed claimed, no runtime | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- The 20%-54% band comes from imagined-speech EEG, e.g. 53.36% on 11 imagined tokens [[7]](#ref-7), and the 47% from 50 attempted words decoded intracranially (p. 1); chance is 25% for four consonants and 2% for 50 words<!--calc-->.
- "Perfect separation could be found with just one EEG channel, optimized for each sound and participant" (p. 6) is selection over 4392 classifiers.
- In the generalized model the best channel "depends on the subject" and the test participants are in the selection set (p. 6), as the authors partly note.

## What the field needs next

- M12: rerun on the group's released datasets [[8]](#ref-8) [later] with channel, delay and condition selection nested in training folds and a label-permutation null.
- M06: DDA against ERP and spectral features on identical splits, with runtime.
- M05: sham-coil, site-randomized TMS with a preregistered phoneme-by-site test.

## Questions for the authors

- Which channel produced each matrix in Figs. 4 and 5, and was it chosen on leave-out trials?
- What does a label-permuted run reach under the same selection?
- The 35 ms window begins 50 ms after the last pulse: how were TMS-evoked responses kept out of the consonant features?

## Appendix: literature search

One population serves the three topics. Inclusion rule: closed-set decoders that identify heard speech (phonemes, syllables, vowels, consonants, words, sentences or segments) from scalp EEG or MEG, first public before 2022-05-16; imagined, produced, read or typed speech, intracranial or animal recordings, reconstruction scored by correlation, text generation, attention decoding, neurophysiology without a decoder, datasets and reviews excluded; versions merged; works the target cites screened by the same rule. Prior = before 2021-05-16, [concurrent] 2021-05-16 to 2022-05-16. Candidates: 316 unique studies by keyword matches over the recorded method fields, joined with the heard-speech identification topic table and a title search, 956 candidate entries screened<!--calc-->, every candidate decided; 14 prior unique studies, 2 [concurrent], one with an unresolved date.

- M05 heard-speech-eeg-decoding-with-brain-stimulation. Inclusion rule as above. Slot filled for 7329 unique studies; keyword matches 316 unique. Usual design: no brain stimulation during the decoded recording, 14 of 14 prior (confirmed). A main-text search for TMS within 300 characters of decoding or classification over the whole collection returns 92 entries; none first public before the target is a speech decoder recorded under stimulation. Read in full: [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4).
- M06 heard-speech-unit-eeg-decoder-features. Inclusion rule as above. Slot filled for 7345 unique studies; keyword matches 316 unique. Usual design: linear signal features, 14 of 14 prior (templates 7, ERP or spectral features with a trained classifier 7; confirmed); nonlinear dynamical features 0 of 14.
- M12 heard-speech-unit-eeg-selection-and-test-data. Inclusion rule as above. Slot filled for 6960 unique studies; keyword matches 316 unique. Selection inside the training data with held-out test trials or participants in 3 of 3 prior studies read at the split passage (the other 11 of 14 not labelled for this design). Read: [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3), [[8]](#ref-8).

## References

Numbered by first citation. BibTeX in the same order and keys: [exploratory-methods-for-high-performance-eeg-speech-decoding.bib](exploratory-methods-for-high-performance-eeg-speech-decoding.bib).

1. <a id="ref-1"></a>Comstock, L., Lainscsek, C., Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J. “Exploratory methods for high-performance EEG speech decoding.” *bioRxiv preprint*, 2021. doi:[10.1101/2021.11.16.468876](https://doi.org/10.1101/2021.11.16.468876). Target. [wiki: doi-10.1101-2021.11.16.468876](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.11.16.468876/article.md)
2. <a id="ref-2"></a>Yi, H. G., Xie, Z., Reetzke, R., Dimakis, A. G., Chandrasekaran, B. “Vowel decoding from single-trial speech-evoked electrophysiological responses: A feature-based machine learning approach.” *Brain and Behavior*, 2017, 7(6), e00665. doi:[10.1002/brb3.665](https://doi.org/10.1002/brb3.665). Prior; four heard vowel stimuli, single-trial FFR, held-out trials. [wiki: pmc-5474698-voweldecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5474698-voweldecode/article.md)
3. <a id="ref-3"></a>Li, X., Tao, Z. “Leakage-audited benchmarking reveals limited evidence for cross-subject auditory-evoked EEG vowel perception decoding.” *Journal of Neural Engineering*, 2026, 23(5), 056023. doi:[10.1088/1741-2552/aea4f7](https://doi.org/10.1088/1741-2552/aea4f7). Later; leave-one-subject-out benchmark of heard vowels. [later] [wiki: doi-10.1088-1741-2552-aea4f7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aea4f7/article.md)
4. <a id="ref-4"></a>Comstock, L., Carvalho, V. R., Lainscsek, C., Fallah, A., Sejnowski, T. J. “Transcranial magnetic stimulation facilitates neural speech decoding.” *Brain Sciences*, 2024, 14(9), 895. doi:[10.3390/brainsci14090895](https://doi.org/10.3390/brainsci14090895). Later; same group, same paradigm. [later] [wiki: pmc-11430724-tmsdecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11430724-tmsdecode/article.md) [wiki: pmc-11430724-tmsfacil](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11430724-tmsfacil/article.md) [wiki: doi-10.3390-brainsci14090895](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci14090895/article.md)
5. <a id="ref-5"></a>Brandmeyer, A., Farquhar, J. D. R., McQueen, J. M., Desain, P. W. M. “Decoding speech perception by native and non-native speakers using single-trial electrophysiological data.” *PLoS ONE*, 2013, 8(7), e68261. doi:[10.1371/journal.pone.0068261](https://doi.org/10.1371/journal.pone.0068261). Prior; heard syllables, nested cross-validation. [wiki: pmc-3708957-native](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3708957-native/article.md)
6. <a id="ref-6"></a>Mahmud, M. S., Yeasin, M., Bidelman, G. M. “Data-driven machine learning models for decoding speech categorization from evoked brain responses.” *bioRxiv preprint*, 2020. doi:[10.1101/2020.08.03.234997](https://doi.org/10.1101/2020.08.03.234997). Prior; heard vowel categories, unseen test data. [wiki: doi-10.1101-2020.08.03.234997-megcat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2020.08.03.234997-megcat/article.md) [wiki: pmc-8738965-speechcatdecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8738965-speechcatdecode/article.md) [wiki: pmc-pmc8738965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc8738965/article.md)
7. <a id="ref-7"></a>Saha, P., Abdul-Mageed, M., Fels, S. “SPEAK YOUR MIND! Towards imagined speech recognition with hierarchical deep learning.” *arXiv preprint*, 2019. arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior; imagined speech; the target's EEG comparator. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
8. <a id="ref-8"></a>Moreira, J. P. C., Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Lainscsek, C., et al. “An open-access EEG dataset for speech decoding: Exploring the role of articulation and coarticulation.” *bioRxiv preprint*, 2022. doi:[10.1101/2022.11.15.516461](https://doi.org/10.1101/2022.11.15.516461). Later; the group's open datasets from the paradigm. [later] [wiki: biorxiv-2022.11.15.516461](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2022.11.15.516461/article.md) [wiki: pmc-12174370-eegdataset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12174370-eegdataset/article.md) [wiki: pmc-12174370-opends](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12174370-opends/article.md) [wiki: pmc-pmc12174370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc12174370/article.md)

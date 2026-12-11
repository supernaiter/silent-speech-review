# CIPHER: Conformer-based Inference of Phonemes from High-density EEG Representations

Varshith Madishetty. arXiv preprint, 2026. [arXiv:2604.02362](https://arxiv.org/abs/2604.02362)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive listening with phoneme identification | Listening to stimuli |  | ● Standard (Taken from the dataset.) |
| M02 Teacher signal | None beyond class labels | No training-only signal |  | ● Standard (No audio or text targets.) |
| M03 Train / calibrate | Pooled training across participants; four jointly trained heads | Per-participant or pooled training |  | ● Standard (Joint heads not compared with single-task.) |
| M04 Use-time act | Heard CV, VC and CVC items with or without motor-cortex stimulation | Heard isolated units |  | ● Standard (Repetition trials unused.) |
| M05 Sensing | 64-channel BioSemi EEG, 2048 Hz | Laboratory scalp EEG or MEG |  | ● Standard (Public dataset.) |
| M06 Decoding | ERP path and DDA path, each through a Conformer encoder | Evoked-response features with linear classifiers, 4 of 8 | 4 of 8,995 | ● Standard (EEG Conformer and DDA both earlier; no gain over EEGNet.) |
| M07 Runtime aids | None | None |  | – Not applicable (No lexicon or language model.) |
| M08 Output | Phoneme and articulatory class labels | Class labels |  | ● Standard (Closed 11-class set.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Stimulus labels from the dataset | Stimulus labels |  | ● Standard (Labels follow the item.) |
| M12 Evaluation | 16 held-out participants; stimulus-only baseline; permutation null | Held-out trials of seen participants, 7 of 8 | 7 of 8,995 | ● Standard (Held-out participants as in Brandmeyer 2013; settings chosen on the reported error.) |
| M13 Hardware & limits | Offline, laboratory, with stimulation | Offline laboratory |  | ● Standard (Real-time use untested.) |

</details>

## Verdict

The headline, a phoneme-level error of 0.671 on heard real CVC words across 16 held-out participants [[1]](#ref-1), shares no measure with earlier decoders of these recordings, which tested held-out trials of seen participants (above 71% per consonant in at least one of three stimulation conditions in a four-way task, with a participant-specific channel [[2]](#ref-2)); today the other held-out-participant result on the data is [concurrent] five-vowel decoding at 21.474% balanced accuracy against 20% chance, not significant [[3]](#ref-3). Both changed components are standard: DDA (delay differential analysis) features were applied to these recordings by the dataset's authors [[2]](#ref-2), [[4]](#ref-4), uncited, EEG Conformer predates the encoder and beats it in the paper's own matched split, as does EEGNet (0.174 against 0.155, Table 5), and held-out-participant testing of heard phoneme contrasts dates back at least to [[5]](#ref-5). The permutation control cited as confirmation came out null (p 0.529 to 0.882, Table 11), and the paper does not say which model it tested. A guess that knows the item frame of four consonants and five vowels [[6]](#ref-6) would err on about 0.77 of phonemes<!--calc-->, which the pseudoword errors (0.772 to 0.780) do not beat.

## Against the field, component by component

### M06 Processing: DDA features beside ERPs, Conformer encoder

**Usual approach:** of 8 earlier decoders of heard sub-word units from scalp EEG or MEG, 4 classify evoked responses with linear classifiers [[5]](#ref-5), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), 2 use DDA on this experiment [[2]](#ref-2), [[4]](#ref-4) and 2 use spectral or statistical features [[10]](#ref-10), [[11]](#ref-11) (Appendix). Conformer encoders for EEG predate the paper: it runs EEG-Conformer as a baseline (Table 5).

**State of the art:** no work reports the 11-class CVC error on these recordings across held-out participants; the closest, [concurrent] 2026 five-vowel decoding on the same data, stays at chance with all 13 implementations [[3]](#ref-3).

Sec. 2.2 frames DDA for speech as untested against ERPs but omits that the dataset's authors had already decoded these recordings with DDA [[2]](#ref-2), [[4]](#ref-4). The new ERP comparison ends in a tie: 0.671 against 0.688 on real words, 0.780 against 0.772 on pseudowords (Table 4). The credited ERP+DDA fusion has no reported result (Sec. 3.3). On the matched split, CIPHER's 0.155 sits below EEGNet (0.174), ShallowConvNet (0.170) and EEG-Conformer (0.167) (Table 5). Removing SE leaves 11-class accuracy unchanged (-0.0001 and -0.003, Tables 9 and 12); its larger effects are on binary tasks that the acoustic baseline already solves (Tables 3, 12). Verdict: standard.

### M12 Evaluation: held-out participants and confound controls

**Usual approach:** 7 of 8 earlier decoders test on held-out trials of seen participants [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[11]](#ref-11), [[10]](#ref-10), [[2]](#ref-2), [[4]](#ref-4); [[5]](#ref-5) also holds out one participant per fold (Appendix).

**State of the art:** two [concurrent] 2026 studies hold out participants and stay at chance: five vowels on the same recordings [[3]](#ref-3), and three heard vowels at 33.08% against 33.33% [[12]](#ref-12).

Testing on 16 held-out participants (Sec. 3.1) is new for this dataset but follows [[5]](#ref-5). Verdict: standard. The configuration was "selected on 11-class Study 2 LOSO phoneme WER prior to evaluation" (Sec. 3.4), the measure Table 4 reports, and the acoustic-only score of 1.000 on phoneme identity (Table 8) only recovers the label from the stimulus identity.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening with phoneme identification | Listening to stimuli | – | standard |
| M02 Training-only supervision | None beyond class labels | No training-only signal | – | standard |
| M03 Training and adaptation | Pooled training across participants; four jointly trained heads | Per-participant or pooled training | – | standard |
| M04 Use-time action | Heard CV, VC and CVC items with or without motor-cortex stimulation | Heard isolated units | – | standard |
| M05 Sensors | 64-channel BioSemi EEG, 2048 Hz | Laboratory scalp EEG or MEG | – | standard |
| M06 Processing and decoding | ERP path and DDA path, each through a Conformer encoder | Evoked-response features with linear classifiers, 4 of 8 (4) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Phoneme and articulatory class labels | Class labels | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Stimulus labels from the dataset | Stimulus labels | – | standard |
| M12 Evaluation | 16 held-out participants; stimulus-only baseline; permutation null | Held-out trials of seen participants, 7 of 8 (7) | – | standard |
| M13 Device and cost | Offline, laboratory, with stimulation | Offline laboratory | – | standard |

## Where the claims outrun the evidence

- **A null read as confirmation.** Sec. 4: "Together, these results confirm that the primary WER result is not an artefact of block structure or early auditory onset responses." The permutation accuracies did not separate from block-permuted labels (Table 11), and they match neither CIPHER (Table 5) nor the pooled-feature controls of Table 8 (0.117 against 0.104 for ERP phoneme identity). A null from an unnamed model does not bear on the error rate of Table 4.
- **The surviving result was not tested.** The Conclusion names "the 11-class CVC phoneme WER under NULL-only LOSO"; Table 4 reports "Study 2 LOSO" with 616 samples per row and no restriction to unstimulated trials. With one stimulation site per run [[6]](#ref-6), blocking can enter that error, a confound the author names in Sec. 5.1.
- **Chance level.** The stated chance error of 0.909 (Sec. 4) assumes 11 equiprobable classes. A frame-aware guess would reach about 0.77<!--calc-->, and real words (0.671) beat it by 0.096<!--calc-->; whether the 11-way head exploits the frame is open (Sec. 3.4).
- **Measures that do not fit.** Table 6 gives DDA a real-word per-item accuracy of 0.079, below 1/11, beside a real-word error of 0.688 (Table 4); the stated granularity explanation covers the direction, not the size.
- **Contributions without results.** Sec. 1 credits the fusion with "demonstrating that nonlinear dynamical features provide complementary discriminative information", yet no ensemble row or single-task comparison is reported (Sec. 3.3, 3.4).

## What the field needs next

- M12: the CVC error on unstimulated trials across held-out participants, with settings chosen on Study 1, a frame-aware chance level and the permutation run on CIPHER.
- M06: ensemble and EEGNet rows under the same error.

## Questions for the authors

1. Is Table 4 restricted to trials without stimulation?
2. Which model does the permutation control of Table 11 test?
3. Is a CVC hypothesis three 11-way decisions or the CTC head's output?
4. Were settings chosen on the same 16 folds that Table 4 reports?

## Appendix: literature search

M06 perceived-phoneme-eeg-classification. Inclusion rule: decoders that classify heard isolated phonemes, syllables, vowels or phoneme categories from single trials of scalp EEG or MEG; continuous or sentence-level heard speech, words, envelope tracking, auditory attention, imagery or production without a heard condition, intracranial and fMRI recordings, datasets without a decoder result, neurophysiology without a classifier, reviews and models without recordings excluded; a study with a heard condition among others included; versions once; prior = first public before 2025-09, [concurrent] 2025-09 to 2026-09 (target arXiv v1 2026-03-22). Precedents for an architecture or test design may come from any signal; the population gives the usual design.

- Counts: 7,345 slot-filled studies for the processing slot; 83 unique studies (104 records) with keyword matches. Every record screened: 86 excluded, 6 included (5 unique studies), 2 records of the target, 10 records [concurrent] (3 unique studies: [[3]](#ref-3), [[13]](#ref-13), [[12]](#ref-12)). Three prior decoders without keyword matches are added, [[2]](#ref-2), [[8]](#ref-8) and [[5]](#ref-5), giving 8 unique prior studies.
- Works the target cites: Card et al. 2024, Willett et al. 2023, Metzger et al. 2023 and Anumanchipalli et al. 2019 (intracranial production), Defossez et al. 2023 (continuous heard speech), DeWave (reading), EEGNet, ShallowConvNet and EEG Conformer (general EEG architectures; precedents for the encoder), Lainscsek et al. 2015 and 2017 (method; seizures), Herff and Schultz 2016 (review) and the dataset paper [[6]](#ref-6) (no decoder result): excluded from the population.
- Designs among the 8 prior studies (pattern match, unique studies): time-resolved evoked-response features with linear classifiers 4; DDA coefficients 2 (same group, same experiment); spectral or statistical features 2. Usual design: evoked-response features with linear classifiers, 4 of 8.
- Same-group priors: [[2]](#ref-2) and [[4]](#ref-4), dataset authors, same recordings.
- Read at the matching passage: [[2]](#ref-2) (Abstract, Secs. IV-VI), [[4]](#ref-4) (Secs. 2.7, 3.2), [[5]](#ref-5) (Methods, Results), [[10]](#ref-10) (Sec. 4), [[7]](#ref-7) (Abstract, Methods), [[9]](#ref-9) (Methods), [[8]](#ref-8) (Methods), [[11]](#ref-11) (Sec. 2), [[3]](#ref-3) [concurrent] (Abstract, Discussion), [[12]](#ref-12) [concurrent] (Abstract), [[6]](#ref-6) (Methods, Data records).
- Known-item recall of the keyword matches: 0.67 (2 of 3; [[2]](#ref-2) came from a search of the source texts).

M12 perceived-phoneme-eeg-held-out-participant-test. Inclusion rule: the same population and rule as the processing topic above.

- Counts: 6,960 slot-filled studies for the evaluation slot; the same 83 unique studies with keyword matches and the same 8 unique prior studies.
- Designs among the 8 prior studies (pattern match): test on held-out trials of seen participants 7; held-out participants reported as a test 1 ([[5]](#ref-5)). Usual design: held-out trials, 7 of 8. Known-item recall 0.67, as above.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Madishetty, V. “CIPHER: Conformer-based Inference of Phonemes from High-density EEG Representations.” *arXiv*, 2026. doi:[10.48550/arXiv.2604.02362](https://doi.org/10.48550/arXiv.2604.02362). arXiv:[2604.02362](https://arxiv.org/abs/2604.02362). Target. arXiv v1, 22 Mar 2026; the arXiv listing title omits the final word Representations. [wiki: arxiv-2604.02362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.02362/article.md) [wiki: arxiv-2604.02362-cipher](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.02362-cipher/article.md)
2. <a id="ref-2"></a>Comstock, L., Lainscsek, C., Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J. “Exploratory methods for high-performance EEG speech decoding.” *bioRxiv*, 2021. doi:[10.1101/2021.11.16.468876](https://doi.org/10.1101/2021.11.16.468876). Prior. Same experiment (Study 1 recordings); not cited by the target. [wiki: doi-10.1101-2021.11.16.468876](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.11.16.468876/article.md)
3. <a id="ref-3"></a>Li, X., Tao, Z. “Leakage-Audited Benchmarking Reveals Limited Evidence for Cross-Subject Auditory-Evoked EEG Vowel Perception Decoding.” *Journal of Neural Engineering*, 2026. doi:[10.1088/1741-2552/aea4f7](https://doi.org/10.1088/1741-2552/aea4f7). arXiv:[2605.00865](https://arxiv.org/abs/2605.00865). Concurrent. arXiv v1 22 Apr 2026; same recordings. [concurrent] [wiki: doi-10.1088-1741-2552-aea4f7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aea4f7/article.md)
4. <a id="ref-4"></a>Comstock, L., Carvalho, V. R., Lainscsek, C., Fallah, A., Sejnowski, T. J. “Transcranial Magnetic Stimulation Facilitates Neural Speech Decoding.” *Brain Sciences*, 2024, 14(9), 895. doi:[10.3390/brainsci14090895](https://doi.org/10.3390/brainsci14090895). Prior. Same recordings (both studies); not cited by the target. [wiki: pmc-11430724-tmsdecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11430724-tmsdecode/article.md) [wiki: pmc-11430724-tmsfacil](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11430724-tmsfacil/article.md)
5. <a id="ref-5"></a>Brandmeyer, A., Farquhar, J. D. R., McQueen, J. M., Desain, P. W. M. “Decoding Speech Perception by Native and Non-Native Speakers Using Single-Trial Electrophysiological Data.” *PLoS ONE*, 2013, 8(7), e68261. doi:[10.1371/journal.pone.0068261](https://doi.org/10.1371/journal.pone.0068261). Prior. Held-out-participant test. [wiki: pmc-3708957-native](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3708957-native/article.md)
6. <a id="ref-6"></a>Moreira, J. P. C., Carvalho, V. R., Mendes, E. M. A. M., Fallah, A., Sejnowski, T. J., Lainscsek, C., et al. “An open-access EEG dataset for speech decoding: Exploring the role of articulation and coarticulation.” *Scientific Data*, 2025, 12, 1017. doi:[10.1038/s41597-025-05187-2](https://doi.org/10.1038/s41597-025-05187-2). Prior. Dataset paper (OpenNeuro ds006104); bioRxiv preprint Nov 2022. [wiki: pmc-12174370-eegdataset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12174370-eegdataset/article.md) [wiki: pmc-pmc12174370](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc12174370/article.md) [wiki: biorxiv-2022.11.15.516461](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2022.11.15.516461/article.md)
7. <a id="ref-7"></a>Mahmud, M. S., Yeasin, M., Bidelman, G. M. “Data-driven machine learning models for decoding speech categorization from evoked brain responses.” *Journal of Neural Engineering*, 2021, 18(4). doi:[10.1088/1741-2552/abecf0](https://doi.org/10.1088/1741-2552/abecf0). Prior. bioRxiv preprint Aug 2020. [wiki: pmc-pmc8738965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc8738965/article.md) [wiki: pmc-8738965-speechcatdecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8738965-speechcatdecode/article.md) [wiki: doi-10.1101-2020.08.03.234997-megcat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2020.08.03.234997-megcat/article.md)
8. <a id="ref-8"></a>Beach, S. D., Ozernov-Palchik, O., May, S. C., Centanni, T. M., Gabrieli, J. D. E., Pantazis, D. “Neural Decoding Reveals Concurrent Phonemic and Subphonemic Representations of Speech Across Tasks.” *Neurobiology of Language*, 2021. doi:[10.1162/nol_a_00034](https://doi.org/10.1162/nol_a_00034). Prior. [wiki: pmc-8360503-meg-subphonemic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8360503-meg-subphonemic/article.md) [wiki: pmc-8360503-subphon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8360503-subphon/article.md) [wiki: doi-10.1162-nol_a_00034](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1162-nol_a_00034/article.md)
9. <a id="ref-9"></a>Gennari, G., Marti, S., Palu, M., Fló, A., Dehaene-Lambertz, G. “Orthogonal neural codes for speech in the infant brain.” *Proceedings of the National Academy of Sciences*, 2021. doi:[10.1073/pnas.2020410118](https://doi.org/10.1073/pnas.2020410118). Prior. [wiki: pmc-8346888-infantcodes](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8346888-infantcodes/article.md)
10. <a id="ref-10"></a>Clayton, J., Wellington, S., Valentini-Botinhao, C., Watts, O. “Decoding imagined, heard, and spoken speech: classification and regression of EEG using a 14-channel dry-contact mobile headset.” *Proc. Interspeech 2020*, 2020. doi:[10.21437/Interspeech.2020-2745](https://doi.org/10.21437/Interspeech.2020-2745). Prior. [wiki: isca-clayton20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-clayton20_interspeech/article.md)
11. <a id="ref-11"></a>de Zuazo, X., Navas, E., Saratxaga, I., Bourguignon, M., Molinaro, N. “Decoding Phone Pairs from MEG Signals Across Speech Modalities.” *Computer Speech & Language*, 2026, 99, 101939. doi:[10.1016/j.csl.2026.101939](https://doi.org/10.1016/j.csl.2026.101939). arXiv:[2505.15355](https://arxiv.org/abs/2505.15355). Prior. arXiv v1 21 May 2025; journal version 2026. [wiki: arxiv-2505.15355](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.15355/article.md)
12. <a id="ref-12"></a>Olivares, C. Y., Schettini, N. “A high-precision synchronization and centroid-based framework for single-trial decoding of perceived natural speech.” *Frontiers in Computational Neuroscience*, 2026. doi:[10.3389/fncom.2026.1947069](https://doi.org/10.3389/fncom.2026.1947069). Concurrent. [concurrent] [wiki: pmc-13642302-fpga](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642302-fpga/article.md) [wiki: pmc-13642302-centroid](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642302-centroid/article.md) [wiki: pmc-13642302-eegsync](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642302-eegsync/article.md) [wiki: pmc-13642302-egvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642302-egvowel/article.md) [wiki: pmc-13642302-singletrial](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642302-singletrial/article.md) [wiki: pmc-13642302-stvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642302-stvowel/article.md)
13. <a id="ref-13"></a>Hons, M., Kober, S. E., Wriessnegger, S. C., Wood, G. “Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech.” *Frontiers in Neuroergonomics*, 2026, 7, 1696865. doi:[10.3389/fnrgo.2026.1696865](https://doi.org/10.3389/fnrgo.2026.1696865). Concurrent. [concurrent] [wiki: doi-10.3389-fnrgo.2026.1696865](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnrgo.2026.1696865/article.md) [wiki: pmc-12929534-fnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12929534-fnirs/article.md) [wiki: pmc-12929534-hybrideegfnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12929534-hybrideegfnirs/article.md)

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
- [`components/M06/perceived-phoneme-eeg-classification.csv`](../../components/M06/perceived-phoneme-eeg-classification.csv): M06 topic "perceived-phoneme-eeg-classification", every candidate paper with its decision (7345 slot-filled, 83 pattern match, usual design in 4, 9 read in full)
- [`components/M12/perceived-phoneme-eeg-held-out-participant-test.csv`](../../components/M12/perceived-phoneme-eeg-held-out-participant-test.csv): M12 topic "perceived-phoneme-eeg-held-out-participant-test", every candidate paper with its decision (6960 slot-filled, 83 pattern match, usual design in 7, 9 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

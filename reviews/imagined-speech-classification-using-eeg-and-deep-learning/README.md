# Imagined Speech Classification Using EEG and Deep Learning

Mokhles M. Abdulghani, Wilbur L. Walters, Khalid H. Abed. *Bioengineering* 10(6):649, 2023 (first public April 2023). [doi:10.3390/bioengineering10060649](https://doi.org/10.3390/bioengineering10060649)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Adam, dropout, L2 | Supervised training |  | ● Standard (Learning rate 0.019, 500 epochs, mini-batch 40 (Sec. 2.5, Sec. 3).) |
| M02 Teacher signal | Command labels coded 0, 0.5, 0.7, 1.0 | Class labels |  | ● Standard (No auxiliary training target (Sec. 2.5).) |
| M03 Train / calibrate | Pooled model; 10-100 Hz, z-score | Per-subject models |  | ● Standard (Source of normalization statistics and artifact handling not stated (Sec. 2.3); see Where the claims outrun the evidence.) |
| M04 Use-time act | Spoken question, 60 s imagery | Cued imagined speech |  | ● Standard (Up always imagined first (Sec. 4); sessions and the order beyond up-first not reported (Sec. 2.2).) |
| M05 Sensing | Fixed 8-channel consumer montage | 62-128 ch montage (28 of 50) |  | ● Standard (Stated Broca-Wernicke placement is the headset's standard positions (Sec. 2.1); 14-channel consumer headsets in 5 of 50 priors, a-priori subsets in 7 of 50 (Appendix); fewer sensors untested, so standard.) |
| M06 Decoding | Wavelet scattering features, 3-layer LSTM | Shallow classifier (38 of 50, upper bound) |  | ● Standard (WST in 0 of 50 priors, recurrent in 15 (Appendix); no ablation or baseline on the same data (Sec. 2.4-3).) |
| M07 Runtime aids | None; four commands | None |  | ● Standard (Closed set of four commands.) |
| M08 Output | One of four command labels | Class label |  | ● Standard (No playback of decoded commands (Sec. 2.5).) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Confirmation is discussed as motivation only (Sec. 1).) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study (Sec. 5).) |
| M11 Eval reference | Protocol-assigned command labels | Cue-defined labels |  | ● Standard (No check that the assigned command was imagined (Sec. 2.2).) |
| M12 Evaluation | One pooled 80/20 split | Cross-validation (named in 37 of 50) |  | ▼ Behind (Chance term in 32 of 50 (mention count); 3 read priors bound or test chance (Appendix); one class per 60-s recording.) |
| M13 Hardware & limits | Offline | Offline |  | ● Standard (Online use and microcontroller deployment proposed only (Sec. 4, Sec. 5).) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06) to wavelet scattering transform (WST) features with a three-layer LSTM and the sensors (M05) to a consumer headset's fixed eight channels; both are standard: WST is absent from 50 prior decoders with text (Appendix) but never ablated. Evaluation (M12) is behind the best comparable work [[2]](#ref-2): one 80/20 split of 400 recordings pooled over four participants, no spread and no chance level, where cross-validation is named in 37 of 50 priors (mention count). The strongest confound is recording order: each 60-s recording is one example and up was always imagined first (§4), suggesting command blocks<!--calc-->; block recording inflated accuracy to 99.3% for three vowels in one participant with overlapping epochs [[2]](#ref-2). Per-subject models tuned by tenfold cross-validation on the same four English words averaged 47.92% with 64 channels [[3]](#ref-3), and a [later] nested benchmark on the Spanish equivalents gives 23.0% to 25.2% at 25.0% chance [[4]](#ref-4); the 92.50% does not show better decoding.

## Against the field, component by component

### M06 Decoder: wavelet scattering features with an LSTM

**Usual approach:** A shallow classifier on hand-crafted features in 38 of 50 prior decoders with text (term search, upper bound; Appendix), e.g. [[3]](#ref-3) on the same four English words; recurrent networks in 15 of 50. WST is in none of the 50; among the 26 records of the collection that name it, the only earlier use is visual speech [[5]](#ref-5).

**State of the art:** On four Spanish direction words (10 participants, 128 electrodes), Van Dyck and Van Hulle (2026) [later] test seven decoders with subject-specific nested 5×5 cross-validation: 23.0% to 25.2% balanced accuracy at 25.0% chance, none above it [[4]](#ref-4).

No LSTM without WST and no baseline is trained on these recordings (§2.4–§3); the M12 protocol explains the 92.50% more simply<!--calc-->. The output is both one ReLU unit coded 0 to 1.0 and a four-class SoftMax (§2.5). Ref. 29, credited with 98% LSTM inner-speech accuracy (§1), reports no classifier [[6]](#ref-6). Verdict: standard.

### M05 Sensors: eight consumer-headset channels

**Usual approach:** A 62-, 64- or 128-channel montage in 28 of 50 priors (term search; Appendix); 14-channel consumer headsets in 5 [[7]](#ref-7) [[8]](#ref-8) [[9]](#ref-9) [[10]](#ref-10); a-priori language-area subsets in 7 of 50.

**State of the art:** Shah et al. (2024) [later], on five imagined words or phrases from 15 participants with 10-fold cross-validation, report 75.2% with 19 backward-selected channels against 71.2% with all 64 [[11]](#ref-11).

The authors place electrodes "as close to Broca’s and Wernicke’s regions as possible" (§2.1), yet FZ, C3, CZ, C4, PZ, PO7, OZ and PO8 are "the standard electrodes positions" of the headset (§2.1), with no left frontal or temporal site such as F7, FC5 or T7 [[7]](#ref-7). Ref. 21 is a connectivity-methods paper; Wang et al.'s 2013 Broca–Wernicke montage had "No specific effect" against 30 channels [[2]](#ref-2). "Fewer sensors" (Abstract) is never tested (§2.1–§3), so it cannot be graded. Verdict: standard.

### M12 Evaluation: split, recording order and chance

**Usual approach:** Cross-validation in 37 of 50 priors, a chance term in 32 (mention counts; Appendix); chance bounds or tests in read priors [[12]](#ref-12) [[13]](#ref-13) [[2]](#ref-2); pseudorandom trial order on the same four words [[3]](#ref-3).

**State of the art:** Van Dyck and Van Hulle (2026) [later] tune inside training folds and test against chance with sign-flip permutations [[4]](#ref-4).

Split rule, seed, validation subset and repetitions are not given (§2.3, §3). Five test recordings per participant and command (Fig. 8) leave 20 of 25 in training<!--calc-->. Block-recorded words fall to chance in random order (Porbadnigk et al., as reported by [[2]](#ref-2)). One command fills each 60-s recording; sessions and the order beyond up-first are unreported (§2.2). The one-sided 5% chance bound for 80 recordings is 33.75%<!--calc-->; session drift shared by a command's training and test recordings would clear it too. Verdict: behind, as the three read priors above bound or test chance and [[2]](#ref-2) cross-validates; best comparable [[2]](#ref-2), which also tests block order.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Adam, dropout, L2 | Supervised training | – | standard |
| M02 Training-only supervision | Command labels coded 0, 0.5, 0.7, 1.0 | Class labels | – | standard |
| M03 Training and adaptation | Pooled model; 10-100 Hz, z-score | Per-subject models | – | standard |
| M04 Use-time action | Spoken question, 60 s imagery | Cued imagined speech | – | standard |
| M05 Sensors | Fixed 8-channel consumer montage | 62-128 ch montage (28 of 50) | 19 of 64 ch selected, 5 words, 10-fold CV, 75.2% vs 71.2% (2024) [[11]](#ref-11) | standard |
| M06 Processing and decoding | Wavelet scattering features, 3-layer LSTM | Shallow classifier (38 of 50, upper bound) | 4 direction words, nested CV, 23.0-25.2% at 25.0% chance (2026) [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None; four commands | None | – | standard |
| M08 Output | One of four command labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Protocol-assigned command labels | Cue-defined labels | – | standard |
| M12 Evaluation | One pooled 80/20 split | Cross-validation (named in 37 of 50) | Nested CV, permutation tests (2026) [[4]](#ref-4) | behind |
| M13 Device and cost | Offline | Offline | – | standard |

## Where the claims outrun the evidence

- The auditory question "showed that greater accuracy could be achieved" (§3) rests on 80.1% for four imagined tones with 64 channels (ref. 20, as the paper describes it); task, montage and split differ, and no visual cue is run.
- Preprocessing should remove face-muscle artifacts (§2.3), but a 10–100 Hz bandpass keeps the range where EMG elicits 20–200 Hz oscillations [[14]](#ref-14), with no EMG or ICA step.
- The authors concede up erred most in all participants and the dataset is potentially flawed, yet call the model "excellent" (§4).
- Recording time is one hour (§2.2) or 100 min (§3) per participant, against 100 two-minute recordings, 200 min<!--calc-->; 80,480 samples at 250 Hz are 321.9 s on one channel or 40.2 s per channel over eight, neither matching<!--calc-->. Precision is defined with the recall denominator (§3).

## What the field needs next

- M12: interleaved commands, held-out sessions, a permutation null and spread over splits, and a block-ordered control as in [[2]](#ref-2).
- M03, M05: record perioral EMG and report accuracy with a band below 20 Hz.
- M06: WST against raw LSTM input, and Thinking Out Loud under the nested protocol of [[4]](#ref-4).

## Questions for the authors

- How were the 80 test recordings chosen, and in what order and sessions were commands recorded?
- Does the classifier see the spoken question, and were normalization statistics fitted on training data only?

## Appendix: literature search

Population for all three topics: scalp-EEG imagined, covert or inner speech closed-set decoders first public before 2022-10 (target first public 2023-04-19 as a preprint, journal 2023-05-26; [concurrent] 2022-10 to 2023-10). 65 prior unique studies: the 55 listed for the 2022-10 target in the published M12 split table less one subject-identification study, 4 decoders listed for the 2020-03 target in the published M12 chance table, Matsumoto and Hori 2014 (target ref. 37), and 6 decoders of 2022-04 to 2022-09. 50 have text and are classified by term search with reference lists removed (unique studies, upper bounds, categories overlap); 15 have no text and are unclassified. Every candidate of the 167-study term-search population has an include or exclude decision; reviews, dataset papers without a decoder, subject identification, synthetic data, MEG and intracranial recordings are excluded and versions merged by title. [Concurrent]: 10, including the same group's CSCI 2022 paper [[15]](#ref-15); the group's CSCI 2022 drone and device-control papers (target refs. 6 and 7, as the target describes them) are also [concurrent]; its earlier refs. 4 and 5 are wheelchair BCIs, not speech decoders. Not in the collection: target refs. 25 (Koizumi 2018, 30 s of repeated speech imagery per recording, as the target describes it) and 36 (D'Zmura 2009).

- M06 imagined-speech-eeg-word-classification (published table, appended). Inclusion rule: feature and decoder stack (shallow classifier, recurrent network, wavelet features, WST). Slot-filled 7,345; term search 167 unique studies. Prior designs: shallow classifier 38 of 50, recurrent 15, wavelet 14, WST 0; 15 unclassified. Term search "wavelet scattering" or "scattering transform" over all 9,071 records: 26 records, every hit classified; before 2022-10 only [[5]](#ref-5) (visual speech), the rest the target, its citers, reviews and handwriting decoding. Read: [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4). Known-item recall of the published table 1.0.
- M05 imagined-speech-eeg-a-priori-electrode-subset (published table, appended). Inclusion rule: full research montage, fixed consumer-headset montage or a-priori anatomical subset; a device-fixed montage counts as full. Slot-filled 7,329; term search 167 unique studies. Prior designs: 62-, 64- or 128-channel montage 28 of 50; 14-channel consumer headset 5; a-priori subset 7 of 50 (8 of 65 with Wang 2013 as reported by [[2]](#ref-2)); 17 with text and 14 without unclassified. Read: [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[2]](#ref-2), [[11]](#ref-11) ([later]).
- M12 imagined-speech-eeg-split-repetition-and-selection (published table, appended). Inclusion rule: repeated partitions against one split, named selection data, chance, held-out subject, trial order. Slot-filled 6,960; term search 167 unique studies. Prior designs (mention counts): cross-validation 37 of 50, chance 32, seeds or repeated runs 17, validation set or nested selection 16, held-out subject 21; 15 unclassified; chance bound or test on own accuracies in at least 5 (published chance table), 3 of them read. Trial-order priors: [[2]](#ref-2), [[3]](#ref-3), [[14]](#ref-14) (one class per run), [[8]](#ref-8) (blocks of 33). Read: [[2]](#ref-2), [[13]](#ref-13), [[12]](#ref-12), [[3]](#ref-3), [[4]](#ref-4). Known-item recall of the published table 0.67.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Abdulghani, M. M., Walters, W. L., Abed, K. H. “Imagined Speech Classification Using EEG and Deep Learning.” *Bioengineering*, 2023, 10(6), 649. doi:[10.3390/bioengineering10060649](https://doi.org/10.3390/bioengineering10060649). Target; preprint v1 posted 2023-04-19 (doi:10.20944/preprints202304.0575.v1). [wiki: doi-10.3390-bioengineering10060649](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-bioengineering10060649/article.md) [wiki: pmc-10295790-eegwst](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10295790-eegwst/article.md) [wiki: pmc-10295790-imagedl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10295790-imagedl/article.md) [wiki: bioeng-10-00649-imagined-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bioeng-10-00649-imagined-eeg/article.md)
2. <a id="ref-2"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15(1), 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). Prior; reports the block-recording effect and reproduces it (99.3% on a block protocol); reports the Wang et al. 2013 montages. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
3. <a id="ref-3"></a>Pawar, D., Dhage, S. “Multiclass covert speech classification using extreme learning machine.” *Biomedical Engineering Letters*, 2020, 10(2), 217–226. doi:[10.1007/s13534-020-00152-x](https://doi.org/10.1007/s13534-020-00152-x). Prior; the same four English direction words, 64 channels, six participants, pseudorandom trial order; target ref. 26. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multiclass-covert-speech-classification-using-extreme-learning-machine) [wiki: pmc-7235109-elm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7235109-elm/article.md) [wiki: doi-10.1007-s13534-020-00152-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s13534-020-00152-x/article.md)
4. <a id="ref-4"></a>Van Dyck, B., Van Hulle, M. M. “The limits of imagined-speech decoding from EEG: A cross-dataset comparison and critical evaluation.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-9694892/v1](https://doi.org/10.21203/rs.3.rs-9694892/v1). Later; nested cross-validation benchmark including Thinking Out Loud (four direction words). [later] [wiki: doi-10.21203-rs.3.rs-9694892-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9694892-v1/article.md)
5. <a id="ref-5"></a>Marcheret, E., Potamianos, G., Vopicka, J., Goel, V. “Scattering vs. Discrete Cosine Transform Features in Visual Speech Processing.” *Proceedings of the 1st Joint Conference on Facial Analysis, Animation, and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015. <https://www.isca-archive.org/avsp_2015/marcheret15_avsp.html> Prior, outside the setting; scattering-transform features for visual speech. [wiki: isca-marcheret15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-marcheret15_avsp/article.md)
6. <a id="ref-6"></a>Stephan, F., Saalbach, H., Rossi, S. “The Brain Differentially Prepares Inner and Overt Speech Production: Electrophysiological and Vascular Evidence.” *Brain Sciences*, 2020, 10(3), 148. doi:[10.3390/brainsci10030148](https://doi.org/10.3390/brainsci10030148). Target ref. 29; inner and overt speech preparation, no classifier. [wiki: doi-10.3390-brainsci10030148](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci10030148/article.md) [wiki: pmc-7139369-innerprep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7139369-innerprep/article.md)
7. <a id="ref-7"></a>Torres García, A. A., Reyes García, C. A., Villaseñor Pineda, L. “Toward a silent speech interface based on unspoken speech.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2012)*, 2012, 370–373. doi:[10.5220/0003769603700373](https://doi.org/10.5220/0003769603700373). Prior; 14-channel Emotiv headset; channels F7, FC5, T7 and P7 chosen for the Geschwind-Wernicke areas. [wiki: doi-10.5220-0003769603700373](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003769603700373/article.md)
8. <a id="ref-8"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *PhD thesis, University of Sheffield*, 2019. <https://etheses.whiterose.ac.uk/24588/> Prior; 14-channel Emotiv headset; trials of each word recorded in blocks of 33. [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)
9. <a id="ref-9"></a>Clayton, J., Wellington, S., Valentini-Botinhao, C., Watts, O. “Decoding Imagined, Heard, and Spoken Speech: Classification and Regression of EEG Using a 14-Channel Dry-Contact Mobile Headset.” *Proc. Interspeech 2020*, 2020, 4886–4890. doi:[10.21437/Interspeech.2020-2745](https://doi.org/10.21437/Interspeech.2020-2745). Prior; 14-channel Emotiv EPOC+ with dry electrodes. [wiki: isca-clayton20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-clayton20_interspeech/article.md)
10. <a id="ref-10"></a>Sarmiento, L. C., Villamizar, S., López, O., Collazos, A. C., Sarmiento, J., Rodríguez, J. B. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21(19), 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). Prior; 14-channel Emotiv EPOC+. [wiki: doi-10.3390-s21196503](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21196503/article.md) [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md)
11. <a id="ref-11"></a>Shah, U., Alzubaidi, M., Mohsen, F., Alam, T., Househ, M. “Ensemble-based feature engineering mechanism to decode imagined speech from brain signals.” *Informatics in Medicine Unlocked*, 2024, 47, 101491. doi:[10.1016/j.imu.2024.101491](https://doi.org/10.1016/j.imu.2024.101491). Later (DOI registered 2024-04); channel selection on a 64-electrode five-class imagined-speech dataset, 19 backward-selected channels above all 64. [later] [wiki: doi-10.1016-j.imu.2024.101491](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.imu.2024.101491/article.md)
12. <a id="ref-12"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; binomial chance bound from the trial count. [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
13. <a id="ref-13"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; per-session and combined chance bounds for covert yes/no/rest EEG. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
14. <a id="ref-14"></a>Jahangiri, A., Sepulveda, F. “The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data.” *Journal of Medical Systems*, 2019, 43(2), 20. doi:[10.1007/s10916-018-1137-9](https://doi.org/10.1007/s10916-018-1137-9). Prior; four covert classes after an auditory cue, 64 channels, one class per recording run; notes that EMG elicits 20-200 Hz oscillations. [wiki: doi-10.1007-s10916-018-1137-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10916-018-1137-9/article.md) [wiki: pmc-6299054-highgammastage](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6299054-highgammastage/article.md)
15. <a id="ref-15"></a>Abdulghani, M. M., Walters, W. L., Abed, K. H. “EEG Classifier Using Wavelet Scattering Transform-Based Features and Deep Learning for Wheelchair Steering.” *2022 International Conference on Computational Science and Computational Intelligence (CSCI)*, 2022, 401–405. doi:[10.1109/CSCI58124.2022.00077](https://doi.org/10.1109/CSCI58124.2022.00077). Concurrent, same group. [concurrent]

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
- [`components/M06/imagined-speech-eeg-word-classification.csv`](../../components/M06/imagined-speech-eeg-word-classification.csv): M06 topic "imagined-speech-eeg-word-classification", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 48, 2 read in full)
- [`components/M12/imagined-speech-eeg-split-repetition-and-selection.csv`](../../components/M12/imagined-speech-eeg-split-repetition-and-selection.csv): M12 topic "imagined-speech-eeg-split-repetition-and-selection", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 24, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A high-performance neuroprosthesis for speech decoding and avatar control](../a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/) (2023). Text, voice and avatar from ECoG in one participant hold as a demonstration; sensor and decoder are standard, and an LM trained on the test pool inflates the text result.
- [A high-performance speech neuroprosthesis](../a-high-performance-speech-neuroprosthesis/) (2023). First online large-vocabulary decoder of attempted speech: 23.8% WER on 125,000 words, one participant; the same design now reaches 2.5%. Its credit to spiking resolution is untested.
- [BrainTalker: Low-Resource Brain-to-Speech Synthesis with Transfer Learning using Wav2Vec 2.0](../braintalker-low-resource-brain-to-speech-synthesis-with-transfer-learning-using-wav2vec-2-0/) (2023). No shared benchmark: 0.90 correlation on 13 mel bins from one patient, not comparable to earlier 0.69; first frozen speech-pretrained front end on raw ECoG, but its benefit is within error bars.
- [Cross-Modal Mutual Learning for Cued Speech Recognition](../cross-modal-mutual-learning-for-cued-speech-recognition/) (2023). First recogniser for Mandarin cued speech (9.7% character error, one cuer); on French (24.9% vs 20.37% earlier) and British English it trails earlier results the paper leaves out.
- [Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation](../cuing-without-sharing-a-federated-cued-speech-recognition-framework-via-mutual-knowledge-distillatio/) (2023). Lowest error on the Mandarin four-cuer cued speech set when published (14.8% vs 24.5%), since superseded; first federated cued speech recogniser, but plain federated averaging already reached 17.8%.
- [Decoding and synthesizing tonal language speech from brain activity](../decoding-and-synthesizing-tonal-language-speech-from-brain-activity/) (2023). Separate tone and syllable streams are standard: tone sub-networks and recognize-then-synthesize exist in earlier interfaces. Synthesis evaluation is behind: no decoder-level null.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

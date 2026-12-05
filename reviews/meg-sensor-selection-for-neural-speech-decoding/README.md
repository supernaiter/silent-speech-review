# MEG Sensor Selection for Neural Speech Decoding

Dash D, Wisler A, Ferrari P, Davenport EM, Maldjian J, Wang J. IEEE Access, 2020. [doi:10.1109/ACCESS.2020.3028831](https://doi.org/10.1109/ACCESS.2020.3028831)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued reading, 1-s imagination, overt articulation | Prompted imagery or overt speech |  | ● Standard (Unchanged from the group's MEG phrase paradigm.) |
| M02 Teacher signal | Five phrase class labels | Class-label supervision |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Per-subject SVM; ranking from full-array recording | Per-subject training |  | ● Standard (Selection needs a full-array calibration recording (Sec. V-A).) |
| M04 Use-time act | Imagination stage and articulation stage decoded separately | Cued imagined or overt speech |  | ● Standard (Unchanged.) |
| M05 Sensing | 9 of 196 gradiometers, SVM forward selection | Data-driven filter, 7 of 18 prior (anatomy 6); 1 MEG | 7 of 18 | ● Standard (Best-sensor selection on MEG dates to 1997; multi-sensor wrapper selection on MEG is new; subset-beats-array shown on micro-ECoG in 2010.) |
| M06 Decoding | Wavelet RMS + polynomial SVM; autoencoder comparison | Hand-crafted features, shallow classifier |  | ● Standard (Authors report autoencoder parity with the nine sensors; the autoencoder uses all sensors.) |
| M07 Runtime aids | None (closed set of five phrases) | No lexicon |  | – Not applicable (Closed-set classification.) |
| M08 Output | Phrase class | Class label |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline, open loop) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue-timed labels, five AAC phrases | Cue labels |  | ● Standard (Unchanged from the group's paradigm.) |
| M12 Evaluation | Selection scored on reported 5-fold CV; nine read off same curve; 20% theoretical chance | Separation not stated, 5 of 11 prior data-driven selectors | 5 of 11 | ▼ Behind (Three read priors keep selection inside training data; best comparable: inner-loop forward selection (2017).) |
| M13 Hardware & limits | SQUID MEG, shielded rooms | Laboratory recording |  | ● Standard (Authors state OPM validation is still needed (Sec. V-D).) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the sensor set (M05): SVM-wrapped forward search keeps 9 of 196 gradiometers per subject and task. The design is standard: best-sensor selection on MEG for internal speech dates to 1997 [[2]](#ref-2), which contradicts the authors' "first MEG sensor selection" claim (§I), and a few electrodes beat the full array on micro-ECoG in 2010 [[3]](#ref-3); only multi-sensor wrapper selection on MEG is new against the Appendix population. Evaluation (M12) is behind the best comparable work: each step is scored on the reported cross-validated accuracy (§III-D) and nine is read off the same curve (§IV-B), while 4 of 11 prior data-driven selectors keep selection off scored data (Appendix). The imagined-phrase gain from 45.46% to 54.34% (five classes, seven subjects, 20% chance) is therefore optimistic. Transfer to a new session or to OPM hardware is untested, as the authors state (§V-D).

## Against the field, component by component

### M05 Sensors: per-subject subset by forward search

**Usual approach:** Of 18 prior neural speech decoders using a channel subset (pattern match, unique studies, Appendix), 7 filter channels before decoding and 6 choose by anatomy, a near tie; 3 rank single channels, 1 uses sparse selection [[4]](#ref-4), 1 forward-selects electrode features [[5]](#ref-5). One of the 18 is MEG [[2]](#ref-2). The paper wraps selection around the decoder.

**State of the art:** A [later] 2026 study by the same senior author runs SVM forward selection on the training set and keeps 7.4 ± 4.6 of 203 gradiometers, 85.8% against 62.1% with all on a chronological 30% test block (yes/no, binary, seven participants) [[6]](#ref-6). Tasks and chance differ, so no gap in points follows.

Suppes picked the best of 148 MEG sensors per subject, at best 49% for internal speech [[2]](#ref-2). Kellis's five best of 16 micro-electrodes beat all 16 by 13.5 ± 5.2 points, averaged over 2- to 10-word sets in one patient [[3]](#ref-3); here nine of 196 beat all by 8.88 points for imagination and 5.05 for articulation (inference), from different starting points. Surface-EMG speech work searched sensor subsets earlier [[7]](#ref-7), [[8]](#ref-8). The senior author's EMA work re-tested a selected sensor set on a public corpus [[9]](#ref-9); this paper defers that (§V-D). Locations vary by subject (§VI) and need a full-array recording (§V-A). Verdict: standard.

### M12 Evaluation: selection scored on the reported folds

**Usual approach:** Of 11 prior studies that select channels from data (pattern match, Appendix), 5 do not state whether selection was kept off scored data, 4 keep it off, and 2 select on scored accuracy and say so [[3]](#ref-3), [[2]](#ref-2). The paper is in the last group: each step adds the sensor with the best cross-validated accuracy (§III-D), and those fold averages are reported (§III-B).

**State of the art:** The 2026 MEG study [later] selects on the training set only and tests on a later chronological block, which its authors say avoids leakage [[6]](#ref-6): 85.8% binary, seven participants.

The best comparable prior is Martin's ECoG thesis, which ran forward feature selection inside an inner cross-validation loop [[5]](#ref-5); Salari repeated selection on each training fold for articulator movements [[10]](#ref-10), and Yoshimura's sparse classifier selected sensors within 5 × 10-fold training [[4]](#ref-4). Suppes corrected chance for picking the best of n sensors [[2]](#ref-2). The target uses no such control: each step keeps the best of up to 196 scores from 12 test trials per phrase per fold (§III-B), inflating the winner (inference); chance is the theoretical 20% (§IV-B); no repeated folds or seeds are reported (§III-B). Verdict: behind the best comparable work, with three read priors meeting the condition.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued reading, 1-s imagination, overt articulation | Prompted imagery or overt speech | – | standard |
| M02 Training-only supervision | Five phrase class labels | Class-label supervision | – | standard |
| M03 Training and adaptation | Per-subject SVM; ranking from full-array recording | Per-subject training | – | standard |
| M04 Use-time action | Imagination stage and articulation stage decoded separately | Cued imagined or overt speech | – | standard |
| M05 Sensors | 9 of 196 gradiometers, SVM forward selection | Data-driven filter, 7 of 18 prior (anatomy 6); 1 MEG (pattern match 7) | 7.4 sensors chosen on training set, 85.8% vs 62.1%, binary [[6]](#ref-6) [later] | standard |
| M06 Processing and decoding | Wavelet RMS + polynomial SVM; autoencoder comparison | Hand-crafted features, shallow classifier | – | standard |
| M07 Lexicon and LM | None (closed set of five phrases) | No lexicon | – | not applicable |
| M08 Output | Phrase class | Class label | – | standard |
| M09 Confirmation | None (offline, open loop) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue-timed labels, five AAC phrases | Cue labels | – | standard |
| M12 Evaluation | Selection scored on reported 5-fold CV; nine read off same curve; 20% theoretical chance | Separation not stated, 5 of 11 prior data-driven selectors (pattern match 5) | Selection on training set, chronological test block [[6]](#ref-6) [later] | behind |
| M13 Device and cost | SQUID MEG, shielded rooms | Laboratory recording | – | standard |

## Where the claims outrun the evidence

- The abstract says nine gradiometers "provided higher decoding accuracy compared to using all channels"; the stated test was "not significantly lower" (§III), both on selection-scored folds (§III-D, Fig. 6).
- The authors report autoencoder parity with the nine sensors and read it as support (Abstract, §IV-D). The autoencoder uses all 196 sensors and reaches 57.92% and 82.08% (§IV-D, Fig. 10), so the gain tracks feature count (54 against 1,176, with 240 training trials per fold), not sensor position (inference).
- The same laboratory's shallow ANN on RMS features of the same 196 gradiometers reaches 80.83% for imagination (70/15/15 splits, eight subjects) [[11]](#ref-11) [concurrent], against 45.46% here (§IV-B); the low baseline reflects the SVM and protocol, not the full array (inference).
- The motivation is wearable OPM arrays (§I), yet all data are SQUID gradiometers (Fig. 1); the authors state OPM validation is needed (§V-D).

## What the field needs next

- M12: selection and subset size inside each training fold, with a permutation null of the whole pipeline.
- M05: re-test the nine sensors in a second session against random nine-sensor subsets, and on OPM.
- M06: nine sensors against a 54-feature reduction of all sensors under one nested protocol.

## Questions for the authors

- Is there a nested estimate of the nine-sensor accuracy?
- Is the seven-subject cohort part of the concurrent study's eight subjects?
- On which trials were autoencoder settings searched; were features standardised?
- Were folds formed by block or by random trial within each recording?

## Appendix: literature search

Target time: first public 2020-10 (IEEE Access, early access 2020-10-06; no earlier preprint). Prior means first public before 2020-04; [concurrent] 2020-04 to 2021-04. One population serves both topics: decoders of produced, attempted, imagined or covert speech (words, phrases, syllables, phonemes, vowels, speech activity, articulator movements) from EEG, MEG, ECoG or intracortical recordings that decode from a channel subset or rank channels by decoding; found by two full-text patterns over the whole wiki (neural-recording term, production or imagery term, channel-selection term), with a decision on every candidate; perception-only studies, reviews, analyses without a decoder and non-speech tasks excluded; versions once. The count is kept to neural recordings because array geometry and source mixing differ from surface EMG and EMA; those precedents are compared separately. 18 prior unique studies (11 ECoG or micro-ECoG, 7 EEG, one with simultaneous MEG), 3 [concurrent].

- M05 neural-speech-channel-subset-selection (new). Inclusion rule: the population above; design compared is how the subset is chosen. Ledger counts: slot-filled 7,329 unique studies (M05); pattern match 37 unique studies in the ledger and 410 full-text folders, all years. Among the 18 prior (pattern match): data-driven filter 7, anatomical subset 6 (two from the published imagined-speech EEG a-priori subset table [[12]](#ref-12), [[13]](#ref-13)), single-channel ranking 3, embedded sparse selection 1, forward feature selection with the decoder 1. Surface-EMG and EMA precedents, compared separately: the published EMG electrode-subset table gives search over trained models as the usual approach (10 of 42, pattern match, all years) [[7]](#ref-7), [[8]](#ref-8); EMA sensor-set re-test by the same senior author [[9]](#ref-9). The group's Interspeech 2019 MEG study uses 196 of 204 gradiometers without selection [[14]](#ref-14); its 2020 phrase study [concurrent] uses all 196 usable ones [[11]](#ref-11). Read: [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5), [[9]](#ref-9) (prior); [[6]](#ref-6) (state of the art). From published topic tables: [[8]](#ref-8), [[7]](#ref-7), [[12]](#ref-12), [[13]](#ref-13). Known-item recall 0.71 for the first pattern (7 seeds); the second pattern found both misses.
- M12 neural-speech-channel-selection-validation (new). Inclusion rule: the same population; design compared is whether channel selection is kept off the data that score the decoder. Ledger counts: slot-filled 6,960 unique studies (M12); pattern match 37 unique studies in the ledger and 410 full-text folders, all years. Among the 18 prior (pattern match): a priori anatomical subset 6, no selection for the multivariate decoder 1 [[15]](#ref-15); among the 11 data-driven selectors, kept off scored data 4 (inner loop 1, each training fold 1, inside classifier training 1, separate screening run 1), on scored data and stated 2 (one with a best-of-n null), not stated 5. Read: [[5]](#ref-5), [[10]](#ref-10), [[4]](#ref-4), [[15]](#ref-15), [[2]](#ref-2), [[3]](#ref-3) (prior); [[6]](#ref-6) (state of the art). Known-item recall 0.8 (5 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Dash, D., Wisler, A., Ferrari, P., Davenport, E. M., Maldjian, J., Wang, J. “MEG Sensor Selection for Neural Speech Decoding.” *IEEE Access*, 2020, 8, 182320-182337. doi:[10.1109/ACCESS.2020.3028831](https://doi.org/10.1109/ACCESS.2020.3028831). Target. Author manuscript (PMC7668411) of the published article read. [wiki: pmc-7668411-megsel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7668411-megsel/article.md) [wiki: doi-10.1109-access.2020.3028831](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2020.3028831/article.md) [wiki: pmc-7668411-meg-sensor-selection](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7668411-meg-sensor-selection/article.md)
2. <a id="ref-2"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; best EEG and MEG sensor per subject, internal speech; best-of-n null. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
3. <a id="ref-3"></a>Kellis, S., Miller, K., Thomson, K., Brown, R., House, P., Greger, B. “Decoding spoken words using local field potentials recorded from the cortical surface.” *Journal of Neural Engineering*, 2010, 7(5), 056007. doi:[10.1088/1741-2560/7/5/056007](https://doi.org/10.1088/1741-2560/7/5/056007). Prior; deciding prior for M05 (best five electrodes by accuracy beat all 16). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface) [wiki: pmc-2970568-lfpwords](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2970568-lfpwords/article.md) [wiki: doi-10.1088-1741-2560-7-5-056007](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-5-056007/article.md)
4. <a id="ref-4"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; deciding prior for M12 (sparse selection with nested cross-validation). [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md)
5. <a id="ref-5"></a>Martin, S. “Understanding and Decoding Imagined Speech using Electrocorticographic Recordings in Humans.” *École Polytechnique Fédérale de Lausanne (PhD thesis 7740)*, 2017. doi:[10.5075/epfl-thesis-7740](https://doi.org/10.5075/epfl-thesis-7740). Prior; deciding prior for M05 and M12 (forward sequential selection inside an inner cross-validation loop). [wiki: doi-10.5075-epfl-thesis-7740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5075-epfl-thesis-7740/article.md)
6. <a id="ref-6"></a>Alba Diaz, P. A., Kwon, J., Berstis, K., Weed, M., Ferrari, P., Wang, J. “Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication.” *Frontiers in Human Neuroscience*, 2026, 20, 1925703. doi:[10.3389/fnhum.2026.1925703](https://doi.org/10.3389/fnhum.2026.1925703). State of the art for M05 and M12; same senior author; selection on the training set, chronological test split. [later] [wiki: pmc-13642280-megsensor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensor/article.md) [wiki: pmc-13642280-megopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megopt/article.md) [wiki: pmc-13642280-megsens](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsens/article.md) [wiki: pmc-13642280-megsensors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensors/article.md) [wiki: pmc-13642280-megsensorset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensorset/article.md) [wiki: pmc-13642280-megspk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megspk/article.md)
7. <a id="ref-7"></a>Deng, Y., Heaton, J. T., Meltzner, G. S. “Towards a Practical Silent Speech Recognition System.” *Proc. Interspeech 2014*, 2014, 1164-1168. doi:[10.21437/Interspeech.2014-296](https://doi.org/10.21437/Interspeech.2014-296). Prior; surface-EMG sensor-subset search (cross-signal precedent for M05). [wiki: isca-deng14b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-deng14b_interspeech/article.md)
8. <a id="ref-8"></a>Sridhar, V. K. R., Prasad, R., Natarajan, P. “Mutual Information analysis for feature and sensor subset selection in surface electromyography based speech recognition.” *Proc. Interspeech 2010*, 2010, 1205-1208. doi:[10.21437/Interspeech.2010-377](https://doi.org/10.21437/Interspeech.2010-377). Prior; surface-EMG sensor subset by mutual information (cross-signal precedent for M05). [wiki: isca-sridhar10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10_interspeech/article.md) [wiki: isca-sridhar10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sridhar10/article.md)
9. <a id="ref-9"></a>Wang, J., Hahm, S., Mau, T. “Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition.” *Proc. SLPAT 2015: 6th Workshop on Speech and Language Processing for Assistive Technologies*, 2015, 79-85. doi:[10.18653/v1/W15-5114](https://doi.org/10.18653/v1/W15-5114). Prior; same senior author; EMA sensor set re-tested on a public corpus. [wiki: doi-10.18653-v1-w15-5114](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-w15-5114/article.md)
10. <a id="ref-10"></a>Salari, E., Freudenburg, Z. V., Branco, M. P., Aarnoutse, E. J., Vansteensel, M. J., Ramsey, N. F. “Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity.” *Scientific Reports*, 2019, 9, 14165. doi:[10.1038/s41598-019-50834-5](https://doi.org/10.1038/s41598-019-50834-5). Prior; deciding prior for M12 (electrode selection on the training set of each fold). [wiki: doi-10.1038-s41598-019-50834-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-019-50834-5/article.md) [wiki: pmc-6775133-articulclass](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6775133-articulclass/article.md) [wiki: pmc-6775133-artic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6775133-artic/article.md) [wiki: pmc-6775133-smcartic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6775133-smcartic/article.md)
11. <a id="ref-11"></a>Dash, D., Ferrari, P., Wang, J. “Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals.” *Frontiers in Neuroscience*, 2020, 14, 290. doi:[10.3389/fnins.2020.00290](https://doi.org/10.3389/fnins.2020.00290). Same laboratory and paradigm; all-gradiometer CNN comparison. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals) [wiki: doi-10.3389-fnins.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2020.00290/article.md) [wiki: doi-10.3389-fnhum.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2020.00290/article.md) [wiki: pmc-7154084-megphrases](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7154084-megphrases/article.md)
12. <a id="ref-12"></a>Torres García, A. A., Reyes García, C. A., Villaseñor Pineda, L. “Toward a silent speech interface based on unspoken speech.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2012)*, 2012, 370-373. doi:[10.5220/0003769603700373](https://doi.org/10.5220/0003769603700373). Prior; a-priori four-channel EEG subset. [wiki: doi-10.5220-0003769603700373](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003769603700373/article.md)
13. <a id="ref-13"></a>Chengaiyan, S., Retnapandian, A. S., Anandan, K. “Identification of vowels in consonant–vowel–consonant words from speech imagery based EEG signals.” *Cognitive Neurodynamics*, 2020, 14(1), 1-19. doi:[10.1007/s11571-019-09558-5](https://doi.org/10.1007/s11571-019-09558-5). Prior; a-priori frontal and temporal EEG subset. [wiki: pmc-6974026-vowelcvc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6974026-vowelcvc/article.md) [wiki: doi-10.1007-s11571-019-09558-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s11571-019-09558-5/article.md)
14. <a id="ref-14"></a>Dash, D., Wisler, A., Ferrari, P., Wang, J. “Towards a Speaker Independent Speech-BCI Using Speaker Adaptation.” *Proc. Interspeech 2019*, 2019, 864-868. doi:[10.21437/Interspeech.2019-3109](https://doi.org/10.21437/Interspeech.2019-3109). Prior; same group; all usable gradiometers. [wiki: isca-dash19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dash19_interspeech/article.md)
15. <a id="ref-15"></a>Kern, M., Bert, S., Glanz, O., Schulze-Bonhage, A., Ball, T. “Human motor cortex relies on sparse and action-specific activation during laughing, smiling and speech production.” *Communications Biology*, 2019, 2, 118. doi:[10.1038/s42003-019-0360-3](https://doi.org/10.1038/s42003-019-0360-3). Prior; deciding prior for M12 (no channel preselection before multivariate decoding). [wiki: doi-10.1038-s42003-019-0360-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-019-0360-3/article.md) [wiki: pmc-6435746-sparsemotor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6435746-sparsemotor/article.md)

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
- [`components/M05/neural-speech-channel-subset-selection.csv`](../../components/M05/neural-speech-channel-subset-selection.csv): M05 topic "neural-speech-channel-subset-selection", every candidate paper with its decision (7329 slot-filled, 37 pattern match, usual design in 7, 8 read in full)
- [`components/M12/neural-speech-channel-selection-validation.csv`](../../components/M12/neural-speech-channel-selection-validation.csv): M12 topic "neural-speech-channel-selection-validation", every candidate paper with its decision (6960 slot-filled, 37 pattern match, usual design in 5, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A comparison of oscillatory characteristics in covert speech and speech perception](../a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception/) (2020). Perception-then-covert dyads (M04) and t-CWT band analysis with pseudo-PAC (M06) are standard; evaluation (M12) is behind: no chance level, features chosen on all trials.
- [Brain2Char: a deep architecture for decoding text from brain recordings](../brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/) (2020). Character CTC decoding from ECoG; all changes are standard. The 7.0-10.6% WER relies on repeated sentences, as the authors concede, and unseen sentences average 80% WER.
- [Continuous Silent Speech Recognition using EEG](../continuous-silent-speech-recognition-using-eeg/) (2020). Standard on silent reading (M04) and CTC decoding (M06); 83% WER on 30 sentences repeated in training, with an undisclosed 4-gram LM and no chance baseline, does not show EEG decoding.
- [Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals](../decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals/) (2020). Scalogram CNNs (M06) and ImageNet weights (M03) were new for imagined speech but standard: effects not isolated; 93% imagination sits on a 43.77% pre-stimulus floor (Table 1).
- [Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus](../decoding-spoken-english-from-intracortical-electrode-arrays-in-dorsal-precentral-gyrus/) (2020). 39-phoneme decoding from dorsal Utah arrays (M06) and overt-speech confound controls (M12) are standard: both have read priors, T5 alone carries them, and folds share words.
- [Discriminative Multi-modality Speech Recognition](../discriminative-multi-modality-speech-recognition/) (2020). Enhance-then-AV-recognise (M06) is standard: video used twice predates it (2002, 2013); LRS3 0 dB WER 41.1% to 25.5%, but a lone run, a clean-trained AV baseline and copied baselines.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

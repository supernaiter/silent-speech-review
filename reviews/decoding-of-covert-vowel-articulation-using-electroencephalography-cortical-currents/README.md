# Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents

Natsue Yoshimura, Atsushi Nishimoto, Abdelkader Nasreddine Belkacem, Duk Shin, Hiroyuki Kambara, Takashi Hanakawa, Yasuharu Koike. Frontiers in Neuroscience 10:175, 2016. [doi:10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued trials | Cued trials |  | ● Standard (Participants performed cued tasks; no familiarisation schedule is described.) |
| M02 Teacher signal | Class labels only | Class labels |  | ● Standard (Three labels: /a/, /i/, no-imagery.) |
| M03 Train / calibrate | Own MRI and fMRI prior | Own labelled trials only | 9 of 9 | ● Standard (fMRI prior in 0 of 9 priors (Appendix); own fMRI equals others' fMRI (p = 0.91).) |
| M04 Use-time act | Cued covert /a/, /i/, no-imagery; offline | Cued imagined speech |  | ● Standard (Participants imagine the sound of the heard vowel (Discussion).) |
| M05 Sensing | 32 scalp EEG channels | Scalp EEG or ECoG |  | ● Standard (MRI and fMRI are recorded on another day for the prior.) |
| M06 Decoding | fMRI-prior cortical currents, sparse logistic regression | Sensor-space features | 11 of 11 | ● Standard (Source-space features in 0 of 11 prior speech decoders (Appendix); Group 55.0% against 39.5% for raw sensors; no filtered baseline.) |
| M07 Runtime aids | None; closed set | None (closed set) |  | ● Standard (Highest-probability class.) |
| M08 Output | One of three class labels | Class label |  | ● Standard (Yes/No use is discussed, not built.) |
| M09 Confirmation | None (offline) | None (offline) |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None (offline) |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue-defined labels | Cue-defined labels |  | ● Standard (Heard vowel or white noise defines the label.) |
| M12 Evaluation | Random trial groups; permutation null; no EMG reported | Random trial split | 5 of 7 | ● Standard (Held-out session in 0 of 7 priors, EMG in 1, label-randomization null in 2 (Appendix); Table 1 parameters differ from the text.) |
| M13 Hardware & limits | Offline; per-user MRI and fMRI | Offline |  | ● Standard (Real-time use is argued, not tested.) |

</details>

## Verdict

The paper decodes imagined vowels from EEG cortical currents estimated with an fMRI prior (M06), calibrated per participant with MRI and fMRI (M03) [[1]](#ref-1). M06 is standard: source-space features are new, in 0 of 8 ledger and 0 of 3 cited prior EEG or MEG speech decoders (Appendix), and priors without per-participant selection beat raw 32-channel EEG in 10 participants (Group 55.0%, LOOgroup 48.8%, sensors 39.5%; chance 33.3%), but no spatially filtered sensor baseline is run. M03 is standard: own fMRI alone gains no accuracy over other participants' fMRI (48.5% against 48.8%, p = 0.91). M12 is standard; the headline 58.5% is a per-participant best whose Table 1 parameters disagree with the text. Unsupported: that current estimation, not the label-contrast fMRI prior, drives the gain, and the untested two-class 82.5% and 87.7%.

## Against the field, component by component

### M06 Representation: fMRI-prior cortical currents instead of sensor signals

**Usual approach:** All 8 ledger and 3 cited prior scalp-EEG or MEG speech decoders used sensor-space features (pattern match, Appendix): 16 sensors [[2]](#ref-2), blind-source components [[3]](#ref-3), four channels [[4]](#ref-4), common spatial patterns in the same lab [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7).

**State of the art:** [later] Zhang et al. (2026) classify five covert phrases from source-localized EEG at 27.26 ± 6.97% (SD), 57 participants, chance 20% [[8]](#ref-8); classes differ, so no ranking follows.

The Appendix count supports "the first demonstration of covert vowel articulation classification using EEG cortical currents" (§ Conclusion). Cortical currents were already decoded for movement, muscle activity, vision and attention [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12). All four fMRI-prior conditions beat sensors (p ≤ 0.0024, permutation) [[1]](#ref-1), but only raw channels, not a spatial filter such as CSP. New, benefit over usual practice unshown. Verdict: standard.

### M03 Calibration: per-participant fMRI prior

**Usual approach:** All 7 prior imagined-speech decoders calibrate from labelled trials alone (pattern match, Appendix); here MRI, fMRI and tuned prior weights are added.

**State of the art:** [later] Zhang et al. (2026) use head models without an fMRI prior; held-out participants stay at chance, 20.56% [[8]](#ref-8).

LOOgroup (others' fMRI) and Unc001 (own fMRI) do not differ (p = 0.91); Group, adding own fMRI to the pool, against LOOgroup gives p = 0.065 [[1]](#ref-1). fMRI and EEG came from different days and protocols (§ Methods). New (0 of 9 priors, Appendix), benefit unshown. Verdict: standard.

### M12 Evaluation: source-versus-sensor protocol and selection

**Usual approach:** Of 7 prior decoders, 5 name random-trial or k-fold splits, 0 a held-out session, 1 EMG during covert speech [[2]](#ref-2), 2 a label-randomization null for accuracy [[13]](#ref-13), [[14]](#ref-14) (pattern match, Appendix). The paper pools 10 sessions into random folds and permutes labels 10,000 times.

**State of the art:** [later] Zhang et al. (2026) hold out blocks, rerun cross-validation under permuted labels (chance 20.01%) and test held-out participants [[8]](#ref-8).

Nested selection over nine pairs for sources is stricter than the sensors' plain 5 × 10-fold (§ Methods); the risk lies in Bestcond, each participant's best, and in m0 = 10, γ0 = 1 picked on pooled accuracy. Table 1 gives other pairs for 8 of 10 participants and, for 3, unequal thresholds outside the stated search; the authors concede a need for "parameter tuning at the individual level" (§ Discussion). Group (55.0%; against Bestcond p = 0.39) carries the claim. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued trials | Cued trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Own MRI and fMRI prior | Own labelled trials only (pattern match 9) | Head models without fMRI prior; held-out participants at chance (2026) [[8]](#ref-8) | standard |
| M04 Use-time action | Cued covert /a/, /i/, no-imagery; offline | Cued imagined speech | – | standard |
| M05 Sensors | 32 scalp EEG channels | Scalp EEG or ECoG | – | standard |
| M06 Processing and decoding | fMRI-prior cortical currents, sparse logistic regression | Sensor-space features (pattern match 11) | Source-localized EEG, 5 phrases, 27.26%, chance 20% (2026) [[8]](#ref-8) | standard |
| M07 Lexicon and LM | None; closed set | None (closed set) | – | standard |
| M08 Output | One of three class labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None (offline) | – | not applicable |
| M10 Correction | None (offline) | None (offline) | – | not applicable |
| M11 Reference construction | Cue-defined labels | Cue-defined labels | – | standard |
| M12 Evaluation | Random trial groups; permutation null; no EMG reported | Random trial split (pattern match 5) | Block-wise CV, within-block permutation, held-out participants (2026) [[8]](#ref-8) | standard |
| M13 Device and cost | Offline; per-user MRI and fMRI | Offline | – | standard |

## Where the claims outrun the evidence

- Every source condition has a prior from /a/ against /i/ fMRI contrasts of six heard repetitions per trial (§ Methods; Table 1), so "accuracy increases using EEG cortical currents likely could not be attributed to increased data dimensionality but rather to meaningful information being extracted by EEG cortical current estimation" (§ Results) is not split from a label-informed, partly perceptual prior.
- RandLOOgroup (35.7%) shuffles labels: it shows labels are needed, not that more labelled features add no accuracy; vertex count tracks accuracy (R = 0.73, § Discussion), and the authors propose more vertices.
- "comparable to existing findings using semi-invasive ECoG" (§ Conclusion) compares other class sets, patient electrode-wise analyses and chance levels, with no number.
- Two-class 82.5% and 87.7% meet a 70% threshold "deemed sufficient for real-time application" (§ Discussion) without protocol, chance test or online session.
- /a/ and /i/ follow different heard vowels, the control white noise (§ Methods); participants "imagine the sound of the vowel speech they heard" (§ Discussion); the 1.0 to 2.0 s window removes evoked potentials, not auditory imagery; no EMG is reported.

## What the field needs next

- M06: the same folds through an fMRI-free inverse and a sensor-space spatial filter; the authors ask for more accuracy and syllables (§ Discussion).
- M03: group or template priors against own fMRI in more people.
- M12: session-held-out tests, EMG during the covert task, Bestcond chosen in inner folds [[8]](#ref-8).

## Questions for the authors

- Were Bestcond settings chosen on inner folds or test accuracy, why do Table 1 rows differ from m0 = 10, γ0 = 1, and did Unc001 use that pair?
- Were labels permuted per trial with cross-validation rerun, or across participant means?
- What protocol, chance level and test produced 82.5% and 87.7%?

## Appendix: literature search

Setting: decoders of imagined, covert or inner speech from electrophysiological recordings (scalp EEG, MEG, ECoG, depth, intracortical), the population of the published M12 test-partition table, for M03 and M12. M06 widens it to scalp-EEG and MEG decoders of any speech task, because an inverse model applies only to extracranial recordings and a source-space speech decoder could come from perception work. Target first public 2016-05; prior before 2015-11, [concurrent] 2015-11 to 2016-11.

**M06 noninvasive-speech-decoding-source-space-features** (new topic). Inclusion rule: scalp-EEG or MEG decoders of speech units (phonemes, syllables, vowels, words, including perceived speech); design compared: anatomical source-space features (inverse solution on a head model) against sensor-space features (channels, spatial filters or statistical components); ECoG, intracortical, encoding-only analyses, ERP studies without a classifier, reviews and toolboxes excluded; versions once. Decoders of word meaning or sentence comprehension are left out because their classes are meanings, while the target's claim concerns spoken units. Ledger counts: slot-filled 7,345 unique studies; pattern match 655 unique studies (886 folders). At target time: 8 ledger prior decoders (Suppes 1997 and 1999, Deng 2010, Torres-Garcia 2012, perceived-speech EEG decoders of 2013 and 2015, Brumberg 2015, an MEG sound decoder of 2015) plus 3 cited in the target's Introduction with no ledger folder, described by title and the target's account: [[5]](#ref-5) (same lab, common spatial patterns), [[6]](#ref-6) (perceived vowels), [[7]](#ref-7) (imagined Chinese characters); Lopez-Gordo 2012, also cited, is excluded as an auditory-attention BCI. Source-space features 0 of 11; sensor-space or blind-source features 11 (pattern match, 0 unclassified). Full-text pattern over the whole wiki (EEG or MEG, a source-space term, a speech-unit term and a decoding term): 420 folders beyond the ledger; all 15 before 2015-11 read, none a source-space speech decoder (perception, ERP and ECoG analyses, reviews, a movement decoder, an attended-speaker decoder); recall sample of 30 (seed 7), 1 before 2015-11, a perception study. All years: source-space term 153 of 655 (mention count, upper bound); fMRI-informed source-prior term 3 unique studies: the target (two folders), one review, and a 2026 MEG study matched only by a reference-list title. Read: [[2]](#ref-2) (Methods), [[3]](#ref-3) (Sec. 2.2), [[4]](#ref-4) (Sec. 2.1), [[15]](#ref-15) (Methods, outside the decoder population), [[8]](#ref-8) (Results). Named by citation: [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12). Known-item recall 1.0 (2 of 2: the 2013 MEG source analysis and the 2026 source-localized decoder; the target is not a seed).

**M03 imagined-speech-decoder-neuroimaging-prior-calibration** (new topic). Inclusion rule: the electrophysiological population above; design compared: calibration from labelled trials alone against a neuroimaging prior (fMRI prior, group or other-participant prior); imaging used only to localise implanted electrodes does not count. Ledger counts: slot-filled 1,526 unique studies; pattern match 309 unique studies (460 folders). At target time: 7 ledger prior decoders (3 scalp EEG, 4 ECoG) plus 2 cited scalp-EEG decoders ([[5]](#ref-5), [[7]](#ref-7), by title and the target's account); per-participant training term 7 of 7, fMRI prior 0 of 9, group or other-participant prior 0 of 9 (pattern match, 0 unclassified). Full-text pattern over the whole wiki (EEG, MEG or ECoG, an imagined-speech term, and an fMRI-informed, hierarchical or group prior term): 12 folders beyond the ledger, all read: the target (two folders), a 2011 intracortical phoneme decoder without a decoder prior (two folders), and later work or reviews. All years: fMRI-prior term 1 (the target), individual head-model term 9 (mention count). Read: [[2]](#ref-2), [[3]](#ref-3), [[8]](#ref-8) (Fig. 1, Results).

**M12 imagined-speech-neural-test-partition-and-artifact-controls** (published topic table, reused and appended). Inclusion rule: the same population; design compared: test partition, EMG during the covert task, and the accuracy null. Ledger counts: slot-filled 6,960 unique studies; pattern match 309 unique studies (460 folders). At target time, 7 ledger prior: random-trial or k-fold term 5, held-out-session term 0, held-out-subject term 4, chance term 7, EMG during the covert task 1 (read), label-randomization null for accuracy 2 (read: [[13]](#ref-13) Sec. 2.6, per-electrode accuracy; [[14]](#ref-14) Statistics, identification rank); cited [[5]](#ref-5) and [[7]](#ref-7) known by citation only; [concurrent] 2. Read: [[2]](#ref-2) (Results, EMG data), [[8]](#ref-8) (Results). Known-item recall of the published table 1.0 (2 of 2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Target. [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
2. <a id="ref-2"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965–14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; sensor-level recognition from 16 EEG sensors; EMG recorded during the speech conditions. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
3. <a id="ref-3"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; blind-source (SOBI) components without a head model; tested against chance. [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
4. <a id="ref-4"></a>Torres García, A. A., Reyes García, C. A., Villaseñor Pineda, L. “Toward a silent speech interface based on unspoken speech.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2012)*, 2012, 370–373. doi:[10.5220/0003769603700373](https://doi.org/10.5220/0003769603700373). Prior; four channels of a 14-channel headset; per-subject 10-fold cross-validation. [wiki: doi-10.5220-0003769603700373](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003769603700373/article.md)
5. <a id="ref-5"></a>DaSalla, C. S., Kambara, H., Sato, M., Koike, Y. “Single-trial classification of vowel speech imagery using common spatial patterns.” *Neural Networks*, 2009, 22(9), 1334–1339. doi:[10.1016/j.neunet.2009.05.008](https://doi.org/10.1016/j.neunet.2009.05.008). Prior, same lab as the target; named by citation in the target's Introduction; no wiki folder; EEG vowel-imagery decoder with common spatial patterns (sensor-space spatial filter, by title).
6. <a id="ref-6"></a>Hausfeld, L., De Martino, F., Bonte, M., Formisano, E. “Pattern analysis of EEG responses to speech and voice: Influence of feature grouping.” *NeuroImage*, 2012, 59(4), 3641–3651. doi:[10.1016/j.neuroimage.2011.11.056](https://doi.org/10.1016/j.neuroimage.2011.11.056). Prior; named by citation in the target's Introduction; no wiki folder; EEG decoder of perceived vowels.
7. <a id="ref-7"></a>Wang, L., Zhang, X., Zhong, X., Zhang, Y. “Analysis and classification of speech imagery EEG for BCI.” *Biomedical Signal Processing and Control*, 2013, 8(6), 901–908. doi:[10.1016/j.bspc.2013.07.011](https://doi.org/10.1016/j.bspc.2013.07.011). Prior; named by citation in the target's Introduction; no wiki folder; imagined-speech EEG decoder.
8. <a id="ref-8"></a>Zhang, W., Jiang, M., Teo, K. A. C., Bhuvanakantham, R., Guo, Z., Zhang, S., et al. “Spatiotemporal encoding signatures of covert speech revealed by source-localized EEG and fMRI.” *Communications Biology*, 2026. doi:[10.1038/s42003-026-11102-1](https://doi.org/10.1038/s42003-026-11102-1). [later]; state of the art for M03, M06 and M12: source-localized EEG with individual head models, block-wise cross-validation, permutation null and a held-out-participant test. [later] [wiki: commsbio-11102-covtsig](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/commsbio-11102-covtsig/article.md)
9. <a id="ref-9"></a>Toda, A., Imamizu, H., Kawato, M., Sato, M. “Reconstruction of two-dimensional movement trajectories from selected magnetoencephalography cortical currents by combined sparse Bayesian methods.” *NeuroImage*, 2011, 54, 892–905. doi:[10.1016/j.neuroimage.2010.09.057](https://doi.org/10.1016/j.neuroimage.2010.09.057). Prior outside speech; named by citation in the target's reference list; MEG cortical currents decoded for movement.
10. <a id="ref-10"></a>Yoshimura, N., DaSalla, C. S., Hanakawa, T., Sato, M., Koike, Y. “Reconstruction of flexor and extensor muscle activities from electroencephalography cortical currents.” *NeuroImage*, 2012, 59, 1324–1337. doi:[10.1016/j.neuroimage.2011.08.029](https://doi.org/10.1016/j.neuroimage.2011.08.029). Same-group prior outside speech; named by citation in the target's reference list; EEG cortical currents with an fMRI prior decoded for muscle activity.
11. <a id="ref-11"></a>Shibata, K., Yamagishi, N., Goda, N., Yoshioka, T., Yamashita, O., Sato, M., et al. “The Effects of Feature Attention on Prestimulus Cortical Activity in the Human Visual System.” *Cerebral Cortex*, 2008, 18(7), 1664–1675. doi:[10.1093/cercor/bhm194](https://doi.org/10.1093/cercor/bhm194). Prior outside speech; named by citation in the target's Introduction; hierarchical-prior cortical currents applied to visual processing.
12. <a id="ref-12"></a>Morioka, H., Kanemura, A., Morimoto, S., Yoshioka, T., Oba, S., Kawanabe, M., et al. “Decoding spatial attention by using cortical currents estimated from electroencephalography with near-infrared spectroscopy prior information.” *NeuroImage*, 2014, 90, 128–139. doi:[10.1016/j.neuroimage.2013.12.035](https://doi.org/10.1016/j.neuroimage.2013.12.035). Prior outside speech; named by citation in the target's reference list; source of the prior-weight method the target follows.
13. <a id="ref-13"></a>Pei, X., Barbour, D. L., Leuthardt, E. C., Schalk, G. “Decoding vowels and consonants in spoken and imagined words using electrocorticographic signals in humans.” *Journal of Neural Engineering*, 2011, 8(4), 046028. doi:[10.1088/1741-2560/8/4/046028](https://doi.org/10.1088/1741-2560/8/4/046028). Prior; ECoG; random-label randomization test for per-electrode accuracy (Sec. 2.6). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h) [wiki: pmc-3772685-vowelcons](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3772685-vowelcons/article.md) [wiki: doi-10.1088-1741-2560-8-4-046028](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-4-046028/article.md)
14. <a id="ref-14"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Prior; ECoG; label-shuffling randomization test for identification rank. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md)
15. <a id="ref-15"></a>Zion Golumbic, E., Cogan, G. B., Schroeder, C. E., Poeppel, D. “Visual Input Enhances Selective Speech Envelope Tracking in Auditory Cortex at a "Cocktail Party".” *The Journal of Neuroscience*, 2013, 33(4), 1417–1426. doi:[10.1523/JNEUROSCI.3675-12.2013](https://doi.org/10.1523/JNEUROSCI.3675-12.2013). Prior outside the decoder population; MEG response functions repeated in source space; no classifier of speech units. [wiki: doi-10.1523-jneurosci.3675-12.2013](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1523-jneurosci.3675-12.2013/article.md)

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
- [`components/M03/imagined-speech-decoder-neuroimaging-prior-calibration.csv`](../../components/M03/imagined-speech-decoder-neuroimaging-prior-calibration.csv): M03 topic "imagined-speech-decoder-neuroimaging-prior-calibration", every candidate paper with its decision (1526 slot-filled, 309 pattern match, usual design in 7, 4 read in full)
- [`components/M06/noninvasive-speech-decoding-source-space-features.csv`](../../components/M06/noninvasive-speech-decoding-source-space-features.csv): M06 topic "noninvasive-speech-decoding-source-space-features", every candidate paper with its decision (7345 slot-filled, 655 pattern match, usual design in 8, 6 read in full)
- [`components/M12/imagined-speech-neural-test-partition-and-artifact-controls.csv`](../../components/M12/imagined-speech-neural-test-partition-and-artifact-controls.csv): M12 topic "imagined-speech-neural-test-partition-and-artifact-controls", every candidate paper with its decision (6960 slot-filled, 309 pattern match, usual design in 14, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS](../fully-implanted-brain-computer-interface-in-a-locked-in-patient-with-als/) (2016). Skin-closed ECoG implant used at home without investigators (M13): standard, one user, skin-closed telemetry predates it; main-text 89% spelling accuracy pools inactive steps, no chance level.
- [Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity](../neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human/) (2016). ASR decoding (M06) and phoneme LM (M07) on heard-speech ECoG: standard, with ECoG precedents of 2015. Electrodes chosen on the test set (M12); LM effect not isolated from smoothing.
- [Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces](../real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces/) (2016). Closed-loop EMA synthesis (M06) and linear speaker calibration (M03) extend the authors' uncited one-speaker 2015 pilot to four speakers; closed-loop output is scored only by forced choice (M12).
- [Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram](../vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram/) (2016). ELM decoder (M06) is standard: new to imagined-speech EEG but beats an at-chance SVM and LDA (by ~2 points); evaluation (M12) is behind: no test against chance, which 3 of 4 priors ran.
- [Word pair classification during imagined speech using direct brain recordings](../word-pair-classification-during-imagined-speech-using-direct-brain-recordings/) (2016). Whole-word output (M08) is new only to intracranial recordings (Suppes 1997, EEG/MEG); DTW kernel (M06) gain unshown; imagery window confounded by heard and upcoming overt word.
- [High performance communication by people with paralysis using an intracortical brain-computer interface](../high-performance-communication-by-people-with-paralysis-using-an-intracortical-brain-computer-interf/) (2017). ReFIT-KF + HMM click (M06) and ccpm/bitrate protocol (M12) are standard for 2017; 1.4-4.2x record gains are cross-study and the HMM is never isolated; later decoders reach 110 chars/min.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

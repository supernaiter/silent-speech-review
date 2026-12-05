# Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents

Natsue Yoshimura, Atsushi Nishimoto, Abdelkader Nasreddine Belkacem, Duk Shin, Hiroyuki Kambara, Takashi Hanakawa, Yasuharu Koike. Frontiers in Neuroscience 10:175, 2016. [doi:10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175)

## Verdict

The paper decodes imagined speech from EEG cortical currents estimated with an fMRI prior (M06), adding a per-participant MRI and fMRI calibration (M03) [[1]](#ref-1). M06 is ahead for speech decoding: source-space features appear in 0 of 8 prior EEG or MEG speech decoders (Appendix), and priors with no per-participant selection beat 32-channel sensor EEG in 10 participants, Group 55.0% and LOOgroup 48.8% against 39.5% (three classes, chance 33.3%). M03 is standard: a prior from the other nine participants matches the participant's own fMRI prior (48.8% against 48.5%, p = 0.91). M12 is standard for 2016, but the headline 58.5% is a per-participant best whose parameters in Table 1 disagree with the text. Unsupported: that the gain comes from current estimation rather than from a label-contrast fMRI prior, and the two-class 82.5% and 87.7%, which have no stated protocol or chance test.

## Against the field, component by component

### M06 Representation: fMRI-prior cortical currents instead of sensor signals

**Usual approach:** All 8 prior scalp-EEG or MEG speech decoders used sensor-space features (pattern match, Appendix): 16 EEG sensors [[2]](#ref-2), blind-source components with no head model [[3]](#ref-3), four a-priori channels [[4]](#ref-4).

**State of the art:** [later] Zhang et al. (2026) classify five covert phrases from source-localized EEG (individual head models, sLORETA, no fMRI prior) at 27.26 ± 6.97% (SD), 57 participants, block-wise cross-validation, chance 20% [[5]](#ref-5); classes, task and cross-validation unit differ, so no ranking follows.

The one source analysis among read priors has no classifier [[6]](#ref-6). Cortical currents were already decoded for movement, muscle activity (the first author, 2012) and attention [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9); the advance is the transfer to speech. Against sensors, Group gains 15.5 points (+39% relative) and LOOgroup 9.3 points (+24%) (inference); all four fMRI-prior conditions beat sensors at p ≤ 0.0024 (permutation) [[1]](#ref-1). Verdict: ahead, for speech decoding.

### M03 Calibration: per-participant fMRI prior

**Usual approach:** All 7 prior electrophysiological imagined-speech decoders calibrate from the participant's own labelled trials with no neuroimaging prior (pattern match, Appendix); here structural MRI, a three-run fMRI session on another day and tuned prior weights are added.

**State of the art:** [later] Zhang et al. (2026) use individual head models without an fMRI prior; their held-out-participant decoder stays at chance, 20.56% [[5]](#ref-5). Per-user EEG calibration remains necessary; per-user fMRI is not shown to be.

LOOgroup (other participants' fMRI) and Unc001 (own fMRI, same threshold) do not differ (p = 0.91); Group against LOOgroup gives p = 0.065 [[1]](#ref-1). The authors note fMRI and EEG came from different days and protocols (§ Methods). The design is new (0 of 7 priors, Appendix), its benefit unshown. Verdict: standard.

### M12 Evaluation: source-versus-sensor protocol and selection

**Usual approach:** Of 7 prior decoders, 5 name random-trial or k-fold splits, 0 a held-out session, 1 recorded EMG during covert speech [[2]](#ref-2), 0 a permutation null for accuracy (pattern match, Appendix). The paper pools 10 sessions into random trial groups and tests chance by 10,000 label permutations.

**State of the art:** [later] Zhang et al. (2026) hold out blocks, permute labels within block with the cross-validation rerun (empirical chance 20.01%), and test held-out participants [[5]](#ref-5).

Sources are scored by nested cross-validation over nine hyper-parameter pairs, sensors by plain 5 × 10-fold without a spatial filter (§ Methods). Bestcond is each participant's best result; Table 1 lists hyper-parameters other than the text's m0 = 10, γ0 = 1 for 8 of 10 participants and unequal area and activity thresholds for 3. Group (55.0%; against Bestcond p = 0.39) carries the claim. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued trials | Cued trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Own MRI and fMRI prior; prior weights tuned | Own labelled trials only (pattern match 7) | Head models without fMRI prior; held-out participants at chance (2026) [[5]](#ref-5) | standard |
| M04 Use-time action | Cued covert /a/, /i/, no-imagery; offline | Cued imagined speech | – | standard |
| M05 Sensors | 32 scalp EEG channels | Scalp EEG or ECoG | – | standard |
| M06 Processing and decoding | fMRI-prior cortical currents, sparse logistic regression | Sensor-space features (pattern match 8) | Source-localized EEG, 5 phrases, 27.26%, chance 20% (2026) [[5]](#ref-5) | ahead |
| M07 Lexicon and LM | None; closed set | None (closed set) | – | standard |
| M08 Output | One of three class labels | Class label | – | standard |
| M09 Confirmation | None (offline) | None (offline) | – | not applicable |
| M10 Correction | None (offline) | None (offline) | – | not applicable |
| M11 Reference construction | Cue-defined labels | Cue-defined labels | – | standard |
| M12 Evaluation | Random trial groups; nested CV for sources only; permutation null; no EMG | Random trial split (pattern match 5) | Block-wise CV, within-block permutation, held-out participants (2026) [[5]](#ref-5) | standard |
| M13 Device and cost | Offline; per-user MRI and fMRI | Offline | – | standard |

## Where the claims outrun the evidence

- Every source condition has an fMRI prior from /a/ > /i/ and /i/ > /a/ contrasts and none omits it (Table 1), so "meaningful information being extracted by EEG cortical current estimation" (§ Results) is not split from a label-informed spatial prior.
- RandLOOgroup (35.7%), added to test dimensionality (§ Methods), only shuffles labels; vertex count tracks accuracy (R = 0.73, p = 0.016, § Discussion).
- "comparable to existing findings using semi-invasive ECoG" (§ Conclusion) uses other tasks.
- The two-class 82.5% and 87.7% are set against a 70% threshold "deemed sufficient for real-time application" (§ Discussion) without protocol or chance test, and no online session is run.
- /a/ and /i/ follow different heard vowels and participants "imagine the sound of the vowel speech they heard" (§ Discussion); the 1.0 to 2.0 s window removes evoked potentials, not auditory imagery, and no EMG was recorded.

## What the field needs next

- M06: the same trials through an fMRI-free inverse and a sensor-space spatial filter on the same folds.
- M03: group or template priors against own fMRI in more people.
- M12: session-held-out tests, EMG during the covert task, and Bestcond chosen in inner folds [[5]](#ref-5).

## Questions for the authors

- Were Bestcond settings chosen on inner validation folds or on test accuracy, and why do Table 1 rows differ from m0 = 10, γ0 = 1?
- Were labels permuted per trial, rerunning cross-validation, or across participant means?
- What protocol, chance level and test produced 82.5% and 87.7%?

## Appendix: literature search

Setting: decoders of imagined, covert or inner speech from electrophysiological recordings (scalp EEG, MEG, ECoG, depth, intracortical), the population of the published M12 test-partition table, for M03 and M12. M06 widens it to scalp-EEG and MEG decoders of any speech task, because an inverse model applies only to extracranial recordings and a source-space speech decoder could come from perception work. Target first public 2016-05; prior before 2015-11, [concurrent] 2015-11 to 2016-11.

**M06 noninvasive-speech-decoding-source-space-features** (new topic). Inclusion rule: scalp-EEG or MEG decoders of speech units; design compared: anatomical source-space features (inverse solution on a head model) against sensor-space features (channels or statistical components); ECoG, intracortical, encoding-only analyses, ERP studies without a classifier, reviews and toolboxes excluded; versions once. Ledger counts: slot-filled 7,345 unique studies; pattern match 655 unique studies (886 folders). At target time: 8 prior decoders (Suppes 1997 and 1999, Deng 2010, Torres-Garcia 2012, perceived-speech EEG decoders of 2013 and 2015, Brumberg 2015, an MEG sound decoder of 2015); source-space features 0 of 8, sensor-space or blind-source features 8 (pattern match, 0 unclassified). All years: source-space term 153 of 655 (mention count, upper bound); fMRI-informed source-prior term 3 (the target, one MEG study, one review). Read: [[2]](#ref-2) (Methods), [[3]](#ref-3) (Sec. 2.2), [[4]](#ref-4) (Sec. 2.1), [[6]](#ref-6) (Methods, outside the decoder population), [[5]](#ref-5) (Results). Named by citation: [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9). Known-item recall 1.0 (1 of 1).

**M03 imagined-speech-decoder-neuroimaging-prior-calibration** (new topic). Inclusion rule: the electrophysiological population above; design compared: calibration from labelled trials alone against a neuroimaging prior (fMRI prior, group or other-participant prior); imaging used only to localise implanted electrodes does not count. Ledger counts: slot-filled 1,526 unique studies; pattern match 309 unique studies (460 folders). At target time: 7 prior decoders (3 scalp EEG, 4 ECoG); per-participant training term 7 of 7, fMRI prior 0, group or other-participant prior 0 (pattern match, 0 unclassified). All years: fMRI-prior term 1 (the target), individual head-model term 9 (mention count). Read: [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5) (Fig. 1, Results).

**M12 imagined-speech-neural-test-partition-and-artifact-controls** (published topic table, reused and appended). Inclusion rule: the same population; design compared: test partition, EMG during the covert task, and the accuracy null. Ledger counts: slot-filled 6,960 unique studies; pattern match 309 unique studies (460 folders). At target time, 7 prior: random-trial or k-fold term 5, held-out-session term 0, held-out-subject term 4, chance term 7, EMG during the covert task 1 (read), accuracy permutation null 0 (the one reshuffling term among the priors tests electrode-map overlap); [concurrent] 2. Read: [[2]](#ref-2) (Results, EMG data), [[5]](#ref-5) (Results). Known-item recall of the published table 1.0 (2 of 2).

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents.bib](decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents.bib).

1. <a id="ref-1"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Target. [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
2. <a id="ref-2"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965–14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; sensor-level recognition from 16 EEG sensors; EMG recorded during the speech conditions. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
3. <a id="ref-3"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; blind-source (SOBI) components without a head model; tested against chance. [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
4. <a id="ref-4"></a>Torres García, A. A., Reyes García, C. A., Villaseñor Pineda, L. “Toward a silent speech interface based on unspoken speech.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2012)*, 2012, 370–373. doi:[10.5220/0003769603700373](https://doi.org/10.5220/0003769603700373). Prior; four channels of a 14-channel headset; per-subject 10-fold cross-validation. [wiki: doi-10.5220-0003769603700373](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003769603700373/article.md)
5. <a id="ref-5"></a>Zhang, W., Jiang, M., Teo, K. A. C., Bhuvanakantham, R., Guo, Z., Zhang, S., et al. “Spatiotemporal encoding signatures of covert speech revealed by source-localized EEG and fMRI.” *Communications Biology*, 2026. doi:[10.1038/s42003-026-11102-1](https://doi.org/10.1038/s42003-026-11102-1). [later]; state of the art for M03, M06 and M12: source-localized EEG with individual head models, block-wise cross-validation, permutation null and a held-out-participant test. [later] [wiki: commsbio-11102-covtsig](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/commsbio-11102-covtsig/article.md)
6. <a id="ref-6"></a>Zion Golumbic, E., Cogan, G. B., Schroeder, C. E., Poeppel, D. “Visual Input Enhances Selective Speech Envelope Tracking in Auditory Cortex at a "Cocktail Party".” *The Journal of Neuroscience*, 2013, 33(4), 1417–1426. doi:[10.1523/JNEUROSCI.3675-12.2013](https://doi.org/10.1523/JNEUROSCI.3675-12.2013). Prior outside the decoder population; MEG response functions repeated in source space; no classifier of speech units. [wiki: doi-10.1523-jneurosci.3675-12.2013](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1523-jneurosci.3675-12.2013/article.md)
7. <a id="ref-7"></a>Toda, A., Imamizu, H., Kawato, M., Sato, M. “Reconstruction of two-dimensional movement trajectories from selected magnetoencephalography cortical currents by combined sparse Bayesian methods.” *NeuroImage*, 2011, 54, 892–905. doi:[10.1016/j.neuroimage.2010.09.057](https://doi.org/10.1016/j.neuroimage.2010.09.057). Prior outside speech; named by citation in the target's reference list; MEG cortical currents decoded for movement.
8. <a id="ref-8"></a>Yoshimura, N., DaSalla, C. S., Hanakawa, T., Sato, M., Koike, Y. “Reconstruction of flexor and extensor muscle activities from electroencephalography cortical currents.” *NeuroImage*, 2012, 59, 1324–1337. doi:[10.1016/j.neuroimage.2011.08.029](https://doi.org/10.1016/j.neuroimage.2011.08.029). Same-group prior outside speech; named by citation in the target's reference list; EEG cortical currents with an fMRI prior decoded for muscle activity.
9. <a id="ref-9"></a>Morioka, H., Kanemura, A., Morimoto, S., Yoshioka, T., Oba, S., Kawanabe, M., et al. “Decoding spatial attention by using cortical currents estimated from electroencephalography with near-infrared spectroscopy prior information.” *NeuroImage*, 2014, 90, 128–139. doi:[10.1016/j.neuroimage.2013.12.035](https://doi.org/10.1016/j.neuroimage.2013.12.035). Prior outside speech; named by citation in the target's reference list; source of the prior-weight method the target follows.

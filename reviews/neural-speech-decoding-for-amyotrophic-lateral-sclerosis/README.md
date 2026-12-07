# Neural Speech Decoding for Amyotrophic Lateral Sclerosis

Dash D, Ferrari P, Hernandez A, Heitzman D, Austin SG, Wang J. Proc. Interspeech 2020, 2020. [doi:10.21437/Interspeech.2020-3071](https://doi.org/10.21437/Interspeech.2020-3071)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued reading, 1-s imagination, then overt speech | Prompted imagined or overt speech |  | ● Standard (Same group paradigm.) |
| M02 Teacher signal | Five AAC phrase labels | Class-label supervision |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Subject-dependent; Bayesian-optimized hyperparameters | Within-subject training |  | ● Standard (Tuning data not stated.) |
| M04 Use-time act | 1-s imagined or prepared phrase, then overt speech | Cued imagined speech |  | ● Standard (Imagery and preparation not separated.) |
| M05 Sensing | 196 gradiometers, Elekta TRIUX, two sites | MEG or EEG |  | ● Standard (Site per group not stated.) |
| M06 Decoding | Band power in 7 bands, PCA, 7 shallow classifiers | Hand-crafted features, shallow classifier |  | ● Standard (Same group lineage.) |
| M07 Runtime aids | None (closed set) | No lexicon |  | – Not applicable (Closed set.) |
| M08 Output | Phrase class | Class label |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline | None |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue-timed segments; 25% of trials rejected | Cue labels |  | ● Standard (Rejection per group not given.) |
| M12 Evaluation | 5-fold within-subject CV and 48/12 sequential split; theoretical 20% chance only | Within-subject trial split, 25 of 32 prior | 25 of 32 | ● Standard (No stated test; best accuracies exceed the binomial bound.) |
| M13 Hardware & limits | 3 mild-ALS patients and 7 controls, laboratory MEG, one session | Intact speech, 30 of 32 prior | 30 of 32 | ● Standard (Implanted decoding in locked-in speech predates it.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes who is decoded (M13), three people with mild ALS beside seven controls, and keeps the group's healthy-speaker pipeline [[2]](#ref-2), [[3]](#ref-3). M13 is standard: 30 of 32 prior decoders of imagined or attempted speech recorded intact speakers, but the other 2 decoded attempted speech of a man with locked-in syndrome from an implanted electrode [[4]](#ref-4), [[5]](#ref-5), so the first-demonstration claim (Abstract; Sec. 5) fails as worded; non-invasive decoding in such patients is new (Appendix). Evaluation (M12) is standard: significance above a theoretical 20% is asserted without a stated test, unlike earlier implanted decoders [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), but the best accuracies would pass one (inference); pooled ALS results and best-of-seven classifier choice are the weak points. The patient-control gap is confounded by posture and fatigue, which the authors raise (Fig. 1; Sec. 4), and by age (Sec. 2; inference).

## Against the field, component by component

### M13 Participants and device: speech-impaired users in laboratory MEG

**Usual approach:** 30 of 32 prior decoders recorded people with intact speech (pattern match, Appendix), as did the group's own MEG studies [[2]](#ref-2), [[3]](#ref-3). The paper adds three people with ALS whose speech was above 90% intelligible but as slow as 132 words per minute, against about 200 for controls (Sec. 2).

**State of the art:** The best decoding in ALS uses four intracortical arrays in a man with severe dysarthria: 99.6% word accuracy online with a language model, 50-word vocabulary, on day 1 after 30 minutes of attempted-speech training data [[8]](#ref-8) ([later], 2024). It sets a ceiling for the population, not a gap to non-invasive five-phrase classification.

Against the authors' statement that earlier studies "are limited to typical speakers with no communication disorders" (Sec. 1), a man with locked-in syndrome after a brainstem stroke drove a vowel synthesizer online (hit rate 45% to 70%) [[4]](#ref-4), and his attempted phonemes were classified at 16 to 21% for 38 classes against 2.6% chance [[5]](#ref-5). None of the 25 non-invasive priors recorded speech-impaired participants (Appendix), so the defensible claim is first non-invasive phrase decoding in ALS. The authors note mild patients (Sec. 2) and call for locked-in patients and more sessions (Sec. 5). Verdict: standard; the departure has an implanted prior, and the extension rests on three patients in one session.

### M12 Evaluation: chance reference and the patient-control comparison

**Usual approach:** 25 of 32 prior decoders name within-subject k-fold, leave-one-out or random splits (pattern match), like the paper's 5-fold and 48/12 sequential splits (Sec. 3.2). A binomial or above-chance test is named in 11 of 32 and a permutation null in 2 (pattern match); the paper gives a theoretical 20% (Sec. 4).

**State of the art:** A [later] study of five covert phrases (2026; 64-channel EEG, 57 participants, leave-one-block-out cross-validation) reaches 27.26% against an empirical chance of 20.01% from 1000 within-block label permutations [[9]](#ref-9).

Three earlier decoders, all read and all implanted, test against a null; the closest, in attempted speech, applies a binomial test to overall accuracy [[5]](#ref-5), and two use randomization tests [[6]](#ref-6), [[7]](#ref-7) (the latter on identification rank). With 300 test trials per participant the one-sided 95% binomial bound is about 24% (inference), so the best accuracies would pass; untested are per-participant ALS results and picking the best of seven classifiers over several feature sets (Sec. 3.2; Sec. 4).

Pipeline moves accuracy more than disease. The group's [concurrent] sensor-selection study, in seven healthy subjects aged 41 ± 14 years, reports 45.46% for imagined phrases [[10]](#ref-10); here healthy imagination reaches 90.10% with the best of seven classifiers after PCA (Sec. 4), 44.64 points higher (inference), against an ALS-control gap of 15.53 points (74.57% vs 90.10%; inference). Posture (Fig. 1), fatigue (Sec. 4) and, by inference, age (52 ± 12 vs 41 ± 14 years; Sec. 2) also differ. The group's 2018 study saw pre-stimulus accuracy rise from memorizing the five stimuli [[2]](#ref-2); no rest-window control is reported here (Sec. 4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued reading, 1-s imagination, then overt speech | Prompted imagined or overt speech | – | standard |
| M02 Training-only supervision | Five AAC phrase labels | Class-label supervision | – | standard |
| M03 Training and adaptation | Subject-dependent; Bayesian-optimized hyperparameters | Within-subject training | – | standard |
| M04 Use-time action | 1-s imagined or prepared phrase, then overt speech | Cued imagined speech | – | standard |
| M05 Sensors | 196 gradiometers, Elekta TRIUX, two sites | MEG or EEG | – | standard |
| M06 Processing and decoding | Band power in 7 bands, PCA, 7 shallow classifiers | Hand-crafted features, shallow classifier | – | standard |
| M07 Lexicon and LM | None (closed set) | No lexicon | – | not applicable |
| M08 Output | Phrase class | Class label | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Cue-timed segments; 25% of trials rejected | Cue labels | – | standard |
| M12 Evaluation | 5-fold within-subject CV and 48/12 sequential split; theoretical 20% chance only | Within-subject trial split, 25 of 32 prior (pattern match 25) | [[9]](#ref-9) (2026): 27.26% vs permutation chance 20.01%, 5 covert phrases | standard |
| M13 Device and cost | 3 mild-ALS patients and 7 controls, laboratory MEG, one session | Intact speech, 30 of 32 prior (pattern match 30) | [[8]](#ref-8) (2024): 99.6%, 50 words, ALS, intracortical | standard |

## Where the claims outrun the evidence

- "To our knowledge, this is the first demonstration of neural speech decoding for a speech disordered population" (Abstract; Section 5 similar): implanted decoding in locked-in syndrome predates it [[4]](#ref-4), [[5]](#ref-5) (Appendix).
- "Significantly higher than chance level" (Abstract): Sec. 3.2 and Sec. 4 describe no test against chance.
- "Imagined": subjects "imagined and prepared to speak" (Sec. 2), mixing imagery and preparation.
- PCA fitting inside training folds is not stated (Sec. 3.1).

## What the field needs next

- M13: non-invasive decoding in severe dysarthria or locked-in syndrome over several sessions, with controls matched for posture, age and site.
- M12: block- or session-wise test sets with a label-permutation null, as in [[9]](#ref-9), and per-participant accuracies.
- M12: classifier, band and PCA chosen inside training folds; a pre-stimulus control window.

## Questions for the authors

- Which participants were recorded at which MEG site?
- Was PCA fitted within each training fold, and on which trials was the Bayesian search run?
- Which test supports "significantly higher than chance", per ALS participant?

## Appendix: literature search

Target first public 2020-10 (Interspeech 2020, 2020-10-25); prior means first public before 2020-04-25, [concurrent] 2020-04-25 to 2021-04-25. One setting for M12 and M13: decoders of imagined, covert, inner, intended or attempted speech (or an imagination or preparation stage) from human electrophysiological recordings (scalp EEG, MEG, ECoG, depth, intracortical). Found by a text search of all papers up to 2020 or undated (stage and electrophysiology terms each at least 3 times): 346 candidates, each included or excluded; 32 prior unique studies included, 0 unclassified. Excluded: 158 later, 11 [concurrent], 31 without a speech-imagery decoder (including Sarmah and Kennedy 2013, peak detection by visual examination in the same locked-in participant), 27 overt-only, 18 perception-only, 26 reviews, 16 non-electrophysiological, 8 other, plus merged versions and the target. Same-group priors in the population: Dash et al. 2018 [[2]](#ref-2), 2019 (Interspeech, doi:10.21437/Interspeech.2019-3109) and 2020 (Frontiers, published 2020-04-07, more than six months before the target) [[3]](#ref-3). Same-group MEG designs in the target's reference list outside the population: Wang et al. 2017 (ICASSP; cited among decoders of typical speakers, Sec. 1), Dash et al. 2018 (GlobalSIP) and 2019 (EMBC), both cited for decoding in healthy subjects (Sec. 1), and Dash et al. 2019 (Interspeech, speaker identification; Sec. 3.2); none is in the scanned corpus. The setting is wider than the published M12 table's imagined-speech population, which left out attempted speech from implanted recordings; that condition is the closest to the target's patients.

- M13 neural-speech-decoding-speech-impaired-participants (new). Inclusion rule: the population above, classified by participants (intact speech versus speech impairment from neurological disease) and recording (non-invasive versus implanted); a disease named only as motivation or related work does not count. Counts: slot-filled 6,075 unique studies (M13); pattern match 309 unique studies, all years. At target time: intact speech 30 of 32; speech-impaired 2 of 32, one participant with locked-in syndrome, implanted (impairment-term matches 5: 2 confirmed, 3 motivation or related-work mentions); implanted 7; non-invasive 25 of 32, speech-impaired 0. Read: [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2) (prior); [[8]](#ref-8) (state of the art). Known-item recall 1.0 (3 seeds).
- M12 imagined-speech-neural-test-partition-and-artifact-controls (published table, reused). Inclusion rule: the same 32 studies; design compared is test separation, the chance reference and a pre-stimulus window; pattern counts over body text, upper bounds. Counts: slot-filled 6,960 unique studies (M12); pattern match 309 unique studies, all years. At target time (pattern match, of 32): within-subject k-fold, leave-one-out or random split 25; held-out subject term 15; session or block term 7; binomial or significance-above-chance term 11; permutation null 2; pre-stimulus or baseline term 7; no design term 4. Accuracy null confirmed in 3: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7). Read: [[9]](#ref-9) (state of the art), [[10]](#ref-10) ([concurrent] comparator). Known-item recall 1.0 (2 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Dash, D., Ferrari, P., Hernandez, A., Heitzman, D., Austin, S. G., Wang, J. “Neural Speech Decoding for Amyotrophic Lateral Sclerosis.” *Proc. Interspeech 2020*, 2020, 2782-2786. doi:[10.21437/Interspeech.2020-3071](https://doi.org/10.21437/Interspeech.2020-3071). Target. Published proceedings version. [wiki: isca-dash20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dash20_interspeech/article.md)
2. <a id="ref-2"></a>Dash, D., Ferrari, P., Malik, S., Montillo, A., Maldjian, J. A., Wang, J. “Determining the Optimal Number of MEG Trials: A Machine Learning and Speech Decoding Perspective.” *Brain Informatics (BI 2018), Lecture Notes in Computer Science*, 2018, 11309, 163-172. doi:[10.1007/978-3-030-05587-5_16](https://doi.org/10.1007/978-3-030-05587-5_16). Prior; same group and paradigm, healthy participants. [wiki: pmc-6876632-megtrials](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6876632-megtrials/article.md) [wiki: doi-10.1007-978-3-030-05587-5_16](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-030-05587-5_16/article.md)
3. <a id="ref-3"></a>Dash, D., Ferrari, P., Wang, J. “Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals.” *Frontiers in Neuroscience*, 2020, 14, 290. doi:[10.3389/fnins.2020.00290](https://doi.org/10.3389/fnins.2020.00290). Prior (published 2020-04-07, more than six months before the target); same group and paradigm, healthy participants. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals) [wiki: pmc-7154084-megphrases](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7154084-megphrases/article.md) [wiki: doi-10.3389-fnins.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2020.00290/article.md)
4. <a id="ref-4"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). Prior; deciding prior for M13 (speech decoding in a participant with locked-in syndrome). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md)
5. <a id="ref-5"></a>Brumberg, J. S., Wright, E. J., Andreasen, D. S., Guenther, F. H., Kennedy, P. R. “Classification of Intended Phoneme Production from Chronic Intracortical Microelectrode Recordings in Speech-Motor Cortex.” *Frontiers in Neuroscience*, 2011, 5, 65. doi:[10.3389/fnins.2011.00065](https://doi.org/10.3389/fnins.2011.00065). Prior; deciding prior for M13 and M12 (same participant; binomial test against chance). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i) [wiki: doi-10.3389-fnins.2011.00065](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2011.00065/article.md) [wiki: pmc-3096823-phonintent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phonintent/article.md) [wiki: pmc-3096823-phoneme-intracortical](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3096823-phoneme-intracortical/article.md)
6. <a id="ref-6"></a>Pei, X., Barbour, D. L., Leuthardt, E. C., Schalk, G. “Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic Signals in Humans.” *Journal of Neural Engineering*, 2011, 8(4), 046028. doi:[10.1088/1741-2560/8/4/046028](https://doi.org/10.1088/1741-2560/8/4/046028). Prior; randomization null for accuracy (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h) [wiki: pmc-3772685-vowelcons](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3772685-vowelcons/article.md) [wiki: doi-10.1088-1741-2560-8-4-046028](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-4-046028/article.md)
7. <a id="ref-7"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding Spectrotemporal Features of Overt and Covert Speech from the Human Cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Prior; randomization test (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md) [wiki: pmc-4034498-spectemp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-spectemp/article.md) [wiki: pmc-4034498-overtcovert](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-overtcovert/article.md)
8. <a id="ref-8"></a>Card, N. S., Wairagkar, M., Iacobacci, C., Hou, X., Singer-Clark, T., Willett, F. R., et al. “An Accurate and Rapidly Calibrating Speech Neuroprosthesis.” *New England Journal of Medicine*, 2024, 391(7), 609-618. doi:[10.1056/NEJMoa2314132](https://doi.org/10.1056/NEJMoa2314132). State of the art for M13 (ALS with severe dysarthria, intracortical). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-accurate-and-rapidly-calibrating-speech-neuroprosthesis) [wiki: doi-10.1056-nejmoa2314132](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2314132/article.md)
9. <a id="ref-9"></a>Zhang, W., Jiang, M., Teo, K. A. C., Bhuvanakantham, R., Guo, Z., Zhang, S., et al. “Spatiotemporal Encoding Signatures of Covert Speech Revealed by Source-Localized EEG and fMRI.” *Communications Biology*, 2026. doi:[10.1038/s42003-026-11102-1](https://doi.org/10.1038/s42003-026-11102-1). State of the art for M12 (block-wise test and permutation null, five covert phrases). [later] [wiki: commsbio-11102-covtsig](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/commsbio-11102-covtsig/article.md) [wiki: doi-s42003-026-11102-1-covtsig](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-s42003-026-11102-1-covtsig/article.md)
10. <a id="ref-10"></a>Dash, D., Wisler, A., Ferrari, P., Davenport, E. M., Maldjian, J., Wang, J. “MEG Sensor Selection for Neural Speech Decoding.” *IEEE Access*, 2020, 8, 182320-182337. doi:[10.1109/ACCESS.2020.3028831](https://doi.org/10.1109/ACCESS.2020.3028831). Same group and paradigm, healthy cohort. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/meg-sensor-selection-for-neural-speech-decoding) [wiki: pmc-7668411-megsel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7668411-megsel/article.md) [wiki: doi-10.1109-access.2020.3028831](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2020.3028831/article.md) [wiki: pmc-7668411-meg-sensor-selection](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7668411-meg-sensor-selection/article.md)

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
- [`components/M12/imagined-speech-neural-test-partition-and-artifact-controls.csv`](../../components/M12/imagined-speech-neural-test-partition-and-artifact-controls.csv): M12 topic "imagined-speech-neural-test-partition-and-artifact-controls", every candidate paper with its decision (6960 slot-filled, 309 pattern match, usual design in 14, 5 read in full)
- [`components/M13/neural-speech-decoding-speech-impaired-participants.csv`](../../components/M13/neural-speech-decoding-speech-impaired-participants.csv): M13 topic "neural-speech-decoding-speech-impaired-participants", every candidate paper with its decision (6075 slot-filled, 309 pattern match, usual design in 30, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A comparison of oscillatory characteristics in covert speech and speech perception](../a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception/) (2020). Perception-then-covert dyads (M04) and t-CWT band analysis with pseudo-PAC (M06) are standard; evaluation (M12) is behind: no chance level, features chosen on all trials.
- [Brain2Char: a deep architecture for decoding text from brain recordings](../brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/) (2020). Character CTC decoding from ECoG; all changes are standard. The 7.0-10.6% WER relies on repeated sentences, as the authors concede, and unseen sentences average 80% WER.
- [Continuous Silent Speech Recognition using EEG](../continuous-silent-speech-recognition-using-eeg/) (2020). Standard on silent reading (M04) and CTC decoding (M06); 83% WER on 30 sentences repeated in training, with an undisclosed 4-gram LM and no chance baseline, does not show EEG decoding.
- [Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals](../decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals/) (2020). Scalogram CNNs (M06) and ImageNet weights (M03) were new for imagined speech but standard: effects not isolated; 93% imagination sits on a 43.77% pre-stimulus floor (Table 1).
- [Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus](../decoding-spoken-english-from-intracortical-electrode-arrays-in-dorsal-precentral-gyrus/) (2020). 39-phoneme decoding from dorsal Utah arrays (M06) and overt-speech confound controls (M12) are standard: both have read priors, T5 alone carries them, and folds share words.
- [Discriminative Multi-modality Speech Recognition](../discriminative-multi-modality-speech-recognition/) (2020). Enhance-then-AV-recognise (M06) is standard: video used twice predates it (2002, 2013); LRS3 0 dB WER 41.1% to 25.5%, but a lone run, a clean-trained AV baseline and copied baselines.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication

Alba Diaz PA, Kwon J, Berstis K, Weed M, Ferrari P, Wang J. Frontiers in Human Neuroscience, 2026. [doi:10.3389/fnhum.2026.1925703](https://doi.org/10.3389/fnhum.2026.1925703)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Uncued yes/no spoken at random every 4-5 s | Cued imagery or overt speech |  | ● Standard (Paradigm and recordings reused from the 2024 study.) |
| M02 Teacher signal | Word labels from voice activity detection | Class-label supervision |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Per-participant SVM and random forest; per-participant subset | Per-participant training |  | ● Standard (Subset needs a full-array recording (Sec. 4).) |
| M04 Use-time act | Pre-onset intended and overt windows, decoded separately | Cued imagined or overt speech |  | ● Standard (Uncued task inherited from the 2024 study [@dash2024neural].) |
| M05 Sensing | Forward selection: 7.4 (SVM) or 11.0 (RF) of 203 gradiometers, intended | Whole array, of 19 prior MEG production decoders | 15 of 19 | ● Standard (Same wrapper as the 2020 study; no random-subset control.) |
| M06 Decoding | Seven DWT band powers; RBF SVM, 500-tree RF; per-band decoding | Hand-crafted band features, shallow classifier |  | ● Standard (Band effect in 1 of 4 ANOVAs.) |
| M07 Runtime aids | None (two words) | No lexicon |  | – Not applicable (Closed binary set.) |
| M08 Output | Word class (yes or no) | Class label |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Intended = word-length window before acoustic onset | Cue- or onset-locked labels |  | ● Standard (Window overlaps pre-onset articulation.) |
| M12 Evaluation | Subset score = selection-curve peak; one split, seed 42; no movement control | No explicit movement test, of 19 prior | 16 of 19 | ▼ Behind (Undoes 'subset beats array' and the intended-speech reading.) |
| M13 Hardware & limits | SQUID MEG; proposes 24 OPM sensors, 250 Hz | Laboratory SQUID recording |  | ● Standard (Wearable figures extrapolated from SQUID data.) |

</details>

## Verdict

On the same seven speakers and the same chronological 70/30 split rule, the paper's full-array decoders [[1]](#ref-1) reach 61.9% (SVM) and 64.9% (random forest) for uncued intended yes/no, below the 67.19% of the 2024 one-dimensional CNN on this dataset [[2]](#ref-2) by 2.3-5.3 points, within participant spread and with different preprocessing<!--calc-->; the headline 85.8% and 88.5% subset figures are selection-curve peaks with no independent held-out score (Sec. 3.1, Algorithm 1). The one changed component, the sensor set (M05), is the group's 2020 forward wrapper [[3]](#ref-3) moved to uncued speech: standard, while 15 of 19 earlier MEG speech-production decoders use the whole array (Appendix). Evaluation (M12) is behind the best comparable work on movement control: three of 19 earlier MEG decoders test for it [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), none here. The subset gain is a selection-curve peak, against baselines weaker than the group's 79.02% overt LDA [[2]](#ref-2); the 24-sensor wearable and the 250 Hz floor are unsupported.

## Against the field, component by component

### M05 Sensors: per-participant forward selection

**Usual approach:** Of 19 earlier MEG decoders of produced, intended or imagined speech (Appendix), 15 use the whole array [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9); one keeps 137 evenly spread sensors a priori [[10]](#ref-10), one a beamformer-localized region [[6]](#ref-6), and two choose sensors by decoding accuracy [[4]](#ref-4), [[3]](#ref-3). The paper reuses the last design (Sec. 2.6.1).

**State of the art:** No MEG speech decoder has reported a selected subset on trials kept out of the selection (Appendix); the closest is the 2020 wrapper: nine of 196 gradiometers, 54.34% against 45.46% with all for five imagined phrases (20% chance), each step scored on the reported folds [[3]](#ref-3). This paper's 7.4 sensors at 85.8% against 62.1% (Sec. 3.1.1) are a selection peak too.

The authors credit the gain to dimension: "the classiﬁers are too simple to handle the higher dimension" (Sec. 4). Without equal-size random subsets or an equal-dimension reduction (Sec. 3), location is untested, as the authors concede ("rather than exact locations to place sensors", Sec. 4). Verdict: standard.

### M12 Evaluation: subset scoring and movement control

**Usual approach:** 16 of 19 earlier MEG speech-production decoders run no explicit test that articulatory movement does not explain decoding (Appendix); three do, with EMG [[4]](#ref-4), [[5]](#ref-5) or cross-frequency decoding [[6]](#ref-6). This paper has none (Sec. 2.3).

**State of the art:** On this dataset (2024), models chosen by fourfold cross-validation inside the first 70% score 67.19% intended and 90.40% overt on the last 30% (1D CNN), and LDA on one RMS feature per gradiometer 79.02% overt [[2]](#ref-2). The paper trails by 2.3-5.3 points intended and 19.4-24.7 overt<!--calc-->.

First conclusion undone, "7-8 sensors beat 203": S\* is the arg max of the selection curve (Algorithm 1), so 85.8-91.4% is the peak of the selection criterion, not an independent score. Sec. 2.6.1 places selection inside the training set, Fig. 1E and Algorithm 1 on the 70/30 split, and the curves' all-sensor lines (62.1-68.3%) differ from Fig. 3 (61.9-71.0%). Scored band by band (Sec. 2.6.3), subsets come out "overall lower" (Sec. 3.3). About 37 inner trials per participant, each step keeping the best of up to 203 scores, can lift a peak by up to about 20 points on selection alone<!--calc-->. Second, "intended speech": the window is the word-length interval before acoustic onset (Sec. 2.4); the 2024 study of these recordings names as a limitation articulation artifacts that an EEG study placed at least 300 ms before onset, and its group found overt MEG decoding mixes neural and movement signals [[2]](#ref-2); a 0.37-0.52 s window covers that interval<!--calc-->. Verdict: behind the best comparable work, the closest being EMG-checked imagery decoding [[5]](#ref-5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Uncued yes/no spoken at random every 4-5 s | Cued imagery or overt speech | – | standard |
| M02 Training-only supervision | Word labels from voice activity detection | Class-label supervision | – | standard |
| M03 Training and adaptation | Per-participant SVM and random forest; per-participant subset | Per-participant training | – | standard |
| M04 Use-time action | Pre-onset intended and overt windows, decoded separately | Cued imagined or overt speech | – | standard |
| M05 Sensors | Forward selection: 7.4 (SVM) or 11.0 (RF) of 203 gradiometers, intended | Whole array, of 19 prior MEG production decoders (15) | – | standard |
| M06 Processing and decoding | Seven DWT band powers; RBF SVM, 500-tree RF; per-band decoding | Hand-crafted band features, shallow classifier | – | standard |
| M07 Lexicon and LM | None (two words) | No lexicon | – | not applicable |
| M08 Output | Word class (yes or no) | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Intended = word-length window before acoustic onset | Cue- or onset-locked labels | – | standard |
| M12 Evaluation | Subset score = selection-curve peak; one split, seed 42; no movement control | No explicit movement test, of 19 prior (16) | 67.19% intended, 90.40% overt, same data and split, inner 4-fold CV [[2]](#ref-2) | behind |
| M13 Device and cost | SQUID MEG; proposes 24 OPM sensors, 250 Hz | Laboratory SQUID recording | – | standard |

## Where the claims outrun the evidence

- Durations of 0.37 s and 0.52 s are "statistically equivalent" (Sec. 3), with effect size 0.16, hard to square with those means; the no window is about 41% longer<!--calc--> and window length equals word duration (Sec. 2.4), so length can carry the class, and no length-matched control is reported.
- The 250 Hz floor rests on 1 of 4 ANOVAs (F(6,36) = 3.83, p = 0.0047) and one surviving post-hoc contrast, whose sentence names Upper High-Gamma on both sides (Sec. 3.3); the authors add "pending replication in a larger cohort" (Sec. 4).
- "Convincing and can be generalized" (Sec. 4) sits beside seven participants, the authors' own major limitation, and one split with seed 42 (Sec. 2.6).
- The 24-sensor module comes from SQUID subsets; the two sessions (Sec. 2.2) go uncompared, though transfer assumes stable locations (Sec. 4).

## What the field needs next

- M12, M05: select inside the training block; score the subset on the last 30% against equal-size random subsets and an equal-dimension reduction, with a permutation null.
- M12: lip and jaw EMG, or kinematic onset, for the pre-onset window.
- M05, M13: re-test locations across sessions and on OPM sensors.

## Questions for the authors

- On which trials are Figs. 4 and 6 scored, and what does each S\* reach on the last 30%?
- Sec. 2.6.1 places selection in the training set; Fig. 1E and Algorithm 1 on the 70/30 split. Which is right, and why do the all-sensor lines in Figs. 4 and 6 differ from Fig. 3?

## Appendix: literature search

Target time: first public 2026-09 (version of record, 23 September 2026; received 1 July 2026; no earlier preprint). Prior means first public before 2026-03; [concurrent] 2026-03 to 2027-03. One population serves both topics: decoders of produced, attempted, intended, imagined or covert speech from MEG (alone or with EEG), found by one keyword pattern over the per-paper summaries (MEG term plus a production or imagery term), plus works the target cites and two known items the pattern missed; every candidate has an include or exclude decision; perception-only decoding, typing, mental-task classification, analyses without a decoder and reviews are excluded; versions are merged by real title. 19 prior unique studies (22 records), design-labelled at the matching passage; 4 further MEG decoders the target cites have no source text and stay unclassified (Dash et al. 2018 GlobalSIP, 2020 IJCNN, 2021 SPECOM, 2021 EUSIPCO); 4 [concurrent] decoders.

- M05 meg-speech-production-sensor-set (new). Inclusion rule: the population above; design compared is how the decoded sensor set is chosen. Counts: slot-filled 7,329 unique studies (M05); pattern match 157 unique studies, all years. Among the 19 prior (confirmed at the matching passage): whole array 15, data-driven selection by decoding 2 [[4]](#ref-4), [[3]](#ref-3), a priori evenly spread subset 1 [[10]](#ref-10), beamformer-localized source region 1 [[6]](#ref-6). Read: [[3]](#ref-3) (state of the art and prior), [[4]](#ref-4), [[7]](#ref-7), [[10]](#ref-10), [[2]](#ref-2) (prior); [[9]](#ref-9) labelled at the matching passage. Known-item recall 0.8 (10 seeds; both misses added).
- M12 meg-speech-production-movement-contamination-control (new). Inclusion rule: the same population; design compared is whether the study tests that decoding is not explained by articulatory movement (EMG or kinematics analysed against decoding, or a decoding test for movement artefact). Counts: slot-filled 6,960 unique studies (M12); pattern match 157 unique studies, all years. Among the 19 prior (confirmed): explicit test 3 [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6); no explicit test 16, of which several reject artifact trials or note the risk [[2]](#ref-2), [[8]](#ref-8). The group's 2018 GlobalSIP study, unclassified for want of source text, is described by the 2024 study as movement-tracked [[2]](#ref-2). Read: [[2]](#ref-2) (state of the art and prior), [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4), [[8]](#ref-8), [[3]](#ref-3) (prior). Known-item recall 0.8 (10 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Alba Diaz, P. A., Kwon, J., Berstis, K., Weed, M., Ferrari, P., Wang, J. “Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication.” *Frontiers in Human Neuroscience*, 2026, 20, 1925703. doi:[10.3389/fnhum.2026.1925703](https://doi.org/10.3389/fnhum.2026.1925703). Target. Version of record (published 23 September 2026). [wiki: fnhum-1925703-meg-sensor-set](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/fnhum-1925703-meg-sensor-set/article.md) [wiki: pmc-13642280-megopt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megopt/article.md) [wiki: pmc-13642280-megsens](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsens/article.md) [wiki: pmc-13642280-megsensor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensor/article.md) [wiki: pmc-13642280-megsensors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensors/article.md) [wiki: pmc-13642280-megsensorset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megsensorset/article.md) [wiki: pmc-13642280-megspk](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13642280-megspk/article.md)
2. <a id="ref-2"></a>Dash, D., Ferrari, P., Wang, J. “Neural Decoding of Spontaneous Overt and Intended Speech.” *Journal of Speech, Language, and Hearing Research*, 2024, 67(11), 4216-4225. doi:[10.1044/2024_JSLHR-24-00046](https://doi.org/10.1044/2024_JSLHR-24-00046). Prior; same dataset and chronological split; best matched result. [wiki: doi-10.1044-2024-jslhr-24-00046](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1044-2024-jslhr-24-00046/article.md) [wiki: pmc-12379578-spont-intend](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12379578-spont-intend/article.md) [wiki: pmc-12379578-spontaneous](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12379578-spontaneous/article.md) [wiki: pmc-12379578-dashspont](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12379578-dashspont/article.md)
3. <a id="ref-3"></a>Dash, D., Wisler, A., Ferrari, P., Davenport, E. M., Maldjian, J., Wang, J. “MEG Sensor Selection for Neural Speech Decoding.” *IEEE Access*, 2020, 8, 182320-182337. doi:[10.1109/ACCESS.2020.3028831](https://doi.org/10.1109/ACCESS.2020.3028831). Prior; same senior author; forward sensor selection on MEG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/meg-sensor-selection-for-neural-speech-decoding) [wiki: pmc-7668411-megsel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7668411-megsel/article.md) [wiki: doi-10.1109-access.2020.3028831](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2020.3028831/article.md) [wiki: pmc-7668411-meg-sensor-selection](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7668411-meg-sensor-selection/article.md)
4. <a id="ref-4"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; best single sensor per subject; EMG control for internal speech. [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
5. <a id="ref-5"></a>Orpella, J., Mantegna, F., Assaneo, M. F., Poeppel, D. “Speech imagery decoding as a window to speech planning and production.” *bioRxiv*, 2022. doi:[10.1101/2022.05.30.494046](https://doi.org/10.1101/2022.05.30.494046). Prior; lip and jaw EMG analysed against imagery decoding; later published in PNAS (2026). [wiki: doi-10.1101-2022.05.30.494046](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.05.30.494046/article.md) [wiki: doi-10.1073-pnas.2536563123](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1073-pnas.2536563123/article.md) [wiki: pmc-13578806-covertsyll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13578806-covertsyll/article.md) [wiki: pmc-13578806-covsyll](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13578806-covsyll/article.md)
6. <a id="ref-6"></a>Anastasopoulou, I., Cheyne, D. O., van Lieshout, P., Johnson, B. W. “Decoding kinematic information from beta-band motor rhythms of speech motor cortex: a methodological/analytic approach using concurrent speech movement tracking and magnetoencephalography.” *Frontiers in Human Neuroscience*, 2024, 18, 1305058. doi:[10.3389/fnhum.2024.1305058](https://doi.org/10.3389/fnhum.2024.1305058). Prior; beamformer source region; cross-frequency test for movement artefact. [wiki: pmc-11027130-betakinem](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11027130-betakinem/article.md)
7. <a id="ref-7"></a>Dash, D., Ferrari, P., Wang, J. “Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals.” *Frontiers in Neuroscience*, 2020, 14, 290. doi:[10.3389/fnins.2020.00290](https://doi.org/10.3389/fnins.2020.00290). Prior; whole-array MEG phrase decoding. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals) [wiki: pmc-7154084-megphrases](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-7154084-megphrases/article.md) [wiki: doi-10.3389-fnins.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2020.00290/article.md) [wiki: doi-10.3389-fnhum.2020.00290](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2020.00290/article.md)
8. <a id="ref-8"></a>de Zuazo, X., Navas, E., Saratxaga, I., Bourguignon, M., Molinaro, N. “Decoding Phone Pairs from MEG Signals Across Speech Modalities.” *arXiv*, 2025. arXiv:[2505.15355](https://arxiv.org/abs/2505.15355). Prior; whole-array MEG production decoding; authors' caveat on residual muscle artifacts. [wiki: arxiv-2505.15355](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.15355/article.md)
9. <a id="ref-9"></a>Csaky, R., van Es, M. W. J., Parker Jones, O., Woolrich, M. “Towards decoding inner speech from EEG and MEG.” *bioRxiv*, 2025. doi:[10.1101/2025.10.13.682161](https://doi.org/10.1101/2025.10.13.682161). Prior; whole-array inner-speech decoding. [wiki: doi-10.1101-2025.10.13.682161](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.10.13.682161/article.md)
10. <a id="ref-10"></a>Voigtlaender, V. A., Sandhaeger, F., Hawellek, D. J., Hage, S. R., Siegel, M. “Neural representations of the content and production of human vocalization.” *Proceedings of the National Academy of Sciences*, 2023, 120(26), e2219310120. doi:[10.1073/pnas.2219310120](https://doi.org/10.1073/pnas.2219310120). Prior; a priori evenly spread sensor subset. [wiki: pmc-10265962-meg-vocalize](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10265962-meg-vocalize/article.md) [wiki: doi-10.1073-pnas.2219310120](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1073-pnas.2219310120/article.md) [wiki: doi-10.1101-2022.09.30.510259-vocalmeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.30.510259-vocalmeg/article.md) [wiki: pmc-10265962-vocalcontent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10265962-vocalcontent/article.md)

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
- [`components/M05/meg-speech-production-sensor-set.csv`](../../components/M05/meg-speech-production-sensor-set.csv): M05 topic "meg-speech-production-sensor-set", every candidate paper with its decision (7329 slot-filled, 157 pattern match, usual design in 15, 7 read in full)
- [`components/M12/meg-speech-production-movement-contamination-control.csv`](../../components/M12/meg-speech-production-movement-contamination-control.csv): M12 topic "meg-speech-production-movement-contamination-control", every candidate paper with its decision (6960 slot-filled, 157 pattern match, usual design in 16, 7 read in full)


## More reviews in Other sensors

- [An in-sensor communication electronic textile for imperceptible and ultrarobust silent speech](../an-in-sensor-communication-electronic-textile-for-imperceptible-and-ultrarobust-silent-speech/) (2026). No shared benchmark with earlier neck-worn or radio-frequency speech sensors (98.7% on five phrases); its surface-wave textile is new, but no aphasic user was tested.
- [Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces](../metric-based-few-shot-learning-framework-for-user-defined-vocabulary-registration-in-electromyograph/) (2026). First EMG-speech result for enrolling unseen silent words from one example (82.85%, 20 words); the scheme existed on lip video since 2017, and the best setup still trains on each new user.
- [Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control](../personalizing-myoelectric-silent-speech-interfaces-via-cross-speaker-training-and-voice-timbre-contr/) (2026). First causal silent-EMG voice synthesis with a selectable voice (32 ms, 17 speakers); silent-speech error rates stay at 60.1-68.6% and the cross-speaker gain is set against from-scratch models.
- [Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data](../speaker-independent-speech-synthesis-from-real-time-mri-articulatory-data/) (2026). No earlier match: speech decoded from the MRI of four held-out speakers reaches 4.5-11.1% dWER on read speech, but the speaker path is never ablated and voice similarity barely separates gender.
- [Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers](../tongue2speech-real-time-speech-synthesis-from-tongue-ultrasound-videos-via-spatiotemporal-transformers/) (2026). Lowest reported tongue-only error on the TaL speaker (15.93% vs 27.9% earlier), but scored by another recognizer without a natural-speech reference, and three of six baselines failed.
- [UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions](../ultraunet-real-time-ultrasound-tongue-segmentation-for-diverse-linguistic-and-imaging-conditions/) (2026). No shared yardstick: Dice 0.855 ties the authors' own U-Net (0.853) within spread; 250 fps follows 287 fps in 2022; annotator agreement never measured; widest one-source cross-corpus test.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects

Aurélie de Borman, Benjamin Wittevrongel, Ine Dauwe, Evelien Carrette, Alfred Meurs, Dirk Van Roost, Paul Boon, Marc M. Van Hulle. Communications Biology 7:818, 2024. [doi:10.1038/s42003-024-06518-6](https://doi.org/10.1038/s42003-024-06518-6)

## Verdict

The paper [[1]](#ref-1) changes three components: imagined speech event detection from ECoG with a per-electrode linear model (M06), detector transfer across speech modes and subjects (M03), and imagined-speech labels timed from performed speech (M11). All three are standard: Martin's 2017 ECoG thesis already separated imagined speech from silence [[2]](#ref-2), Soroush et al. detected imagined events from sEEG, transferred detectors across modes and introduced the same overt-timed labels [[3]](#ref-3), and Sharon and Murthy tested an EEG speech-state detector on held-out subjects [[4]](#ref-4) (Appendix). The main confound is timing: imagined "speech" labels start after a visual go cue and "no speech" samples come mostly from before it (§Methods), so above-chance detection in 10 of 16 subjects is not separated from cue-locked activity. Best-electrode accuracies (up to 86.81% imagined) are maxima chosen on the same cross-validation and do not rank against the 69% median quoted for Soroush et al. (§Discussion).

## Against the field, component by component

### M06 Detection: imagined speech events from ECoG

**Usual approach:** Of 22 prior neural speech-event detectors (term search, Appendix), 14 detect overt or attempted speech from ECoG [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7); 3 of the 18 with a known speech mode include imagined speech [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3).

**State of the art:** Soroush et al. (2022): imagined events from sEEG, 7 participants, 69% median balanced accuracy (as the target reports it, §Discussion) [[3]](#ref-3).

The authors hedge their first-attempt claim ("To the best of our knowledge", §Introduction), but Martin's thesis classified speech against silence in imagined speech from ECoG in two patients, significant in one (61%), not in the other (55%) [[2]](#ref-2) (Appendix). Its hit rate is below the sEEG precedent: 10 of 16 subjects had an above-chance imagined electrode (§Results), against all 7 of Soroush et al. [[3]](#ref-3); multi-electrode models helped in only 2. Envelopes are low-pass filtered below 0.25 Hz (§Methods), so the samples at -125 and +125 ms add almost no context (inference). Verdict: standard.

### M03 Training: transfer across speech modes and subjects

**Usual approach:** 14 of 16 prior detectors with source text train and test within one participant and one mode; one transfers across modes [[3]](#ref-3) and one tests held-out subjects [[4]](#ref-4) (Appendix).

**State of the art:** Ko et al. (2025) [later]: scalp-EEG imagined speech versus idle on a held-out subject, 0.781 accuracy and 0.801 AUC after calibration on 10% of that subject's data [[8]](#ref-8).

Overt, mouthed and imagined detectors already transferred above chance in nearly every participant [[3]](#ref-3); the target adds perceived-to-imagined transfer in motor cortex for 3 subjects (§Discussion). The transfer electrodes are each subject's best imagined electrodes (Fig. 7), chosen on the test data (inference), and the population model keeps every subject in both training and validation folds (§Results), so it is not a held-out-subject test; it was neither better nor worse than subject-specific models (p > 0.05). Verdict: standard.

### M11 Ground truth: surrogate timing of imagined speech

**Usual approach:** Of the 3 prior imagined-speech detectors, 2 take labels from a paired overt or heard condition [[3]](#ref-3), [[4]](#ref-4) and 1 paces imagery with scrolling text [[2]](#ref-2) (Appendix).

**State of the art:** Soroush et al. (2022): imagined labels from the average overt onset and duration [[3]](#ref-3); the target adopts it (§Methods).

The authors state that the window overestimates onset delay and underestimates offset, and they drop ambiguous samples (§Methods). Yet "no speech" is chosen "to favor the selection of data before the go cue" (§Methods), so a detector of the visual cue scores above chance (inference). The passive control is centred on the task cue, a different event 2 to 4 s earlier (inference). The authors concede that, without EMG, covert vocal-tract activity is not ruled out (§Discussion). Verdict: standard, and the main weakness of the imagined results.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued performed, perceived and imagined sentences, 60 trials per mode | Cued task trials | – | standard |
| M02 Training-only supervision | Forced-aligned audio labels for performed and perceived speech | Audio-derived speech/silence labels | – | standard |
| M03 Training and adaptation | Transfer across modes and subjects; pooled model | Within-participant, within-mode training (pattern match 14) | Held-out EEG subject, 10% calibration: 0.781 accuracy [[8]](#ref-8) [later] | standard |
| M04 Use-time action | Imagined, performed and perceived sentences, offline | Cued overt or attempted speech | – | standard |
| M05 Sensors | Subdural and epidural ECoG, 588 electrodes in 16 participants, 256 Hz | Clinical ECoG grids | – | standard |
| M06 Processing and decoding | Per-electrode linear model on 7 band envelopes | Overt or attempted speech from ECoG (pattern match 14) | Imagined, sEEG, 7 participants: 69% median balanced accuracy [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Speech or silence per frame | Speech/non-speech state | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Imagined labels from average performed timing | Labels from a paired overt or heard condition (pattern match 2) | Overt-timed surrogate labels [[3]](#ref-3) | standard |
| M12 Evaluation | Leave-one-trial-out frame accuracy; best electrode per subject; trial-wise permutation | Within-participant cross-validation with a chance level | – | standard |
| M13 Device and cost | Offline clinical recordings; data and code on request | Offline | – | not applicable |

## Where the claims outrun the evidence

- "imagined speech event detection from ECoG has not yet been attempted" (§Introduction): [[2]](#ref-2) reports it.
- 93.23% performed, 93.98% perceived and 86.81% imagined (§Results) are best electrodes among about 37 per subject (inference); the permutation test ran only on the best electrode (§Statistics).
- The recursive multi-electrode selection "should not be considered as rigorous as a held-out test set or nested cross-validation" (§Methods), in the authors' words.
- That few electrodes "might be sufficient to chronically implant" (§Discussion) is untested.

## What the field needs next

- M11: the same cue sequence with a no-imagery instruction as the null.
- M03: electrodes chosen on the source only, and a population model scored on held-out subjects.
- M06: a median over all 16 subjects from a pre-specified multi-electrode model with nested selection.

## Questions for the authors

- Did each permutation repeat the best-electrode selection?
- Were z-score statistics computed within training folds?
- How many trials per subject and mode remained after exclusions?

## Appendix: literature search

**M06 neural-speech-event-detection** (new topic). Inclusion rule: detectors that decide speech present versus absent over time (frame or segment speech/non-speech states, onsets or offsets) from EEG, MEG, ECoG, sEEG, intracortical or fNIRS recordings in any speech mode; acoustic voice activity detection on audio, output-side metrics, trial-level speech-versus-rest classification, reviews, analyses without a detector and papers that only cite a detector excluded; versions merged by title. Counts: slot-filled 7,345 unique studies; term search (neural term plus speech detection, voice activity, speech onset, speech/non-speech, idle-state terms; reference lists removed) 22 unique studies in slot records and 254 further folders in source texts, 289 folders in all, each with a decision. Included: 45 studies with source text including the target. At target time (first public 2024-07; prior before 2024-01, [concurrent] 2024-01 to 2025-01): 22 prior (16 with source text, 6 without: Kanas et al. 2014 DSP, Alasfour 2019, Koctúrová and Juhár 2018 and 2021, Hamilton and Tewfik 2021, Soroush et al. 2022 EMBC), 2 date unresolved, 8 [concurrent], 18 [later]. Usual design: overt or attempted speech from ECoG, 14 of 22; imagined mode 3 of 18 mode-classified, 4 unclassified. Same-group earlier detectors: 0. Recall sample: 30 source-text hits, 8 folders included, 3 prior, none with imagined speech. Known-item recall 1.0 (9 seeds). Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7).

**M03 neural-speech-detector-transfer** (new topic). Inclusion rule: same population; design classified as within-participant within-mode training only, cross-mode transfer, held-out-subject testing or pooled training; joint training on two modes is not transfer. Counts: slot-filled 1,526 unique studies; term search as for M06 (22 unique studies, 289 folders). Prior with source text 16: within-participant within-mode only 14, cross-mode transfer 1, held-out-subject testing 1; 6 without source text unclassified. Known-item recall 1.0. Read in full: [[3]](#ref-3), [[4]](#ref-4), [[8]](#ref-8).

**M11 imagined-speech-detection-label-timing** (new topic). Inclusion rule: same population, imagined-speech detectors only; design classified by the source of imagined timing labels (paired overt or heard condition, visual pacing, cue-locked windows). Counts: slot-filled 234 unique studies; term search as for M06 (22 unique studies, 289 folders). Prior imagined detectors 3: paired overt or heard condition 2, visual pacing 1. Known-item recall 1.0. Read in full: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [imagined-speech-event-detection-from-electrocorticography-and-its-transfer-between-speech-modes-and.bib](imagined-speech-event-detection-from-electrocorticography-and-its-transfer-between-speech-modes-and.bib).

1. <a id="ref-1"></a>de Borman, A., Wittevrongel, B., Dauwe, I., Carrette, E., Meurs, A., Van Roost, D., et al. “Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects.” *Communications Biology*, 2024, 7, 818. doi:[10.1038/s42003-024-06518-6](https://doi.org/10.1038/s42003-024-06518-6). Target. Published 5 July 2024; received 22 August 2023. [wiki: doi-10.1038-s42003-024-06518-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-024-06518-6/article.md) [wiki: pmc-11226700-ecogevent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11226700-ecogevent/article.md) [wiki: pmc-11226700-imagineddetect](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11226700-imagineddetect/article.md)
2. <a id="ref-2"></a>Martin, S. “Understanding and Decoding Imagined Speech using Electrocorticographic Recordings in Humans.” *École Polytechnique Fédérale de Lausanne, PhD thesis 7740*, 2017. doi:[10.5075/epfl-thesis-7740](https://doi.org/10.5075/epfl-thesis-7740). Prior; deciding prior for M06 (ECoG speech versus silence in listening, overt and imagined speech, Sec. 3.4.2) and M11 (visual pacing). [wiki: doi-10.5075-epfl-thesis-7740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5075-epfl-thesis-7740/article.md)
3. <a id="ref-3"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings.” *bioRxiv*, 2022. doi:[10.1101/2022.08.04.502829](https://doi.org/10.1101/2022.08.04.502829). Prior; cited by the target; state of the art for M06 and M11, deciding prior for M03 (published in NeuroImage, 2023). [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
4. <a id="ref-4"></a>Sharon, R. A., Murthy, H. A. “The "Sound of Silence" in EEG -- Cognitive Voice Activity Detection.” *Proc. Interspeech 2020*, 2020, 2767-2771. doi:[10.21437/Interspeech.2020-2383](https://doi.org/10.21437/Interspeech.2020-2383). arXiv:[2010.05497](https://arxiv.org/abs/2010.05497). Prior; EEG speech and non-speech states in heard and imagined phrases, leave-one-subject-out testing. [wiki: isca-sharon20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharon20_interspeech/article.md) [wiki: arxiv-2010.05497](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.05497/article.md)
5. <a id="ref-5"></a>Kanas, V. G., Mporas, I., Benz, H. L., Sgarbas, K. N., Bezerianos, A., Crone, N. E. “Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals.” *IEEE Transactions on Biomedical Engineering*, 2014, 61(4), 1241-1250. doi:[10.1109/TBME.2014.2298897](https://doi.org/10.1109/TBME.2014.2298897). Prior; overt speech activity detection from ECoG, one subject. [wiki: pmc-4005607-speechad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4005607-speechad/article.md)
6. <a id="ref-6"></a>Moses, D. A., Leonard, M. K., Makin, J. G., Chang, E. F. “Real-time decoding of question-and-answer speech dialogue using human cortical activity.” *Nature Communications*, 2019, 10, 3096. doi:[10.1038/s41467-019-10994-4](https://doi.org/10.1038/s41467-019-10994-4). Prior; cited by the target; speech event detection of perceived and produced speech from ECoG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity) [wiki: doi-10.1038-s41467-019-10994-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-019-10994-4/article.md) [wiki: pmc-6667454-qa](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qa/article.md) [wiki: pmc-6667454-qadecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadecode/article.md) [wiki: pmc-6667454-qadialogue](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadialogue/article.md)
7. <a id="ref-7"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385, 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). Prior; cited by the target; real-time detection of attempted words from ECoG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md)
8. <a id="ref-8"></a>Ko, B., Kim, S., Lee, S. “Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2511.13739](https://doi.org/10.48550/arXiv.2511.13739). arXiv:[2511.13739](https://arxiv.org/abs/2511.13739). Later; state of the art for M03 (held-out EEG subject with calibration). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/subject-independent-imagined-speech-detection-via-cross-subject-generalization-and-calibration) [wiki: arxiv-2511.13739](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.13739/article.md)

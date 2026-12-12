# Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects

Aurélie de Borman, Benjamin Wittevrongel, Ine Dauwe, Evelien Carrette, Alfred Meurs, Dirk Van Roost, Paul Boon, Marc M. Van Hulle. Communications Biology 7:818, 2024. [doi:10.1038/s42003-024-06518-6](https://doi.org/10.1038/s42003-024-06518-6)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued performed, perceived and imagined sentences, 60 trials per mode | Cued task trials |  | ● Standard (Three blocks of 20 Dutch LIST sentences; P15 had imagined instead of perceived trials (Methods).) |
| M02 Teacher signal | Forced-aligned audio labels for performed and perceived speech | Audio-derived speech/silence labels |  | ● Standard (Alignments checked and manually corrected (Methods).) |
| M03 Train / calibrate | Transfer across modes and subjects; pooled model | Within-participant, within-mode training | 15 of 15 | ● Standard (Transfer electrodes chosen on imagined results; pooled model not held out by subject.) |
| M04 Use-time act | Imagined, performed and perceived sentences, offline | Cued overt or attempted speech |  | ● Standard (Three participants excluded for lip or sound production during imagery (Methods).) |
| M05 Sensing | Subdural and epidural ECoG, 588 electrodes in 16 participants, 256 Hz | Clinical ECoG grids |  | ● Standard (Low-density coverage named by the authors as a limit (Discussion).) |
| M06 Decoding | Per-electrode linear model on 7 band envelopes | Overt or attempted speech from ECoG | 15 of 15 | ● Standard (Preceded by Martin 2017 (ECoG) and Soroush 2022 (sEEG).) |
| M07 Runtime aids | None | None |  | – Not applicable (Binary event detection, no lexicon.) |
| M08 Output | Speech or silence per frame | Speech/non-speech state |  | ● Standard (Output thresholded at zero (Methods).) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Imagined labels from average performed timing | Labels from a paired overt or heard condition | 2 of 2 | ● Standard (No-speech samples mostly precede the go cue.) |
| M12 Evaluation | Leave-one-trial-out frame accuracy; best electrode per subject; trial-wise permutation | Within-participant cross-validation with a chance level |  | ● Standard (Best-electrode selection not nested.) |
| M13 Hardware & limits | Offline clinical recordings; data and code on request | Offline |  | – Not applicable (Chronic use with few electrodes suggested, not tested (Discussion).) |

</details>

## Verdict

The paper [[1]](#ref-1) changes three components: imagined speech event detection from ECoG (M06), detector transfer across speech modes and subjects (M03), and imagined-speech labels timed from performed speech (M11). All three are standard: Martin's 2017 ECoG thesis separated imagined speech from silence in one of two patients [[2]](#ref-2), Soroush et al. detected imagined events from sEEG, transferred detectors across modes and used the same overt-timed labels [[3]](#ref-3), and Sharon and Murthy evaluated an EEG pipeline with a speech-state stage leave-one-subject-out [[4]](#ref-4) (Appendix). The main confound is timing: imagined "speech" labels start after a visual go cue and "no speech" samples come mostly from before it (§Methods); the authors' passive control against visual responses is centred on the earlier task cue, so above-chance detection in 10 of 16 subjects is not separated from go-cue-locked activity<!--calc-->. Best-electrode maxima (up to 86.81% imagined) come from the same cross-validation and do not rank against the 69% sEEG median (§Discussion).

## Against the field, component by component

### M06 Detection: imagined speech events from ECoG

**Usual approach:** Of 24 prior neural speech-event detectors (term search, Appendix), 15 detect overt or attempted speech from ECoG [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7); 3 of the 20 with a known speech mode include imagined speech [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3).

**State of the art:** Soroush et al. (2022): imagined events from sEEG, 7 participants, 69% median balanced accuracy (as the target reports it, §Discussion) [[3]](#ref-3); no later intracranial imagined detector (Appendix).

The authors hedge ("To the best of our knowledge", §Introduction), but Martin's thesis classified speech against silence in imagined speech from ECoG, in an unpublished chapter [[2]](#ref-2) (Appendix). Multi-electrode models helped imagined detection in only 2 subjects (§Results). Envelopes pass a zero-phase, non-causal 0.25 Hz low-pass chosen for sentence length, as the authors note (§Methods), so the detector tracks a slow trial-phase signal and is offline only<!--calc-->. Verdict: standard.

### M03 Training: transfer across speech modes and subjects

**Usual approach:** 15 of 17 prior detectors with source text train and test within one participant and one mode; one transfers across modes [[3]](#ref-3) and one scores a pipeline leave-one-subject-out [[4]](#ref-4) (Appendix).

**State of the art:** Ko et al. (2025) [later], scalp EEG, 6 subjects, 500-ms windows: AUC 0.619 on unseen subjects without calibration, 0.801 after calibration on 10% of the test subject's data (MCC 0.382) [[8]](#ref-8).

Soroush et al. already transferred across overt, mouthed and imagined speech [[3]](#ref-3); the target adds perceived-to-imagined transfer in motor cortex for 3 subjects (§Discussion). Subject transfer used each subject's best imagined electrode, and only subjects whose best electrode reached p < 0.001 in all modes (Figs. 5 and 7 captions), so both were selected on test data. The population model keeps every subject in both training and validation folds (§Results), so it is not a held-out-subject test. Verdict: standard.

### M11 Ground truth: surrogate timing of imagined speech

**Usual approach:** Of the 3 prior imagined-speech detectors, 2 take labels from a paired overt or heard condition [[3]](#ref-3), [[4]](#ref-4) and 1 paces imagery with scrolling text [[2]](#ref-2) (Appendix).

**State of the art:** Soroush et al. (2022): imagined labels from the average overt onset and duration [[3]](#ref-3); the target adopts it (§Methods).

The authors state that the window overestimates onset delay and underestimates offset (§Methods). Yet "no speech" is chosen "to favor the selection of data before the go cue" (§Methods). The passive control, built to reject visual-cue responses (§Methods), is centred on the task cue, whose onset precedes the go cue by 2 to 4 s, so go-cue-specific activity is not tested<!--calc-->. The authors concede that covert vocal-tract activity is not ruled out without EMG (§Discussion). Verdict: standard; the main weakness of the imagined results.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued performed, perceived and imagined sentences, 60 trials per mode | Cued task trials | – | standard |
| M02 Training-only supervision | Forced-aligned audio labels for performed and perceived speech | Audio-derived speech/silence labels | – | standard |
| M03 Training and adaptation | Transfer across modes and subjects; pooled model | Within-participant, within-mode training (15) | EEG, unseen subject AUC 0.619; 0.801 with 10% calibration [[8]](#ref-8) [later] | standard |
| M04 Use-time action | Imagined, performed and perceived sentences, offline | Cued overt or attempted speech | – | standard |
| M05 Sensors | Subdural and epidural ECoG, 588 electrodes in 16 participants, 256 Hz | Clinical ECoG grids | – | standard |
| M06 Processing and decoding | Per-electrode linear model on 7 band envelopes | Overt or attempted speech from ECoG (15) | Imagined, sEEG, 7 participants: 69% median balanced accuracy [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Speech or silence per frame | Speech/non-speech state | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Imagined labels from average performed timing | Labels from a paired overt or heard condition (2) | Overt-timed surrogate labels [[3]](#ref-3) | standard |
| M12 Evaluation | Leave-one-trial-out frame accuracy; best electrode per subject; trial-wise permutation | Within-participant cross-validation with a chance level | – | standard |
| M13 Device and cost | Offline clinical recordings; data and code on request | Offline | – | not applicable |

## Where the claims outrun the evidence

- "imagined speech event detection from ECoG has not yet been attempted" (§Introduction): [[2]](#ref-2) reports it (one of two patients, 61%, unpublished chapter).
- 93.23% performed, 93.98% perceived and 86.81% imagined (§Results) are best electrodes among about 37 per subject<!--calc-->; the permutation test ran only on the best electrode (§Statistics).
- The recursive multi-electrode selection "should not be considered as rigorous as a held-out test set or nested cross-validation" (§Methods), as the authors say.

## What the field needs next

- M11: the same cue sequence with a no-imagery instruction as the null.
- M03: electrodes chosen on the source only; a population model scored on unseen subjects.
- M06: a median over all 16 subjects with nested electrode selection.

## Questions for the authors

- Did each permutation repeat the best-electrode selection?
- Were z-score statistics computed within training folds?
- How many trials per subject and mode remained after exclusions?
- How far before the go cue were "no speech" samples drawn, and do they overlap the passive window?

## Appendix: literature search

**M06 neural-speech-event-detection** (new topic). Inclusion rule: detectors that decide speech present versus absent over time (frame or segment speech/non-speech states, onsets or offsets) from EEG, MEG, ECoG, sEEG, intracortical or fNIRS recordings in any speech mode; acoustic voice activity detection on audio, output-side metrics, trial-level speech-versus-rest classification, reviews, analyses without a detector and papers that only cite a detector excluded; versions merged by title. Counts: slot-filled 7,345 unique studies; term search (neural term plus speech detection, voice activity, speech onset, speech/non-speech, idle-state terms; reference lists removed) 22 unique studies in slot records and 254 further folders in source texts, 289 folders in all, each with a decision. Included: 45 studies with source text including the target. At target time (first public 2024-07; prior before 2024-01, [concurrent] 2024-01 to 2025-01): 24 prior (17 with source text, 7 without: Kanas et al. 2014 DSP, Alasfour 2019, Koctúrová and Juhár 2018 and 2021, Hamilton and Tewfik 2021, Soroush et al. 2021 SMC and 2022 EMBC), 0 date unresolved, 9 [concurrent], 18 [later]; Kanas et al. 2014 TBME and DSP count as two detectors; Soroush et al. 2023 NER (mode discrimination) excluded. Usual design: overt or attempted speech from ECoG, 15 of 24; imagined mode 3 of 20 mode-classified, 4 unclassified; no [later] intracranial imagined detector. Same-group earlier detectors: 0. Recall sample: 30 source-text hits, 8 folders included, 3 prior, none with imagined speech. Known-item recall 1.0 (9 seeds). Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7).

**M03 neural-speech-detector-transfer** (new topic). Inclusion rule: same population; design classified as within-participant within-mode training only, cross-mode transfer, held-out-subject testing or pooled training; joint training on two modes is not transfer. Counts: slot-filled 1,526 unique studies; term search as for M06 (22 unique studies, 289 folders). Prior with source text 17: within-participant within-mode only 15, cross-mode transfer 1, held-out-subject testing 1 (pipeline level); 7 without source text unclassified. Known-item recall 1.0. Read in full: [[3]](#ref-3), [[4]](#ref-4), [[8]](#ref-8).

**M11 imagined-speech-detection-label-timing** (new topic). Inclusion rule: same population, imagined-speech detectors only; design classified by the source of imagined timing labels (paired overt or heard condition, visual pacing, cue-locked windows). Counts: slot-filled 234 unique studies; term search as for M06 (22 unique studies, 289 folders). Prior imagined detectors 3: paired overt or heard condition 2, visual pacing 1. Known-item recall 1.0. Read in full: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>de Borman, A., Wittevrongel, B., Dauwe, I., Carrette, E., Meurs, A., Van Roost, D., et al. “Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects.” *Communications Biology*, 2024, 7, 818. doi:[10.1038/s42003-024-06518-6](https://doi.org/10.1038/s42003-024-06518-6). Target. Published 5 July 2024; received 22 August 2023. [wiki: doi-10.1038-s42003-024-06518-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-024-06518-6/article.md) [wiki: pmc-11226700-ecogevent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11226700-ecogevent/article.md) [wiki: pmc-11226700-imagineddetect](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11226700-imagineddetect/article.md)
2. <a id="ref-2"></a>Martin, S. “Understanding and Decoding Imagined Speech using Electrocorticographic Recordings in Humans.” *École Polytechnique Fédérale de Lausanne, PhD thesis 7740*, 2017. doi:[10.5075/epfl-thesis-7740](https://doi.org/10.5075/epfl-thesis-7740). Prior; deciding prior for M06 (ECoG speech versus silence in listening, overt and imagined speech, Sec. 3.4.2) and M11 (visual pacing). [wiki: doi-10.5075-epfl-thesis-7740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5075-epfl-thesis-7740/article.md)
3. <a id="ref-3"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings.” *bioRxiv*, 2022. doi:[10.1101/2022.08.04.502829](https://doi.org/10.1101/2022.08.04.502829). Prior; cited by the target; state of the art for M06 and M11, deciding prior for M03 (published in NeuroImage 269:119913, 2023, doi:10.1016/j.neuroimage.2023.119913). [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
4. <a id="ref-4"></a>Sharon, R. A., Murthy, H. A. “The "Sound of Silence" in EEG -- Cognitive Voice Activity Detection.” *Proc. Interspeech 2020*, 2020, 2767-2771. doi:[10.21437/Interspeech.2020-2383](https://doi.org/10.21437/Interspeech.2020-2383). arXiv:[2010.05497](https://arxiv.org/abs/2010.05497). Prior; EEG speech and non-speech states in heard and imagined phrases, leave-one-subject-out testing of the pipeline scored by unit classification on heard EEG. [wiki: isca-sharon20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharon20_interspeech/article.md) [wiki: arxiv-2010.05497](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.05497/article.md)
5. <a id="ref-5"></a>Kanas, V. G., Mporas, I., Benz, H. L., Sgarbas, K. N., Bezerianos, A., Crone, N. E. “Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals.” *IEEE Transactions on Biomedical Engineering*, 2014, 61(4), 1241-1250. doi:[10.1109/TBME.2014.2298897](https://doi.org/10.1109/TBME.2014.2298897). Prior; overt speech activity detection from ECoG, one subject. [wiki: pmc-4005607-speechad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4005607-speechad/article.md)
6. <a id="ref-6"></a>Moses, D. A., Leonard, M. K., Makin, J. G., Chang, E. F. “Real-time decoding of question-and-answer speech dialogue using human cortical activity.” *Nature Communications*, 2019, 10, 3096. doi:[10.1038/s41467-019-10994-4](https://doi.org/10.1038/s41467-019-10994-4). Prior; cited by the target; speech event detection of perceived and produced speech from ECoG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity) [wiki: doi-10.1038-s41467-019-10994-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-019-10994-4/article.md) [wiki: pmc-6667454-qa](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qa/article.md) [wiki: pmc-6667454-qadecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadecode/article.md) [wiki: pmc-6667454-qadialogue](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadialogue/article.md)
7. <a id="ref-7"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385, 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). Prior; cited by the target; real-time detection of attempted words from ECoG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md)
8. <a id="ref-8"></a>Ko, B., Kim, S., Lee, S. “Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2511.13739](https://doi.org/10.48550/arXiv.2511.13739). arXiv:[2511.13739](https://arxiv.org/abs/2511.13739). Later; state of the art for M03 (EEG, unseen subject without and with 10% calibration). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/subject-independent-imagined-speech-detection-via-cross-subject-generalization-and-calibration) [wiki: arxiv-2511.13739](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.13739/article.md)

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
- [`components/M03/neural-speech-detector-transfer.csv`](../../components/M03/neural-speech-detector-transfer.csv): M03 topic "neural-speech-detector-transfer", every candidate paper with its decision (1526 slot-filled, 22 pattern match, usual design in 15, 3 read in full)
- [`components/M06/neural-speech-event-detection.csv`](../../components/M06/neural-speech-event-detection.csv): M06 topic "neural-speech-event-detection", every candidate paper with its decision (7345 slot-filled, 22 pattern match, usual design in 15, 6 read in full)
- [`components/M11/imagined-speech-detection-label-timing.csv`](../../components/M11/imagined-speech-detection-label-timing.csv): M11 topic "imagined-speech-detection-label-timing", every candidate paper with its decision (234 slot-filled, 22 pattern match, usual design in 2, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Decoding speech intent from non-frontal cortical areas

Prashanth Ravi Prakash, Tianhao Lei, Robert D. Flint, Jason K. Hsieh, Zachary Fitzgerald, Emily Mugler, Jessica Templer, Matthew A. Goldrick, Matthew C. Tate, Joshua Rosenow, Joshua Glaser, Marc W. Slutzky. Journal of Neural Engineering 22(1):016024, 2025. [doi:10.1088/1741-2552/adaa20](https://doi.org/10.1088/1741-2552/adaa20)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued single words: reading, naming, repetition | Cued task trials |  | ● Standard (Five task variants across 9 participants; S1 and S2 without a go cue (Sec. 2.3).) |
| M02 Teacher signal | Hand-marked voice onset and offset from the audio | Audio-derived speech/silence labels |  | ● Standard (Labels marked in audio software (Sec. 2.5).) |
| M03 Train / calibrate | Per-participant SVM, grid search in training folds | Within-participant training |  | ● Standard (20 random 80/20 resamplings (Sec. 2.7).) |
| M04 Use-time act | Overt monosyllabic words, offline | Cued overt or attempted speech |  | ● Standard (No participant had a speech deficit (Sec. 2.1).) |
| M05 Sensing | ECoG and sEEG over temporal and parietal lobes only, 9 participants | Perisylvian ECoG during overt or attempted speech |  | ● Standard (Preceded by mostly non-motor sEEG detection [@soroush2022nested].) |
| M06 Decoding | RBF-SVM on 100 ms high-gamma windows before voice onset | Overt or attempted speech detected from ECoG | 18 of 18 | ● Standard (65.3% one window, 67.5% four windows at 100 to 0 ms before onset (Sec. 3.3).) |
| M07 Runtime aids | None | None |  | – Not applicable (Binary classification, no lexicon.) |
| M08 Output | Speech intent or silence per window | Speech/non-speech state |  | ● Standard (Balanced classes (Sec. 2.5).) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Silence 1.5 s (0.5 s auditory) after offset; no articulator timing | Audio-timed speech and rest windows |  | ● Standard (Pre-voice window can include pre-sound articulation (Sec. 2.2).) |
| M12 Evaluation | Intent versus instructed delay, 5 participants | Speech versus rest or silence only | 18 of 18 | ● Standard (Metzger 2022 trained on a preparation class; delay window not matched for the go cue (Sec. 2.5, 3.4).) |
| M13 Hardware & limits | Epilepsy monitoring and awake craniotomy; data on request | Clinical intracranial monitoring |  | ● Standard (Data not public (Data availability).) |

</details>

## Verdict

The paper's headline [[1]](#ref-1), speech intent separated from silence at 65.3% mean accuracy with one 100 ms window ending at voice onset (67.5% with four windows; 9 participants, temporal and parietal electrodes), had no shared measure at publication: none of the 20 earlier detectors with methods available scores pre-onset windows from non-frontal electrodes (Appendix), and the nearest [concurrent] number is the 60.13% to 93.79% balanced accuracy of continuous detection over all sEEG contacts during speech [[2]](#ref-2). Electrode placement (M05), decoder (M06) and evaluation (M12) are standard: single temporal sEEG channels already detected speech [[3]](#ref-3), and an earlier detector was trained to tell speech from a cued preparation epoch [[4]](#ref-4). The delay control is weaker than its conclusion: five participants, 64.33 ± 12.1% against 67.7 ± 8.5%, and a delay window that, unlike the intent window, follows no go cue (Sec. 2.5, 3.4). Use in people with frontal lesions is untested: no participant had a speech deficit or a reported frontal lesion (Sec. 2.1).

## Against the field, component by component

### M05 Sensors: temporal and parietal electrodes only

**Usual approach:** ECoG during overt or attempted speech (18 of 27 earlier detectors, Appendix) [[5]](#ref-5), [[6]](#ref-6); the paper keeps only temporal and parietal electrodes (Sec. 2.1).

**State of the art:** Verwoert et al. (2024) [concurrent] detect overt speech in all 30 sEEG participants and rank supramarginal and transverse temporal cortex among the best sites, scoring the spoken period [[2]](#ref-2).

None of the 20 earlier detectors restricts electrodes this way (Appendix), but Soroush et al. showed single temporal channels detecting speech, imagined mode included [[3]](#ref-3); only the restriction is new. The authors themselves note "hints of increasing HG power in temporal areas during speech production" in earlier ECoG work (Sec. 4.1), which makes "has not been previously described" (Sec. 4.1) too strong. Verdict: standard.

### M06 Decoding: pre-onset window classification

**Usual approach:** Frame-level detection during overt or attempted speech from ECoG (18 of 27, Appendix), such as SVM detection at 98.8% in one subject [[7]](#ref-7); the paper sweeps a balanced RBF-SVM window classifier toward voice onset (Sec. 2.5, 2.7).

**State of the art:** Verwoert et al. (2024) [concurrent], 60.13% to 93.79% balanced accuracy over imbalanced frames including the spoken period; their lag sweep peaks just before alignment, unseparated from articulation [[2]](#ref-2).

The sweep adds timing (above chance from 300 ms before onset, Sec. 3.3). Silence starts 1.5 s after voice offset (0.5 s in the auditory tasks, Sec. 2.5). In the same five participants, replacing silence with the delay epoch lowers accuracy from 67.7% to 64.33% (Sec. 3.4); a detector that must also reject cue and delay periods would score near the lower figure. The authors note that the two participants below chance had fewer than 60 trials (Sec. 3.3). Verdict: standard.

### M12 Evaluation: production versus working-memory control

**Usual approach:** Of the 20 earlier detectors with methods available (27 in all), 18 score speech against rest or silence only, one separates produced from perceived events [[5]](#ref-5) and one trains on a speech-preparation class during a countdown before the go cue [[4]](#ref-4) (Appendix).

**State of the art:** – (no intent-versus-delay accuracy before 2025, Appendix).

Metzger et al. used the preparation class only to help training; the target is first among the 20 to report intent-versus-delay accuracy as a control (Appendix), a narrow step on a known design. Its execution does not carry the conclusion that the signal "truly was related to motor intent" (Sec. 4): the intent window follows the green go screen, while the delay window, 0.9 to 1 s after the word disappeared, follows the word's offset rather than a go cue (Sec. 2.5), so cue-evoked visual and attentional responses also separate the classes; the go-cue check rests on example electrodes (Fig. 3) and one occipital control (Sec. 3.3). With five participants, a non-significant rank-sum test does not show equivalence, and the −200 ms offset differs (p = 0.007, Sec. 3.4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued single words: reading, naming, repetition | Cued task trials | – | standard |
| M02 Training-only supervision | Hand-marked voice onset and offset from the audio | Audio-derived speech/silence labels | – | standard |
| M03 Training and adaptation | Per-participant SVM, grid search in training folds | Within-participant training | – | standard |
| M04 Use-time action | Overt monosyllabic words, offline | Cued overt or attempted speech | – | standard |
| M05 Sensors | ECoG and sEEG over temporal and parietal lobes only, 9 participants | Perisylvian ECoG during overt or attempted speech | 30 sEEG participants, region-wise [[2]](#ref-2) [concurrent] | standard |
| M06 Processing and decoding | RBF-SVM on 100 ms high-gamma windows before voice onset | Overt or attempted speech detected from ECoG (18) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Speech intent or silence per window | Speech/non-speech state | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Silence 1.5 s (0.5 s auditory) after offset; no articulator timing | Audio-timed speech and rest windows | – | standard |
| M12 Evaluation | Intent versus instructed delay, 5 participants | Speech versus rest or silence only (18) | – | standard |
| M13 Device and cost | Epilepsy monitoring and awake craniotomy; data on request | Clinical intracranial monitoring | – | standard |

## Where the claims outrun the evidence

- "include people with frontal lobe damage" (Abstract) is untested: no participant had a reported frontal lesion (Sec. 2.1). The authors raise an efference copy as one explanation, which a frontal lesion could remove, while arguing the signal "may be more than an efference copy signal" (Sec. 4.1).
- Voice onset is hand-marked from a lapel microphone (Sec. 2.2, 2.5); without articulator or EMG timing, the last 100 ms window can contain movement before sound.

## What the field needs next

- M12: catch trials in which the go screen appears but no speech is required, matching the cue across classes.
- M05: within-participant comparisons with and without frontal contacts, and recordings in people with frontal lesions.
- M06: whole-session detection scored as false activations per minute.

## Questions for the authors

- What was the go-cue-to-voice-onset time per participant?
- Were the 80/20 splits made by trial, keeping each trial's intent and silence windows on one side?

## Appendix: literature search

**M06 neural-speech-event-detection** (topic table extended). Inclusion rule: detectors that decide speech present versus absent over time (frame or segment speech/non-speech states, onsets or offsets) from EEG, MEG, ECoG, sEEG, intracortical or fNIRS recordings in any speech mode; acoustic voice activity detection, output-side metrics, trial-level speech-versus-rest classification without event timing, reviews, analyses without a detector and papers that only cite a detector excluded; versions and multiple reports of one experiment merged by title. The target is included as window-level speech-intent versus silence classification swept over offsets to voice onset. Counts: slot-filled 7,345 unique studies; keyword matches 22 unique studies in slot records plus 254 further source-text records, 289 records with a decision each. At target time (first public 2025-01; prior before 2024-07, [concurrent] 2024-07 to 2025-07): 27 prior (20 with source text, 7 without), 12 [concurrent], 2 date unresolved, 11 [later]. Usual design: overt or attempted speech from ECoG, 18 of 27 prior (signal: ECoG 18, sEEG 3, EEG 4, MEG 1, intracortical 1). Electrodes restricted to temporal and parietal cortex with an offset sweep to voice onset: 0 of 20 prior with source text, 7 unclassified. Of 24 [concurrent], [later] or date-unresolved detectors with source text, none reports pre-onset accuracy from non-frontal electrodes; Verwoert et al. [concurrent] count the most significant sEEG channels at lags just before alignment and state that pre- and post-articulation signals are not separated (Discussion), and Bras et al. 2024 [concurrent] use a pre-articulation scalp-EEG window. Target references: 61, of which 2 detectors are included (Moses et al. 2021, Metzger et al. 2023) and Soroush et al. 2023 (conference report of the same experiment as Soroush et al. 2022) is merged; a 2023 BCI Society abstract by the same group (4 participants) is an earlier report of the same experiment, merged with the target; the rest are decoders without a detector or neuroscience, lesion and methods studies. Known-item recall 1.0 (6 seeds). Read in full: [[3]](#ref-3), [[5]](#ref-5), [[7]](#ref-7), [[6]](#ref-6), [[2]](#ref-2).

**M12 speech-intent-detection-production-controls** (new topic). Inclusion rule: same population; design classified by the non-speech epochs a detector is scored against: rest or silence only, perceived speech, other speech modes, or a task epoch that shares the cue and memory load without production (instructed delay, working memory). Counts: slot-filled 6,960 unique studies; keyword matches 22 unique studies in slot records plus 254 further source-text records, the same 289 records and decisions as the M06 topic. 27 prior detectors: 20 with source text classified, 7 unclassified. Rest or silence only 18 of 20; produced versus perceived events 1 of 20 [[5]](#ref-5); speech-preparation epoch as a training class 1 of 20 [[4]](#ref-4); reported intent-versus-delay accuracy 0 of 20 (terms: instructed delay, delay period, working memory, speech preparation, countdown, hold period, before or prior to speech or voice onset; each hit read at the matching passage). Recall sample: 30 source-text hits, 3 prior detectors, none with a delay contrast. Known-item recall 1.0 (6 seeds). Read in full: [[5]](#ref-5), [[3]](#ref-3), [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Prakash, P. R., Lei, T., Flint, R. D., Hsieh, J. K., Fitzgerald, Z., Mugler, E., et al. “Decoding speech intent from non-frontal cortical areas.” *Journal of Neural Engineering*, 2025, 22(1), 016024. doi:[10.1088/1741-2552/adaa20](https://doi.org/10.1088/1741-2552/adaa20). Target. Accepted 14 January 2025; Version of Record 13 February 2025. [wiki: doi-10.1088-1741-2552-adaa20](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-adaa20/article.md)
2. <a id="ref-2"></a>Verwoert, M., Ottenhoff, M. C., Tousseyn, S., van Dijk, J. P., Kubben, P. L., Herff, C. “Moving beyond the motor cortex: A brain-wide evaluation of target locations for intracranial speech neuroprostheses.” *Cell Reports*, 2025, 44(9), 116241. doi:[10.1016/j.celrep.2025.116241](https://doi.org/10.1016/j.celrep.2025.116241). [concurrent]; bioRxiv preprint doi:10.1101/2024.11.29.626019 posted 2024-12-03; nearest region-wise speech detector. [concurrent] [wiki: doi-10.1016-j.celrep.2025.116241](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.celrep.2025.116241/article.md)
3. <a id="ref-3"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings.” *bioRxiv*, 2022. doi:[10.1101/2022.08.04.502829](https://doi.org/10.1101/2022.08.04.502829). Prior; deciding prior for M05 and M12 (sEEG speech activity detection with narrow motor coverage). Conference report cited by the target as Soroush et al. 2023 (NER); journal version NeuroImage 269:119913, 2023, doi:10.1016/j.neuroimage.2023.119913. [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
4. <a id="ref-4"></a>Metzger, S. L., Liu, J. R., Moses, D. A., Dougherty, M. E., Seaton, M. P., Littlejohn, K. T., et al. “Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis.” *Nature Communications*, 2022, 13, 6510. doi:[10.1038/s41467-022-33611-3](https://doi.org/10.1038/s41467-022-33611-3). Prior; deciding prior for M12 (speech detector trained with a speech-preparation class during a countdown before the go cue). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa) [wiki: doi-10.1038-s41467-022-33611-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-022-33611-3/article.md) [wiki: pmc-9643551-bravospell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9643551-bravospell/article.md)
5. <a id="ref-5"></a>Moses, D. A., Leonard, M. K., Makin, J. G., Chang, E. F. “Real-time decoding of question-and-answer speech dialogue using human cortical activity.” *Nature Communications*, 2019, 10, 3096. doi:[10.1038/s41467-019-10994-4](https://doi.org/10.1038/s41467-019-10994-4). Prior; deciding prior for M12 (detector separating perceived and produced speech events). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity) [wiki: doi-10.1038-s41467-019-10994-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-019-10994-4/article.md) [wiki: pmc-6667454-qa](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qa/article.md) [wiki: pmc-6667454-qadecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadecode/article.md) [wiki: pmc-6667454-qadialogue](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadialogue/article.md)
6. <a id="ref-6"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385, 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). Prior; cited by the target; real-time detection of attempted words from ECoG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md)
7. <a id="ref-7"></a>Kanas, V. G., Mporas, I., Benz, H. L., Sgarbas, K. N., Bezerianos, A., Crone, N. E. “Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals.” *IEEE Transactions on Biomedical Engineering*, 2014, 61(4), 1241-1250. doi:[10.1109/TBME.2014.2298897](https://doi.org/10.1109/TBME.2014.2298897). Prior; SVM speech activity detection from ECoG during overt speech, one subject. [wiki: pmc-4005607-speechad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4005607-speechad/article.md)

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
- [`components/M06/neural-speech-event-detection.csv`](../../components/M06/neural-speech-event-detection.csv): M06 topic "neural-speech-event-detection", every candidate paper with its decision (7345 slot-filled, 22 pattern match, usual design in 15, 6 read in full)
- [`components/M12/speech-intent-detection-production-controls.csv`](../../components/M12/speech-intent-detection-production-controls.csv): M12 topic "speech-intent-detection-production-controls", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

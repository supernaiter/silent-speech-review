# Decoding speech intent from non-frontal cortical areas

Prashanth Ravi Prakash, Tianhao Lei, Robert D. Flint, Jason K. Hsieh, Zachary Fitzgerald, Emily Mugler, Jessica Templer, Matthew A. Goldrick, Matthew C. Tate, Joshua Rosenow, Joshua Glaser, Marc W. Slutzky. Journal of Neural Engineering 22(1):016024, 2025. [doi:10.1088/1741-2552/adaa20](https://doi.org/10.1088/1741-2552/adaa20)

## Verdict

The paper's headline [[1]](#ref-1), speech intent separated from silence at 65.3% mean accuracy with one 100 ms window ending at voice onset (67.5% with four windows; 9 participants, temporal and parietal electrodes only), had no shared measure at publication: none of the 20 earlier detectors with methods available scores pre-onset windows from non-frontal electrodes (Appendix), and the nearest number today is the [concurrent] 60.13% to 93.79% balanced accuracy of continuous detection over all sEEG contacts during speech [[2]](#ref-2). The one component ahead of the field is the evaluation design (M12): no earlier detector contrasted intent with an instructed-delay epoch (Appendix). Electrode placement (M05) and the decoder (M06) are standard, because Soroush et al. already detected overt, mouthed and imagined speech from sEEG with narrow motor coverage [[3]](#ref-3). The delay control is weaker than its conclusion: five participants, 64.33 ± 12.1% against 67.7 ± 8.5%, and a delay window that, unlike the intent window, follows no go cue (Sec. 2.5, 3.4). Use in people with frontal lesions is untested, since every participant had intact frontal cortex and no speech deficit (Sec. 2.1).

## Against the field, component by component

### M05 Sensors: temporal and parietal electrodes only

**Usual approach:** ECoG over perisylvian cortex, sensorimotor contacts included, during overt or attempted speech (18 of 27 earlier detectors, Appendix) [[4]](#ref-4), [[5]](#ref-5); the paper keeps only temporal and parietal electrodes (Sec. 2.1).

**State of the art:** Verwoert et al. (2024) [concurrent] detect overt speech in all 30 sEEG participants and rank supramarginal and transverse temporal cortex among the best sites, scoring the spoken period [[2]](#ref-2).

Soroush et al. mapped single-channel detection with "narrow coverage of the motor cortices", imagined-mode channels included in temporal gyri [[3]](#ref-3). The authors' statement that an intent signal here "has not been previously described" (Sec. 4.1) is too strong, though they cite the Soroush conference report and argue it did not address intent (Sec. 1). Verdict: standard.

### M06 Decoding: pre-onset window classification

**Usual approach:** Frame-level detection during overt or attempted speech from ECoG (18 of 27, Appendix), such as SVM detection at 98.8% in one subject [[6]](#ref-6); the paper sweeps a balanced RBF-SVM window classifier toward voice onset (Sec. 2.5, 2.7).

**State of the art:** Verwoert et al. (2024) [concurrent], 60.13% to 93.79% balanced accuracy including the spoken period [[2]](#ref-2); no intracranial pre-onset comparator exists before or after the paper (Appendix).

The sweep adds timing (above chance from 300 ms before onset, Sec. 3.3). Silence starts 1.5 s after voice offset (Sec. 2.5) (the easiest non-speech epoch), so a continuous detector that must reject delay and cue periods would score nearer the 64.33% delay contrast than the 65.3% to 67.5% headline<!--calc-->. The authors note that the two participants below chance had fewer than 60 trials (Sec. 3.3). Verdict: standard.

### M12 Evaluation: production versus working-memory control

**Usual approach:** Of the 20 earlier detectors with methods available (27 in all), 19 score speech against rest or silence only and one separates produced from perceived events [[4]](#ref-4); none uses an instructed-delay contrast (Appendix).

**State of the art:** – ; Soroush et al. (2022) compare overt, mouthed and imagined modes, not a memory control [[3]](#ref-3).

Contrasting the pre-onset window with a memory delay separates production from retrieval and memory, a design no earlier detector used (Appendix). Its execution does not carry the conclusion that the signal "truly was related to motor intent" (Sec. 4): the intent window follows the green go screen, while the delay window, 0.9 to 1 s after the word disappeared, follows no new stimulus (Sec. 2.5), so cue-evoked visual and attentional responses also separate the classes; the go-cue check rests on example electrodes (Fig. 3) and one participant's occipital control (Sec. 3.3). With five participants, a non-significant rank-sum test does not show equivalence, and the −200 ms offset differs (p = 0.007, Sec. 3.4). Verdict: ahead by design.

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
| M11 Reference construction | Audio-timed windows; no articulator timing | Audio-timed speech and rest windows | – | standard |
| M12 Evaluation | Intent versus instructed delay, 5 participants | Speech versus rest or silence only (19) | – | ahead |
| M13 Device and cost | Epilepsy monitoring and awake craniotomy; data on request | Clinical intracranial monitoring | – | standard |

## Where the claims outrun the evidence

- "include people with frontal lobe damage" (Abstract) is untested: frontal cortex was intact in all participants (Sec. 2.1), and the authors raise an efference copy as an explanation (Sec. 4.1), which a frontal lesion would remove.
- Voice onset is hand-marked from a lapel microphone (Sec. 2.2, 2.5); without articulator or EMG timing, the last 100 ms window can contain movement before sound.

## What the field needs next

- M12: catch trials in which the go screen appears but no speech is required, matching the cue across classes.
- M05: within-participant comparisons with and without frontal contacts, and recordings in people with frontal lesions.
- M06: continuous detection over whole sessions, scored as false activations per minute.

## Questions for the authors

- What was the go-cue-to-voice-onset time per participant?
- Were the 80/20 splits made by trial, keeping each trial's intent and silence windows on one side?
- What are the intent-versus-delay accuracies for S4 to S8 individually?

## Appendix: literature search

**M06 neural-speech-event-detection** (topic table extended). Inclusion rule: detectors that decide speech present versus absent over time (frame or segment speech/non-speech states, onsets or offsets) from EEG, MEG, ECoG, sEEG, intracortical or fNIRS recordings in any speech mode; acoustic voice activity detection, output-side metrics, trial-level speech-versus-rest classification without event timing, reviews, analyses without a detector and papers that only cite a detector excluded; versions and multiple reports of one experiment merged by title. The target is included as window-level speech-intent versus silence classification swept over offsets to voice onset. Counts: slot-filled 7,345 unique studies; keyword matches 22 unique studies in slot records plus 254 further source-text records, 289 records with a decision each. At target time (first public 2025-01; prior before 2024-07, [concurrent] 2024-07 to 2025-07): 27 prior (20 with source text, 7 without), 12 [concurrent], 2 date unresolved, 11 [later]. Usual design: overt or attempted speech from ECoG, 18 of 27 prior (signal: ECoG 18, sEEG 3, EEG 4, MEG 1, intracortical 1). Electrodes restricted to temporal and parietal cortex with an offset sweep to voice onset: 0 of 20 prior with source text, 7 unclassified. Of 24 [concurrent], [later] or date-unresolved detectors with source text, none scores an intracranial pre-onset window; one [concurrent] scalp-EEG study labels a pre-articulation window for imagined-speech segmentation (Bras et al. 2024). Target references: 61, of which 2 detectors are included (Moses et al. 2021, Metzger et al. 2023) and Soroush et al. 2023 (conference report of the same experiment as Soroush et al. 2022) is merged; the rest are decoders without a detector or neuroscience, lesion and methods studies. Known-item recall 1.0 (6 seeds). Read in full: [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6), [[5]](#ref-5), [[2]](#ref-2).

**M12 speech-intent-detection-production-controls** (new topic). Inclusion rule: same population; design classified by the non-speech epochs a detector is scored against: rest or silence only, perceived speech, other speech modes, or a task epoch that shares the cue and memory load without production (instructed delay, working memory). Counts: slot-filled 6,960 unique studies; keyword matches 22 unique studies in slot records plus 254 further source-text records, the same 289 records and decisions as the M06 topic. 27 prior detectors: 20 with source text classified, 7 unclassified. Rest or silence only 19 of 20; produced versus perceived events 1 of 20 [[4]](#ref-4); instructed-delay or working-memory contrast 0 of 20 (terms: instructed delay, delay period, working memory, preparation or hold period, before or prior to speech or voice onset; each hit read at the matching passage). Recall sample: 30 source-text hits, 3 prior detectors, none with a delay contrast. Known-item recall 1.0 (6 seeds). Read in full: [[4]](#ref-4), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [decoding-speech-intent-from-non-frontal-cortical-areas.bib](decoding-speech-intent-from-non-frontal-cortical-areas.bib).

1. <a id="ref-1"></a>Prakash, P. R., Lei, T., Flint, R. D., Hsieh, J. K., Fitzgerald, Z., Mugler, E., et al. “Decoding speech intent from non-frontal cortical areas.” *Journal of Neural Engineering*, 2025, 22(1), 016024. doi:[10.1088/1741-2552/adaa20](https://doi.org/10.1088/1741-2552/adaa20). Target. Accepted 14 January 2025; Version of Record 13 February 2025. [wiki: doi-10.1088-1741-2552-adaa20](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-adaa20/article.md)
2. <a id="ref-2"></a>Verwoert, M., Ottenhoff, M. C., Tousseyn, S., van Dijk, J. P., Kubben, P. L., Herff, C. “Moving beyond the motor cortex: A brain-wide evaluation of target locations for intracranial speech neuroprostheses.” *Cell Reports*, 2025, 44(7), 116241. doi:[10.1016/j.celrep.2025.116241](https://doi.org/10.1016/j.celrep.2025.116241). [concurrent]; bioRxiv preprint doi:10.1101/2024.11.29.626019 posted 2024-12-03; nearest region-wise speech detector. [concurrent] [wiki: doi-10.1016-j.celrep.2025.116241](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.celrep.2025.116241/article.md)
3. <a id="ref-3"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings.” *bioRxiv*, 2022. doi:[10.1101/2022.08.04.502829](https://doi.org/10.1101/2022.08.04.502829). Prior; deciding prior for M05 and M12 (sEEG speech activity detection with narrow motor coverage). Conference report cited by the target as Soroush et al. 2023 (NER); journal version NeuroImage 269:119913, 2023, doi:10.1016/j.neuroimage.2023.119913. [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
4. <a id="ref-4"></a>Moses, D. A., Leonard, M. K., Makin, J. G., Chang, E. F. “Real-time decoding of question-and-answer speech dialogue using human cortical activity.” *Nature Communications*, 2019, 10, 3096. doi:[10.1038/s41467-019-10994-4](https://doi.org/10.1038/s41467-019-10994-4). Prior; deciding prior for M12 (detector separating perceived and produced speech events). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity) [wiki: doi-10.1038-s41467-019-10994-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-019-10994-4/article.md) [wiki: pmc-6667454-qa](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qa/article.md) [wiki: pmc-6667454-qadecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadecode/article.md) [wiki: pmc-6667454-qadialogue](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadialogue/article.md)
5. <a id="ref-5"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385, 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). Prior; cited by the target; real-time detection of attempted words from ECoG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md)
6. <a id="ref-6"></a>Kanas, V. G., Mporas, I., Benz, H. L., Sgarbas, K. N., Bezerianos, A., Crone, N. E. “Joint Spatial-Spectral Feature Space Clustering for Speech Activity Detection from ECoG Signals.” *IEEE Transactions on Biomedical Engineering*, 2014, 61(4), 1241-1250. doi:[10.1109/TBME.2014.2298897](https://doi.org/10.1109/TBME.2014.2298897). Prior; SVM speech activity detection from ECoG during overt speech, one subject. [wiki: pmc-4005607-speechad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4005607-speechad/article.md)

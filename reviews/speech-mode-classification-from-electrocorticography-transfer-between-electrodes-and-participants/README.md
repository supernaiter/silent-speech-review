# Speech mode classification from electrocorticography: transfer between electrodes and participants

Aurélie de Borman, Benjamin Wittevrongel, Bob Van Dyck, Kato Van Rooy, Evelien Carrette, Alfred Meurs, Dirk Van Roost, Marc M. Van Hulle. Journal of Neural Engineering 22(4):046033, 2025. [doi:10.1088/1741-2552/adf2de](https://doi.org/10.1088/1741-2552/adf2de)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued sentence and word trials | Cued task trials |  | ● Standard (34 datasets, 29 participants (§2.3).) |
| M02 Teacher signal | None | None |  | – Not applicable (Labels from the cue (§2.3).) |
| M03 Train / calibrate | Neighbour-electrode and PCA transfer across participants | Within-participant only | 30 of 30 | ● Standard (Best source picked on the target (Fig. 5).) |
| M04 Use-time act | Five speech modes, offline | Cued overt or attempted speech |  | ● Standard (Overlapping modes deferred (§4).) |
| M05 Sensing | ECoG, 892 electrodes, 29 participants | Clinical ECoG grids |  | ● Standard (Right-hemisphere advantage reported earlier [@verwoert2024moving].) |
| M06 Decoding | Shrinkage LDA on 7 band envelopes | Per-participant linear classifiers on band power |  | ● Standard (As in the group's 2024 detector.) |
| M07 Runtime aids | None | None |  | – Not applicable (Mode classification, no lexicon.) |
| M08 Output | Five speech modes plus silence across the cohort | Speech versus silence or rest | 29 of 29 | ● Standard (Listening, overt and imagined already discriminated [@proix2022imagined]; reading is new.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Cue-timed labels | Cue- or audio-timed trial labels |  | ● Standard (Silence from one trial phase (§2.4).) |
| M12 Evaluation | 10-fold cross-validation per participant | Within-participant cross-validation |  | ● Standard (No per-participant permutation test.) |
| M13 Hardware & limits | Offline; data on request | Offline |  | – Not applicable (No code statement.) |

</details>

## Verdict

The headline 96.49% [[1]](#ref-1) (three classes, balanced, best of 34 datasets that differ in class count) cannot be ranked against any earlier result: the nearest, a three-way perception/production/rest classifier at 91.68% mean over five participants [[2]](#ref-2), differs in class balance, validation and statistic, and no later study reports either task. The output (M08) is standard: listening, overt and imagined speech were already discriminated from ECoG [[3]](#ref-3); 5 of 41 earlier speech-state studies separate speech modes (Appendix), and reading, the one new class, is confounded with visual input (§2.3). The four-class mean is 60.91% against 25% chance, with imagining confused with silence (§3.2). Participant transfer (M03) is standard: 3 earlier studies, one by this group [[4]](#ref-4), already tested on unseen participants (Appendix). Its claim that transfer "is feasible" needs target labels to pick the source; the leave-one-subject-out model fell below chance for some participants (§3.4).

## Against the field, component by component

### M08 Output: speech-mode classes

**Usual approach:** 29 of 33 earlier speech-state classifiers with source text decide only speech versus silence or rest (Appendix) [[5]](#ref-5); the paper outputs five modes plus silence across the cohort, though not all modes were collected for each participant (§2.3).

**State of the art:** No study reports the five-mode task. The nearest is Schippers et al. (2024): perception, production and rest from high-density ECoG, five participants, leave-one-out, rest-dominated classes, 91.68% for overt and 90.69% for mimed production [[2]](#ref-2). Kwon et al. [concurrent] classify overt, mimed and imagined speech from ECoG [[6]](#ref-6).

Mode discrimination predates the authors' "two outcomes" framing (§1). Proix et al., cited by the target only for imagery, discriminated "listening vs overt vs imagined" speech from ECoG [[3]](#ref-3); Moses et al. predicted whether a question "is being heard" or an answer "is being produced" [[7]](#ref-7); Kamavuako et al. separated overt from covert speech with fNIRS at 95.14% [[8]](#ref-8); Herff et al. separated audible, silently uttered and imagined speech from no speech [[9]](#ref-9) [[10]](#ref-10). Schippers et al. joined perception and mimed production in one classifier [[2]](#ref-2). What remains new is reading as a class and mouthing beside imagining in one cohort (Appendix). Verdict: standard. Reading and mouthing were the most misclassified modes (§3.1).

### M03 Training: transfer across electrodes and participants

**Usual approach:** 30 of 33 earlier speech-state classifiers train and test within each participant; 3 test on unseen participants [[11]](#ref-11), [[12]](#ref-12), [[4]](#ref-4) (Appendix). The paper extends the group's single-electrode subject transfer [[4]](#ref-4) with a 2 cm neighbour rule and hemisphere mirroring (§2.6), and fits principal components on the target for the source classifier (§2.7).

**State of the art:** No study reports participant transfer for speech-mode classification; on a different task, Ko et al. (2025) [concurrent] reach AUC 0.801 for EEG imagined speech versus idle on a held-out subject after calibration with 10% of its data [[13]](#ref-13).

Single-electrode transfer stayed within 3% of the electrode's own model for 243 of 732 electrodes, about one in three<!--calc-->, and own models were better overall (§3.3). For participant models, the reported transfer is a maximum over sources scored on the target (Fig. 5), and mixed transfer picks sources "based on the accuracy on the training data of the target subject" (§3.4), so its parity with no transfer (p = 0.2345) is calibration with labelled target data. The authors concede full transfer "did not yield satisfying results" (§4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued sentence and word trials | Cued task trials | – | standard |
| M02 Training-only supervision | None | None | – | not applicable |
| M03 Training and adaptation | Neighbour-electrode and PCA transfer across participants | Within-participant only (30) | – | standard |
| M04 Use-time action | Five speech modes, offline | Cued overt or attempted speech | – | standard |
| M05 Sensors | ECoG, 892 electrodes, 29 participants | Clinical ECoG grids | – | standard |
| M06 Processing and decoding | Shrinkage LDA on 7 band envelopes | Per-participant linear classifiers on band power | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Five speech modes plus silence across the cohort | Speech versus silence or rest (29) | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cue-timed labels | Cue- or audio-timed trial labels | – | standard |
| M12 Evaluation | 10-fold cross-validation per participant | Within-participant cross-validation | – | standard |
| M13 Device and cost | Offline; data on request | Offline | – | not applicable |

## Where the claims outrun the evidence

- "We demonstrated that model transfer across participants is feasible" (§5): only with target labels choosing the source (§3.4). The model trained on all other participants was "in some cases even performing below chance level" (§3.4), while §4 says performance "remained above chance level".
- Reading and listening follow a written or a spoken word (§2.3), so separating them can rest on visual versus auditory input; no sensory control is reported.
- Word-paradigm blocks hold one execution mode each (§2.3), and cross-validation (§2.5) is not said to respect blocks, so block drifts can separate speaking, mouthing and imagining; block-wise folds are needed.
- Silence is always the second before a listening trial (§2.4), so silence-versus-mode accuracy partly encodes trial phase.
- The "unexpected" right-hemisphere advantage (§4) matches Verwoert et al.'s "more focal clustering in the right hemisphere" [[5]](#ref-5); the authors call their explanation speculative (§4).
- Both headlines are maxima, the best of 892 electrodes and the best participant (§3.1, §3.2), without a per-participant permutation test.
- Single-electrode transfer counts 732 electrodes in §3.3 and 739 in the Fig. 4 caption.

## What the field needs next

- M08: interleaved listening, reading and attempted speech in one unsegmented session, scored frame by frame, with sensory controls (overlapping modes are deferred by the authors, §4).
- M03: a source chosen without target labels, reported beside leave-one-subject-out.

## Questions for the authors

- How many trials per class and participant remained after undersampling?
- Which datasets contain all five modes, and did participant P8 have imagining trials?
- Were word-paradigm folds split by block?
- How was the source participant chosen for full transfer?

## Appendix: literature search

**M08 neural-speech-mode-classification** (new topic). Inclusion rule: neural classifiers whose output is a speech state, speech present versus absent (frame, event or trial level) or a choice among speech modes (production, perception, imagery, mouthing, reading), from EEG, MEG, ECoG, sEEG, intracortical or fNIRS recordings; content decoders without a speech-state output, neuroscience or connectivity analyses without a classifier, fMRI, acoustic voice activity detection and reviews excluded; versions merged by title; studies known only from reference lists or summaries counted as prior without source text. Counts: slot-filled 3,268 unique studies; pattern match (speech-event detection and speech-mode discrimination terms, reference lists removed) 27 unique studies in slot records and 253 further source-text records, plus 32 source-text records matching the mode-discrimination terms; 330 candidate records, each with a decision. At target time (first public 2025-07; prior before 2025-01, [concurrent] 2025-01 to 2026-01): 41 prior (33 with source text, 8 without, including Herff et al. 2012 and Kanas et al. 2014 DSP), 0 date unresolved, 11 [concurrent], 10 [later]. Usual design: speech versus silence or rest only, 29 of 33 with source text. Mode discrimination: 5 of 41 (Moses et al. 2019, Schippers et al. 2024, Proix et al. 2022, Kamavuako et al. 2018, Herff et al. 2012); perception with covert production in one classifier 2 (Proix et al. 2022, Schippers et al. 2024); reading as a class 0; [concurrent] Kwon et al. 2025. Works the target cites were each decided (12 included, the rest excluded as content or movement decoders). Known-item recall 0.67 (4 of 6 seeds by the keyword search; Kamavuako et al. 2018 and Kwon et al. 2025 added as seeds). Read in full: [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5), [[10]](#ref-10).

**M03 neural-speech-mode-classifier-participant-transfer** (new topic). Inclusion rule: same population; design classified as tested on participants not used for training (leave-one-subject-out, train on one and test on another, subject-independent models) or within-participant only; transfer between speech modes within a participant is not participant transfer. Counts as for M08. Prior with source text 33: within-participant only 30, tested on unseen participants 3; 8 without source text unclassified; [concurrent] Ko et al. 2025. Known-item recall 0.67. Read in full: [[4]](#ref-4), [[12]](#ref-12), [[11]](#ref-11), [[13]](#ref-13).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>de Borman, A., Wittevrongel, B., Van Dyck, B., Van Rooy, K., Carrette, E., Meurs, A., et al. “Speech mode classification from electrocorticography: transfer between electrodes and participants.” *Journal of Neural Engineering*, 2025, 22(4), 046033. doi:[10.1088/1741-2552/adf2de](https://doi.org/10.1088/1741-2552/adf2de). Target. Accepted manuscript online July 2025; issue dated 31 July 2025. [wiki: lirias-90c2-ecogmode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/lirias-90c2-ecogmode/article.md) [wiki: doi-10.1088-1741-2552-adf2de](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-adf2de/article.md) [wiki: rs-40695313-ecogmode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/rs-40695313-ecogmode/article.md)
2. <a id="ref-2"></a>Schippers, A., Vansteensel, M. J., Freudenburg, Z. V., Ramsey, N. F. “Don't put words in my mouth: speech perception can falsely activate a brain-computer interface.” *medRxiv (published in Journal of NeuroEngineering and Rehabilitation 22:181, 2025, doi:10.1186/s12984-025-01689-7)*, 2024. doi:[10.1101/2024.01.21.23300437](https://doi.org/10.1101/2024.01.21.23300437). Prior; cited by the target; nearest earlier three-way perception/production/rest classifier (numbers from the 2024 preprint). [wiki: pmc-10854295-falsepos](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10854295-falsepos/article.md) [wiki: pmc-12362870-falsepos](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12362870-falsepos/article.md) [wiki: doi-10.1186-s12984-025-01689-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1186-s12984-025-01689-7/article.md)
3. <a id="ref-3"></a>Proix, T., Delgado Saa, J., Christen, A., Martin, S., Pasley, B. N., Knight, R. T., et al. “Imagined speech can be decoded from low- and cross-frequency intracranial EEG features.” *Nature Communications*, 2022, 13, 48. doi:[10.1038/s41467-021-27725-3](https://doi.org/10.1038/s41467-021-27725-3). Prior; cited by the target; deciding prior for M08 (listening, overt and imagined speech discriminated from ECoG, Fig. 2b; bioRxiv 2021). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features) [wiki: doi-10.1038-s41467-021-27725-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-021-27725-3/article.md) [wiki: doi-10.1101-2021.01.26.428315](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.01.26.428315/article.md) [wiki: pmc-8748882-cfc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-cfc/article.md) [wiki: pmc-8748882-imaginedecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-imaginedecog/article.md) [wiki: pmc-8748882-lcf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8748882-lcf/article.md)
4. <a id="ref-4"></a>de Borman, A., Wittevrongel, B., Dauwe, I., Carrette, E., Meurs, A., Van Roost, D., et al. “Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects.” *Communications Biology*, 2024, 7, 818. doi:[10.1038/s42003-024-06518-6](https://doi.org/10.1038/s42003-024-06518-6). Prior, same group; cited by the target; deciding prior for M03 (detector trained on one subject and tested on another); shares the sentence-paradigm data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-event-detection-from-electrocorticography-and-its-transfer-between-speech-modes-and) [wiki: doi-10.1038-s42003-024-06518-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-024-06518-6/article.md) [wiki: pmc-11226700-ecogevent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11226700-ecogevent/article.md) [wiki: pmc-11226700-imagineddetect](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11226700-imagineddetect/article.md)
5. <a id="ref-5"></a>Verwoert, M., Ottenhoff, M. C., Tousseyn, S., van Dijk, J. P., Kubben, P. L., Herff, C. “Moving beyond the motor cortex: a brain-wide evaluation of target locations for intracranial speech neuroprostheses.” *bioRxiv (published in Cell Reports 44(9):116241, 2025, doi:10.1016/j.celrep.2025.116241)*, 2024. doi:[10.1101/2024.11.29.626019](https://doi.org/10.1101/2024.11.29.626019). Prior; cited by the target; per-channel LDA speech versus silence from sEEG in 30 participants. [wiki: doi-10.1016-j.celrep.2025.116241](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.celrep.2025.116241/article.md)
6. <a id="ref-6"></a>Kwon, J., Lee, G., Park, Y. J., Lee, E. J., Chung, C. K. “Mimed speech as an intermediary state between overt and imagined speech production in an electrocorticography study.” *Scientific Reports*, 2025, 15, 33393. doi:[10.1038/s41598-025-18537-2](https://doi.org/10.1038/s41598-025-18537-2). Concurrent; overt, mimed and imagined speech classified using ECoG preparation activity. [concurrent] [wiki: doi-10.1038-s41598-025-18537-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-18537-2/article.md) [wiki: pmc-12480242-mimed](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12480242-mimed/article.md) [wiki: pmc-12480242-mimedecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12480242-mimedecog/article.md) [wiki: pmc-12480242-mimedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12480242-mimedspeech/article.md)
7. <a id="ref-7"></a>Moses, D. A., Leonard, M. K., Makin, J. G., Chang, E. F. “Real-time decoding of question-and-answer speech dialogue using human cortical activity.” *Nature Communications*, 2019, 10, 3096. doi:[10.1038/s41467-019-10994-4](https://doi.org/10.1038/s41467-019-10994-4). Prior; cited by the target; deciding prior for M08 (heard, produced or neither, from ECoG in real time). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity) [wiki: doi-10.1038-s41467-019-10994-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-019-10994-4/article.md) [wiki: pmc-6667454-qa](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qa/article.md) [wiki: pmc-6667454-qadecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadecode/article.md) [wiki: pmc-6667454-qadialogue](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadialogue/article.md)
8. <a id="ref-8"></a>Kamavuako, E. N., Sheikh, U. A., Gilani, S. O., Jamil, M., Niazi, I. K. “Classification of Overt and Covert Speech for Near-Infrared Spectroscopy-Based Brain Computer Interface.” *Sensors*, 2018, 18(9), 2989. doi:[10.3390/s18092989](https://doi.org/10.3390/s18092989). Prior; deciding prior for M08 (overt versus covert speech, fNIRS). [wiki: doi-10.3390-s18092989](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s18092989/article.md)
9. <a id="ref-9"></a>Herff, C., Putze, F., Heger, D., Guan, C., Schultz, T. “Speaking mode recognition from functional Near Infrared Spectroscopy.” *2012 Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 2012, 1715-1718. doi:[10.1109/EMBC.2012.6346279](https://doi.org/10.1109/EMBC.2012.6346279). Prior; audible, silently uttered and imagined speech versus no speech from fNIRS (results as summarised in Alsaleh 2019).
10. <a id="ref-10"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *University of Sheffield, PhD thesis*, 2019. <https://openalex.org/W2975100131> Prior; EEG imagined speech versus silence; summary of Herff et al. 2012 in Sec. 3.3. [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)
11. <a id="ref-11"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *University of Toronto, PhD thesis*, 2018. <http://hdl.handle.net/1807/97898> Prior; deciding prior for M03 (subject-independent imagined yes/no/rest classifier, EEG and fNIRS, Sec. 6.4.4). [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
12. <a id="ref-12"></a>Sharon, R. A., Murthy, H. A. “The "Sound of Silence" in EEG -- Cognitive Voice Activity Detection.” *Proc. Interspeech 2020*, 2020, 2767-2771. doi:[10.21437/Interspeech.2020-2383](https://doi.org/10.21437/Interspeech.2020-2383). arXiv:[2010.05497](https://arxiv.org/abs/2010.05497). Prior; deciding prior for M03 (leave-one-subject-out evaluation, EEG). [wiki: isca-sharon20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharon20_interspeech/article.md) [wiki: arxiv-2010.05497](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.05497/article.md)
13. <a id="ref-13"></a>Ko, B., Kim, S., Lee, S. “Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2511.13739](https://doi.org/10.48550/arXiv.2511.13739). arXiv:[2511.13739](https://arxiv.org/abs/2511.13739). Concurrent; state of the art for M03 (EEG, held-out subject with 10% calibration). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/subject-independent-imagined-speech-detection-via-cross-subject-generalization-and-calibration) [wiki: arxiv-2511.13739](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.13739/article.md)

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
- [`components/M03/neural-speech-mode-classifier-participant-transfer.csv`](../../components/M03/neural-speech-mode-classifier-participant-transfer.csv): M03 topic "neural-speech-mode-classifier-participant-transfer", every candidate paper with its decision (3268 slot-filled, 27 pattern match, usual design in 30, 4 read in full)
- [`components/M08/neural-speech-mode-classification.csv`](../../components/M08/neural-speech-mode-classification.csv): M08 topic "neural-speech-mode-classification", every candidate paper with its decision (3268 slot-filled, 27 pattern match, usual design in 29, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

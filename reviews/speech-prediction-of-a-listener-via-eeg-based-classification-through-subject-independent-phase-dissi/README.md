# Speech prediction of a listener via EEG-based classification through subject-independent phase dissimilarity model

Alireza Malekmohammadi, Josef P. Rauschecker, Gordon Cheng. Scientific Reports 15, 26174 (2025). [doi:10.1038/s41598-025-12135-y](https://doi.org/10.1038/s41598-025-12135-y)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Heard audiobook passages (passive listening) | Heard speech, closed stimulus set |  | ● Standard (–) |
| M02 Teacher signal | Passage identity labels only | Stimulus class labels |  | ● Standard (–) |
| M03 Train / calibrate | Templates averaged over 16 other listeners | Test listener's own labelled trials | 9 of 17 | ● Standard (Gain comes from 48 versus 1 templates (Table 1).) |
| M04 Use-time act | Offline; 17 listeners; 22 one-minute passages, 3 listens | Offline closed-set listening |  | ● Standard (Same passages in templates and test.) |
| M05 Sensing | 59-channel EEG; 20 electrodes chosen on all 17 listeners | Scalp EEG, recorded channels |  | ● Standard (Selection includes the held-out listener.) |
| M06 Decoding | Nearest phase template; logistic regression; small network | Phase templates or linear classifiers per listener |  | ● Standard (Template method from earlier MEG work [@luo2007phase].) |
| M07 Runtime aids | None, closed set | None |  | – Not applicable (–) |
| M08 Output | One of 22 passage labels | Stimulus class label |  | ● Standard (–) |
| M09 Confirmation | None, offline | None |  | – Not applicable (–) |
| M10 Correction | None, offline | None |  | – Not applicable (–) |
| M11 Eval reference | Passage identity from the presentation log | Stimulus identity |  | ● Standard (–) |
| M12 Evaluation | Leave-one-listener-out; binomial chance | Per-listener cross-validation |  | ● Standard (Selection on all listeners; conflicting shortest-segment statements.) |
| M13 Hardware & limits | Offline; data and code announced | Offline analysis |  | ● Standard (–) |

</details>

## Verdict

At first public (July 2025) the 74.96% for naming which of 22 one-minute audiobook passages a held-out listener heard, from one EEG trial with chance at 10.61% [[1]](#ref-1), had no shared measure before or since: the nearest earlier design, EEG phase templates from other listeners scored on single trials of a held-out listener, reached 44.0% on three heard sentences [[2]](#ref-2). The one component the paper changes, building class templates only from other listeners, is standard: 4 of 17 earlier studies of heard-speech identification already held the test listener out [[3]](#ref-3) [[2]](#ref-2) [[4]](#ref-4) [[5]](#ref-5), and the paper cites none of them (Appendix). The headline contrast with the listener's own model, 74.96% against 36.57%, compares 48 averaged templates with one, as the authors concede (Results) and their Table 1 quantifies. The claim that a new listener needs no data of their own is weakened by electrode and frequency selection on labelled trials of all 17 listeners, the tested one included. What holds is narrower: delta and theta phase evoked by one recording is shared across listeners well enough to name one of 22 known passages from a minute of EEG.

## Against the field, component by component

### M03 Training data: class templates from other listeners only

**Usual approach:** 9 of 17 earlier studies that identify a heard speech stimulus from scalp EEG or MEG build the decoder or templates from the test listener's own labelled trials, including the phase-template work this paper extends [[6]](#ref-6) [[7]](#ref-7) [[8]](#ref-8); 4 of 17 evaluate on listeners absent from training, and 4 of 17 pool listeners with the test listener seen or do not state the split [[9]](#ref-9) [[10]](#ref-10) (Appendix).

**State of the art:** no study before or after (2025 to 2026) reports closed-set passage identification for a held-out EEG listener, so 74.96% is the only figure on its task. The nearest earlier design (2017) is the same phase-template method with leave-one-subject-out testing, at 44.0% for three heard sentences [[2]](#ref-2); trial-averaged prototypes and test samples from disjoint listener groups gave 27% for 48 heard sentences (1999) [[3]](#ref-3); one later cross-listener decoder fine-tunes on the test listener [[11]](#ref-11) [later].

The verdict is standard: other-listener phase templates scored on a held-out listener date from 2017 [[2]](#ref-2), with a trial-averaged precedent from 1999 [[3]](#ref-3) and match-mismatch decoders tested on held-out listeners [[4]](#ref-4) [[5]](#ref-5). New are 22 classes and minute-long passages, which leave no earlier figure on the same task to beat.

Table 1 indicates that the gain credited to listener independence is a template-count effect: one of the listener's own trials (36.6%) beats all three trials of another listener (20.7%), and only six (31.8%) to nine (39.3%) other-listener trials match it at 60 s<!--calc-->. Puffay et al. likewise found no significant increase between listener-dependent and held-out training [[4]](#ref-4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Heard audiobook passages (passive listening) | Heard speech, closed stimulus set | – | standard |
| M02 Training-only supervision | Passage identity labels only | Stimulus class labels | – | standard |
| M03 Training and adaptation | Templates averaged over 16 other listeners | Test listener's own labelled trials (9) | No matched result; nearest: 44.0%, 3 heard sentences, phase templates, held-out listener [[2]](#ref-2) | standard |
| M04 Use-time action | Offline; 17 listeners; 22 one-minute passages, 3 listens | Offline closed-set listening | – | standard |
| M05 Sensors | 59-channel EEG; 20 electrodes chosen on all 17 listeners | Scalp EEG, recorded channels | – | standard |
| M06 Processing and decoding | Nearest phase template; logistic regression; small network | Phase templates or linear classifiers per listener | – | standard |
| M07 Lexicon and LM | None, closed set | None | – | not applicable |
| M08 Output | One of 22 passage labels | Stimulus class label | – | standard |
| M09 Confirmation | None, offline | None | – | not applicable |
| M10 Correction | None, offline | None | – | not applicable |
| M11 Reference construction | Passage identity from the presentation log | Stimulus identity | – | standard |
| M12 Evaluation | Leave-one-listener-out; binomial chance | Per-listener cross-validation | – | standard |
| M13 Device and cost | Offline; data and code announced | Offline analysis | – | standard |

## Where the claims outrun the evidence

- **Selection on the test listener.** The 20 electrodes and the 1-8 Hz band come from phase dissimilarity "averaged across all 17 subjects" (Fig. 1C; Methods), over within-groups of 51 labelled trials that include the listener later held out. Classifying "a new subject without requiring any training data from that subject" overstates; the effect is not measured. The practice is inherited: the 2017 precedent picked its channels by averaged phase coherence without stating a per-fold reselection [[2]](#ref-2).
- **Comparisons with earlier studies share no measure.** Cohen's kappa of 0.72 is set against 15.3% for 10 stimuli [[7]](#ref-7) and under 15% for 30 stimuli [[8]](#ref-8). Kappa corrects for class count, not segment length, sensor or listener transfer; with 5 s segments the model reaches 15.86% on 22 classes (Fig. 6).
- **Internal inconsistencies.** The Discussion puts all 17 listeners above chance with 5 s of input; the Results and Fig. 3C require 20 s. The minimum template count is 18 from 40 s with a maximum of 27 in the text, but 18 above 30 s with a maximum of 24 in Fig. 5.
- **Model ranking without spread.** Logistic regression (80.84%) and the network (77.01%) beat the template model at 60 s; at 5 s the order reverses (15.86% against 8.91% and 14.62%) (Fig. 6). With no repeated runs, "more robust under limited temporal information" rests on one ordering. The authors concede offline-only ICA cleaning and non-native listeners [[1]](#ref-1).

## What the field needs next

- M03 and M05: repeat leave-one-listener-out with electrode and band selection recomputed inside each fold, and report the drop.
- M03: compare own-listener and other-listener templates at equal template counts, which needs more than three repetitions per passage per listener.
- M04 and M12: test on new recordings of the same texts, to separate naming a known recording from decoding speech content.

## Questions for the authors

- Were the 20 electrodes and the 1-8 Hz band reselected without the test listener in the leave-one-listener-out runs?
- Was the passage order the same for every listener, and were the three repetitions consecutive?
- Which statement on the shortest above-chance segment is correct, 5 s or 20 s, and for how many of the 17 listeners?
- How many training runs with different seeds underlie the logistic-regression and network accuracies?

## Appendix: literature search

M03, eeg-meg-heard-speech-identification-listener-transfer. Inclusion rule: decoders that identify which heard speech stimulus (word, syllable, sentence, passage or story segment) a listener heard, by choosing among two or more candidates, from scalp EEG or MEG; match-mismatch counts. Design compared: own listener; other listeners only with the test listener held out; pooled with the test listener seen or split not stated. Attended-talker decoding, reconstruction scored only by correlation, text generation, imagined, read, typed or produced speech, non-speech sounds, encoding or ERP analyses, datasets and reviews are excluded; versions count once. Counts: 1526 unique studies with the slot filled; 104 unique studies by keyword match on the component records, plus 523 entries by keyword match on the main text and 14 works added<!--calc--> from the target's reference list and the listener-transfer check; every candidate received a decision (29 included, 633 excluded, versions merged). Prior population (first public before 2025-01-18): 17 unique studies; own listener 9 (confirmed), other listeners only 4 (Puffay et al. in one condition with 20 held-out listeners), pooled with the test listener seen or split not stated 4. Monesi et al. 2021 reports results over all 86 recorded subjects and is counted as pooled; the same group's 2020 match-mismatch study with unseen listeners lies outside the screened population and is not counted. Watanabe et al. 2017 lies outside the collection and was added from the listener-transfer check. Recall sample of 30 main-text keyword matches: none had the included design. Known-item recall 1.0 (4 of 4). Read in full or at the matching passage: [[3]](#ref-3), [[2]](#ref-2), [[9]](#ref-9), [[4]](#ref-4), [[5]](#ref-5), [[10]](#ref-10), [[11]](#ref-11).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Malekmohammadi, A., Rauschecker, J. P., Cheng, G. “Speech prediction of a listener via EEG-based classification through subject-independent phase dissimilarity model.” *Scientific Reports*, 2025, 15, 26174. doi:[10.1038/s41598-025-12135-y](https://doi.org/10.1038/s41598-025-12135-y). Target. Version of record; received 2 March 2025, published 18 July 2025. [wiki: pmc-12274610-phasepred](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12274610-phasepred/article.md)
2. <a id="ref-2"></a>Watanabe, H., Tanaka, H., Sakti, S., Nakamura, S. “Subject-independent classification of Japanese spoken sentences by multiple frequency bands phase pattern of EEG response during speech perception.” *Proc. Interspeech 2017*, 2017, 2431-2435. doi:[10.21437/Interspeech.2017-854](https://doi.org/10.21437/Interspeech.2017-854).
3. <a id="ref-3"></a>Suppes, P., Han, B., Epelboim, J., Lu, Z. “Invariance between subjects of brain wave representations of language.” *Proceedings of the National Academy of Sciences*, 1999, 96(22), 12953-12958. doi:[10.1073/pnas.96.22.12953](https://doi.org/10.1073/pnas.96.22.12953). [wiki: pmc-23179-invariance](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-23179-invariance/article.md)
4. <a id="ref-4"></a>Puffay, C., Van Canneyt, J., Vanthornhout, J., Van hamme, H., Francart, T. “Relating the fundamental frequency of speech with EEG using a dilated convolutional network.” *Proc. Interspeech 2022*, 2022, 4038-4042. doi:[10.21437/Interspeech.2022-315](https://doi.org/10.21437/Interspeech.2022-315). [wiki: isca-puffay22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-puffay22_interspeech/article.md) [wiki: isca-puffay22-f0eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-puffay22-f0eeg/article.md)
5. <a id="ref-5"></a>Soman, A., Sinha, V., Ganapathy, S. “Enhancing the EEG speech match mismatch tasks with word boundaries.” *Proc. Interspeech 2023*, 2023, 5177-5181. doi:[10.21437/Interspeech.2023-2378](https://doi.org/10.21437/Interspeech.2023-2378). [wiki: isca-soman23-matchmismatch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-soman23-matchmismatch/article.md) [wiki: isca-soman23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-soman23_interspeech/article.md)
6. <a id="ref-6"></a>Luo, H., Poeppel, D. “Phase patterns of neuronal responses reliably discriminate speech in human auditory cortex.” *Neuron*, 2007, 54(6), 1001-1010. doi:[10.1016/j.neuron.2007.06.004](https://doi.org/10.1016/j.neuron.2007.06.004).
7. <a id="ref-7"></a>Ng, B. S. W., Logothetis, N. K., Kayser, C. “EEG phase patterns reflect the selectivity of neural firing.” *Cerebral Cortex*, 2013, 23(2), 389-398. doi:[10.1093/cercor/bhs031](https://doi.org/10.1093/cercor/bhs031).
8. <a id="ref-8"></a>Zuk, N. J., Teoh, E. S., Lalor, E. C. “EEG-based classification of natural sounds reveals specialized responses to speech and music.” *NeuroImage*, 2020, 210, 116558. doi:[10.1016/j.neuroimage.2020.116558](https://doi.org/10.1016/j.neuroimage.2020.116558).
9. <a id="ref-9"></a>Jalilpour Monesi, M., Accou, B., Francart, T., Van hamme, H. “Extracting different levels of speech information from EEG using an LSTM-based model.” *Proc. Interspeech 2021*, 2021, 526-530. doi:[10.21437/Interspeech.2021-336](https://doi.org/10.21437/Interspeech.2021-336). [wiki: isca-monesi21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-monesi21_interspeech/article.md)
10. <a id="ref-10"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5, 1097-1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
11. <a id="ref-11"></a>Zhang, A., Wang, B., Wu, X., Cheng, H., Chen, J. “Cross-subject generalization in decoding perceived speech from non-invasive brain recordings.” *arXiv preprint*, 2026. arXiv:[2608.22420](https://arxiv.org/abs/2608.22420). [later] [wiki: arxiv-2608.22420](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.22420/article.md)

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
- [`components/M03/eeg-meg-heard-speech-identification-listener-transfer.csv`](../../components/M03/eeg-meg-heard-speech-identification-listener-transfer.csv): M03 topic "eeg-meg-heard-speech-identification-listener-transfer", every candidate paper with its decision (1526 slot-filled, 104 pattern match, usual design in 9, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

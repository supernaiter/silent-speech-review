# Inner-speech marker detection with EEG and possible extension to auditory-verbal hallucinations

Elias Benyahia, François Cabestaing, Renaud Jardri, Pierre Yger. Poster, Réunion annuelle de la SPNC 2025, Paris, November 2025. [HAL hal-05371232](https://hal.science/hal-05371232v1)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued inner speech: recall of a read sentence (Chisco); self-generated sentences (pilot) | Cued inner or imagined speech |  | ● Standard (–) |
| M02 Teacher signal | Class labels only | Class labels only |  | ● Standard (–) |
| M03 Train / calibrate | Per-participant models, per session on Chisco | Per-participant training |  | ● Standard (–) |
| M04 Use-time act | Offline binary contrasts: inner speech vs rest, reading or motor imagery; 3 and 7 participants | Offline cued trials, speech vs rest |  | ● Standard (Rest follows recall in every Chisco trial; pilot in blocks.) |
| M05 Sensing | Scalp EEG; pilot channel count and ocular handling not stated | Scalp EEG |  | ✕ Not reported (Top Chisco pattern for recall vs rest is frontopolar; screen differs between recall and rest.) |
| M06 Decoding | Filter-bank CSP (4 bands, 10 patterns each), linear SVM; covariance recentering in the pilot | Spatial-covariance features with a shallow classifier | 4 of 7 | ● Standard (Filter-bank CSP with an SVM used for imagined speech vs relaxation in 2019 [@alsaleh2019toward]; covariance recentering established in EEG BCI [@zanini2018transfer].) |
| M07 Runtime aids | None | None |  | – Not applicable (–) |
| M08 Output | Binary state label per epoch | Binary or few-state label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Cue-timed labels; button-held duration report tested without EEG | Cue-timed labels |  | ● Standard (–) |
| M12 Evaluation | Cross-validated accuracy; fold structure, window length and recentering sets not stated | Non-speech epoch at a fixed place in each trial, random folds | 4 of 7 | ✕ Not reported (Short same-class blocks; folds and recentering sets not stated.) |
| M13 Hardware & limits | Offline analysis; neurofeedback loop proposed | Offline analysis |  | ● Standard (–) |

</details>

## Verdict

At first public the headline, about 65% for imagined-speech recall versus rest on the Chisco recordings [[1]](#ref-1) [[2]](#ref-2), had no shared measure and sat below most earlier per-participant speech-versus-rest figures on other recordings, which range from 62.06% with filter-bank CSP and 1 s windows [[3]](#ref-3), 68% to 78% [[4]](#ref-4) and 75.7% [[5]](#ref-5) to 0.858 with tangent-space features [[6]](#ref-6); a [concurrent] network reports 0.817 under a different windowing [[7]](#ref-7). The decoder is standard: 4 of 7 earlier EEG speech-versus-rest studies decode with spatial-covariance features (Appendix). The inner-speech-marker claim does not hold on this evidence: on Chisco rest always follows recall, with more blinks [[2]](#ref-2), a different screen and frontopolar top patterns. In the pilot, recentering lifts inner speech versus relaxation from about 0.64 to about 0.75, but folds and recentering sets are unstated.

## Against the field, component by component

### M06 Decoder: filter-bank CSP with covariance recentering

**Usual approach:** Of 7 earlier EEG studies separating imagined speech from rest or a non-speech task, 4 decode with spatial-covariance features and a shallow classifier [[4]](#ref-4) [[3]](#ref-3) [[6]](#ref-6) [[8]](#ref-8), 1 with a convolutional network, CSP-SVM serving as its baseline [[9]](#ref-9), and 2 with spectral, wavelet or fractal features [[5]](#ref-5) [[10]](#ref-10) (Appendix, counted by main decoder). Filter-bank CSP into a linear SVM [[11]](#ref-11) sits in that majority. Recentering appears in 0 of 7 speech-versus-rest studies (Appendix) but is established in EEG BCI [[12]](#ref-12).

**State of the art:** A [concurrent] 2025 study reports 0.817 for imagined speech versus idle with per-participant training, 500 ms overlapping windows on another dataset [[7]](#ref-7); in 2024 the same group had CSP-SVM at 0.5890 against 0.7080 for EEGNet [[9]](#ref-9). The poster's 65% is close to the 62.06% of filter-bank CSP with 1 s windows [[3]](#ref-3) and below the other earlier figures; no recordings or folds are shared, so this places the result without ranking it.

As in 2019, when imagined speech separated better from visual attention than from relaxation, 67.15% against 63.14% [[3]](#ref-3), the poster's Recall versus Read (about 0.81 to 0.95) is higher, and its occipital top patterns point to the reading screen as the separating signal. The poster's raw-versus-recentered panels show recentering lifting all three pilot contrasts, but with recentering sets unstated the gain is not shown to belong to the decoder rather than to the evaluation (M12). Verdict: standard.

### M12 Evaluation: epoch order and folds

**Usual approach:** In 4 of the 7 earlier studies the non-speech epoch sits at a fixed place in every trial under random folds; one uses separate speech and rest trials in pseudorandom order [[5]](#ref-5) (Appendix). The poster uses the fixed order on Chisco (3.3 s recall, then a 1.8 s pause) [[2]](#ref-2) and a block paradigm in the pilot [[1]](#ref-1).

**State of the art:** The best-controlled earlier design, from 2018, sets 10 s of imagined "yes" or "no" against 10 s of rest in pseudorandom order, 20 runs of 10-fold cross-validation: 75.7% offline with all 12 participants above a 57.8% chance bound, 75.9% online [[5]](#ref-5). The pilot's 10 s task interval matches it (the classification window is not stated); its mean of about 0.64 before recentering is about 12 points lower<!--calc-->.

This bears on a named conclusion. The authors report covariance drift that affects classification if uncorrected [[1]](#ref-1). Their projection shows the three tasks interleaved along the drift, so slow drift alone does not separate the classes; but same-class epochs come in short blocks, folds are unstated, and recentering over "consecutive sets of epochs" may follow block boundaries and carry block identity<!--calc-->. The reproduction claim rests on these omitted choices. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued inner speech: recall of a read sentence (Chisco); self-generated sentences (pilot) | Cued inner or imagined speech | – | standard |
| M02 Training-only supervision | Class labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-participant models, per session on Chisco | Per-participant training | – | standard |
| M04 Use-time action | Offline binary contrasts: inner speech vs rest, reading or motor imagery; 3 and 7 participants | Offline cued trials, speech vs rest | – | standard |
| M05 Sensors | Scalp EEG; pilot channel count and ocular handling not stated | Scalp EEG | – | not reported |
| M06 Processing and decoding | Filter-bank CSP (4 bands, 10 patterns each), linear SVM; covariance recentering in the pilot | Spatial-covariance features with a shallow classifier (4) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Binary state label per epoch | Binary or few-state label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue-timed labels; button-held duration report tested without EEG | Cue-timed labels | – | standard |
| M12 Evaluation | Cross-validated accuracy; fold structure, window length and recentering sets not stated | Non-speech epoch at a fixed place in each trial, random folds (4) | – | not reported |
| M13 Device and cost | Offline analysis; neurofeedback loop proposed | Offline analysis | – | standard |

## Where the claims outrun the evidence

- Ocular activity and screen content are not excluded as the source of the Chisco result: blink rates in recall against rest are 9.09 against 6.55, 15.99 against 10.91 and 10.24 against 7.52 per minute (Table 2) [[2]](#ref-2), the dataset authors tie the lower rest rate to the fixation cross shown in rest but not in recall [[2]](#ref-2), and the top Chisco patterns are frontopolar; the release used (raw or ICA-cleaned) is not stated.
- "Similar results" on Thinking Out Loud come with no number [[1]](#ref-1); that dataset also places rest after each action interval [[13]](#ref-13).
- "Above chance" rests on a 0.5 line [[1]](#ref-1); with about 120 trials per binary pair the 95% bound is near 0.58, the lowest raw pilot values, about 0.43 and 0.49, are below 0.5, and after recentering two participant-contrast pairs, about 0.56 and 0.58, remain at or under the bound<!--calc-->.

## What the field needs next

- M12: pseudorandom interleaving of inner speech, motor imagery and relaxation, chronological folds, recentering fitted on training epochs only.
- M05: EOG recorded and an ocular-only classifier reported beside the EEG one, with an identical screen in speech and rest.
- M11: the button-held report paired with EEG, to test detection on self-timed inner speech.

## Questions for the authors

- Were epochs shuffled across folds, or split by session or block?
- Were recall and rest epochs equal in length, and from which Chisco release?
- Do recentering sets cross class or fold boundaries?
- Which frequency band do the frontopolar Chisco patterns come from?

## Appendix: literature search

Window: prior = first public before 2025-05; [concurrent] 2025-05 to 2026-05; [later] after 2026-05 (target first public 2025-11, HAL deposit 18 November 2025).

- M06, inner-speech-versus-rest-eeg-detection. Inclusion rule: trial-, window- or segment-level classifiers that separate inner or imagined speech epochs from non-speech epochs (rest, idle, relaxation or a non-speech mental task) with scalp EEG or MEG, any decoder; word, phoneme or speaker decoding with one rest class among word classes, overt-speech-only, intracranial and fNIRS detectors, reviews, dataset descriptors without such a classifier and neuroscience contrasts excluded; versions merged by title; the target's four references decided. Slot-filled: 7,345 unique studies; keyword match: 5 unique studies in the records plus 109 by a main-text keyword search; 119 candidate rows, every one included or excluded. Included: 10 unique studies (7 prior, one of them known from its abstract [[4]](#ref-4); 1 [concurrent]; 1 [later]; the target). Prior designs by main decoder, labelled study by study (tier: confirmed): spatial-covariance features with a shallow classifier 4 of 7; convolutional network 1 of 7 (with a CSP-SVM baseline); spectral, wavelet or fractal features 2 of 7; filter-bank CSP with an SVM 1 of 7 [[3]](#ref-3); covariance recentering 0 of 7. Singh and Gumaste 2019 and 2020 are two designs from one group; no earlier decoder comes from the target's group. Read at the deciding passage: [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6), [[9]](#ref-9), [[7]](#ref-7). Known-item recall 1.0 (5 of 5).
- M12, inner-speech-versus-rest-epoch-order. Inclusion rule: the population above; design compared: where non-speech epochs sit relative to speech epochs and how folds are drawn. Prior designs (of 7, tier: confirmed): non-speech epoch at a fixed place in each trial with random folds 4; separate trials in pseudorandom order 1 [[5]](#ref-5); continuous recordings with annotated segments 1 [[10]](#ref-10); separate blocks 0; unclassified 1 [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Benyahia, E., Cabestaing, F., Jardri, R., Yger, P. “Inner-speech marker detection with EEG and possible extension to auditory-verbal hallucinations.” *Réunion annuelle de la SPNC 2025 (poster), Paris*, 2025. <https://hal.science/hal-05371232v1> Target. HAL hal-05371232v1, deposited 18 November 2025; no DOI. [wiki: hal-5371232-ismeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/hal-5371232-ismeeg/article.md)
2. <a id="ref-2"></a>Zhang, Z., Ding, X., Bao, Y., Zhao, Y., Liang, X., Qin, B., et al. “Chisco: An EEG-based BCI dataset for decoding of imagined speech.” *Scientific Data*, 2024, 11, 1265. doi:[10.1038/s41597-024-04114-1](https://doi.org/10.1038/s41597-024-04114-1). Prior; dataset used by the target (its reference 2). [wiki: pmc-11582579-chisco](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11582579-chisco/article.md) [wiki: doi-10.1038-s41597-024-04114-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-024-04114-1/article.md)
3. <a id="ref-3"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *PhD thesis, University of Sheffield*, 2019. <https://etheses.whiterose.ac.uk/24588/> Prior; filter-bank CSP for imagined words vs relaxation (Ch. 4). [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)
4. <a id="ref-4"></a>DaSalla, C. S., Kambara, H., Sato, M., Koike, Y. “Single-trial classification of vowel speech imagery using common spatial patterns.” *Neural Networks*, 2009, 22(9), 1334-1339. doi:[10.1016/j.neunet.2009.05.008](https://doi.org/10.1016/j.neunet.2009.05.008). Prior; known from its abstract.
5. <a id="ref-5"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; Chapters 3 and 4 were published as journal articles in 2017. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
6. <a id="ref-6"></a>Singh, A., Gumaste, A. “Decoding Imagined Speech and Computer Control using Brain Waves.” *arXiv*, 2019. arXiv:[1911.04255](https://arxiv.org/abs/1911.04255). Prior; first public November 2019; version 4, April 2021. [wiki: arxiv-1911.04255](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04255/article.md)
7. <a id="ref-7"></a>Ko, B., Kim, S., Lee, S. “Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration.” *arXiv*, 2025. arXiv:[2511.13739](https://arxiv.org/abs/2511.13739). First public 11 November 2025. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/subject-independent-imagined-speech-detection-via-cross-subject-generalization-and-calibration) [wiki: arxiv-2511.13739](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.13739/article.md)
8. <a id="ref-8"></a>Singh, A., Gumaste, A. “Interpreting Imagined Speech Waves with Machine Learning techniques.” *arXiv*, 2020. arXiv:[2010.03360](https://arxiv.org/abs/2010.03360). Prior; same group as Singh and Gumaste 2019. [wiki: arxiv-2010.03360](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.03360/article.md)
9. <a id="ref-9"></a>Ko, B., Kim, J., Lee, S. “Imagined Speech State Classification for Robust Brain-Computer Interface.” *arXiv*, 2024. arXiv:[2412.12215](https://arxiv.org/abs/2412.12215). Prior. [wiki: arxiv-2412.12215](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.12215/article.md)
10. <a id="ref-10"></a>Hernández-Del-Toro, T., Reyes-García, C. A., Villaseñor-Pineda, L. “Toward asynchronous EEG-based BCI: Detecting imagined words segments in continuous EEG signals.” *arXiv*, 2021. arXiv:[2105.04294](https://arxiv.org/abs/2105.04294). Prior. [wiki: arxiv-2105.04294](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.04294/article.md)
11. <a id="ref-11"></a>Ang, K. K., Chin, Z. Y., Zhang, H., Guan, C. “Filter Bank Common Spatial Pattern (FBCSP) in Brain-Computer Interface.” *2008 IEEE International Joint Conference on Neural Networks*, 2008, 2390-2397. doi:[10.1109/IJCNN.2008.4634130](https://doi.org/10.1109/IJCNN.2008.4634130). Prior; the target's reference 1.
12. <a id="ref-12"></a>Zanini, P., Congedo, M., Jutten, C., Said, S., Berthoumieu, Y. “Transfer Learning: A Riemannian Geometry Framework With Applications to Brain-Computer Interfaces.” *IEEE Transactions on Biomedical Engineering*, 2018, 65(5), 1107-1116. doi:[10.1109/TBME.2017.2742541](https://doi.org/10.1109/TBME.2017.2742541). Prior; covariance recentering in EEG BCI.
13. <a id="ref-13"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; dataset used by the target (its reference 3). [wiki: pmc-8844234-thinkingout](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8844234-thinkingout/article.md) [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md)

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
- [`components/M06/inner-speech-versus-rest-eeg-detection.csv`](../../components/M06/inner-speech-versus-rest-eeg-detection.csv): M06 topic "inner-speech-versus-rest-eeg-detection", every candidate paper with its decision (7345 slot-filled, 5 pattern match, usual design in 4, 6 read in full)
- [`components/M12/inner-speech-versus-rest-epoch-order.csv`](../../components/M12/inner-speech-versus-rest-epoch-order.csv): M12 topic "inner-speech-versus-rest-epoch-order", every candidate paper with its decision (7345 slot-filled, 5 pattern match, usual design in 4, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Spider Web‐Inspired Strain Sensor for Subtle Deformation Monitoring
Shuran Du, Senyuan Ye, Zhiyong Peng, Chong Gao, Zhe Lv, Keshuai Liu, Can Ge, Yingcun Liu and Duo Xu · Advanced Science, 2026 · [DOI](https://doi.org/10.1002/advs.79116)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent vowel trials | Silent words in Kim et al. |  | ● Standard (Silent vowel trials.) |
| M02 Teacher signal | Vowel labels | Word labels in Kim et al. |  | ● Standard (Vowel labels.) |
| M03 Train / calibrate | Split unclear in Fig. 6 | – |  | ✕ Not reported (Split unclear in Fig. 6.) |
| M04 Use-time act | Mouth a vowel | Silent articulation in Kim et al. |  | ● Standard (Mouth a vowel.) |
| M05 Sensing | Throat strain sensor | Four facial gauges in Kim et al. |  | ● Standard (Throat strain sensor.) |
| M06 Decoding | Spectrograms, silent decoder unclear | 3D convolution in Kim et al. |  | ● Standard (Spectrograms, silent decoder unclear.) |
| M07 Runtime aids | Five vowels | Closed word list in Kim et al. |  | ● Standard (Five vowels.) |
| M08 Output | Vowel display | Word prediction in Kim et al. |  | ● Standard (Vowel display.) |
| M09 Confirmation | No confirmation task | – |  | – Not applicable (No confirmation task.) |
| M10 Correction | No correction task | – |  | – Not applicable (No correction task.) |
| M11 Eval reference | Vowel identity | Word identity in Kim et al. |  | ● Standard (Vowel identity.) |
| M12 Evaluation | Silent vowel confusion matrix | Offline evaluation label | 91 of 280 | ● Standard (Closed-set classification with no matched split.) |
| M13 Hardware & limits | Cost unclear in demonstration | – |  | ✕ Not reported (Cost unclear in demonstration.) |

</details>

## Verdict

At publication and today, 95.9% on five silent vowels and 87.53% on 100 silent words leave the two systems unranked because the tasks differ [[1]](#ref-1), [[2]](#ref-2). Can a sensor on the throat distinguish vowels when the wearer makes the movements of speech silently? Du and colleagues show that it can, and display the decoded vowel as the wearer articulates [[1]](#ref-1). The contribution is a demonstration at a different sensing site. Whether the decoder works for a new wearer remains open.

## Against the field, component by component

### M12 What counts as a new example?

**Usual approach:** Both studies ask a classifier to pick one label from a fixed list [[1]](#ref-1), [[2]](#ref-2). The standard ratings here refer to the shared use of skin strain and closed-set accuracy. The search counts span other tasks and give no estimate of how common throat sensors are. A random split can test whether the system recognizes another repetition of a familiar movement. A test on an unfamiliar throat asks a different question.
**State of the art:** In the earlier comparison study from 2022, Kim and colleagues placed four strain sensors around the mouth and used a 3D convolutional network to distinguish 100 words [[2]](#ref-2). Two people supplied 100 repetitions per word between them [[2]](#ref-2). The researchers randomly divided the datasets into five folds, with one person contributing 58 datasets and the other 42 [[2]](#ref-2). Accuracy ranged from 80.1% to 91.55% across the five folds and averaged 87.53% [[2]](#ref-2).

Du and colleagues built a strain sensor with two spirals and spokes pointing in several directions [[1]](#ref-1). On the throat, the electrical resistance changes as the skin moves. Figure 6a shows spectrograms of the resistance traces. Figure 5a describes recurrent networks for voice signals [[1]](#ref-1). The diagram leaves unclear which processing steps the silent trials share. The five possible answers were A, E, I, O and U [[1]](#ref-1).

Figure 6c gives the 95.9% silent vowel score [[1]](#ref-1). Figure 6d describes ten volunteers and the authors report accuracy above 90% for both normal and silent speech [[1]](#ref-1). Those panels answer how often the system picked the right vowel. They leave out the detail needed to interpret the result for a new wearer. Whose recordings did the model learn from before each prediction?

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent vowel trials | Silent words in Kim et al. | – | standard |
| M02 Training-only supervision | Vowel labels | Word labels in Kim et al. | – | standard |
| M03 Training and adaptation | Split unclear in Fig. 6 | – | – | not reported |
| M04 Use-time action | Mouth a vowel | Silent articulation in Kim et al. | – | standard |
| M05 Sensors | Throat strain sensor | Four facial gauges in Kim et al. | – | standard |
| M06 Processing and decoding | Spectrograms, silent decoder unclear | 3D convolution in Kim et al. | – | standard |
| M07 Lexicon and LM | Five vowels | Closed word list in Kim et al. | – | standard |
| M08 Output | Vowel display | Word prediction in Kim et al. | – | standard |
| M09 Confirmation | No confirmation task | – | – | not applicable |
| M10 Correction | No correction task | – | – | not applicable |
| M11 Reference construction | Vowel identity | Word identity in Kim et al. | – | standard |
| M12 Evaluation | Silent vowel confusion matrix | Offline evaluation label (91) | Kim et al. random folds on 100 words | standard |
| M13 Device and cost | Cost unclear in demonstration | – | – | not reported |

## Where the claims outrun the evidence

The throat placement in Figure 6e raises a second question [[1]](#ref-1). Imagine taking the sensor off after breakfast and putting it back on before a call. Even on the same throat, a shift in placement could change which patch of skin stretches under a spoke. A fresh recording from the original fitting would miss that problem.

Figure 6e shows the predicted vowel on a screen during a simulation of speech impairment [[1]](#ref-1). That is useful evidence that the signal can drive a display. It leaves two practical questions unanswered. How often does the screen change when the wearer swallows? Can a person who has lost speech still produce the movements that distinguish these vowels?

## What the field needs next

1. **M05** Record throat and facial strain together on the same silent words. Compare the web with a straight gauge on the throat to separate geometry from placement.
2. **M12** Reserve whole wearers for testing. For returning wearers, compare a second fitting with the original fitting before allowing recalibration.
3. **M04** Include people with impaired speech. Monitor sound independently, include swallowing and rest, and count false selections per hour alongside vowel accuracy.

## Questions for the authors

- Did any volunteer in the confusion matrix contribute examples to both training and testing?
- Which vowel pairs become harder to distinguish after the sensor is reapplied?

## Appendix: literature search

### M12 silent-strain-classification-evaluation

Inclusion rule: include classification of silent articulation from skin strain with explicit accuracy. Exclude voiced speech alone and sensing without decoding.

The search covered 8,995 folders representing 7,388 unique studies. The evaluation slot was filled for 6,960 studies. A broad pattern match returned 298 unique candidates. Of 280 candidates with evaluation mode recorded, 91 carried an offline label. These counts describe search results across tasks. For the comparison I used the throat sensor study [[1]](#ref-1) and the facial gauge study [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Du, S., Ye, S., Peng, Z., Gao, C., Lv, Z., Liu, K., et al. “Spider Web‐Inspired Strain Sensor for Subtle Deformation Monitoring.” *Advanced Science*, 2026. doi:[10.1002/advs.79116](https://doi.org/10.1002/advs.79116).
2. <a id="ref-2"></a>Kim, T., Shin, Y., Kang, K., Kim, K., Kim, G., Byeon, Y., et al. “Ultrathin crystalline-silicon-based strain gauges with deep learning algorithms for silent speech interfaces.” *Nature Communications*, 2022, 13, 5815. doi:[10.1038/s41467-022-33457-9](https://doi.org/10.1038/s41467-022-33457-9). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrathin-crystalline-silicon-based-strain-gauges-with-deep-learning-algorithms-for-silent-speech-in)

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
- [`components/M12/silent-strain-classification-evaluation.csv`](../../components/M12/silent-strain-classification-evaluation.csv): M12 topic "silent-strain-classification-evaluation", every candidate paper with its decision (6960 slot-filled, 298 pattern match, usual design in 91, 2 read in full)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Brain-inspired cascaded EEG speech decoding with conformal calibration and adaptive exit: simulation validation and five-stage real-data assessment](../brain-inspired-cascaded-eeg-speech-decoding-with-conformal-calibration-and-adaptive-exit-simulation/) (2026). Earlier work on these recordings decodes sentences, not envelopes; no listener shows envelope tracking (best |r| 0.19, not tracking); the online conformal exit is new but needs true labels.
- [Can your glasses “hear” your silently mouthed commands?](../can-your-glasses-hear-your-silently-mouthed-commands/) (2026). Glasses can recognize calibrated silent commands. Walking cut accuracy to roughly 31–47% in four wearers, even after training for movement.
- [Efficient Sensor Configuration for Accelerometer-based Silent Speech Interfaces: Regionally Distributed Sensor Placement Strategy Considering Articulatory Dynamics](../efficient-sensor-configuration-for-accelerometer-based-silent-speech-interfaces/) (2026). No matched result exists for its 92.30% on 100 silent words with five face and neck accelerometers; the subset search is standard and its five-sensor coverage test is confounded.
- [Evaluating the Intelligibility-Articulatory Fidelity Trade-Off in Speaker-Dependent Articulatory Copy Synthesis](../evaluating-the-intelligibility-articulatory-fidelity-trade-off-in-speaker-dependent-articulatory-cop/) (2026). Decoder acoustic loss and joint WER/EMA scoring are standard; best EMA r 0.291 matches the reimplemented baseline 0.289, and the trade-off rests on one seed.
- [Interpretable MEG Decoding of Perceived Speech: Cortical Sources and the Stimulus Features That Drive Retrieval](../interpretable-meg-decoding-of-perceived-speech-cortical-sources-and-the-stimulus-features-that-d/) (2026). No shared measure: 39.75% top-1 among 1,005 MEG-MASC windows vs a prior 41.3% on another bank. First source-mapped deep front end for this task; which speech features it uses stays unranked.
- [NasoVoce: A Nose-Mounted Low-Audibility Speech Interface for Always-Available Speech Interaction](../nasovoce/) (2026). No shared measure with earlier whisper wearables: about 14% whispered word error at 0 dB SNR, but noise was added to the microphone only, so robustness in real noise is unmeasured.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

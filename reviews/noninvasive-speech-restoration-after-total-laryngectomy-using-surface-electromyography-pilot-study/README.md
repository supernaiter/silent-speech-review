# Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study
Naresh K. Kaushal, Daniel C. Comstock, Peter C. Belafsky, Adolfo Ramirez-Aristizabal and Lee M. Miller · Laryngoscope Investigative Otolaryngology, 2026 · [DOI](https://doi.org/10.1002/lio2.70559)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent articulation | – |  | ● Standard (Experiment condition.) |
| M02 Teacher signal | Speech units | – |  | ● Standard (Earlier synthesis also used learned speech representations.) |
| M03 Train / calibrate | Individual training in one session | – |  | ● Standard (Experiment condition.) |
| M04 Use-time act | Silent mouthing | – |  | ● Standard (Experiment condition.) |
| M05 Sensing | Nine selected patient channels | – |  | ● Standard (Surface recording also used by Meltzner and colleagues.) |
| M06 Decoding | Speech units to audio | Time-domain feature mentions | 18 of 83 | ● Standard (Learned speech targets have precedent. The gain is evidence in a different clinical setting.) |
| M07 Runtime aids | Dates and times | – |  | ● Standard (Experiment condition.) |
| M08 Output | Generic speech | – |  | ● Standard (Speech output has precedent in the synthesis comparison.) |
| M09 Confirmation | not reported | – |  | ✕ Not reported (No user control tested.) |
| M10 Correction | not reported | – |  | ✕ Not reported (No user control tested.) |
| M11 Eval reference | Prompt words | – |  | ● Standard (Experiment condition.) |
| M12 Evaluation | Listener word error | – |  | ● Standard (Transcription of generic audio measures intelligibility before personalization.) |
| M13 Hardware & limits | Device cost | – |  | ✕ Not reported (No price for a wearable system.) |

</details>

## Verdict

The pilot reports 20.16% listener word error on generic speech from one patient, while the earlier eight-sensor system reported 10.3% machine recognition error [[1]](#ref-1), [[2]](#ref-2). These endpoints leave the pilot’s rank at publication and today unresolved by this comparison. The clinical advance is evidence that a patient can train a speech synthesis system without providing paired recordings of their own postoperative voice [[1]](#ref-1). The score stops before the step that gives the voice a personal identity [[1]](#ref-1).

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** Among 83 surface electromyography (EMG) speech records, 18 mention hand-crafted time-domain features. That count describes inputs. For a precedent on what the decoder predicts, consider the phoneme models that Meltzner and colleagues used to recognize words after laryngectomy [[2]](#ref-2).
**State of the art:** The 2018 clinical study demonstrated word recognition from silent articulation in eight people after laryngectomy with a vocabulary of 2,500 words [[2]](#ref-2). In 2025 Gowda and colleagues demonstrated synthesis from learned speech representations with a participant with amyotrophic lateral sclerosis [[3]](#ref-3). These results establish separate precedents for clinical recognition and for synthesis from learned representations. They leave open whether such a synthesis target can work for a person without a larynx.

Kaushal and colleagues predict speaker-independent speech units [[1]](#ref-1). The distinction between a speech unit and a speaker matters. The core decoder requires no patient audio [[1]](#ref-1). The muscle recordings still come from the person who will use the system. The result supports the feasibility of training an individual speech-unit decoder after total laryngectomy. It says little about whether a decoder trained on one patient can serve another.

The practical alternative is to decode words and have a speech synthesizer read them aloud. That route also avoids asking the patient to phonate. A fair comparison would give both systems the same muscle recordings and ask listeners to transcribe both outputs. Without that control, the pilot establishes feasibility while the benefit of predicting units remains open.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent articulation | – | – | standard |
| M02 Training-only supervision | Speech units | – | – | standard |
| M03 Training and adaptation | Individual training in one session | – | – | standard |
| M04 Use-time action | Silent mouthing | – | – | standard |
| M05 Sensors | Nine selected patient channels | – | – | standard |
| M06 Processing and decoding | Speech units to audio | Time-domain feature mentions (18) | Different endpoints | standard |
| M07 Lexicon and LM | Dates and times | – | – | standard |
| M08 Output | Generic speech | – | – | standard |
| M09 Confirmation | – | – | – | not reported |
| M10 Correction | – | – | – | not reported |
| M11 Reference construction | Prompt words | – | – | standard |
| M12 Evaluation | Listener word error | – | – | standard |
| M13 Device and cost | Device cost | – | – | not reported |

## Where the claims outrun the evidence

The study held out 19 of 499 date and time prompts and used five human transcribers [[1]](#ref-1). Their mean word error rate was 20.16% for the patient and 14.88% for the healthy reference [[1]](#ref-1). One person per condition leaves anatomy, articulation strategy and recording quality entangled. Listeners also agreed less closely on which utterances were easy for the patient than for the reference speaker. The mean pairwise correlation of their per-utterance fractions of correct words was 0.48 versus 0.83 [[1]](#ref-1). That makes the distribution of errors across messages especially relevant.

The authors explicitly limit the data to a single recording session [[1]](#ref-1). A user who removes the electrodes at night needs the system to work after putting them back on. Holding out phrases within a session leaves that problem untouched.

The personalized output passes through text and uses archived audio [[1]](#ref-1). A voice can sound familiar while saying the wrong date. The listener score for the generic output gives no estimate of how often the extra stage changes a word.

## What the field needs next

- M06. Compare text and unit targets on identical training splits. Ask blinded listeners to transcribe the generic and personalized versions of each test utterance. Count dates and times recovered exactly alongside word errors.
- M06. Reapply the electrodes on another day and test before recalibration. Include conversational requests outside the date and time vocabulary, then measure how much calibration restores performance.

## Questions for the authors

Which errors change the intended appointment time? When the personalized voice gets a word wrong, was the error present in the generic audio or introduced during conversion to text?

## Appendix: literature search

### emg-speech-encoder-input-and-sequence-model

Inclusion rule: surface EMG studies of speech synthesis or recognition grouped by input features and sequence model. Of 7,345 slot-filled studies, 83 were pattern matches. The 18 time-domain mentions include potential references to earlier methods. Full texts: [[1]](#ref-1), [[2]](#ref-2), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kaushal, N. K., Comstock, D. C., Belafsky, P. C., Ramirez-Aristizabal, A., Miller, L. M. “Noninvasive Speech Restoration After Total Laryngectomy Using Surface Electromyography: Pilot Study.” *Laryngoscope Investigative Otolaryngology*, 2026, 11(5). doi:[10.1002/lio2.70559](https://doi.org/10.1002/lio2.70559).
2. <a id="ref-2"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Silent Speech Recognition as an Alternative Communication Device for Persons with Laryngectomy.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2018. doi:[10.1109/TASLP.2017.2740000](https://doi.org/10.1109/TASLP.2017.2740000). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-recognition-as-an-alternative-communication-device-for-persons-with-laryngectomy)
3. <a id="ref-3"></a>Gowda, H. T., Comstock, D. C., Miller, L. M. “emg2speech: Synthesizing speech from electromyography using self-supervised speech models.” *arXiv*, 2025. arXiv:[2510.23969](https://arxiv.org/abs/2510.23969). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/emg2speech-synthesizing-speech-from-electromyography-using-self-supervised-speech-models)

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
- [`components/M06/emg-speech-encoder-input-and-sequence-model.csv`](../../components/M06/emg-speech-encoder-input-and-sequence-model.csv): M06 topic "emg-speech-encoder-input-and-sequence-model", every candidate paper with its decision (7345 slot-filled, 83 pattern match, usual design in 18, 3 read in full)


## More reviews in Other sensors

- [An in-sensor communication electronic textile for imperceptible and ultrarobust silent speech](../an-in-sensor-communication-electronic-textile-for-imperceptible-and-ultrarobust-silent-speech/) (2026). No shared benchmark with earlier neck-worn or radio-frequency speech sensors (98.7% on five phrases); its surface-wave textile is new, but no aphasic user was tested.
- [Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces](../metric-based-few-shot-learning-framework-for-user-defined-vocabulary-registration-in-electromyograph/) (2026). First EMG-speech result for enrolling unseen silent words from one example (82.85%, 20 words); the scheme existed on lip video since 2017, and the best setup still trains on each new user.
- [Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication](../optimal-sensor-set-for-meg-based-spontaneous-and-intended-speech-decoding-toward-practical-commu/) (2026). Below the best matched result on its own data (64.9% vs 67.19%, uncued intended yes/no). The 7-8-sensor gain is a selection-curve peak with no independent held-out score; no movement control.
- [Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control](../personalizing-myoelectric-silent-speech-interfaces-via-cross-speaker-training-and-voice-timbre-contr/) (2026). First causal silent-EMG voice synthesis with a selectable voice (32 ms, 17 speakers); silent-speech error rates stay at 60.1-68.6% and the cross-speaker gain is set against from-scratch models.
- [Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data](../speaker-independent-speech-synthesis-from-real-time-mri-articulatory-data/) (2026). No earlier match: speech decoded from the MRI of four held-out speakers reaches 4.5-11.1% dWER on read speech, but the speaker path is never ablated and voice similarity barely separates gender.
- [Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers](../tongue2speech-real-time-speech-synthesis-from-tongue-ultrasound-videos-via-spatiotemporal-transformers/) (2026). Lowest reported tongue-only error on the TaL speaker (15.93% vs 27.9% earlier), but scored by another recognizer without a natural-speech reference, and three of six baselines failed.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

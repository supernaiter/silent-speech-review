# Geometry of orofacial neuromuscular signals: speech articulation decoding using surface electromyography
Harshavardhana T. Gowda, Zachary D. McNaughton and Lee M. Miller · arXiv, 2024 · [arXiv:2411.02591](https://arxiv.org/abs/2411.02591)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued code words | – |  | ● Standard (Shared experimental condition.) |
| M02 Teacher signal | Code labels | – |  | ● Standard (Shared experimental condition.) |
| M03 Train / calibrate | Repetitions per person | – |  | ● Standard (Shared experimental condition.) |
| M04 Use-time act | Silent spelling | – |  | ● Standard (Shared experimental condition.) |
| M05 Sensing | Surface EMG | – |  | ● Standard (Shared experimental condition.) |
| M06 Decoding | Recurrent covariance sequence | Time-domain feature mentions | 18 of 83 | ● Standard (Recurrent processing has a precedent in EMG synthesis. The observed gain is within the spelling task.) |
| M07 Runtime aids | NATO alphabet | – |  | ● Standard (Held constant across both networks in the passage test.) |
| M08 Output | Ranked codes | – |  | ● Standard (Held constant across both networks in the passage test.) |
| M09 Confirmation | not reported | – |  | ✕ Not reported (No selection interface reported.) |
| M10 Correction | not reported | – |  | ✕ Not reported (No selection interface reported.) |
| M11 Eval reference | Prompted letters | – |  | ● Standard (Shared experimental condition.) |
| M12 Evaluation | Top-five accuracy | – |  | ● Standard (Held constant across both networks in the passage test.) |
| M13 Hardware & limits | Timed cues | – |  | ● Standard (Held constant across both networks in the passage test.) |

</details>

## Verdict

The historical and current ranking of the 0.773 top-five accuracy for silent spelling remains open because the earlier 68.0% word error measures automatic transcription of synthesized speech [[1]](#ref-1), [[2]](#ref-2). The strongest evidence comes from the same four people spelling the same passages. Every participant scored higher with the recurrent network than with the whole-articulation network, whose mean was 0.631 [[1]](#ref-1). The recurrent system preserves local detail as well as temporal order, so the gain supports the combination. A usable speller still needs to turn a shortlist into one letter.

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** Among 83 surface electromyography (EMG) speech records, 18 mention hand-crafted time-domain features. Gowda and colleagues instead use a sequence of matrices describing how signals at different electrodes vary together [[1]](#ref-1).
**State of the art:** As a historical contrast, Gaddy and Klein in 2020 used paired vocalized recordings to supply audio targets for silent EMG and evaluated the intelligibility of reconstructed speech [[2]](#ref-2). The two tasks share recurrent processing, but success in synthesis leaves a practical question open. If a user can silently articulate a code for each letter, how much can a recognizer recover from labeled muscle signals alone?

The passage test separates learning the alphabet from learning a particular passage. Four participants silently practiced the NATO codes in isolation and then silently spelled two passages [[1]](#ref-1). The test includes 1,968 prompted code articulations [[1]](#ref-1). The decoder can encounter a new arrangement of letters while every code belongs to its training vocabulary. The experiment therefore tests reuse of familiar movements in new strings. It offers no evidence that an unfamiliar spoken word can be recognized from its natural articulation.

The time scale matters. Section 2.3.6 uses one matrix for the full 1.5 seconds. Section 2.3.7 uses 46 matrices from 150 ms windows with a 30 ms step and keeps the same data split [[1]](#ref-1). Its advantage could come from distinguishing movements that visit similar muscle configurations in different orders. A model that also gets short windows but sees them shuffled would test that interpretation. The current comparison changes access to local detail along with the ability to follow a trajectory.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued code words | – | – | standard |
| M02 Training-only supervision | Code labels | – | – | standard |
| M03 Training and adaptation | Repetitions per person | – | – | standard |
| M04 Use-time action | Silent spelling | – | – | standard |
| M05 Sensors | Surface EMG | – | – | standard |
| M06 Processing and decoding | Recurrent covariance sequence | Time-domain feature mentions (18) | No shared output metric | standard |
| M07 Lexicon and LM | NATO alphabet | – | – | standard |
| M08 Output | Ranked codes | – | – | standard |
| M09 Confirmation | – | – | – | not reported |
| M10 Correction | – | – | – | not reported |
| M11 Reference construction | Prompted letters | – | – | standard |
| M12 Evaluation | Top-five accuracy | – | – | standard |
| M13 Device and cost | Timed cues | – | – | standard |

## Where the claims outrun the evidence

Table 4 gives 0.178 as chance for a top-five decision among 26 codes [[1]](#ref-1). Five distinct choices drawn uniformly from 26 would include the answer with probability 5/26, about 0.192<!--calc-->. Allowing repeats gives 1 − (25/26)⁵, about 0.178<!--calc-->. That reproduces the reported value. A ranked list of distinct classes calls for the higher baseline. Both networks clear it.

A five-item shortlist can contain the right answer even if the first choice is wrong every time. Table 12 reports a mean across participants [[1]](#ref-1). Neither the frequency of first-choice corrections nor the time to complete a message follows from that mean.

The isolated-word comparison shows how much a mean can hide. Mean silent accuracy rises from 0.584 to 0.611 with recurrence, yet the recurrent scores span 0.274 to 0.810 across participants [[1]](#ref-1). A person choosing an interface needs an estimate of their own likely performance. The clustering of audible words by participant suggests that individual anatomy or electrode placement could matter [[1]](#ref-1). Whether recalibration helps in silent spelling remains an experimental question.

## What the field needs next

- M06. Compare ordered, shuffled and averaged windows from the same articulations with equal training budgets. Report each participant’s most frequent letter confusions.
- M06. Remove and replace the electrodes before testing a new passage. Measure first-choice accuracy and corrected characters per minute with a real selection control, both before and after recalibration.

## Questions for the authors

How often does the intended letter rank second through fifth? Which letters benefit from temporal order after accounting for their frequency in the passages?

## Appendix: literature search

### emg-speech-encoder-input-and-sequence-model

Inclusion rule: surface EMG studies of speech recognition or synthesis classified by input features and sequence model. Of 7,345 slot-filled records, 83 were pattern matches. The 18 time-domain hits include possible references to prior work. Full texts: [[1]](#ref-1), [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Gowda, H. T., McNaughton, Z. D., Miller, L. M. “Geometry of orofacial neuromuscular signals: speech articulation decoding using surface electromyography.” *arXiv*, 2024. arXiv:[2411.02591](https://arxiv.org/abs/2411.02591).
2. <a id="ref-2"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *arXiv*, 2020. arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech)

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


## More reviews in Surface EMG

- [A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition](../a-cross-modal-approach-to-silent-speech-with-llm-enhanced-recognition/) (2024). Standard throughout: the LLM merge of ten seeded EMG decoders follows acoustic N-best LLM correction; crossCon and LibriSpeech gains are validation-only. Headline 12.2% is a selected ensemble.
- [Deep Speech Synthesis from Multimodal Articulatory Representations](../deep-speech-synthesis-from-multimodal-articulatory-representations/) (2024). Best result at publication for speech from one speaker's vocal-tract MRI (33.4% WER vs 69.5%), but half the gain comes from the new pipeline, not the multi-sensor pre-training it highlights.
- [Diff-ETS: Learning a Diffusion Probabilistic Model for Electromyography-to-Speech Conversion](../diff-ets-learning-a-diffusion-probabilistic-model-for-electromyography-to-speech-conversion/) (2024). Below the best on intelligibility (32.1% vs 25.74% WER, silent EMG benchmark), but the first EMG synthesizer to raise rated naturalness with diffusion (MOS 3.70 vs 3.19), at an intelligibility cost.
- [Scaling Law in Neural Data: Non-Invasive Speech Decoding with 175 Hours of EEG Data](../scaling-law-in-neural-data-non-invasive-speech-decoding-with-175-hours-of-eeg-data/) (2024). Scaling curve from one participant without seeds (training, behind); EOG/EMG fed to the EEG encoder as a contamination test (evaluation, standard); headline top-10 from the unaugmented model.
- [A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband](../a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband/) (2025). Below earlier silent EMG results (68% on 8 commands, one volunteer); the first worn EMG band dry throughout with reported results, but accuracy fell to 54% after re-donning.
- [A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations](../a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations/) (2025). Pooled EEG/EMG pretraining lifts 64-word accuracy, but each test subject's training sessions, the patient's included, are in pretraining; the coordinate kernel is neither new nor best.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

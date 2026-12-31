# Neuro-Composer: Bridging Intention and Articulation via Dual-Stream Predictive Coding and Metacognitive Feedback
Liying Zhang, Qi Zhu, Peiliang Gong, Chuhang Zheng, Kun Wang and Daoqiang Zhang · Topics in Cognitive Science, 2026 · [DOI](https://doi.org/10.1111/tops.70099) · [Conference text reviewed](https://escholarship.org/uc/item/3gv1w1kc)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read aloud | Spoken EEG in Lee et al. |  | ● Standard (Read aloud.) |
| M02 Teacher signal | Acoustic and semantic supervision | – |  | ✕ Not reported (Acoustic and semantic supervision.) |
| M03 Train / calibrate | Separate model per person | – |  | ● Standard (Separate model per person.) |
| M04 Use-time act | Overt reading | Imagined words in Lee et al. |  | ✕ Not reported (Overt reading.) |
| M05 Sensing | Intracranial EEG | Scalp EEG in Lee et al. |  | ✕ Not reported (Intracranial EEG.) |
| M06 Decoding | Two streams and a feedback loss | – |  | ✕ Not reported (Two streams and a feedback loss.) |
| M07 Runtime aids | Word reading task | – |  | ✕ Not reported (Word reading task.) |
| M08 Output | Reconstructed spectrogram | Voice reconstruction in Lee et al. |  | ● Standard (Reconstructed spectrogram.) |
| M09 Confirmation | No user confirmation | – |  | – Not applicable (No user confirmation.) |
| M10 Correction | No user editing | – |  | – Not applicable (No user editing.) |
| M11 Eval reference | Recorded speech | Audio reference in Lee et al. |  | ● Standard (Recorded speech.) |
| M12 Evaluation | Ten folds per person | Fold-based validation in Lee et al. |  | ● Standard (Individual ten-fold evaluation.) |
| M13 Hardware & limits | Deployment cost unclear | – |  | ✕ Not reported (Deployment cost unclear.) |

</details>

## Verdict

For the journal article [[1]](#ref-1), standing at release and today remains unknown, but the conference report shows a correlation advantage of 0.0171 over MiSTR in Table 1 [[2]](#ref-2) <!--calc-->. The respective spectrogram correlations were 0.9264 and 0.9093 [[2]](#ref-2). Does checking a reconstruction against the decoder’s own estimate of meaning help recover the sound? In Table 2, removing that check lowered correlation from 0.926 to 0.901 during reading aloud [[2]](#ref-2). The acoustic benefit leaves open whether listeners would recover more of the intended message. All experimental findings here refer to the conference version because I could verify only the journal abstract.

## Against the field, component by component

### M12 What would count as a better reconstruction?

**Usual approach:** Both studies used folds to test on withheld data [[2]](#ref-2), [[3]](#ref-3). This shared choice explains the standard evaluation rating below. Two ways to score a reconstruction answer different questions. A researcher can measure how closely the predicted pattern of energy across frequencies follows the recording. A listener might care more about whether the output preserves a word.
**State of the art:** An example of a different outcome measure is Lee and colleagues’ 2023 study. They reconstructed voice from EEG during imagined speech and reported a character error rate of 68.26% for the imagined EEG condition [[3]](#ref-3). Their five-fold experiment gives a reference for a different task [[3]](#ref-3). A character error rate has no direct conversion to a correlation.

Zhang and colleagues used intracranial recordings from ten people reading 100 Dutch words aloud. They trained and evaluated a separate decoder for each person using ten folds [[2]](#ref-2). The model has a ventral branch for meaning and a dorsal branch for the changing movements of articulation [[2]](#ref-2). The feedback module converts the predicted spectrogram back into a representation of meaning. Training penalizes disagreement with the model’s initial estimate [[2]](#ref-2).

Suppose the decoder starts with the wrong word. A reconstruction could agree with that initial guess all the way through the loop. This matters because the model supplies its own check. This computation uses model outputs in place of an independent judgment by the speaker.

Table 2 separates the contributions. Removing the ventral branch lowered correlation to 0.845. Removing the dorsal branch lowered it to 0.772 [[2]](#ref-2). On those figures, losing the pathway for articulation cost more than losing either the semantic branch or the feedback check. Removing a whole branch also changes the capacity of the model, so the ordering tells us little about the relative importance of those pathways in a human brain.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read aloud | Spoken EEG in Lee et al. | – | standard |
| M02 Training-only supervision | Acoustic and semantic supervision | – | – | not reported |
| M03 Training and adaptation | Separate model per person | – | – | standard |
| M04 Use-time action | Overt reading | Imagined words in Lee et al. | – | not reported |
| M05 Sensors | Intracranial EEG | Scalp EEG in Lee et al. | – | not reported |
| M06 Processing and decoding | Two streams and a feedback loss | – | – | not reported |
| M07 Lexicon and LM | Word reading task | – | – | not reported |
| M08 Output | Reconstructed spectrogram | Voice reconstruction in Lee et al. | – | standard |
| M09 Confirmation | No user confirmation | – | – | not applicable |
| M10 Correction | No user editing | – | – | not applicable |
| M11 Reference construction | Recorded speech | Audio reference in Lee et al. | – | standard |
| M12 Evaluation | Ten folds per person | Fold-based validation in Lee et al. | Within-study spectrogram comparison | standard |
| M13 Device and cost | Deployment cost unclear | – | – | not reported |

## Where the claims outrun the evidence

The conference preprocessing section pairs a one-second neural window with 464 milliseconds of speech and moves the window by 25 milliseconds [[2]](#ref-2). Consecutive neural windows therefore share 975 milliseconds of recording <!--calc-->. If adjacent windows enter different folds, a test example can share most of its samples with a training example. The ten-fold description in Implementation Details leaves the unit of assignment unclear [[2]](#ref-2). Establishing overlap across folds would require the split assignments.

The training windows pair neural activity with recorded speech [[2]](#ref-2). A person trying to communicate silently would supply a different input. The benefit of the feedback check needs a separate test in that setting.

## What the field needs next

1. **M12** Assign complete recordings to folds before cutting windows. Repeat the feedback comparison with entire words held out.
2. **M06** Keep both branches and compare the original feedback target with a shuffled target and a decoder trained without feedback.
3. **M11** Ask blinded listeners to transcribe the output. Score word identity and meaning separately on the same trials used for spectrogram correlation.

## Questions for the authors

- Which recording identifiers determined fold membership before segmentation?
- Did feedback improve the words that listeners found hardest to recognize, or mainly those with a close acoustic match?

## Appendix: literature search

### M12 neural-semantic-decoding

Inclusion rule: screen neural decoding of language and meaning, including perception and production. Exclude surveys and analyses without decoding. Separate acoustic reconstruction from intended meaning tests.

The search covered 8,995 folders representing 7,388 unique studies. The evaluation slot was filled for 6,960 studies. A broad pattern match returned 172 unique candidates. Of 171 with evaluation data in the tally, 28 carried an executed evaluation label. These counts span tasks and give no estimate of independent recording splits. The comparison uses the conference text linked above [[2]](#ref-2) and the imagined speech study [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, L., Zhu, Q., Gong, P., Zheng, C., Wang, K., Zhang, D. “Neuro-Composer: Bridging Intention and Articulation via Dual-Stream Predictive Coding and Metacognitive Feedback.” *Topics in Cognitive Science*, 2026. doi:[10.1111/tops.70099](https://doi.org/10.1111/tops.70099).
2. <a id="ref-2"></a>Zhang, L., Zhu, Q., Gong, P., Zheng, C., Wang, K., Zhang, D. “Neuro-Composer: Bridging Intention and Articulation via Dual-Stream Predictive Coding and Metacognitive Feedback.” *Proceedings of the Annual Meeting of the Cognitive Science Society*, 2026, 48. <https://escholarship.org/uc/item/3gv1w1kc>
3. <a id="ref-3"></a>Lee, Y., Lee, S., Kim, S., Lee, S. “Towards Voice Reconstruction from EEG during Imagined Speech.” *AAAI*, 2023. doi:[10.1609/AAAI.V37I5.25745](https://doi.org/10.1609/AAAI.V37I5.25745). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-voice-reconstruction-from-eeg-during-imagined-speech)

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
- [`components/M12/neural-semantic-decoding.csv`](../../components/M12/neural-semantic-decoding.csv): M12 topic "neural-semantic-decoding", every candidate paper with its decision (6960 slot-filled, 172 pattern match, usual design in 28, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [A generalizable speech neuroprosthesis](../a-generalizable-speech-neuroprosthesis/) (2026). Lowest error on the T12 benchmark holdout (3.77% vs 5.10%), but with other users' copies of test sentences; 7.09% without them. Pooling beats per-user models for all six users.
- [A high-performance language neuroprosthesis using precentral gyrus activity](../a-high-performance-language-neuroprosthesis-using-precentral-gyrus-activity/) (2026). One speaker judged 39 of 45 generated replies to convey all or most of his meaning. He had intact language, so benefit in aphasia remains open.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [Adapting Pretrained ASR Models for Brain-to-Text Decoding](../adapting-pretrained-asr-models-for-brain-to-text-decoding/) (2026). Reusing the neural signal to rank sentences reduces word error even with an ensemble. A shuffled-trial control would show how much of that gain requires the correct recording.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

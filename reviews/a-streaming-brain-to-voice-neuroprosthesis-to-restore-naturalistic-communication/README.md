# A streaming brain-to-voice neuroprosthesis to restore naturalistic communication
Kaylo T. Littlejohn and colleagues · Nature Neuroscience, 2025 · [DOI](https://doi.org/10.1038/s41593-025-01905-6)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent attempted articulation of prompted sentences | – |  | ● Standard (Task condition.) |
| M02 Teacher signal | Acoustic units and subword text targets; speech language model pretrained separately | – |  | ● Standard (Task condition.) |
| M03 Train / calibrate | Subject-specific training on 23,378 general-set trials; development set held out | – |  | ● Standard (Task condition.) |
| M04 Use-time act | Continuous attempted speech with live audio and text feedback | – |  | ● Standard (Task condition.) |
| M05 Sensing | 253-electrode subdural ECoG, high gamma and low-frequency features | – |  | ● Standard (Task condition.) |
| M06 Decoding | Shared causal neural encoder, separate RNN-T joiners and predictors | CTC mentions | 63 of 145 | ▲ Ahead (Design advance relative to the cited delayed acoustic system only. No field ranking.) |
| M07 Runtime aids | Separate acoustic and text predictors, pretrained and frozen during neural training | – |  | ● Standard (Task condition.) |
| M08 Output | Streaming waveform and synchronized text output | – |  | ● Standard (Task condition.) |
| M09 Confirmation | not reported | – |  | ✕ Not reported (Task condition.) |
| M10 Correction | not reported | – |  | ✕ Not reported (Task condition.) |
| M11 Eval reference | Prompted target transcripts and independent human transcription of synthesized audio | – |  | ● Standard (Task condition.) |
| M12 Evaluation | WER, CER, PER on sequential pseudoblocks with 99% intervals | – |  | ● Standard (Task condition.) |
| M13 Hardware & limits | 80 ms steps, measured synthesis onset | – |  | ● Standard (Task condition.) |

</details>

## Verdict

Littlejohn and colleagues advance the timing of speech feedback over the 2023 system by allowing audio to start before an attempted sentence ends [[1]](#ref-1), [[2]](#ref-2). The general vocabulary test yielded a median of 1.12 seconds from detected speech attempt to synthesis onset, while the earlier headline rate of 78 words per minute measured text throughput [[3]](#ref-3), [[2]](#ref-2). For synthesized speech, the study reports a general-set median of 47.5 words per minute against 28.3 for the delayed approach [[3]](#ref-3). Figure 3.3 attributes the delayed comparison to Metzger and colleagues [[3]](#ref-3). The design advance concerns this specific comparison, leaving the wider ranking at publication and today open. How soon that listener can understand enough to reply is a harder question.

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** Among 145 neural speech decoding records with text output, 63 mention connectionist temporal classification. That count describes text decoding. It gives no measure of how often speech systems wait for a sentence to end.
**State of the art:** In 2023 Metzger and colleagues used a bidirectional network to predict speech units from a window of brain activity [[2]](#ref-2). Their median word error rate of 25% describes text [[2]](#ref-2). Their work established that the participant could drive both text and synthesized speech. The remaining obstacle was the wait for the acoustic output.

A causal decoder can start emitting sound using only the signals available so far. Here a shared encoder supports separate predictions for speech and text [[1]](#ref-1), [[3]](#ref-3). This changes the cost of a mistake. A decoder with a complete sentence can use later evidence to disambiguate an early sound. A streaming decoder has to choose between waiting for that evidence and playing a sound the listener may have to reinterpret.

Three timings put that choice in perspective. The system takes neural input in 80 ms steps [[1]](#ref-1), [[3]](#ref-3). Chapter 3 of Littlejohn’s concurrent dissertation reports a median of 11.83 ms to process a step offline and a median of 1.12 seconds to start speech online on the general set [[3]](#ref-3). The median step fits within the input interval, but the median hides slow steps. Starting the clock at the cue instead puts general-set synthesis onset at 1.67 seconds [[3]](#ref-3). Neither clock measures when a listener understands a word.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent attempted articulation of prompted sentences | – | – | standard |
| M02 Training-only supervision | Acoustic units and subword text targets; speech language model pretrained separately | – | – | standard |
| M03 Training and adaptation | Subject-specific training on 23,378 general-set trials; development set held out | – | – | standard |
| M04 Use-time action | Continuous attempted speech with live audio and text feedback | – | – | standard |
| M05 Sensors | 253-electrode subdural ECoG, high gamma and low-frequency features | – | – | standard |
| M06 Processing and decoding | Shared causal neural encoder, separate RNN-T joiners and predictors | CTC mentions (63) | Streaming versus cited delayed system | ahead |
| M07 Lexicon and LM | Separate acoustic and text predictors, pretrained and frozen during neural training | – | – | standard |
| M08 Output | Streaming waveform and synchronized text output | – | – | standard |
| M09 Confirmation | – | – | – | not reported |
| M10 Correction | – | – | – | not reported |
| M11 Reference construction | Prompted target transcripts and independent human transcription of synthesized audio | – | – | standard |
| M12 Evaluation | WER, CER, PER on sequential pseudoblocks with 99% intervals | – | – | standard |
| M13 Device and cost | 80 ms steps, measured synthesis onset | – | – | standard |

## Where the claims outrun the evidence

The closest test of the cost of streaming comes from the offline cortical recordings. In Figure 3.6 automatic transcription gives a median word error rate of 63.8% for streaming and 55.4% for delayed synthesis [[3]](#ref-3). The delayed network also uses a bidirectional encoder [[3]](#ref-3). The comparison changes access to future signals along with the network, so it leaves the cost of shortening the buffer alone unresolved.

The online experiment uses human transcriptions [[3]](#ref-3). On the 50-phrase set, median speech onset took 2.14 seconds and speech word error was 12.3% [[3]](#ref-3). On the 1,024-word general set, speech began sooner but listener word error reached 58.8% [[3]](#ref-3). The prompts and speaking tasks differ, so the earlier onset alone does not explain the higher error. Their ordering gives a reason to measure the time to a correctly understood message alongside the time to the first sound.

On the general set, text word error was 31.9% [[3]](#ref-3). A listener who can see the transcript has another source of evidence. The speech score alone leaves open whether a conversation partner benefits from hearing an early partial utterance while reading along.

The participant attempted prompted sentences with instructed pauses between words [[3]](#ref-3). The authors tested freeform attempts offline in four blocks [[1]](#ref-1), [[3]](#ref-3). A conversation adds a decision that a prompt supplies for free. When does the user want to take the floor?

## What the field needs next

- M06. Compare streaming and delayed playback on the same attempted messages. Record when a blinded listener first identifies the requested action and how often that choice changes before the message ends.
- M06. Randomize voice alone, text alone and both together during live exchanges. Include periods of listening and count unintended speech starts per hour alongside successful turns.

## Questions for the authors

Which general-set utterances began quickly but required a repetition? Does an early text prediction help a listener recover a word that was unclear in the audio?

## Appendix: literature search

### neural-encoder-decoder-text-decoding

Inclusion rule: neural decoders with text output and word, character or phoneme error measures. Of 7,345 slot-filled records, 145 were pattern matches and 63 mentioned connectionist temporal classification. Study and companion references: [[1]](#ref-1), [[2]](#ref-2), [[3]](#ref-3). Chapter 3 supplies the detailed experimental results for the target study.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Littlejohn, K. T., Cho, C. J., Liu, J. R., Silva, A. B., Yu, B., Anderson, V. R., et al. “A streaming brain-to-voice neuroprosthesis to restore naturalistic communication.” *Nature Neuroscience*, 2025, 28(4), 902–912. doi:[10.1038/s41593-025-01905-6](https://doi.org/10.1038/s41593-025-01905-6).
2. <a id="ref-2"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620(7976), 1037–1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control)
3. <a id="ref-3"></a>Littlejohn, K. “AI-Driven Speech Neuroprostheses for Restoring Naturalistic Communication and Embodiment.” *University of California, Berkeley, UCB/EECS-2025-147, Chapter 3*, 2025. <https://www2.eecs.berkeley.edu/Pubs/TechRpts/2025/EECS-2025-147.html> [concurrent]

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
- [`components/M06/neural-encoder-decoder-text-decoding.csv`](../../components/M06/neural-encoder-decoder-text-decoding.csv): M06 topic "neural-encoder-decoder-text-decoding", every candidate paper with its decision (7345 slot-filled, 145 pattern match, usual design in 63, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.
- [An instantaneous voice-synthesis neuroprosthesis](../an-instantaneous-voice-synthesis-neuroprosthesis/) (2025). Closed-loop sentence voice from intracortical arrays holds for one participant; the design is standard, forced-choice and proxy-target metrics overstate intelligibility.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Distinct Theta Synchrony across Speech Modes: Perceived, Spoken, Whispered, and Imagined

Jung-Sun Lee, Ha-Na Jo, Eunyeong Ko  
arXiv 2025 · [arXiv](https://arxiv.org/abs/2511.07918)

**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical) · **Format:** itemized summary (earlier format; see the [component reviews](../../README.md#component-reviews))

A structured review of *Distinct Theta Synchrony across Speech Modes: Perceived, Spoken, Whispered, and Imagined* (Jung-Sun Lee et al., arXiv 2025) for the silent speech interface field: sensor, task, evaluation conditions, results and limitations.

Exploratory comparison of EEG theta-band functional connectivity across perceived, spoken, whispered and imagined speech in ten healthy subjects; no recognition performance is measured.

## Evaluation conditions

| | |
| --- | --- |
| Sensor | 128-channel active Ag/AgCl scalp EEG |
| Task | Functional connectivity analysis across speech modes |
| Vocabulary | Not stated |
| Speaker | Not stated |
| Session | Not applicable |
| Online / offline | Offline |
| Key result | Not reported |

**Limitations.** No decoding evaluation, statistical tests are unspecified, PLI formula is inconsistent, and muscle or auditory confounds are not separated.


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.
- [An instantaneous voice-synthesis neuroprosthesis](../an-instantaneous-voice-synthesis-neuroprosthesis/) (2025). Closed-loop sentence voice from intracortical arrays holds for one participant; the design is standard, forced-choice and proxy-target metrics overstate intelligibility.
- [Brain-to-Text Decoding: A Non-invasive Approach via Typing](../brain-to-text-decoding-a-non-invasive-approach-via-typing/) (2025). Executed typing as the decoded action was ahead for MEG/EEG in 2025; keystroke-locked decoding and an n-gram LM are standard, and decoding needs known keystroke times.
- [Decoding Handwriting Trajectories from Intracortical Brain Signals for Brain-to-Text Communication](../decoding-handwriting-trajectories-from-intracortical-brain-signals-for-brain-to-text-communication/) (2025). First decoder of attempted Chinese handwriting into text (91.1% in a closed 1000-character library, offline); open-vocabulary output reaches 52.2%; code selects checkpoints on the test character.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

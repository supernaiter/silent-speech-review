# Enhancing Zero-Shot Intention Decoding by Focusing on the Speech Planning Phase
Ha-Na Jo, Eunyeong Ko and Jung-Sun Lee · arXiv, 2026 · [arXiv:2612.21563](https://arxiv.org/abs/2612.21563)

## Verdict

At publication and today, the strongest matched comparison is internal. Across 20 participants on the same four-way transfer task, CTNet rises from 30.74% with the full joint-training window to 34.67% with the early window [[1]](#ref-1). Earlier joint training on vowels used a different test, leaving the external ranking open [[2]](#ref-2). The advance is a way to test whether a decoder can recover one intended sequence while the speaker says something else. The result supports choosing an early interval for this task, while the timing of speech planning itself remains unresolved.

## Against the field, component by component

### M06 Processing and decoding

**Usual approach:** In this sample, convolutional models account for 37 of 165 classified designs in the imagined-speech EEG comparison. Jo and colleagues change the time interval supplied to established classifiers [[1]](#ref-1).
**State of the art:** No matched external ranking is available. For four Mandarin vowels, Table 2 of Li and colleagues (2025) gives 34.95% imagined accuracy with spoken-mode masking versus 32.69% without masking. Their discussion gives 34.92% for the masked score [[2]](#ref-2). We use the table value, which agrees with the abstract [[2]](#ref-2). Its proximity to the CTNet score is misleading. Li’s participants imagine the vowel in a separate stage [[2]](#ref-2), whereas the new experiment introduces competing articulation at test time [[1]](#ref-1).

The architecture is held fixed within each comparison. The useful control holds joint overt and imagined training fixed. EEGNet improves from 30.66% to 33.77% when training and inference both use the early crop [[1]](#ref-1). Yet its second class moves from 29.27% to 29.07% [[1]](#ref-1). A higher overall score offers little guidance about which command a user could rely on.

### M12 Evaluation

**Usual approach:** In a historical subset, 24 of 32 studies mention cross-validation or repeated runs. The more informative distinction here is what changes between training and testing [[1]](#ref-1).
**State of the art:** No matched external ranking is available. Diff-E reported 60.63% on a thirteen-class imagined-speech task in 2023 [[3]](#ref-3). Its score answers a different question from the 2026 test of an internal target during an unrelated utterance [[1]](#ref-1).

Neither of the two comparison tasks tests an imagined target during a fixed competing utterance [[2]](#ref-2), [[3]](#ref-3). This narrow comparison establishes a difference in protocol and leaves historical priority open. Every class requires repeating the same syllable, “ne” [[1]](#ref-1). Identifying that utterance gives a classifier no way to choose among targets. The transfer is within a person. Section II-F describes a separate model for each participant trained on that person’s clean trials, so zero-shot here concerns the concurrent-speech condition [[1]](#ref-1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt and imagined sequences | – | – | standard |
| M02 Training-only supervision | Target class | – | – | standard |
| M03 Training and adaptation | Per-person training | – | – | standard |
| M04 Use-time action | Maintain a sequence while saying “ne” | – | – | standard |
| M05 Sensors | Scalp EEG | – | – | standard |
| M06 Processing and decoding | Early cue-aligned window | Convolutional family (37) | No matched external ranking | standard |
| M07 Lexicon and LM | – | – | – | not applicable |
| M08 Output | One of four classes | – | – | standard |
| M09 Confirmation | – | – | – | not applicable |
| M10 Correction | – | – | – | not applicable |
| M11 Reference construction | Instructed target | – | – | standard |
| M12 Evaluation | Clean to concurrent speech | Cross-validation or repeats in a historical subset (24) | No matched external ranking | standard |
| M13 Device and cost | – | – | – | not applicable |

## Where the claims outrun the evidence

The 0.1–0.5 s interval is anchored to cue onset. Performance falls toward 25% chance in later windows [[1]](#ref-1). That pattern also fits a transient response to a target-specific cue. A comparison against later activity tells us when the signal is useful, while leaving cue recognition and speech planning entangled.

Four of five models improve significantly over full-window joint training after Holm correction [[1]](#ref-1). The permutation tests against chance cover the two best models [[1]](#ref-1). They answer a separate question. Neither test determines what process generated the signal.

## What the field needs next

- M06. Assign two physically distinct cues to each sequence. Train on one cue set and test on the other, keeping the utterance fixed.
- M12. Jitter the interval between target presentation and a separate go signal. Compare cue-locked, go-locked and voice-onset windows on identical trials.

## Questions for the authors

How often did overt speech begin inside the early window? If participants simply recognized the same cues without preparing the target sequence, how much of the accuracy would remain?

## Appendix: literature search

### imagined-speech-eeg-word-classification

Inclusion rule: scalp EEG classification of closed-set imagined or inner speech units. Of 7,345 slot-filled studies, 167 were pattern matches. Among 165 classified model families, 37 were convolutional. Full texts: [[1]](#ref-1), [[2]](#ref-2), [[3]](#ref-3).

### imagined-speech-eeg-split-repetition-and-selection

Inclusion rule: imagined-speech EEG studies classified by split, repetition and selection procedures. Of 6,960 slot-filled studies, 167 were pattern matches. The historical subset includes 32 studies. The 24 mentions of cross-validation or repetition describe reporting only. They do not count concurrent-speech tests. Full-text comparison: [[1]](#ref-1), [[2]](#ref-2), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jo, H., Ko, E., Lee, J. “Enhancing Zero-Shot Intention Decoding by Focusing on the Speech Planning Phase.” *arXiv*, 2026. arXiv:[2612.21563](https://arxiv.org/abs/2612.21563).
2. <a id="ref-2"></a>Li, P., Chen, F., Wu, X. “EEG-based Speech Decoding Based on Multi-mode Joint Modeling.” *Interspeech*, 2025. doi:[10.21437/Interspeech.2025-769](https://doi.org/10.21437/Interspeech.2025-769). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-based-speech-decoding-based-on-multi-mode-joint-modeling)
3. <a id="ref-3"></a>Kim, S., Lee, Y., Lee, S., Lee, S. “Diff-E: Diffusion-based Learning for Decoding Imagined Speech EEG.” *Interspeech*, 2023. doi:[10.21437/Interspeech.2023-1381](https://doi.org/10.21437/Interspeech.2023-1381). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/diff-e-diffusion-based-learning-for-decoding-imagined-speech-eeg)

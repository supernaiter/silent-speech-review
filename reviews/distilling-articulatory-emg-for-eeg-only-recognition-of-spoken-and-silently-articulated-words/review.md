# Distilling articulatory EMG for EEG-only recognition of spoken and silently articulated words
Beichen Hu, Haonian Zhao, Jianhao Sun, Pengxiang Dong and Ran Wang · bioRxiv, 2026 · [DOI](https://doi.org/10.64898/2026.12.21.775780)

## Verdict

At release and today, the standing of 44.63% balanced accuracy on ten silently articulated Mandarin words remains unresolved because the comparison here reports 85.10% accuracy on four tones using both EEG and EMG [[1]](#ref-1), [[2]](#ref-2). Can muscle recordings improve an EEG word decoder even if the user leaves the muscle sensors off? Yes, in a development test that kept word labels fixed, adding a muscle signal teacher raised silent balanced accuracy from 33.11% to 38.95% [[1]](#ref-1). The practical gain is that the teacher can stay in the lab. New speakers still supplied labeled EEG, and the scalp recordings could themselves carry facial muscle activity [[1]](#ref-1).

## Against the field, component by component

### M05 When can the wearer take the muscle sensors off?

**Usual approach:** Researchers who record both scalp electrical activity (EEG) and muscle activity (EMG) face two different choices. They can use EMG to check for contamination or feed both signals to the decoder. Both patterns appear in the Appendix. The comparisons below identify specific designs, with no claim to field leadership.
**State of the art:** In 2025 Zhuang and colleagues combined EEG and EMG to identify four Mandarin tones [[2]](#ref-2). Their fusion system keeps both signals in the decision. A user who removes the EMG electrodes loses one of its inputs.

Hu and colleagues pair each EEG recording with muscle activity from the same attempt. A fixed teacher turns that EMG into a pattern of numbers. The EEG student learns to reproduce the pattern, a training procedure called distillation. Calibration and prediction then use EEG alone [[1]](#ref-1).

Table 2A asks whether the teacher adds anything that the word label could not supply. All students learned to reconstruct EEG. With word supervision, adding distillation raised overt balanced accuracy from 46.36% to 52.42% and silent accuracy from 33.11% to 38.95% [[1]](#ref-1). For comparison, a student with distillation but no direct word supervision reached 39.27% on silent trials [[1]](#ref-1). On these means, adding the teacher helped the word-supervised student. Adding word labels to the distilled student gave no corresponding benefit on silent trials.

### M12 Which recordings were new?

**Usual approach:** The main word test used five folds within 30 speakers. Balanced accuracy averaged 59.05% for spoken words and 44.63% for silent articulation [[1]](#ref-1). These are separate from the comparison above, which used 3,076 evaluation trials drawn from the training portion of one outer fold [[1]](#ref-1).
**State of the art:** The 2025 tone experiment held out one person and trained on the other nine, reaching 85.10% in the silent condition [[2]](#ref-2). For ten new Mandarin speakers, Hu and colleagues found similar means for the distilled decoder and a competing EEG decoder at smaller calibration budgets. The competing decoder had the highest mean with all calibration labels [[1]](#ref-1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt and silent articulation | Silent and audible trials in Zhuang et al. | – | standard |
| M02 Training-only supervision | Paired EMG features | Tone labels in Zhuang et al. | – | not reported |
| M03 Training and adaptation | Labeled EEG calibration | Held-out speaker testing in Zhuang et al. | – | not reported |
| M04 Use-time action | Speak or silently articulate | Silent articulation in Zhuang et al. | – | standard |
| M05 Sensors | EEG at use | Artifact control matches (11) | EEG and EMG for tone recognition | not reported |
| M06 Processing and decoding | Teacher representation matching | Cross-attention fusion in Zhuang et al. | – | not reported |
| M07 Lexicon and LM | Ten Mandarin words | Four tones in Zhuang et al. | – | standard |
| M08 Output | Word classification | Tone classification in Zhuang et al. | – | standard |
| M09 Confirmation | No confirmation task | – | – | not applicable |
| M10 Correction | No editing task | – | – | not applicable |
| M11 Reference construction | Word identity | Tone identity in Zhuang et al. | – | standard |
| M12 Evaluation | Within-speaker trials | Leave one speaker out in Zhuang et al. | Held-out speaker tone test | not reported |
| M13 Device and cost | Deployment cost unspecified | – | – | not reported |

## Where the claims outrun the evidence

Section 3.1 allows trials from one session to cross the split [[1]](#ref-1). A person putting the cap back on tomorrow could produce a different signal. The authors describe low audio contrast for one speaker and a possible timing offset for another whose audio often matched the next retained label [[1]](#ref-1). Whether a training window included a held-out utterance remains unresolved [[1]](#ref-1).

Even perfect alignment would leave another question. Facial activity can reach the scalp electrodes during deliberate articulation [[1]](#ref-1). A decoder could learn that signal and still satisfy the EEG-only equipment requirement. The result says little about imagining a word without moving the mouth.

## What the field needs next

1. **M05** Shuffle EMG trials within each speaker, condition and word. This keeps label information intact while breaking the link to the particular movement.
2. **M12** Verify audio boundaries before splitting and reserve complete days after refitting the cap.
3. **M03** Give each decoder the same number of labeled trials from each new wearer. Compare gains on a later day with and without measurable facial activity.

## Questions for the authors

- How do the paired gains change after removing the recordings with suspect alignment?
- Which speakers gain most from the teacher when their facial activity is weakest?

## Appendix: literature search

### M05 eeg-emg-fusion-speech-decoding

Inclusion rule: include speech decoding with scalp or ear EEG and surface EMG from speech muscles. Separate artifact checks from fusion. Exclude limb tasks, surveys and datasets without decoding.

The search scanned 8,995 folders representing 7,388 unique studies. The sensor slot was filled for 7,329 studies. A broad pattern match returned 30 unique candidates. Of those, 11 matched artifact control and 10 matched fusion. These are text matches and may overlap. The direct comparison is the tone study [[2]](#ref-2).

### M12 within-session-evaluation

Inclusion rule: screen EEG speech alignment and session evaluation studies. Distinguish new trials from new people.

Across the same 8,995 folders and 7,388 unique studies, the evaluation slot was filled for 6,960 studies. A broad pattern match returned 27 unique candidates. Of these, 8 carried an executed evaluation label. That count gives no estimate of session independence. The two protocols compared here come from the word study [[1]](#ref-1) and the tone study [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hu, B., Zhao, H., Sun, J., Dong, P., Wang, R. “Distilling articulatory EMG for EEG-only recognition of spoken and silently articulated words.” *bioRxiv*, 2026. doi:[10.64898/2026.12.21.775780](https://doi.org/10.64898/2026.12.21.775780).
2. <a id="ref-2"></a>Zhuang, Y., Huang, C., Yu, Z., Zou, Y., Ju, J. “CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding.” *arXiv*, 2025. arXiv:[2511.10935](https://arxiv.org/abs/2511.10935). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding)

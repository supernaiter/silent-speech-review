# Distilling articulatory EMG for EEG-only recognition of spoken and silently articulated words
Beichen Hu, Haonian Zhao, Jianhao Sun, Pengxiang Dong and Ran Wang · bioRxiv, 2026 · [DOI](https://doi.org/10.64898/2026.12.21.775780)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt and silent articulation | Silent and audible trials in Zhuang et al. |  | ● Standard (Overt and silent articulation.) |
| M02 Teacher signal | Paired EMG features | Tone labels in Zhuang et al. |  | ✕ Not reported (Paired EMG features.) |
| M03 Train / calibrate | Labeled EEG calibration | Held-out speaker testing in Zhuang et al. |  | ✕ Not reported (Labeled EEG calibration.) |
| M04 Use-time act | Speak or silently articulate | Silent articulation in Zhuang et al. |  | ● Standard (Speak or silently articulate.) |
| M05 Sensing | EEG at use | Artifact control matches | 11 of 30 | ✕ Not reported (EMG teaches the student during pretraining.) |
| M06 Decoding | Teacher representation matching | Cross-attention fusion in Zhuang et al. |  | ✕ Not reported (Teacher representation matching.) |
| M07 Runtime aids | Ten Mandarin words | Four tones in Zhuang et al. |  | ● Standard (Ten Mandarin words.) |
| M08 Output | Word classification | Tone classification in Zhuang et al. |  | ● Standard (Word classification.) |
| M09 Confirmation | No confirmation task | – |  | – Not applicable (No confirmation task.) |
| M10 Correction | No editing task | – |  | – Not applicable (No editing task.) |
| M11 Eval reference | Word identity | Tone identity in Zhuang et al. |  | ● Standard (Word identity.) |
| M12 Evaluation | Within-speaker trials | Leave one speaker out in Zhuang et al. |  | ✕ Not reported (Within-speaker folds and a separate calibration study.) |
| M13 Hardware & limits | Deployment cost unspecified | – |  | ✕ Not reported (Deployment cost unspecified.) |

</details>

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
- [`components/M05/eeg-emg-fusion-speech-decoding.csv`](../../components/M05/eeg-emg-fusion-speech-decoding.csv): M05 topic "eeg-emg-fusion-speech-decoding", every candidate paper with its decision (7329 slot-filled, 30 pattern match, usual design in 11, 2 read in full)
- [`components/M12/within-session-evaluation.csv`](../../components/M12/within-session-evaluation.csv): M12 topic "within-session-evaluation", every candidate paper with its decision (6960 slot-filled, 27 pattern match, usual design in 8, 3 read in full)


## More reviews in Surface EMG

- [A 1000-hour EEG-EMG-audio dataset of Japanese speech production](../a-1000-hour-eeg-emg-audio-dataset-of-japanese-speech-production/) (2026). A 1020-hour EEG-EMG-audio dataset of Japanese overt speech from three participants, with signal-quality and physiological validation but no decoding benchmarks.
- [Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish](../adaptive-phone-wise-weighted-loss-for-silent-speech-restoration-in-continuous-spanish/) (2026). First Whisper CER for silent Spanish speech synthesis on ReSSInt (27.1% lip, 61.0% sEMG); the phone-weighted loss is new, but its 1.7-3.6 point gains sit within unpaired error bars from one run.
- [AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration](../aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat/) (2026). Cross-day reuse and a live 21-day test depart from the usual design but have priors, so standard. The live test scores a different model and cannot validate the 92.24% holdout.
- [Affect Decoding in Phonated and Silent Speech Production from Surface EMG](../affect-decoding-in-phonated-and-silent-speech-production-from-surface-emg/) (2026). Affect decoded from silent-articulation EMG, a design absent from 99 studies (output, ahead); it works within subject, nears chance across speakers, and is not separated from facial expression.
- [BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding](../brainstack-neuro-moe-with-functionally-guided-expert-routing-for-eeg-based-language-decoding/) (2026). Best result on its own new 24-word silent-speech EEG set (42%, 10 subjects), but its ablation shows the brain-region experts help only with distillation; the dataset is unreleased.
- [Comparison of sEMG Encoding Accuracy Across Speech Modes Using Articulatory and Phoneme Features](../comparison-of-semg-encoding-accuracy-across-speech-modes-using-articulatory-and-phoneme-features/) (2026). Applies an ECoG articulatory-versus-phoneme encoding comparison (Chartier 2018) to sEMG in three speech modes; the gain is small, mode contrasts are confounded, and no decoder is tested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

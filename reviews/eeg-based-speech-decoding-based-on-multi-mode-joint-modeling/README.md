# EEG-based Speech Decoding Based on Multi-mode Joint Modeling

Peiran Li, Fei Chen, Xixin Wu. Interspeech 2025, pp. 5598-5602, 2025. [doi:10.21437/Interspeech.2025-769](https://doi.org/10.21437/Interspeech.2025-769)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listen, imagine, mouth, speak each vowel | Cued production |  | ● Standard (Three modes per trial.) |
| M02 Teacher signal | Cued vowel labels | Prompt labels |  | ● Standard (No extra supervision.) |
| M03 Train / calibrate | Joint three-mode training, mode masking | Imagined-only, of 40 | 23 of 8,995 | ● Standard (Overt data in training has 8 priors.) |
| M04 Use-time act | Offline four-vowel classification | Closed-set units |  | ● Standard (Unchanged.) |
| M05 Sensing | 62-channel scalp EEG; ranked channel subsets | Scalp EEG |  | ● Standard (Selection data not stated.) |
| M06 Decoding | EEGNet + attention + multi-scale convolution | EEGNet-family CNN |  | ● Standard (No ablation against EEGNet.) |
| M07 Runtime aids | Closed four-class set | Closed set |  | ● Standard (Unchanged.) |
| M08 Output | Vowel class per mode | Class label |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline | None |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cued vowel as label | Cue as label |  | ● Standard (Unchanged.) |
| M12 Evaluation | Pooled 10-fold CV, mean ± SD; fold unit and test not stated | Cross-validation, mean ± SD |  | ● Standard (Weaknesses listed in the claims section.) |
| M13 Hardware & limits | Offline, 10 healthy adults | Offline, healthy |  | ● Standard (Unchanged.) |

</details>

## Verdict

There is no shared measure for this result: on the authors' own unpublished four-vowel recordings, joint training lifts imagined-speech accuracy to 32.69% (34.95% with the best masking setting) against 29.18% for their WMCnet baseline [[1]](#ref-1), [[2]](#ref-2), and no later study reports on these recordings (Table 1, Table 2). The changed training component, adding mouthed and spoken EEG to imagined-speech training, is standard: 8 of 40 earlier studies with an overt condition already do so, including the WMCnet authors' 2020 multi-phase model [[3]](#ref-3) (Appendix). The attention-enhanced EEGNet decoder is standard, and on intended speech it trails the group's own TA-EEGNet [[4]](#ref-4). The fold unit is not stated (Sec. 3.2): split epoch by epoch, a trial's spoken epoch can train while its imagined epoch tests; joined into one input (Sec. 2.1), the test input carries spoken EEG; either way imagined-only decoding is not shown. Frequent classes lift accuracy: the most frequent vowel is 28.8% to 30.0% of the samples, by the paper's two totals, and the imagined model's per-class recall averages 32.09% against its 34.95% accuracy, with /ü/ at 16.59% (Sec. 3.1, Table 3)<!--calc-->. The paper's own tables do not support its claims of significance or of mode-selective masking benefits.

## Against the field, component by component

### M03 Training: joint training across speech modes, with mode masking

**Usual approach:** Of 40 earlier imagined-speech decoders with an overt or mouthed condition, 23 train on imagined trials only, 8 apply an overt-trained model and 8 add overt data to imagined training (Appendix); the paper takes the third route.

**State of the art:** The largest absolute earlier gain from overt data on a closed imagined set is DAL's 7.42 points, to 48.41% on four words (2021) [[5]](#ref-5); WMCnet reports an 18.2% gain on 25 continuous-speech units, absolute or relative unstated [[2]](#ref-2); neither uses these recordings, where joint training adds 4.62 points (Table 1)<!--calc-->.

Sharon and Murthy already trained across imagined, spoken and articulated EEG phases "to strengthen single phase unit discrimination", gaining about 3 points absolute [[3]](#ref-3); new here is one network with three outputs (Sec. 1). [concurrent] Adding overt EEG raised 4 of 10 binary word pairs by 3% to 5.17% in intra-subject tests [[6]](#ref-6). Speaker-independently, articulated EEG did not help imagined vowels [[7]](#ref-7); within subjects, EEGNet did not gain from overt EEG (34.13% to 33.65%) while DAL did [[5]](#ref-5). The 3.51-point lead over WMCnet is on one unpublished dataset, against the authors' own WMCnet run with unstated settings, and the design has eight earlier precedents, so it does not earn ahead<!--calc-->. Single-mode and joint training also differ in budget, 300 against 500 epochs (Sec. 3.2). Masking the spoken mode adds 2.26 imagined points, less than that row's fold standard deviation of 2.34, and costs spoken accuracy 5.33 points (Table 2)<!--calc-->. Verdict: standard.

### M06 Decoder: attention-enhanced multi-scale EEGNet

**Usual approach:** Compact EEG CNNs of the EEGNet family [[8]](#ref-8) are the common decoder for small closed-set speech EEG data; the paper adds the group's TA-EEGNet attention blocks [[4]](#ref-4), three multi-scale temporal convolutions and one output per mode (Sec. 2.2).

**State of the art:** The same group's TA-EEGNet reported 49.47% on intended speech of four Mandarin vowels from 10 participants (2024) [[4]](#ref-4), most likely these recordings; every intended figure here is lower, the best being 49.16% with the spoken mode masked (Table 2).

So the decoder shows no gain over its predecessor where a comparison exists, and neither EEGNet nor TA-EEGNet is run on the paper's folds (Table 1). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listen, imagine, mouth, speak each vowel | Cued production | – | standard |
| M02 Training-only supervision | Cued vowel labels | Prompt labels | – | standard |
| M03 Training and adaptation | Joint three-mode training, mode masking | Imagined-only, of 40 (23) | – | standard |
| M04 Use-time action | Offline four-vowel classification | Closed-set units | – | standard |
| M05 Sensors | 62-channel scalp EEG; ranked channel subsets | Scalp EEG | – | standard |
| M06 Processing and decoding | EEGNet + attention + multi-scale convolution | EEGNet-family CNN | – | standard |
| M07 Lexicon and LM | Closed four-class set | Closed set | – | standard |
| M08 Output | Vowel class per mode | Class label | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Cued vowel as label | Cue as label | – | standard |
| M12 Evaluation | Pooled 10-fold CV, mean ± SD; fold unit and test not stated | Cross-validation, mean ± SD | – | standard |
| M13 Device and cost | Offline, 10 healthy adults | Offline, healthy | – | standard |

## Where the claims outrun the evidence

- The claim that multi-mode models "generally achieve significantly better performance on all three modes" (Sec. 3.3) has no reported test, and intended accuracy moves only from 47.14% to 47.35% when imagined data are added, inside fold standard deviations of 1.76 and 1.43 (Table 1)<!--calc-->.
- The abstract's 34.95% is the best of five masking rows scored on the test folds, with no selection rule stated (Table 2); the unmasked 32.69% is the figure the evidence supports.
- The reading that "applying masking mechanism to one mode hurts that mode but benefits the other modes" (Sec. 3.3) fails in two of three rows: masking intended speech lowers spoken accuracy from 61.41% to 59.52%, and masking imagined speech lowers intended accuracy from 47.93% to 44.11% (Table 2).
- Per-vowel counts sum to 8,674 against 9,034 samples by mode (Sec. 3.1), and the text gives 34.92% for the result that Table 2 gives as 34.95% (Sec. 3.3)<!--calc-->.
- Channel importance for Fig. 4 (Sec. 3.3) comes from unnamed data, possibly the test folds.

## What the field needs next

- M12: folds that keep a trial's or a participant's epochs together, with per-participant accuracy against the majority-class rate.
- M03: a budget-matched single-mode baseline.
- M06: an ablation of the attention and multi-scale blocks against EEGNet and TA-EEGNet on the same folds.
- M05: channel importance from training folds only, with subsets scored on untouched folds.

## Questions for the authors

1. Were folds assigned by trial, by sample or by participant?
2. At test time, what fills the mouthed and spoken inputs when decoding imagined speech?
3. Was the abstract's masking setting chosen on validation data or on test folds?
4. What are the per-mode class distribution and each participant's accuracy?
5. Are the recordings those of the TA-EEGNet result, and why is it not a baseline?
6. On which data was channel importance computed for Fig. 4?

## Appendix: literature search

M03 overt-to-imagined-neural-transfer. Inclusion rule: decoders (classification or reconstruction) of imagined, covert or inner speech from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical) in studies that also record an overt or mouthed condition; design compared: how overt or mouthed data enter the imagined decoder (none; an overt-trained model applied to imagined trials; overt data used in imagined training, including joint training). Reviews, perception studies, speech-mode classification, speaker identification and studies without an overt condition are excluded; versions counted once; prior = first public before 2025-02-17, [concurrent] 2025-02-17 to 2026-02-17.

- Counts: 1,526 slot-filled studies for the training slot; 328 unique studies with keyword matches for the topic (main text). The topic table's 2024-12 population of 37 unique studies was extended by a screen of 8 candidates dated 2024-11 to 2025-08 (3 included; 5 excluded: the target, one [concurrent] work, one speech-mode classifier, one state detector, one biometric study).
- Prior population: 40 unique studies (37 with records plus three works counted by citation, among them [[2]](#ref-2)); 6 further records date unresolved.
- Designs (pattern match tier, unique studies): imagined trials only 23; overt-trained model applied to imagined trials 8 (one by citation); overt data in imagined training 8 (two by citation), all scalp EEG; other cross-condition decoding 1.
- Same-group priors: three earlier studies by the target's group decode intended or spoken Mandarin vowels only, among them [[4]](#ref-4); excluded (no imagined-speech decoder).
- Usual design: imagined trials only, 23 of 40 (pattern match).
- Read at the matching passage: [[3]](#ref-3) (Sec. 1, Sec. 5.1), [[5]](#ref-5) (Abstract, Table 1), [[7]](#ref-7) (Abstract), [[6]](#ref-6) [concurrent] (Abstract); [[2]](#ref-2) and [[4]](#ref-4) at the abstract.
- Known-item recall: 1.0 (2 of 2 works the target cites on cross-mode or imagined vowel decoding that have records).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Li, P., Chen, F., Wu, X. “EEG-based Speech Decoding Based on Multi-mode Joint Modeling.” *Interspeech 2025*, 2025, 5598-5602. doi:[10.21437/Interspeech.2025-769](https://doi.org/10.21437/Interspeech.2025-769). Target. Interspeech 2025, 17-21 August 2025, Rotterdam. [wiki: isca-li25j-multimode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li25j-multimode/article.md)
2. <a id="ref-2"></a>Sharon, R. A., Sur, M., Murthy, H. A. “Harnessing the Multi-Phasal Nature of Speech-EEG for Enhancing Imagined Speech Recognition.” *IEEE Open Journal of Signal Processing*, 2025, 6, 78-88. doi:[10.1109/OJSP.2025.3528368](https://doi.org/10.1109/OJSP.2025.3528368). Prior; the target's WMCnet baseline.
3. <a id="ref-3"></a>Sharon, R. A., Murthy, H. A. “Correlation based Multi-phasal models for improved imagined speech EEG recognition.” *Workshop on Speech, Music and Mind (SMM 2020)*, 2020, 21-25. doi:[10.21437/SMM.2020-5](https://doi.org/10.21437/SMM.2020-5). arXiv:[2011.02195](https://arxiv.org/abs/2011.02195). Prior. [wiki: arxiv-2011.02195](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.02195/article.md)
4. <a id="ref-4"></a>Wang, X., Lai, Y., Chen, F. “Intended Speech Classification with EEG Signals Based on a Temporal Attention Mechanism: A Study of Mandarin Vowels.” *2024 46th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2024. doi:[10.1109/EMBC53108.2024.10782383](https://doi.org/10.1109/EMBC53108.2024.10782383). Prior; same group.
5. <a id="ref-5"></a>Lee, D., Kim, S., Lee, S. “DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder.” *arXiv*, 2021. arXiv:[2107.07064](https://arxiv.org/abs/2107.07064). Prior. [wiki: arxiv-2107-07064-dal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107-07064-dal/article.md) [wiki: arxiv-2107.07064](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.07064/article.md)
6. <a id="ref-6"></a>Alonso-Vázquez, D., Mendoza-Montoya, O., Caraza, R., Martinez, H. R., Antelis, J. M. “From pronounced to imagined: improving speech decoding with multi-condition EEG data.” *Frontiers in Neuroinformatics*, 2025, 19, 1583428. doi:[10.3389/fninf.2025.1583428](https://doi.org/10.3389/fninf.2025.1583428). Concurrent. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/from-pronounced-to-imagined-improving-speech-decoding-with-multi-condition-eeg-data) [wiki: doi-10.3389-fninf.2025.1583428](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fninf.2025.1583428/article.md) [wiki: pmc-12245923-imaginedeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12245923-imaginedeeg/article.md) [wiki: pmc-12245923-multicond](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12245923-multicond/article.md) [wiki: pmc-12245923-pron2img-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12245923-pron2img-eeg/article.md)
7. <a id="ref-7"></a>Bras, C., Patel, T., Scharenborg, O. “Using articulated speech EEG signals for imagined speech decoding.” *Interspeech 2024*, 2024, 407-411. doi:[10.21437/Interspeech.2024-1289](https://doi.org/10.21437/Interspeech.2024-1289). Prior. [wiki: isca-bras24-articeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bras24-articeeg/article.md)
8. <a id="ref-8"></a>Lawhern, V. J., Solon, A. J., Waytowich, N. R., Gordon, S. M., Hung, C. P., Lance, B. J. “EEGNet: a compact convolutional neural network for EEG-based brain-computer interfaces.” *Journal of Neural Engineering*, 2018, 15(5), 056013. doi:[10.1088/1741-2552/aace8c](https://doi.org/10.1088/1741-2552/aace8c). Prior; backbone.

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
- [`components/M03/overt-to-imagined-neural-transfer.csv`](../../components/M03/overt-to-imagined-neural-transfer.csv): M03 topic "overt-to-imagined-neural-transfer", every candidate paper with its decision (1526 slot-filled, 328 pattern match, usual design in 13, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# EEG-based Speech Decoding Based on Multi-mode Joint Modeling

Peiran Li, Fei Chen, Xixin Wu. Interspeech 2025, pp. 5598-5602, 2025. [doi:10.21437/Interspeech.2025-769](https://doi.org/10.21437/Interspeech.2025-769)

## Verdict

There is no shared measure for this result: on the authors' own unpublished four-vowel recordings, joint training lifts imagined-speech accuracy to 32.69% (34.95% with the best masking setting) against 29.18% for the one earlier method they rerun [[1]](#ref-1), [[2]](#ref-2), and no later study reports on these recordings (Table 1, Table 2). The changed training component, adding mouthed and spoken EEG to imagined-speech training, is standard: 7 of 39 earlier studies with an overt condition already do so, including the WMCnet authors' 2020 multi-phase model [[3]](#ref-3) (Appendix). The attention-enhanced EEGNet decoder is standard and untested against EEGNet or the group's TA-EEGNet [[4]](#ref-4) (Table 1). The strongest confound is the split: a 90/10 split of the pooled samples of 10 participants, repeated over 10 folds (Sec. 3.2), lets a trial's spoken epoch sit in training while its imagined epoch, recorded seconds apart with the same vowel, sits in test, which favours joint training. The most frequent vowel is 30.0% of the samples, above the single-mode 28.07% and WMCnet's 29.18%<!--calc-->. Its own tables do not support its claims of significance or of mode-selective masking benefits.

## Against the field, component by component

### M03 Training: joint training across speech modes, with mode masking

**Usual approach:** Of 39 earlier imagined-speech decoders with an overt or mouthed condition, 23 train on imagined trials only, 8 apply an overt-trained model and 7 add overt data to imagined training (Appendix); the paper takes the third route.

**State of the art:** The largest earlier gain from overt data on a closed imagined set is 7.42 points, to 48.41% on four words from eight subjects (2021) [[5]](#ref-5), on other recordings; the paper's own gain from joint training is 4.62 points, from 28.07% to 32.69% (Table 1)<!--calc-->.

Sharon and Murthy already trained across imagined, spoken and articulated EEG phases "to strengthen single phase unit discrimination", gaining about 3 points absolute [[3]](#ref-3); what is new is one network with three outputs instead of shared features feeding a single-mode classifier (Sec. 1). The same network alone stays below WMCnet (Table 1), so the matched lead is the training scheme's, but three things limit it: single-mode models train for 300 epochs and multi-mode models for 500 (Sec. 3.2); under stricter splits, articulated EEG did not help speaker-independent imagined vowel classification [[6]](#ref-6) and EEGNet got worse with overt EEG [[5]](#ref-5); and the split confound above applies to every joint result. Masking the spoken mode adds 2.26 imagined points, less than that row's fold standard deviation of 2.34, and costs spoken accuracy 5.33 points (Table 2)<!--calc-->. Verdict: standard.

### M06 Decoder: attention-enhanced multi-scale EEGNet

**Usual approach:** The paper extends EEGNet [[7]](#ref-7) with attention blocks from the group's TA-EEGNet (Sec. 2.2) [[4]](#ref-4), multi-scale convolutions and one output per mode.

**State of the art:** On four-vowel intended speech from 10 participants, TA-EEGNet reported 49.47% (2024) [[4]](#ref-4), above this paper's intended results of 47.14% single-mode and 47.93% joint (Table 1); shared recordings or splits are not stated.

Neither is run on the paper's folds (Table 1), so the network's share of any gain is unmeasured. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listen, imagine, mouth, speak each vowel | Cued production | – | standard |
| M02 Training-only supervision | Cued vowel labels | Prompt labels | – | standard |
| M03 Training and adaptation | Joint three-mode training, mode masking | Imagined-only, of 39 (23) | – | standard |
| M04 Use-time action | Offline four-vowel classification | Closed-set units | – | standard |
| M05 Sensors | 62-channel scalp EEG; ranked channel subsets | Scalp EEG | – | standard |
| M06 Processing and decoding | EEGNet + attention + multi-scale convolution | EEGNet-family CNN | – | standard |
| M07 Lexicon and LM | Closed four-class set | Closed set | – | standard |
| M08 Output | Vowel class per mode | Class label | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Cued vowel as label | Cue as label | – | standard |
| M12 Evaluation | Pooled 10-fold CV; fold unit and test not stated | Within-participant CV | – | not reported |
| M13 Device and cost | Offline, 10 healthy adults | Offline, healthy | – | standard |

## Where the claims outrun the evidence

- The claim that multi-mode models "generally achieve significantly better performance on all three modes" (Sec. 3.3) has no reported test, and intended accuracy moves only from 47.14% to 47.35% when imagined data are added, inside fold standard deviations of 1.76 and 1.43 (Table 1)<!--calc-->.
- The abstract's 34.95% is the best of five masking rows scored on the test folds, with no selection rule stated (Table 2); the unmasked 32.69% is the figure the evidence supports.
- The reading that "applying masking mechanism to one mode hurts that mode but benefits the other modes" (Sec. 3.3) fails in two of three rows: masking intended speech lowers spoken accuracy from 61.41% to 59.52%, and masking imagined speech lowers intended accuracy from 47.93% to 44.11% (Table 2).
- Per-vowel counts sum to 8,674 against 9,034 samples by mode (Sec. 3.1)<!--calc-->.
- The modes are concatenated per time step and vowels "may be different for different modes" (Sec. 2.1), so decoding from imagined EEG alone is not shown.
- The authors note articulatory noise in spoken-mode EEG (Sec. 2.1); spoken EEG gives the larger imagined gain, 32.36% against 29.53% with mouthed EEG (Table 1), untested against that noise.
- Channel importance for Fig. 4 (Sec. 3.3) comes from unnamed data; if test folds, subsets are chosen on the data that score them.

## What the field needs next

- M12: folds that keep a trial's or a participant's epochs together, with per-participant accuracy against the majority-class rate.
- M03: a budget-matched single-mode baseline and a plain extra-data control.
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

M03 overt-to-imagined-neural-transfer. Inclusion rule: decoders (classification or reconstruction) of imagined, covert or inner speech from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical) in studies that also record an overt or mouthed condition; design compared: how overt or mouthed data enter the imagined decoder (none; an overt-trained model applied to imagined trials; overt data used in imagined training, including joint training). Reviews, perception studies, speech-mode classification, speaker identification and studies without an overt condition are excluded; versions counted once; prior = first public before 2025-02, [concurrent] 2025-02 to 2026-02.

- Counts: 1,526 slot-filled studies for the training slot; 328 unique studies with keyword matches for the topic (main text). The topic table's 2024-12 population of 37 unique studies was extended by a screen of 8 candidates dated 2024-11 to 2025-08 (2 included; 6 excluded: the target, two [concurrent] works, one speech-mode classifier, one state detector, one biometric study).
- Prior population: 39 unique studies (36 with records plus three works counted by citation, among them [[2]](#ref-2)); 6 further records date unresolved.
- Designs (pattern match tier, unique studies): imagined trials only 23; overt-trained model applied to imagined trials 8 (one by citation); overt data in imagined training 7 (two by citation), all scalp EEG; other cross-condition decoding 1.
- Same-group priors: three earlier studies by the target's group decode intended or spoken Mandarin vowels only, among them [[4]](#ref-4); excluded (no imagined-speech decoder).
- Usual design: imagined trials only, 23 of 39 (pattern match).
- Read at the matching passage: [[3]](#ref-3) (Sec. 1, Sec. 5.1), [[5]](#ref-5) (Abstract, Table 1), [[6]](#ref-6) (Abstract); [[2]](#ref-2) and [[4]](#ref-4) at the abstract.
- Known-item recall: 1.0 (2 of 2 works the target cites on cross-mode or imagined vowel decoding that have records).

## References

Numbered by first citation. BibTeX in the same order and keys: [eeg-based-speech-decoding-based-on-multi-mode-joint-modeling.bib](eeg-based-speech-decoding-based-on-multi-mode-joint-modeling.bib).

1. <a id="ref-1"></a>Li, P., Chen, F., Wu, X. “EEG-based Speech Decoding Based on Multi-mode Joint Modeling.” *Interspeech 2025*, 2025, 5598-5602. doi:[10.21437/Interspeech.2025-769](https://doi.org/10.21437/Interspeech.2025-769). Target. Interspeech 2025, 17-21 August 2025, Rotterdam. [wiki: isca-li25j-multimode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li25j-multimode/article.md)
2. <a id="ref-2"></a>Sharon, R. A., Sur, M., Murthy, H. A. “Harnessing the Multi-Phasal Nature of Speech-EEG for Enhancing Imagined Speech Recognition.” *IEEE Open Journal of Signal Processing*, 2025, 6, 78-88. doi:[10.1109/OJSP.2025.3528368](https://doi.org/10.1109/OJSP.2025.3528368). Prior; the target's WMCnet baseline.
3. <a id="ref-3"></a>Sharon, R. A., Murthy, H. A. “Correlation based Multi-phasal models for improved imagined speech EEG recognition.” *Workshop on Speech, Music and Mind (SMM 2020)*, 2020, 21-25. doi:[10.21437/SMM.2020-5](https://doi.org/10.21437/SMM.2020-5). arXiv:[2011.02195](https://arxiv.org/abs/2011.02195). Prior. [wiki: arxiv-2011.02195](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.02195/article.md)
4. <a id="ref-4"></a>Wang, X., Lai, Y., Chen, F. “Intended Speech Classification with EEG Signals Based on a Temporal Attention Mechanism: A Study of Mandarin Vowels.” *2024 46th Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC)*, 2024. doi:[10.1109/EMBC53108.2024.10782383](https://doi.org/10.1109/EMBC53108.2024.10782383). Prior; same group.
5. <a id="ref-5"></a>Lee, D., Kim, S., Lee, S. “DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder.” *arXiv*, 2021. arXiv:[2107.07064](https://arxiv.org/abs/2107.07064). Prior. [wiki: arxiv-2107-07064-dal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107-07064-dal/article.md) [wiki: arxiv-2107.07064](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.07064/article.md)
6. <a id="ref-6"></a>Bras, C., Patel, T., Scharenborg, O. “Using articulated speech EEG signals for imagined speech decoding.” *Interspeech 2024*, 2024, 407-411. doi:[10.21437/Interspeech.2024-1289](https://doi.org/10.21437/Interspeech.2024-1289). Prior. [wiki: isca-bras24-articeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bras24-articeeg/article.md)
7. <a id="ref-7"></a>Lawhern, V. J., Solon, A. J., Waytowich, N. R., Gordon, S. M., Hung, C. P., Lance, B. J. “EEGNet: a compact convolutional neural network for EEG-based brain-computer interfaces.” *Journal of Neural Engineering*, 2018, 15(5), 056013. doi:[10.1088/1741-2552/aace8c](https://doi.org/10.1088/1741-2552/aace8c). Prior; backbone.

# A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors

Kang, Moon, Lee, Satterlee, Zuo. Sensors 25(8):2624, 2025. [doi:10.3390/s25082624](https://doi.org/10.3390/s25082624)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent articulation of 8 English letters, 100 trials each | Prompted letters, words or phrases |  | ● Standard (Closed set of the eight most frequent letters; authors concede it limits generalizability.) |
| M02 Teacher signal | Letter class labels | Class labels |  | ● Standard (No audio or articulatory targets.) |
| M03 Train / calibrate | Random 60/20/20 split of trials; wearer count not stated | Per-user training with held-out trials |  | ✕ Not reported (Number of wearers and sessions not given.) |
| M04 Use-time act | Silent articulation | Silent articulation |  | ● Standard (Static posture only.) |
| M05 Sensing | Gel EMG electrodes and a PZT plate under the chin | Mechanical channel fused into recognition (1 of 2 earlier EMG-plus-mechanical speech recognizers, silent or voiced) | 1 of 2 | ● Standard (Raw PZT alone beats raw EMG alone with the same networks; fusion precedent from 2022 [@tian2022dualchannel].) |
| M06 Decoding | Two parallel convolutional branches fused, Siamese few-shot head | Group's earlier few-shot Siamese network [@moon2024eegemg] |  | ● Standard (Adds a second input branch to the 2024 network; no ablation of the fusion layers.) |
| M07 Runtime aids | None; closed set of 8 classes | Closed class set |  | ● Standard (No lexicon or language model needed for isolated letters.) |
| M08 Output | Letter class | Class label or text |  | ● Standard (Isolated letters, no spelling sequence.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline classification.) |
| M10 Correction | None | None |  | – Not applicable (Offline classification.) |
| M11 Eval reference | Prompted letter labels | Prompt labels |  | ● Standard (Labels from the recording protocol.) |
| M12 Evaluation | One accuracy per model on 160 test trials | Cross-validation over all samples in the group's earlier study [@moon2024eegemg] |  | ✕ Not reported (Fusion-over-PZT and model gaps are one to three test trials; one split, no repeats; Table 6 implies a different test set.) |
| M13 Hardware & limits | Chin patch, BLE, classification in MATLAB on a PC | Lab device with off-board inference |  | ● Standard (No latency or on-line test despite the real-time claim.) |

</details>

## Verdict

At publication the headline, 95.63% accuracy on eight silently articulated English letters [[1]](#ref-1), had no matched precedent: the nearest earlier silent recognizer with EMG and a mechanical sensor reaches 98.6% on 70 subvocally articulated words from six subjects, using its IMU only to detect speech activity [[2]](#ref-2), and the group's own earlier few-shot system reached 95% on three mouthed phonemes from EEG [[3]](#ref-3); today nothing has been measured on this letter set; the one later EMG-plus-strain system reports word error on another task [[4]](#ref-4). The sensor component (M05) is standard: one of the two earlier speech recognizers, silent or voiced, that pair surface EMG with a mechanical channel already fuses both into the classifier (Appendix), and the gel electrodes at one site under the chin are a wearability choice the paper never compares against any other site. The claims that fusion over the PZT plate alone "significantly enhances" accuracy and that the Siamese network beats the CNN rest on one to three test trials<!--calc-->. Feature selection helps EMG features but lowers every PZT result, and the best feature-based model (RF, 91.25%) uses none (Table 6). The wearer count is not given, so whether any of this holds beyond the people who recorded the 800 trials is unsupported<!--calc-->.

## Against the field, component by component

### M05 Sensors: chin EMG plus a piezoelectric plate

**Usual approach:** Surface-EMG silent-speech recognizers record several channels over the face and neck [[5]](#ref-5), the wearability problem the authors cite (Sec. 1). Among earlier speech recognizers that add a mechanical channel to EMG, one fuses it into recognition [[6]](#ref-6) and one, on subvocal words, uses an IMU only to detect speech activity [[2]](#ref-2).

**State of the art:** No result on this task exists since 2025; the later EMG-plus-strain system reports 8.5% validation WER on 1,396 words, five subjects pooled [[4]](#ref-4), another task and metric.

The paper departs from the usual multi-site EMG layout by placing gel EMG electrodes and a PZT plate under the chin (Sec. 2.1, Table 1). Fusing a mechanical channel with EMG is not new: the 2022 dual-channel graphene EMG and mechanical sensor already fuses both channels for a 71-word vocabulary [[6]](#ref-6), and the target does not cite it. That system does not establish mouthed speech, so the target moves the fusion to silent letters at one chin site. Verdict: standard, counting silent and voiced recognizers (Appendix).

The more interesting finding is the authors' own: with the same networks, raw PZT alone (93.13% CNN, 94.38% Siamese) beats raw EMG alone (88.75%, 88.13%) by about four to six points (Table 7)<!--calc-->. The title and introduction lead with EMG, yet the authors' own Table 7 and Sec. 5 show the PZT plate carries more of the result. No control separates articulation from contact pressure, and all trials were recorded "under static conditions, excluding any physical movement" (Sec. 2.2).

### M12 Evaluation: the comparative conclusions sit inside one to three test trials

**Usual approach:** The group's earlier study scored all 60 samples by cross-validation with ten iterations [[3]](#ref-3); this paper drops to one random 60/20/20 split with no repeats.

**State of the art:** No benchmark for this letter set has appeared since 2025; the comparison is internal.

With 800 trials and a 20% test split (Sec. 4), the test set holds 160 trials, so 95.63% is 153 correct, fusion over PZT alone is two trials with the Siamese network and three with the CNN (149 to 152), and the Siamese network over the CNN on fused input is one trial<!--calc-->. At 95% on 160 trials one binomial standard error is about 1.7 points, the size of these gaps (0.6 to 1.9 points)<!--calc-->. No repeated runs, seeds or intervals are reported, so "significantly enhances model performance" (Sec. 4) is not shown. The claim that the Siamese network was "slightly superior ... across all input configurations" (Sec. 4) is false for raw EMG, where the CNN is higher, 88.75% against 88.13% (Table 7). All 18 feature-based accuracies in Table 6 are multiples of 1/240 and 15 of them cannot be multiples of 1/160, which points to a different test set from the stated split<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent articulation of 8 English letters, 100 trials each | Prompted letters, words or phrases | – | standard |
| M02 Training-only supervision | Letter class labels | Class labels | – | standard |
| M03 Training and adaptation | Random 60/20/20 split of trials; wearer count not stated | Per-user training with held-out trials | – | not reported |
| M04 Use-time action | Silent articulation | Silent articulation | – | standard |
| M05 Sensors | Gel EMG electrodes and a PZT plate under the chin | Mechanical channel fused into recognition (1 of 2 earlier EMG-plus-mechanical speech recognizers, silent or voiced) (1) | – | standard |
| M06 Processing and decoding | Two parallel convolutional branches fused, Siamese few-shot head | Group's earlier few-shot Siamese network [[3]](#ref-3) | – | standard |
| M07 Lexicon and LM | None; closed set of 8 classes | Closed class set | – | standard |
| M08 Output | Letter class | Class label or text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted letter labels | Prompt labels | – | standard |
| M12 Evaluation | One accuracy per model on 160 test trials | Cross-validation over all samples in the group's earlier study [[3]](#ref-3) | – | not reported |
| M13 Device and cost | Chin patch, BLE, classification in MATLAB on a PC | Lab device with off-board inference | – | standard |

## Where the claims outrun the evidence

- **Feature selection.** The paper says selection "positively impacted model performance" (Sec. 5). Table 6 is mixed: selection raises all three EMG models and SVM and DT on combined features (DT 68.33 to 83.33), but lowers every PZT model (77.08 to 74.58, 79.58 to 76.25, 69.58 to 62.08) and RF on combined features (91.25 to 88.33).
- **Real time.** The abstract claims "real-time performance", yet classification runs in MATLAB on a PC (Sec. 2.1) and no latency or on-line test is reported.

## What the field needs next

- M05: the PZT plate tested under jaw clenching, head motion, chewing and swallowing, to show what it senses.
- M12: several wearers, held-out sessions and repeated training runs, with the fusion and model differences reported against run spread.
- M01: the full alphabet with an on-line spelling test, to justify "text input".

## Questions for the authors

- How many people recorded the 800 trials<!--calc-->, and were test trials drawn from the same sessions as training trials?
- Which test set produced the Table 6 accuracies, given that 15 of 18 cannot be multiples of 1/160<!--calc-->?

## Appendix: literature search

- **M05, emg-with-mechanical-sensor-fusion-for-silent-speech.** Inclusion rule: speech recognizers, silent or voiced, recording surface EMG together with a strain, pressure, piezoelectric, accelerometer or IMU channel, classified by whether the mechanical channel enters the recognizer; single-modality wearables, EEG or EEG-plus-EMG decoders without a mechanical channel, reviews and datasets excluded; works the target cites included when they meet the rule. Counts: slot-filled 7,329 unique studies scanned; keyword matches 22 unique studies; filtered population 2 prior (1 fusing the mechanical channel into recognition, taken from its abstract and a later comparison table; 1 subvocal with the IMU for activity detection only, confirmed), 1 [later]. Excluded from the count: the four works the target cites on EEG-plus-EMG, piezoelectric airflow and piezoelectric acoustic sensing, which lack one of the two channels. Known-item recall 0.5 (1 of 2 known works besides the target). Read: [[2]](#ref-2), [[3]](#ref-3) (same group, prior); state of the art [[4]](#ref-4) [later], whose Table 3 gives the 2022 dual-channel result [[6]](#ref-6).
- **M12.** Comparator read: [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kang, J. S., Moon, K. S., Lee, S. Q., Satterlee, N., Zuo, X. “A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors.” *Sensors*, 2025, 25(8), 2624. doi:[10.3390/s25082624](https://doi.org/10.3390/s25082624). [wiki: doi-10.3390-s25082624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25082624/article.md) [wiki: pmc-12031478-emg-pzt-siltext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031478-emg-pzt-siltext/article.md)
2. <a id="ref-2"></a>Shafiq, U., Waris, A., Iqbal, J., Gilani, S. O. “A Fusion of EMG and IMU for an Augmentative Speech Detection and Recognition System.” *IEEE Access*, 2024, 12, 14027-14039. doi:[10.1109/ACCESS.2024.3356597](https://doi.org/10.1109/ACCESS.2024.3356597). [wiki: doi-10.1109-access.2024.3356597](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2024.3356597/article.md)
3. <a id="ref-3"></a>Moon, K. S., Kang, J. S., Lee, S. Q., Thompson, J., Satterlee, N. “Wireless Mouth Motion Recognition System Based on EEG-EMG Sensors for Severe Speech Impairments.” *Sensors*, 2024, 24(13), 4125. doi:[10.3390/s24134125](https://doi.org/10.3390/s24134125). [wiki: doi-10.3390-s24134125](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s24134125/article.md) [wiki: pmc-11244127-eeg-emg-mouth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11244127-eeg-emg-mouth/article.md) [wiki: pmc-11244127-mouthmotion](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11244127-mouthmotion/article.md)
4. <a id="ref-4"></a>Lin, S., Lee, J., Tsai, H., Chen, Y., Zhang, M., Kuo, W., et al. “A silent speech interface with machine learning recognition model using microneedle array electrodes and polymer-based strain sensors.” *Sensors and Actuators Reports*, 2026, 11, 100407. doi:[10.1016/j.snr.2025.100407](https://doi.org/10.1016/j.snr.2025.100407). [later] [wiki: doi-10.1016-j.snr.2025.100407](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.snr.2025.100407/article.md)
5. <a id="ref-5"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Development of sEMG sensors and algorithms for silent speech recognition.” *Journal of Neural Engineering*, 2018, 15(4), 046031. doi:[10.1088/1741-2552/aac965](https://doi.org/10.1088/1741-2552/aac965). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition) [wiki: doi-10.1088-1741-2552-aac965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aac965/article.md)
6. <a id="ref-6"></a>Tian, H., Li, X., Wei, Y., Ji, S., Yang, Q., Gou, G., et al. “Bioinspired dual-channel speech recognition using graphene-based electromyographic and mechanical sensors.” *Cell Reports Physical Science*, 2022, 3(10), 101075. doi:[10.1016/j.xcrp.2022.101075](https://doi.org/10.1016/j.xcrp.2022.101075).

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
- [`components/M05/emg-with-mechanical-sensor-fusion-for-silent-speech.csv`](../../components/M05/emg-with-mechanical-sensor-fusion-for-silent-speech.csv): M05 topic "emg-with-mechanical-sensor-fusion-for-silent-speech", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Surface EMG

- [A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband](../a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband/) (2025). A fully dry wearable EMG neckband with ultra-low-power BioGAP-Ultra classifies 8 silently articulated words for one healthy user at 68% accuracy, dropping to 54% on an unseen re-wearing session; acquisition plus BLE uses 22.2 mW.
- [A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations](../a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations/) (2025). Pooled EEG/EMG pretraining lifts 64-word accuracy, but each test subject's training sessions, the patient's included, are in pretraining; the coordinate kernel is neither new nor best.
- [Articulatory Feature Prediction from Surface EMG during Speech Production](../articulatory-feature-prediction-from-surface-emg-during-speech-production/) (2025). Articulatory route works on vocalized EMG but trails the mel baseline on WER; it exists for ECoG since 2019, and the electrode subset is never tested against equal-size alternatives.
- [CAT-Net: A Cross-Attention Tone Network for Cross-Subject EEG-EMG Fusion Tone Decoding](../cat-net-a-cross-attention-tone-network-for-cross-subject-eeg-emg-fusion-tone-decoding/) (2025). Cross-attention EEG-EMG fusion is new among EEG-EMG decoders but rests on a five-fold ablation with no seed count; no EEG-only result, and the subject adversary adds 0.41 points.
- [Confidence-Based Self-Training for EMG-to-Speech: Leveraging Synthetic EMG for Robust Modeling](../confidence-based-self-training-for-emg-to-speech-leveraging-synthetic-emg-for-robust-modeling/) (2025). Synthetic EMG with confidence filtering (training, standard) gives a small real-EMG gain, 23.30% to 21.87% WER on one speaker; large gains appear only on synthetic test EMG.
- [DiffMV-ETS: Diffusion-based Multi-Voice Electromyography-to-Speech Conversion using Speaker-Independent Speech Training Targets](../diffmv-ets-diffusion-based-multi-voice-electromyography-to-speech-conversion-using-speaker-independe/) (2025). First multi-voice silent-EMG synthesis trained on text-to-speech targets: .842 similarity to unseen voices vs .809 for the authors' SU-E2S run; intelligibility unchanged (45.8% CER), one speaker.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Microphone with Infrared Distance Sensors

Yuya Igarashi, Kyosuke Futami, Kazuya Murao. Sensors 24(22), 7368, 2024. [doi:10.3390/s24227368](https://doi.org/10.3390/s24227368)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Per-user prompted silent commands, 10 repetitions | Per-user prompted recordings |  | ● Standard (Ten repetitions per command (Sec. 7.2).) |
| M02 Teacher signal | Command class labels | Command class labels |  | ● Standard (No auxiliary targets.) |
| M03 Train / calibrate | Per-user training; retraining per wearing condition | Per-user training |  | ● Standard (No cross-user model (Sec. 9.2).) |
| M04 Use-time act | Pre-segmented trials, offline | Offline segmented trials |  | ● Standard (No real-time test (Sec. 9.2).) |
| M05 Sensing | 12 infrared distance sensors at cheek, jaw joint and jaw (glasses rim and ear-mounted device) | Surface EMG on the face or neck | 22 of 39 | ● Standard (Design public in the authors' 2022 paper; ear-mounted points carry much of the gain (Tables 2, 4).) |
| M06 Decoding | DTW + kNN per sensor; CNN-LSTM added | Small per-user classifiers |  | ● Standard (LSTM 0.76 vs DTW 0.70 under the same 10-fold protocol (Table 4).) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed-set commands.) |
| M08 Output | Command label | Command label |  | ● Standard (Closed set of 5, 10 or 21 commands.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted command labels | Prompted labels |  | ● Standard (Labels from the displayed command.) |
| M12 Evaluation | Within-participant 10-fold CV; re-attachment and walking tests | Within-session per-user test, no re-attachment or walking test | 30 of 39 | ● Standard (0.63 after re-attachment, 0.48 walking with stationary training; 0.61 walking with walking training (Table 5).) |
| M13 Hardware & limits | Accuracy only | Accuracy only |  | ✕ Not reported (Comfort, latency and power not measured (Sec. 9.2).) |

</details>

## Verdict

On the 21 silent commands it adds, the paper's best mean accuracy, 0.76 for ten speakers [[1]](#ref-1), was below the best earlier result on that list, 84.4% for five speakers with the strain-sensor mask E-MASK [[2]](#ref-2), and no later result on the list exists (Appendix): below the best then and now. The list was taken from Derma's 35 commands, recognized at 94% in 2021 [[3]](#ref-3), and SilentMask reached 79.9% on it plus a no-speech state [[4]](#ref-4). The infrared sensing (M05) is standard: the same design, with F 0.90 on five commands, was public in the authors' 2022 short paper [[5]](#ref-5). The re-attachment and walking tests (M12) are standard; walking with matched training, the paper trails E-MASK on the same commands, 0.61 against 79.1% [[2]](#ref-2). The claim to be the first wearable method that adds silent speech to eyewear (Sec. 1) does not hold for the 2024 article, because glasses-mounted silent command recognition was published in 2023 [[6]](#ref-6) and is not cited. It supports a camera-free layout reaching about 0.9 on five commands within one wearing, not use across wearings without recalibration.

## Against the field, component by component

### M05 Sensors: infrared skin-distance sensing on glasses and an ear-mounted device

**Usual approach:** Among 39 earlier worn word or command classifiers, surface EMG on the face or neck dominates (22 of 39), followed by strain or pressure sensors (7), emitted near-ultrasound (4), inertial sensors (4) and radar (1); infrared skin-distance sensing appears only in the authors' own 2022 paper (Appendix). Optical distance sensing of the articulators for silent word recognition existed earlier inside the mouth, with five laser-optical sensors on a pseudopalate [[7]](#ref-7). The paper moves that principle outside the mouth, onto the glasses rim and an ear-mounted microphone body (Sec. 3.2).

**State of the art:** On the same 21 commands the best result is E-MASK (2022), 84.4% sitting for five speakers [[2]](#ref-2), 8.4 points above the paper's 0.76<!--calc-->. At a larger vocabulary, glasses-mounted acoustic sensing (2023) reports 4.5% word error rate on 31 isolated commands for 12 participants [[6]](#ref-6), a different metric.

The E-MASK comparison is not matched in training data: E-MASK recorded 20 repetitions per command [[2]](#ref-2), the target 10, so with 10-fold cross-validation about 9 per class train each fold (Sec. 7.2)<!--calc-->. The target cites E-MASK only as mask hardware (Sec. 2.1) and does not compare with it in Section 7. The paper's own ablation says where the signal is: on 21 commands one cheek point gives 0.58 and three points 0.76 with the LSTM (Table 4), a relative gain of 31%<!--calc-->, and on five commands the glasses-only cheek point gives F 0.78 against 0.90 with all points (Table 2). The ear-mounted points carry much of the accuracy. Verdict standard: the design was public in 2022 [[5]](#ref-5).

### M12 Evaluation: re-attachment and walking

**Usual approach:** 30 of the 39 earlier classifiers test neither after re-attachment or on a held-out session nor while walking; 5 test walking and 5 after re-attachment or on a held-out session (Appendix). The paper adds both tests (Sec. 8), on five participants.

**State of the art:** E-MASK (2022) reports 79.1% walking for five speakers on the same 21 commands [[2]](#ref-2), and about 77.6% after re-attachment for one participant in an inconsistently worded preliminary test (Secs. 5.1, 7.2); a radar headset [[8]](#ref-8) and headphone acoustic sensing [[9]](#ref-9) remount between sessions. The paper reaches 0.61 and 0.63 for five participants (Table 5).

With condition-matched training, walking costs the paper 20% relative (0.76 to 0.61, Table 5) against 6% for E-MASK<!--calc-->. Without retraining, accuracy falls to 0.63 after re-attachment and 0.48 walking, relative losses of 17% and 37%<!--calc-->; E-MASK reports no such condition. The authors note that walking training data take effort (Sec. 8.3) and call re-collection at re-attachment a minimal burden (Sec. 9.2). Verdict standard: both tests exist in earlier work [[2]](#ref-2), [[8]](#ref-8), and the losses are reported openly.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Per-user prompted silent commands, 10 repetitions | Per-user prompted recordings | – | standard |
| M02 Training-only supervision | Command class labels | Command class labels | – | standard |
| M03 Training and adaptation | Per-user training; retraining per wearing condition | Per-user training | – | standard |
| M04 Use-time action | Pre-segmented trials, offline | Offline segmented trials | – | standard |
| M05 Sensors | 12 infrared distance sensors at cheek, jaw joint and jaw (glasses rim and ear-mounted device) | Surface EMG on the face or neck (22) | 84.4% on the same 21 commands [[2]](#ref-2) | standard |
| M06 Processing and decoding | DTW + kNN per sensor; CNN-LSTM added | Small per-user classifiers | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Command label | Command label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted command labels | Prompted labels | – | standard |
| M12 Evaluation | Within-participant 10-fold CV; re-attachment and walking tests | Within-session per-user test, no re-attachment or walking test (30) | 79.1% walking, same 21 commands, five speakers [[2]](#ref-2) | standard |
| M13 Device and cost | Accuracy only | Accuracy only | – | not reported |

## Where the claims outrun the evidence

- Re-collecting data "at re-attachment" is said to restore accuracy (Sec. 8.3), but the 0.73 comes from 10-fold cross-validation inside the re-attachment recording, the same within-wearing protocol as the stationary 0.76. The authors themselves leave mounting misalignment to future work (Sec. 9.2); the 0.73 shows that recalibrating after every donning works, and the only cross-wearing number is 0.63 (Table 5).
- The first-of-its-kind claim (Sec. 1) was dated correctly for the 2022 short paper; by 2024 glasses-mounted silent command recognition at 31 commands had been published [[6]](#ref-6).
- Evaluation 2 finds three points best but not significantly better than two (Sec. 5) without naming the test, and Table 2 gives ranges (0.70 to 1.00 for three points) that differ from those in the prose (0.78 to 1.00).

## What the field needs next

- M12: a test on a later wearing with no new training data, with the number of re-attachments, on the 21 E-MASK commands [[2]](#ref-2).
- M03: a cross-user or few-shot calibration test, since every result needs per-user data (Sec. 9.2).

## Questions for the authors

- What chance level and fold assignment apply to the 21-command results, and are folds stratified by command?
- Which sensor points and classifier produced the Evaluation 5 scores in Table 5?
- How many re-attachments were recorded per participant in Evaluation 5, and on which days?
- Why is E-MASK, which used the same 21 commands, not compared in Section 7?

## Appendix: literature search

- M05, head-worn-silent-command-sensing-principle. Inclusion rule: word, phrase or command classifiers from worn non-camera sensors on the head, face or neck (glasses, earables, headphones, headsets, masks, skin-attached electrodes and patches), silent or voiced articulation, first public before 2024-05 (prior) or within six months of the target (concurrent); camera and depth-camera lip reading, ultrasound and MRI imaging, intraoral, articulograph and implanted-magnet sensing, EEG, MEG and intracranial decoding, speech-audio microphone input, sensors placed in front of the speaker, continuous recognizers and reviews are excluded; versions count once; the earlier face- and neck-sensor word classifiers of the E-MASK review population are included. Counts: 7,329 studies with this component recorded (slot-filled); 136 keyword matches in the main text across two keyword sets<!--calc-->, 181 candidates decided; 39 prior and 7 [concurrent] unique studies included, 7 of the 39 known only from abstracts or the target's citation. Design counts among the 39 prior: surface EMG 22, strain or pressure 7, active acoustic 4, inertial 4, radar 1, infrared distance 1 (the authors' 2022 paper); [concurrent]: inertial 3, surface EMG 3, strain 1. Usual design: surface EMG, 22 of 39 (pattern match). Command-list check: the list is drawn from Derma's 35 commands; as a 21-command set it occurs only in E-MASK and the target, and SilentMask used it with a no-speech state. Read in full: [[2]](#ref-2) (state of the art and prior), [[7]](#ref-7) (prior). Known-item recall 1.0 (3 of 3).
- M12, head-worn-silent-command-remount-and-walking-test. Inclusion rule: the same 39 prior studies; the design compared is a test after re-attachment or on a held-out session, and a test while walking, each study counted under every test it reports. Counts: 6,960 studies with this component recorded (slot-filled); walking 5, re-attachment or held-out session 5, neither 30 of 39 (pattern match). Read in full: [[2]](#ref-2), [[8]](#ref-8), [[9]](#ref-9) (prior). Known-item recall 1.0 (3 of 3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Igarashi, Y., Futami, K., Murao, K. “Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Microphone with Infrared Distance Sensors.” *Sensors*, 2024, 24(22), 7368. doi:[10.3390/s24227368](https://doi.org/10.3390/s24227368). Target. [wiki: doi-10.3390-s24227368](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s24227368/article.md) [wiki: pmc-11598394-eyewear-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11598394-eyewear-ssi/article.md)
2. <a id="ref-2"></a>Kunimi, Y., Ogata, M., Hiraki, H., Itagaki, M., Kanazawa, S., Mochimaru, M. “E-MASK: A Mask-Shaped Interface for Silent Speech Interaction with Flexible Strain Sensors.” *Augmented Humans International Conference 2022 (AHs 2022)*, 2022, 26–34. doi:[10.1145/3519391.3519399](https://doi.org/10.1145/3519391.3519399). Prior; same 21-command list; best earlier result on it. [wiki: doi-10.1145-3519391.3519399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3519391.3519399/article.md)
3. <a id="ref-3"></a>Rekimoto, J., Nishimura, Y. “Derma: Silent Speech Interaction Using Transcutaneous Motion Sensing.” *Augmented Humans International Conference 2021 (AHs 2021)*, 2021, 91–100. doi:[10.1145/3458709.3458941](https://doi.org/10.1145/3458709.3458941). Prior; cited by the target as the source of its commands.
4. <a id="ref-4"></a>Hiraki, H., Rekimoto, J. “SilentMask: Mask-type Silent Speech Interface with Measurement of Mouth Movement.” *Augmented Humans International Conference 2021 (AHs 2021)*, 2021, 86–90. doi:[10.1145/3458709.3458985](https://doi.org/10.1145/3458709.3458985). Prior; the same 21 commands plus a no-speech state.
5. <a id="ref-5"></a>Igarashi, Y., Futami, K., Murao, K. “Silent Speech Eyewear Interface: Silent Speech Recognition Method using Eyewear with Infrared Distance Sensors.” *Proceedings of the 2022 ACM International Symposium on Wearable Computers (ISWC 2022)*, 2022, 33–38. doi:[10.1145/3544794.3558458](https://doi.org/10.1145/3544794.3558458). Prior; the authors' short paper with the same sensing design.
6. <a id="ref-6"></a>Zhang, R., Li, K., Hao, Y., Wang, Y., Lai, Z., Guimbretière, F., et al. “EchoSpeech: Continuous Silent Speech Recognition on Minimally-obtrusive Eyewear Powered by Acoustic Sensing.” *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems (CHI '23)*, 2023. doi:[10.1145/3544548.3580801](https://doi.org/10.1145/3544548.3580801). Prior; glasses-mounted silent command recognition, not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/echospeech-continuous-silent-speech-recognition-on-minimally-obtrusive-eyewear-powered-by-acoustic)
7. <a id="ref-7"></a>Stone, S., Birkholz, P. “Silent-Speech Command Word Recognition using Electro-Optical Stomatography.” *Interspeech 2016 (Show and Tell)*, 2016. <https://www.isca-archive.org/interspeech_2016/stone16_interspeech.html> Prior; optical distance sensing of articulators inside the mouth. [wiki: isca-stone16-eos](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stone16-eos/article.md)
8. <a id="ref-8"></a>Amini Digehsara, P., Possamai de Menezes, J. V., Wagner, C., Bärhold, M., Schaffer, P., Plettemeier, D., et al. “A User-Friendly Headset for Radar-Based Silent Speech Recognition.” *Interspeech 2022*, 2022. doi:[10.21437/Interspeech.2022-10090](https://doi.org/10.21437/Interspeech.2022-10090). Prior; remounting between sessions. [wiki: isca-aminidigehsara22-radarheadset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22-radarheadset/article.md) [wiki: isca-aminidigehsara22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22_interspeech/article.md)
9. <a id="ref-9"></a>Zhang, R., Chen, H., Agarwal, D., Jin, R., Li, K., Guimbretière, F., et al. “HPSpeech: Silent Speech Interface for Commodity Headphones.” *Proceedings of the 2023 ACM International Symposium on Wearable Computers (ISWC 2023)*, 2023, 60–65. doi:[10.1145/3594738.3611365](https://doi.org/10.1145/3594738.3611365). Prior; remounting between sessions. [wiki: doi-10.1145-3594738.3611365](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3594738.3611365/article.md)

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
- [`components/M05/head-worn-silent-command-sensing-principle.csv`](../../components/M05/head-worn-silent-command-sensing-principle.csv): M05 topic "head-worn-silent-command-sensing-principle", every candidate paper with its decision (7329 slot-filled, 76 pattern match, usual design in 22, 3 read in full)
- [`components/M12/head-worn-silent-command-remount-and-walking-test.csv`](../../components/M12/head-worn-silent-command-remount-and-walking-test.csv): M12 topic "head-worn-silent-command-remount-and-walking-test", every candidate paper with its decision (6960 slot-filled, 76 pattern match, usual design in 30, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

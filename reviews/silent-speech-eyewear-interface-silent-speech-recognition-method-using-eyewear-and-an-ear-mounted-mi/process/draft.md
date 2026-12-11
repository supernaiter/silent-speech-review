# Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Microphone with Infrared Distance Sensors

Yuya Igarashi, Kyosuke Futami, Kazuya Murao. Sensors 24(22), 7368, 2024. [doi:10.3390/s24227368](https://doi.org/10.3390/s24227368)

## Verdict

On the 21 silent commands it adds, the paper's best mean accuracy, 0.76 for ten speakers [[1]](#ref-1), was below the only earlier result on the identical command list, 84.4% for five speakers with the strain-sensor mask E-MASK [[2]](#ref-2), still the only other result on that list (Appendix): below the best then and now. The infrared sensing (M05) is standard: the same design, with F 0.90 on five commands, was public in the authors' 2022 short paper [[3]](#ref-3), and worn recognizers reached 94% or more at 35 to 100 commands before it [[4]](#ref-4), [[5]](#ref-5). The added LSTM (M06) and the re-attachment and walking tests (M12) are standard, and on both tests the paper trails E-MASK on the same commands: 0.63 against 77.6% after re-attachment, 0.61 against 79.1% walking [[2]](#ref-2). The claim to be the first wearable method that adds silent speech to eyewear (Sec. 1) does not hold for the 2024 article, because glasses-mounted silent command recognition was published in 2023 [[6]](#ref-6) and is not cited. It supports a camera-free layout reaching about 0.9 on five commands within one wearing, not use across wearings without recalibration.

## Against the field, component by component

### M05 Sensors: infrared skin-distance sensing on glasses and an ear-mounted device

**Usual approach:** Among 18 earlier worn silent command recognizers, the most common sensor is a strain or pressure sensor on the skin, throat or mask (6 of 18), followed by surface EMG (4), emitted near-ultrasound (4), inertial sensors (2) and radar (1); infrared skin-distance sensing appears only in the authors' own 2022 paper (Appendix). Optical distance sensing of the articulators for silent word recognition existed earlier inside the mouth, with five laser-optical sensors on a pseudopalate [[7]](#ref-7). The paper moves that principle outside the mouth, onto the glasses rim and an ear-mounted microphone body (Sec. 3.2).

**State of the art:** On the same 21 commands the best result is E-MASK (2022), 84.4% sitting for five speakers [[2]](#ref-2), 8.4 points above the paper's 0.76<!--calc-->. At larger vocabularies, glasses-mounted acoustic sensing (2023) reaches 4.5% WER on 31 commands [[6]](#ref-6).

The E-MASK comparison is not matched in training data: E-MASK recorded 20 repetitions per command [[2]](#ref-2), the target 10, so with 10-fold cross-validation about 9 per class train each fold (Sec. 7.2)<!--calc-->. The target cites E-MASK only as mask hardware (Sec. 2.1) and does not compare with it in Section 7. The paper's own ablation says where the signal is: on 21 commands one cheek point gives 0.58 and three points 0.76 with the LSTM (Table 4), a relative gain of 31%<!--calc-->, and on five commands the glasses-only cheek point gives F 0.78 against 0.90 with all points (Table 2). The ear-mounted points carry much of the accuracy, which the "eyewear" framing understates. Verdict standard: the design was public in 2022 [[3]](#ref-3) and joins five other skin-motion principles.

### M12 Evaluation: re-attachment and walking

**Usual approach:** 11 of the 18 earlier recognizers test neither after re-attachment nor while walking; 5 test walking and 3 test after taking the device off and on (Appendix). The paper adds both tests (Sec. 8), on five participants.

**State of the art:** E-MASK (2022) reports 79.1% walking and about 77.6% across a re-attachment on the same 21 commands [[2]](#ref-2); a radar headset [[8]](#ref-8) and headphone acoustic sensing [[9]](#ref-9) remount between sessions. The paper reaches 0.61 walking with walking training data and 0.63 after re-attachment (Table 5).

With stationary training, accuracy falls from 0.76 to 0.63 after re-attachment and to 0.48 while walking (Table 5), relative losses of 17% and 37%<!--calc-->, against a 6% relative loss from sitting to walking for E-MASK<!--calc-->. The authors attribute the loss to a shifted measurement point and state the effort of re-collecting data (Sec. 8.3). Verdict standard: both tests exist in earlier work [[2]](#ref-2), [[8]](#ref-8), and the losses are reported openly.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Per-user prompted silent commands, 10 repetitions | Per-user prompted recordings | – | standard |
| M02 Training-only supervision | Command class labels | Command class labels | – | standard |
| M03 Training and adaptation | Per-user training; retraining per wearing condition | Per-user training | – | standard |
| M04 Use-time action | Pre-segmented trials, offline | Offline segmented trials | – | standard |
| M05 Sensors | 12 infrared distance sensors at cheek, jaw joint and jaw (glasses rim and ear-mounted device) | Strain or pressure sensors on the skin, throat or mask (6) | 84.4% on the same 21 commands [[2]](#ref-2) | standard |
| M06 Processing and decoding | DTW + kNN per sensor; CNN-LSTM added | Small per-user classifiers | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Command label | Command label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted command labels | Prompted labels | – | standard |
| M12 Evaluation | Within-participant 10-fold CV; re-attachment and walking tests | Within-session per-user test, no re-attachment or walking test (11) | 77.6% across a re-attachment, 79.1% walking, same 21 commands [[2]](#ref-2) | standard |
| M13 Device and cost | Accuracy only | Accuracy only | – | not reported |

## Where the claims outrun the evidence

- Re-collecting data "at re-attachment" is said to restore accuracy (Sec. 8.3), but the 0.73 comes from 10-fold cross-validation inside the re-attachment recording, the same within-wearing protocol as the stationary 0.76. It shows that recalibrating after every donning works, not tolerance to re-attachment; the only cross-wearing number is 0.63 (Table 5).
- The first-of-its-kind claim (Sec. 1) was dated correctly for the 2022 short paper; by 2024 glasses-mounted silent command recognition at 31 commands had been published [[6]](#ref-6).
- Evaluation 2 finds three points best but not significantly better than two (Sec. 5) without naming the test, and Table 2 gives ranges (0.70 to 1.00 for three points) that differ from those in the prose (0.78 to 1.00).

## What the field needs next

- M12: a test on a later wearing with no new training data, with the number of re-attachments, on the 21 E-MASK commands [[2]](#ref-2).
- M05: glasses-only against ear-mounted points in the same participants at 21 or more commands.
- M03: a cross-user or few-shot calibration test, since every result needs per-user data (Sec. 9.2).

## Questions for the authors

- What chance level and fold assignment apply to the 21-command results, and are folds stratified by command?
- Which sensor points and classifier produced the Evaluation 5 scores in Table 5?
- How many re-attachments were recorded per participant in Evaluation 5, and on which days?
- Why is E-MASK, which used the same 21 commands, not compared in Section 7?

## Appendix: literature search

- M05, head-worn-silent-command-sensing-principle. Inclusion rule: silent word or command recognizers worn on the head, face or neck (glasses, earables, headphones, headsets, masks, skin-attached patches), non-camera and non-neural, first public before the target (prior) or within six months of it (concurrent); camera and depth-camera lip reading, ultrasound and MRI imaging, intraoral, articulograph and implanted-magnet sensing, EEG, MEG and intracranial decoding, whispered or murmured input, sensors placed in front of the speaker, and reviews are excluded; versions count once. Counts: 7,329 studies with this component recorded (slot-filled); 76 keyword matches in the main text and 60 further matches from a second keyword search, 160 candidates decided, seven of them added (studies the target cites and known head-worn command recognizers); 18 prior and 7 [concurrent] unique studies included, 5 of the 18 counted by their abstracts. Design counts among the 18 prior: strain or pressure 6, surface EMG 4, active acoustic 4, inertial 2, radar 1, infrared distance 1 (the authors' 2022 paper); [concurrent]: inertial 3, surface EMG 3, strain 1. Usual design: strain or pressure sensors, 6 of 18 (pattern match). Command-list check: the 21-command list occurs only in E-MASK and the target. Read in full: [[2]](#ref-2) (state of the art and prior), [[7]](#ref-7) (prior). Known-item recall 3 of 3.
- M12, head-worn-silent-command-remount-and-walking-test. Inclusion rule: the same 18 prior studies; the design compared is a test after re-attachment, a test while walking and a speaker-disjoint test, each study counted under every test it reports. Counts: 6,960 studies with this component recorded (slot-filled); walking 5, re-attachment 3, speaker-disjoint 1, neither walking nor re-attachment 11 of 18 (pattern match). Read in full: [[2]](#ref-2), [[8]](#ref-8), [[9]](#ref-9) (prior).

## References

Numbered by first citation. BibTeX in the same order and keys: [silent-speech-eyewear-interface-silent-speech-recognition-method-using-eyewear-and-an-ear-mounted-mi.bib](silent-speech-eyewear-interface-silent-speech-recognition-method-using-eyewear-and-an-ear-mounted-mi.bib).

1. <a id="ref-1"></a>Igarashi, Y., Futami, K., Murao, K. “Silent Speech Eyewear Interface: Silent Speech Recognition Method Using Eyewear and an Ear-Mounted Microphone with Infrared Distance Sensors.” *Sensors*, 2024, 24(22), 7368. doi:[10.3390/s24227368](https://doi.org/10.3390/s24227368). Target. [wiki: doi-10.3390-s24227368](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s24227368/article.md) [wiki: pmc-11598394-eyewear-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11598394-eyewear-ssi/article.md)
2. <a id="ref-2"></a>Kunimi, Y., Ogata, M., Hiraki, H., Itagaki, M., Kanazawa, S., Mochimaru, M. “E-MASK: A Mask-Shaped Interface for Silent Speech Interaction with Flexible Strain Sensors.” *Augmented Humans International Conference 2022 (AHs 2022)*, 2022, 26–34. doi:[10.1145/3519391.3519399](https://doi.org/10.1145/3519391.3519399). Prior; same 21-command list; best earlier result on it. [wiki: doi-10.1145-3519391.3519399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3519391.3519399/article.md)
3. <a id="ref-3"></a>Igarashi, Y., Futami, K., Murao, K. “Silent Speech Eyewear Interface: Silent Speech Recognition Method using Eyewear with Infrared Distance Sensors.” *Proceedings of the 2022 ACM International Symposium on Wearable Computers (ISWC 2022)*, 2022, 33–38. doi:[10.1145/3544794.3558458](https://doi.org/10.1145/3544794.3558458). Prior; the authors' short paper with the same sensing design.
4. <a id="ref-4"></a>Rekimoto, J., Nishimura, Y. “Derma: Silent Speech Interaction Using Transcutaneous Motion Sensing.” *Augmented Humans International Conference 2021 (AHs 2021)*, 2021, 91–100. doi:[10.1145/3458709.3458941](https://doi.org/10.1145/3458709.3458941). Prior; cited by the target as the source of its commands.
5. <a id="ref-5"></a>Srivastava, T., Khanna, P., Pan, S., Nguyen, P., Jain, S. “MuteIt: Jaw Motion Based Unvoiced Command Recognition Using Earable.” *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies*, 2022, 6(3). doi:[10.1145/3550281](https://doi.org/10.1145/3550281). Prior; earable jaw-motion command recognition, not cited by the target.
6. <a id="ref-6"></a>Zhang, R., Li, K., Hao, Y., Wang, Y., Lai, Z., Guimbretière, F., et al. “EchoSpeech: Continuous Silent Speech Recognition on Minimally-obtrusive Eyewear Powered by Acoustic Sensing.” *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems (CHI '23)*, 2023. doi:[10.1145/3544548.3580801](https://doi.org/10.1145/3544548.3580801). Prior; glasses-mounted silent command recognition, not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/echospeech-continuous-silent-speech-recognition-on-minimally-obtrusive-eyewear-powered-by-acoustic)
7. <a id="ref-7"></a>Stone, S., Birkholz, P. “Silent-Speech Command Word Recognition using Electro-Optical Stomatography.” *Interspeech 2016 (Show and Tell)*, 2016. <https://www.isca-archive.org/interspeech_2016/stone16_interspeech.html> Prior; optical distance sensing of articulators inside the mouth. [wiki: isca-stone16-eos](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stone16-eos/article.md)
8. <a id="ref-8"></a>Amini Digehsara, P., Possamai de Menezes, J. V., Wagner, C., Bärhold, M., Schaffer, P., Plettemeier, D., et al. “A User-Friendly Headset for Radar-Based Silent Speech Recognition.” *Interspeech 2022*, 2022. doi:[10.21437/Interspeech.2022-10090](https://doi.org/10.21437/Interspeech.2022-10090). Prior; remounting between sessions. [wiki: isca-aminidigehsara22-radarheadset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22-radarheadset/article.md) [wiki: isca-aminidigehsara22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22_interspeech/article.md)
9. <a id="ref-9"></a>Zhang, R., Chen, H., Agarwal, D., Jin, R., Li, K., Guimbretière, F., et al. “HPSpeech: Silent Speech Interface for Commodity Headphones.” *Proceedings of the 2023 ACM International Symposium on Wearable Computers (ISWC 2023)*, 2023, 60–65. doi:[10.1145/3594738.3611365](https://doi.org/10.1145/3594738.3611365). Prior; remounting between sessions. [wiki: doi-10.1145-3594738.3611365](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3594738.3611365/article.md)

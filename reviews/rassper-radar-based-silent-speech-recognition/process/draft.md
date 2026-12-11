# RaSSpeR: Radar-based Silent Speech Recognition

David Ferreira, Samuel Silva, Francisco Curado, António Teixeira. Proc. Interspeech 2021, 646–650. [DOI](https://doi.org/10.21437/Interspeech.2021-1413)

## Verdict

The paper's 0.826 mean accuracy on 13 Portuguese words from 3 speakers [[1]](#ref-1) has no earlier result on the same task; the closest prior, contactless IR-UWB radar, reached about 85% on 10 silently spoken words [[2]](#ref-2), and today a learned IR-UWB network reaches 91.1% on 50 words with sessions held out, for one participant [[3]](#ref-3). The change is the sensor (M05), a commodity FMCW board at about 15 cm, and it is standard: contactless radar word recognition existed [[2]](#ref-2), and FMCW millimetre-wave sensing of silent speech was shown in 2020 without a recognition test [[4]](#ref-4), [[5]](#ref-5), uncited. The front end (M06), velocity images into five classical classifiers, is standard and drops range on a qualitative argument (§3.4). The paper does not state whether the words were mouthed or voiced (§3.2), so "silent" is not established. Both comparative conclusions fail (M12): Bagging leads Random Forest by 0.010 against a fold spread of 0.092<!--calc-->, and "comparable or superior" to other modalities rests on numbers with no stated protocol (§5). On the same data, the [concurrent] extension shows one speaker falling from 82.20% to 65.77% three months later and two held-out speakers at 47.30% and 43.40% [[6]](#ref-6).

## Against the field, component by component

### M05 Sensors: radar waveform and placement

**Usual approach:** The one earlier radar word recognizer in the Appendix population used IR-UWB at 10–16 cm [[2]](#ref-2); other RF recognizers put a UWB antenna 1–2 cm from the mouth [[7]](#ref-7) or antennas on the skin [[8]](#ref-8), as summarised in [[2]](#ref-2) and, [later], [[9]](#ref-9). The paper uses a TI AWR1642 FMCW board at about 15 cm, frontal, head unfixed (§3.1).

**State of the art:** [later] (2025) contactless IR-UWB at 5–10 cm reaches 91.1% on 50 words, leave-one-session-out, one participant [[3]](#ref-3).

FMCW chips are cheap and common (§1), but the capability is not new: contactless radar recognised silent words at the same range in 2016 [[2]](#ref-2), and Wen et al. sensed silent speech with a dual FMCW and continuous-wave millimetre-wave radar in 2020 [[4]](#ref-4), [[5]](#ref-5). The claim of "a first exploration of FMCW radar" (§1) holds only for recognition. Range and orientation are fixed, as the authors concede (§3.1, §6). Verdict: standard.

### M06 Processing: velocity image and classifier

**Usual approach:** Engineered radar features into template matching; the earlier recognizer fed distance and correlation amplitude to multi-dimensional DTW [[2]](#ref-2). The paper uses a 2-s velocity image from the board's clustered point cloud, range discarded, with five classical classifiers (§3.4).

**State of the art:** [later] (2025) a temporal convolutional network on minimally processed IR-UWB frames: 91.1% against 74.0% for hand-crafted features on the same 50 words [[3]](#ref-3).

Range is dropped because "small distance differences between recordings of the same word would produce substantially different representations" (§3.4), the head-motion problem reported in 2016 [[2]](#ref-2); no result tests distance. The fixed 2-s window ignores word duration (§3.4.1). Verdict: standard.

### M12 Evaluation: what 0.826 measures

**Usual approach:** Within-speaker testing inside one session, as in the per-speaker jackknife of 2016 [[2]](#ref-2); here, per-speaker 5-fold cross-validation over 60 repetitions per word (§3.3, §3.4.1).

**State of the art:** [later] (2025) leave-one-session-out over 20 sessions, 91.1%, one participant [[3]](#ref-3).

Two named conclusions fail. "The best results, obtained using Bagging" (Abstract): Table 1 gives Bagging 0.826 (SD 0.092) and Random Forest 0.816 (SD 0.072), picked from five classifiers on the same folds with no held-out selection data. The "comparable or superior" claim (§5) sets 0.826 against 75% (sEMG), 71.4%, 72.6% and 83% (Video, Depth, ultrasonic Doppler) without speakers, sessions or splits for those numbers, and the 83% is higher. Without the author-speaker, whose advantage the authors acknowledge (§5), the Bagging mean is 0.781<!--calc-->. Chance, 7.7%<!--calc-->, is not reported. In the [concurrent] extension, training on session 1 and testing three months later, Bagging fell from 91.50% to 81.79% for Speaker 1 and from 82.20% to 65.77% for Speaker 3 [[6]](#ref-6). Verdict: standard, the default of the time.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 60 prompted repetitions per word | Prompted repetitions | – | standard |
| M02 Training-only supervision | Prompt labels, no audio | Prompt labels | – | standard |
| M03 Training and adaptation | Per-speaker models | Speaker-dependent training | – | standard |
| M04 Use-time action | Words at a normal rhythm; silent or voiced not stated | Silent articulation | – | not reported |
| M05 Sensors | FMCW radar board at about 15 cm, frontal, head unfixed | IR-UWB radar at 10–16 cm (1) | 91.1%, 50 words, one participant [[3]](#ref-3) (2025) | standard |
| M06 Processing and decoding | 2-s velocity image, five classical classifiers | Engineered features with template matching (1) | 91.1%, 50 words, one participant [[3]](#ref-3) (2025) | standard |
| M07 Lexicon and LM | None | No lexicon or LM | – | not applicable |
| M08 Output | 13 isolated words | Closed-set word labels | – | standard |
| M09 Confirmation | None | Offline | – | not applicable |
| M10 Correction | None | Offline | – | not applicable |
| M11 Reference construction | Prompted word; failed recordings removed | Prompted labels | – | standard |
| M12 Evaluation | Per-speaker 5-fold CV within one session | Within speaker, one session (1) | 91.1%, 50 words, one participant [[3]](#ref-3) (2025) | standard |
| M13 Device and cost | Evaluation board, offline processing | Offline prototype | – | standard |

## Where the claims outrun the evidence

- "Silent" is asserted, not shown: participants were "only asked to speak at a normal rhythm" (§3.2) and no voicing instruction or audio check is described; the 2016 study stated that words were silently spoken [[2]](#ref-2).
- The best single fold, 0.955 (§4), is reported as a result; a maximum over folds is not an estimate.
- The "Lembretes" and "Ligar" confusions (0.63 and 0.71, §4) are attributed to articulatory similarity (§5) without articulatory evidence.

## What the field needs next

- M04: record audio with every radar trial and report voiced, mouthed and whispered words separately.
- M12: test FMCW recognition on held-out sessions and speakers with seeds and chance level [[6]](#ref-6).
- M06: compare distance, velocity and both, and a learned front end on raw FMCW frames.
- M05: vary range and head orientation with the MIMO beamforming the authors propose (§3.1).

## Questions for the authors

- Were the words voiced, whispered or mouthed, and was audio recorded?
- Were the folds stratified by word, and how many runs underlie each Table 1 cell?
- What are the input size of the velocity image and the classifier hyperparameters?
- How were the sEMG, Video, Depth and ultrasonic Doppler numbers in §5 obtained?

## Appendix: literature search

**Population (all topics).** Inclusion rule: recognition (classification or decoding) of speech items from radar or other RF sensing of the face or articulators (impulse, FMCW, SFCW or CW radar, microwave antennas, Wi-Fi channel sensing, RFID or backscatter), versions merged by title. Excluded: acoustic sonar, throat microphones, neural telemetry, articulator characterization or movement detection without speech items, voiced-speech audio recovery without recognition, datasets without a recognizer, reviews, and works the target cites that use other signals. Chronology: prior before 2021-02, concurrent 2021-02 to 2022-02, later after. Counts: slot-filled 7,329 (M05), 7,345 (M06) and 6,960 (M12) unique studies; keyword matches 35 unique studies; 61 candidate records, 25 included records, 13 included studies besides the target: 1 prior, 1 concurrent, 11 later. Earlier RF studies outside the collection, known from citing papers: Eid and Wallace 2009, Birkholz et al. 2018, Wen et al. 2020. Known-item recall 1.0 (4 seeds).

**M05, contactless-radar-word-recognition-sensor.** Inclusion rule: the population above. Design compared: radar waveform and placement. Usual design: IR-UWB contactless at 10–16 cm, 1 of 1 prior study (confirmed); FMCW 0 of 1. Read in full: [[2]](#ref-2), [[3]](#ref-3); at the passage: [[5]](#ref-5), [[9]](#ref-9).

**M06, radar-word-recognition-features-and-classifier.** Inclusion rule: the population above. Design compared: input representation and classifier. Usual design: engineered features with template matching, 1 of 1 prior study (confirmed); learned network 0 of 1. Read in full: [[2]](#ref-2), [[3]](#ref-3).

**M12, radar-word-recognition-test-protocol.** Inclusion rule: the population above. Design compared: whether sessions or speakers are held out. Usual design: within speaker inside one session, 1 of 1 prior study (confirmed); held-out session 0, held-out speaker 0. Read in full: [[2]](#ref-2), [[6]](#ref-6), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [rassper-radar-based-silent-speech-recognition.bib](rassper-radar-based-silent-speech-recognition.bib).

1. <a id="ref-1"></a>Ferreira, D., Silva, S., Curado, F., Teixeira, A. “RaSSpeR: Radar-based Silent Speech Recognition.” *Proc. Interspeech 2021*, 2021, 646–650. doi:[10.21437/Interspeech.2021-1413](https://doi.org/10.21437/Interspeech.2021-1413). [wiki: isca-ferreira21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ferreira21_interspeech/article.md) [wiki: isca-ferreira21-rassper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ferreira21-rassper/article.md)
2. <a id="ref-2"></a>Shin, Y. H., Seo, J. “Towards Contactless Silent Speech Recognition Based on Detection of Active and Visible Articulators Using IR-UWB Radar.” *Sensors*, 2016, 16(11), 1812. doi:[10.3390/s16111812](https://doi.org/10.3390/s16111812). [wiki: doi-10.3390-s16111812](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s16111812/article.md) [wiki: pmc-5134471-iruwb](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-iruwb/article.md) [wiki: pmc-5134471-contactless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5134471-contactless/article.md)
3. <a id="ref-3"></a>Lee, S., Yu, J. “IR-UWB Radar-Based Contactless Silent Speech Recognition with Attention-Enhanced Temporal Convolutional Networks.” *IEEE/IEIE International Conference on Consumer Electronics-Asia (ICCE-Asia)*, 2025. doi:[10.1109/ICCE-Asia67487.2025.11263683](https://doi.org/10.1109/ICCE-Asia67487.2025.11263683). arXiv:[2509.26409](https://arxiv.org/abs/2509.26409). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-with-attention-enhanced-temporal-convol) [wiki: arxiv-2509.26409](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.26409/article.md)
4. <a id="ref-4"></a>Wen, L., Gu, C., Mao, J. “Silent Speech Recognition based on Short-Range Millimeter-Wave Sensing.” *IEEE/MTT-S International Microwave Symposium (IMS)*, 2020, 779–782. doi:[10.1109/IMS30576.2020.9223988](https://doi.org/10.1109/IMS30576.2020.9223988).
5. <a id="ref-5"></a>Lee, S., Shin, Y., Kim, M., Seo, J. “IR-UWB Radar-Based Contactless Silent Speech Recognition of Vowels, Consonants, Words, and Phrases.” *IEEE Access*, 2023, 11, 144844–144859. doi:[10.1109/ACCESS.2023.3344177](https://doi.org/10.1109/ACCESS.2023.3344177). arXiv:[2312.09572](https://arxiv.org/abs/2312.09572). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ir-uwb-radar-based-contactless-silent-speech-recognition-of-vowels-consonants-words-and-phrases) [wiki: arxiv-2312.09572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.09572/article.md) [wiki: doi-10.1109-access.2023.3344177](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2023.3344177/article.md)
6. <a id="ref-6"></a>Ferreira, D., Silva, S., Curado, F., Teixeira, A. “Exploring Silent Speech Interfaces Based on Frequency-Modulated Continuous-Wave Radar.” *Sensors*, 2022, 22(2), 649. doi:[10.3390/s22020649](https://doi.org/10.3390/s22020649). [concurrent] [wiki: doi-10.3390-s22020649](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22020649/article.md) [wiki: pmc-8781659-fmcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8781659-fmcw-radar/article.md)
7. <a id="ref-7"></a>Eid, A. M., Wallace, J. W. “Ultrawideband Speech Sensing.” *IEEE Antennas and Wireless Propagation Letters*, 2009, 8, 1414–1417. doi:[10.1109/LAWP.2010.2040574](https://doi.org/10.1109/LAWP.2010.2040574).
8. <a id="ref-8"></a>Birkholz, P., Stone, S., Wolf, K., Plettemeier, D. “Non-Invasive Silent Phoneme Recognition Using Microwave Signals.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2018, 26(12), 2404–2411. doi:[10.1109/TASLP.2018.2865609](https://doi.org/10.1109/TASLP.2018.2865609).
9. <a id="ref-9"></a>Amini Digehsara, P., Possamai de Menezes, J. V., Wagner, C., Bärhold, M., Schaffer, P., Plettemeier, D., et al. “A user-friendly headset for radar-based silent speech recognition.” *Proc. Interspeech 2022*, 2022, 4835–4839. doi:[10.21437/Interspeech.2022-10090](https://doi.org/10.21437/Interspeech.2022-10090). [later] [wiki: isca-aminidigehsara22-radarheadset](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22-radarheadset/article.md) [wiki: isca-aminidigehsara22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aminidigehsara22_interspeech/article.md)

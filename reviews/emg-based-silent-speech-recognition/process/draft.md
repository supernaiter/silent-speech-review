# EMG Based Silent Speech Recognition

Swetha, S., Sharmeela, A. S., Sharmila, R. · International Journal for Research in Applied Science and Engineering Technology · 2026 · [doi:10.22214/ijraset.2026.82364](https://doi.org/10.22214/ijraset.2026.82364)

## Verdict

At publication the headline, 94.2% on four silent commands plus rest from one EMG channel [[1]](#ref-1), was below earlier surface-EMG results on larger vocabularies, 96% on ten words [[2]](#ref-2) and 94.3% on 30 words, 97.2% in that study's journal version, the best today [[3]](#ref-3); the nearest one-channel result, 90.33% on ten words [[4]](#ref-4), cannot be ranked against it without a speaker count or split (§III.D). Neither changed component is new: one-channel acquisition read by an Arduino had three earlier precedents (M05, standard, Appendix), and RMS and zero-crossing features with an SVM follow the most common classifier design, 20 of 37 earlier studies (M06, standard, Appendix). The evaluation (M12) is not reported, with no participant count, repetition count or split ratio (§III.D), and Table 1 contradicts the text (§IV.A). The real-time claim rests on a 180 to 250 ms response time with no accuracy measured in live operation (§IV.C).

## Against the field, component by component

### M05 Sensors: one channel on a hobbyist amplifier

**Usual approach:** 33 of 37 earlier surface-EMG closed-set classifiers record several channels, from 2 to 320 (Appendix); the paper records one three-electrode channel on the throat or jaw through a Bio-Amp EXG Pill and an Arduino (Abstract, §III.B).

**State of the art:** the best one-channel result is 90.33% on ten isolated words from one participant under a 70/30 split (2025) [[4]](#ref-4); with four channels, 94.3% on 30 silent words (2025) [[3]](#ref-3).

The paper calls earlier systems multi-channel (§I), but one-channel designs were in print: a facial sensor read by an Arduino Uno [[5]](#ref-5), and a chin channel beside a piezoelectric sensor [[6]](#ref-6) or an EEG channel [[4]](#ref-4). The paper cites none of them (Appendix). Its site is "throat or jaw", with no muscle, sampling rate or filter cut-offs (§III.B). The authors list multi-channel sensors as future work (§VI); a prior that varied electrode count on silent words found four better than two or three [[3]](#ref-3). Verdict: standard (three precedents, Appendix).

### M06 Decoder: RMS and zero-crossing features with a cubic SVM

**Usual approach:** 20 of 37 earlier studies classify hand-crafted features with a classical or shallow classifier, 3 with an SVM, and 9 use a learned deep network (Appendix); the paper's features, cubic SVM and majority voting (§III.C to III.E) are that usual design.

**State of the art:** 97.2 ± 1.3% on 30 silent words across three subjects with a deep network on MFCC features from four fingertip electrodes, journal version (2026) of a 2025 preprint at 94.3% [[3]](#ref-3).

No second classifier, kernel setting or feature ablation is reported (§III.D), and Eq. 3 defines a mean-absolute-value feature the results omit. On the closest earlier hardware, one chin EMG channel with eight letters on a fixed 60/20/20 split, a feature SVM reached 80.83% and a CNN on raw EMG 88.75% [[6]](#ref-6), 7.92 points higher<!--calc-->; the paper never tests that alternative. Verdict: standard.

### M12 Evaluation: a headline without a protocol

**Usual approach:** 21 of 37 earlier studies test on trials from the training recordings by random split or cross-validation; one holds out a session after repositioning and one tests under electrode shift and across users (Appendix); the paper names only "training and testing sets" (§III.D).

**State of the art:** per-subject reporting with spread, 97.2 ± 1.3% over three subjects on 30 words (2026) [[3]](#ref-3).

The 94.2% has no participant or repetition count, split ratio, repeated runs or chance level (20% here)<!--calc-->. That undoes the claim of "reliable classification performance" (§IV.A): with the same one-sensor Arduino design, five items and four speakers, naive-Bayes accuracy on one item ranged from 20% to 100% across speakers [[5]](#ref-5). Table 1 gives Down 92.6% recall against "above 93% for all command classes" (§IV.A); at 94.2% overall on five classes one-versus-rest accuracy would average about 97.7%, yet per-class values run from 93.0% to 96.2%, none equal to its recall<!--calc-->. The authors concede degradation with electrode displacement (§IV.E) but test no re-attachment. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued silent commands | Cued articulation | – | standard |
| M02 Training-only supervision | Class labels only | Cue labels, no audio or text | – | standard |
| M03 Training and adaptation | Supervised, own repetitions | Supervised training | – | standard |
| M04 Use-time action | Silent; sliding windows, majority vote | Silent or overt articulation | – | standard |
| M05 Sensors | One channel, Bio-Amp EXG Pill, Arduino | Several EMG channels (33) | 90.33%, ten words, one channel [[4]](#ref-4) (2025) | standard |
| M06 Processing and decoding | RMS, ZCR, spectral features; cubic SVM | Hand-crafted features, classical classifier (20) | 97.2%, 30 silent words, three subjects [[3]](#ref-3) (2026) | standard |
| M07 Lexicon and LM | None (five classes) | Closed set, no language model | – | not applicable |
| M08 Output | Command label as text | Class label | – | standard |
| M09 Confirmation | None | No confirmation step | – | not applicable |
| M10 Correction | None | No correction step | – | not applicable |
| M11 Reference construction | Own five-class set | Own corpus, prompt labels | – | not reported |
| M12 Evaluation | Train/test sets, ratio not stated | Trials from the training recordings (21) | – | not reported |
| M13 Device and cost | Arduino to MATLAB on a host; 180-250 ms | Host-side decoding | – | standard |

## Where the claims outrun the evidence

- "Real-time" use (Abstract, §IV.C) rests on an undefined 180 to 250 ms response time; Table 2 repeats the offline 94.2% and gives no accuracy for the live sliding-window loop.
- "Low-cost" and "portable" (Abstract) carry no cost, weight or power figure; decoding runs in MATLAB on a host computer (§III.A).
- The reference list misleads: references 6 and 18 share one locator under two titles, reference 10 repeats reference 1, and the pages given for references 3, 4, 12 and 19 belong to other articles (§II, References).

## What the field needs next

- M12: report participants, repetitions and per-subject accuracy, and test a session recorded after the electrodes are re-attached.
- M06: compare the cubic SVM with LDA and a CNN on raw signal on the same split, with repeated runs.
- M13: measure live sliding-window accuracy and define the latency interval.

## Questions for the authors

- How many people were recorded, were any speech-impaired, how many repetitions per command were collected, and was the split random over pooled windows, per speaker or across sessions?
- What does the Accuracy column of Table 1 measure?
- What sampling rate, window length and band-pass cut-offs were used, and on which data were the extremes of Eq. 5 computed?

## Appendix: literature search

- Population for all three topics (one population, design labels assigned per study): surface-EMG closed-set classifiers of isolated words, phrases, syllables, letters or commands, silent or voiced, first public before 2026-01 (target first public 2026-07, IJRASET vol. 14 issue VII). Continuous recognizers, EMG-to-speech synthesis, EEG-led hybrids, non-EMG sensors and reviews excluded; versions merged by title; same-group papers counted separately. 37 unique studies: the 28 studies of the population used for the topic wearable-integrated-dry-emg-speech-sensing (cutoff 2024-10-11; the test separation of [[5]](#ref-5) corrected to 5-fold cross-validation from its Sec. 3.3) plus nine studies first public from 2024-10-11 to 2025-12, among them [[2]](#ref-2), [[6]](#ref-6), [[4]](#ref-4) and [[3]](#ref-3). The target's own references add no identifiable closed-set EMG classifier. Excluded as [concurrent]: three studies first public in 2026.
- M05 single-channel-emg-command-sensing. Inclusion rule: the population above; design compared is the number of EMG channels; a study fusing one EMG channel with a non-EMG sensor counts as one channel. Slot-filled 7,329 unique studies; keyword matches 95 unique studies. Usual design at the target's time: several channels, 33 of 37 (confirmed, unique studies); one EMG channel 3; not resolved 1. State of the art for one channel: [[4]](#ref-4). Deciding priors read: [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4); also read: [[2]](#ref-2).
- M06 emg-command-classifier-family. Inclusion rule: the population above; design compared is hand-crafted features with a classical or shallow classifier versus a learned deep network. Slot-filled 7,345 unique studies; keyword matches 95 unique studies. Usual design: features with a classical or shallow classifier, 20 of 37 (confirmed, unique studies; SVM 3); learned deep network 9; both compared 1; not resolved 7. State of the art: [[3]](#ref-3). Read: [[6]](#ref-6), [[5]](#ref-5), [[3]](#ref-3).
- M12 emg-command-evaluation-reporting. Inclusion rule: the population above; design compared is how test samples are separated from training samples. Slot-filled 6,960 unique studies; keyword matches 95 unique studies. Usual design: test trials from the training recordings, 21 of 37 (confirmed, unique studies); held-out session after repositioning 1; electrode shift and held-out users 1; not resolved 14. State of the art: [[3]](#ref-3). Read: [[5]](#ref-5), [[4]](#ref-4), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [emg-based-silent-speech-recognition.bib](emg-based-silent-speech-recognition.bib).

1. <a id="ref-1"></a>Swetha, S., Sharmeela, A. S., Sharmila, R. “EMG Based Silent Speech Recognition.” *International Journal for Research in Applied Science and Engineering Technology*, 2026, 14(7), 1718-1725. doi:[10.22214/ijraset.2026.82364](https://doi.org/10.22214/ijraset.2026.82364). Target. Vol. 14 issue VII, July 2026. [wiki: doi-10.22214-ijraset.2026.82364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.22214-ijraset.2026.82364/article.md)
2. <a id="ref-2"></a>Tang, C., Mallah, J., Kazieczko, D., Yi, W., Kandukuri, T. R., Occhipinti, E., et al. “Wireless Silent Speech Interface Using Multi-Channel Textile EMG Sensors Integrated into Headphones.” *IEEE Transactions on Instrumentation and Measurement*, 2025, 74, 1-10. doi:[10.1109/TIM.2025.3583386](https://doi.org/10.1109/TIM.2025.3583386). arXiv:[2504.13921](https://arxiv.org/abs/2504.13921). Prior; four textile channels, ten silent words, standing comparison. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/wireless-silent-speech-interface-using-multi-channel-textile-emg-sensors-integrated-into-headpho) [wiki: doi-10.1109-tim.2025.3583386](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tim.2025.3583386/article.md) [wiki: arxiv-2504.13921](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.13921/article.md)
3. <a id="ref-3"></a>Kurotaki, Y., Yamakoshi, S., Yoshida, R., Isoda, Y., Takano, T., Isano, Y., et al. “Soft Active Electromyography Interface for Machine Learning-Enabled Silent Speech Recognition.” *Advanced Intelligent Systems*, 2026, 8(9), e70440. doi:[10.1002/aisy.70440](https://doi.org/10.1002/aisy.70440). arXiv:[2608.27048](https://arxiv.org/abs/2608.27048). Prior; first public as Research Square preprint doi:10.21203/rs.3.rs-7777281/v1 (2025-11-07, 94.3%); journal version 2026-06-09 (97.2%), state of the art for M06 and M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/soft-active-electromyography-interface-for-machine-learning-enabled-silent-speech-recognition) [wiki: doi-10.21203-rs.3.rs-7777281-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-7777281-v1/article.md) [wiki: doi-10.1002-aisy.70440](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-aisy.70440/article.md) [wiki: arxiv-2608.27048](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.27048/article.md)
4. <a id="ref-4"></a>Satterlee, N., Zuo, X., Moon, K., Lee, S. Q., Peterson, M., Kang, J. S. “Sentence-Level Silent Speech Recognition Using a Wearable EMG/EEG Sensor System with AI-Driven Sensor Fusion and Language Model.” *Sensors*, 2025, 25(19), 6168. doi:[10.3390/s25196168](https://doi.org/10.3390/s25196168). Prior; one EMG channel under the chin; deciding prior and state of the art for M05. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sentence-level-silent-speech-recognition-using-a-wearable-emg-eeg-sensor-system-with-ai-driven-sensor-fusion-and-language-model) [wiki: doi-10.3390-s25196168](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25196168/article.md) [wiki: pmc-12526642-emgeeg-snn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12526642-emgeeg-snn/article.md)
5. <a id="ref-5"></a>Putra, D. S., Weru, Y. U. W., Fardiansyah, Fitriady, Fakhruddin, Yahya, Z. “Pattern Recognition of Facial Electromyography (FEMG) Signal for Aceh Language Speech using Naive Bayes and Learning Vector Quantization (LVQ).” *IOP Conference Series: Materials Science and Engineering*, 2021, 1062, 012055. doi:[10.1088/1757-899X/1062/1/012055](https://doi.org/10.1088/1757-899X/1062/1/012055). Prior; one EMG sensor read by an Arduino Uno; deciding prior for M05 and M12. [wiki: doi-10.1088-1757-899x-1062-1-012055](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1757-899x-1062-1-012055/article.md)
6. <a id="ref-6"></a>Kang, J. S., Moon, K. S., Lee, S. Q., Satterlee, N., Zuo, X. “A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors.” *Sensors*, 2025, 25(8), 2624. doi:[10.3390/s25082624](https://doi.org/10.3390/s25082624). Prior; one EMG channel with a piezoelectric sensor; feature SVM versus CNN on the same split; deciding prior for M05 and M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wearable-silent-text-input-system-using-emg-and-piezoelectric-sensors) [wiki: pmc-12031478-emg-pzt-siltext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031478-emg-pzt-siltext/article.md) [wiki: doi-10.3390-s25082624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25082624/article.md)

# A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors

Kang, Moon, Lee, Satterlee, Zuo. Sensors 25(8):2624, 2025. [doi:10.3390/s25082624](https://doi.org/10.3390/s25082624)

## Verdict

At publication the headline, 95.63% accuracy on eight silently articulated English letters [[1]](#ref-1), had no matched precedent: the closest earlier EMG-plus-mechanical recognizer reports 96.85% on 71 words [[2]](#ref-2), [[3]](#ref-3), and the group's own earlier few-shot system reports 95% on three mouthed phonemes from EEG [[4]](#ref-4); today the one later EMG-plus-mechanical system reports 8.5% WER on 1,396 words [[3]](#ref-3), and nothing has been measured on this letter set since. The sensor component (M05) is standard: one of the two earlier speech recognizers that pair surface EMG with a mechanical channel already fuses both into the classifier (Appendix), and the gel electrodes at one site under the chin are a wearability choice the paper never compares against any other site. The claims that fusion "significantly enhances" accuracy and that the Siamese network beats the CNN rest on one to three test trials<!--calc-->, and the claim that feature selection helps is contradicted by the paper's own Table 6. The wearer count is not given, so whether any of this holds beyond the people who recorded the 800 trials is unsupported<!--calc-->.

## Against the field, component by component

### M05 Sensors: chin EMG plus a piezoelectric plate

**Usual approach:** Surface-EMG silent-speech recognizers record several channels over the face and neck [[5]](#ref-5), which the authors themselves cite as the wearability problem they address (Sec. 1). Among earlier recognizers that add a mechanical channel to EMG, one fuses it into recognition [[2]](#ref-2) and one uses an IMU only to detect speech activity [[6]](#ref-6).

**State of the art:** No later result on letters exists; the one later EMG-plus-strain system (2025) reports 8.5% WER on 1,396 silently articulated words, read from the validation curve [[3]](#ref-3).

The paper departs from the usual multi-site EMG layout by placing gel EMG electrodes and a PZT plate under the chin (Sec. 2.1, Table 1). Fusing a mechanical channel with EMG is not new: the 2022 dual-channel graphene EMG and mechanical sensor already fuses both channels for a 71-word vocabulary [[2]](#ref-2), and the target does not cite it. Verdict: standard.

The more interesting finding is the authors' own: with the same networks, raw PZT alone (93.13% CNN, 94.38% Siamese) beats raw EMG alone (88.75%, 88.13%) by about four to six points (Table 7)<!--calc-->. The EMG electrode is the weaker part of the device, the opposite of the paper's framing. The authors credit the plate's "higher sensitivity to subtle muscle movements" (Sec. 5), but no control separates articulation from contact pressure, and all trials were recorded "under static conditions, excluding any physical movement" (Sec. 2.2).

### M12 Evaluation: the comparative conclusions sit inside one to three test trials

**Usual approach:** Small closed-set silent-speech studies report one accuracy per configuration on a random split, as the group's earlier phoneme study did with 60 samples from two individuals [[4]](#ref-4).

**State of the art:** No benchmark for this letter set has appeared since 2025; the comparison is internal.

With 800 trials and a 20% test split (Sec. 4), the test set holds 160 trials, so 95.63% is 153 correct, fusion over PZT alone with the Siamese network is two trials, and the Siamese network over the CNN on fused input is one trial<!--calc-->. No repeated runs, seeds or intervals are reported, so "significantly enhances model performance" (Sec. 4) is not shown. The claim that the Siamese network was "slightly superior ... across all input configurations" (Sec. 4) is false for raw EMG, where the CNN is higher, 88.75% against 88.13% (Table 7). The feature-based accuracies in Table 6 are all multiples of 1/240, not 1/160, which points to a different test set from the stated split<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent articulation of 8 English letters, 100 trials each | Prompted letters, words or phrases | – | standard |
| M02 Training-only supervision | Letter class labels | Class labels | – | standard |
| M03 Training and adaptation | Random 60/20/20 split of trials; wearer count not stated | Per-user training with held-out trials | – | not reported |
| M04 Use-time action | Silent articulation | Silent articulation | – | standard |
| M05 Sensors | Gel EMG electrodes and a PZT plate under the chin | Mechanical channel fused into recognition (1 of 2 earlier EMG-plus-mechanical recognizers) (1) | 8.5% WER, 1,396 words, EMG plus strain (2025) [[3]](#ref-3) | standard |
| M06 Processing and decoding | Two parallel convolutional branches fused, Siamese few-shot head | Group's earlier few-shot Siamese network [[4]](#ref-4) | – | standard |
| M07 Lexicon and LM | None; closed set of 8 classes | Closed class set | – | standard |
| M08 Output | Letter class | Class label or text | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted letter labels | Prompt labels | – | standard |
| M12 Evaluation | One accuracy per model on 160 test trials | One accuracy per configuration | – | not reported |
| M13 Device and cost | Chin patch, BLE, classification in MATLAB on a PC | Lab device with off-board inference | – | standard |

## Where the claims outrun the evidence

- **Feature selection.** The paper says selection "positively impacted model performance" (Sec. 5), but in Table 6 the selected PZT features score below all PZT features for every model (77.08 to 74.58, 79.58 to 76.25, 69.58 to 62.08), and RF on combined features drops from 91.25% to 88.33%.
- **Real time.** The abstract claims "real-time performance", yet classification runs in MATLAB on a PC (Sec. 2.1) and no latency or on-line test is reported.
- **Text input.** Eight prompted, segmented letters are closed-set classification, not text entry; the authors concede that eight letters "may limit the generalizability" (Sec. 6).

## What the field needs next

- M05: the same networks on EMG alone, PZT alone and both, with the PZT plate tested under jaw clenching, head motion, chewing and swallowing, to show what the plate actually senses.
- M12: several wearers, held-out sessions and repeated training runs, with the fusion and model differences reported against run spread.
- M01: the full alphabet or a word-level task with an on-line spelling test, to justify "text input".

## Questions for the authors

- How many people recorded the 800 trials<!--calc-->, and were test trials drawn from the same sessions as training trials?
- Which test set produced the Table 6 accuracies, given that they are multiples of 1/240<!--calc-->?
- How many EMG channels does the device record, and where is the reference electrode?

## Appendix: literature search

- **M05, emg-with-mechanical-sensor-fusion-for-silent-speech.** Inclusion rule: speech recognizers recording surface EMG together with a strain, pressure, piezoelectric, accelerometer or IMU channel, classified by whether the mechanical channel enters the recognizer; single-modality wearables, EEG or EEG-plus-EMG decoders without a mechanical channel, reviews and datasets excluded; works the target cites included when they meet the rule. Counts: slot-filled 7,329 unique studies scanned; pattern match 22 unique studies; filtered population 2 prior (1 fusing the mechanical channel into recognition, confirmed), 1 [later]. Excluded from the count: the four works the target cites on EEG-plus-EMG, piezoelectric airflow and piezoelectric acoustic sensing, which lack one of the two channels. Known-item recall 0.67 (2 of 3). Read: [[6]](#ref-6), [[4]](#ref-4) (same group, prior); state of the art [[3]](#ref-3) [later], whose Table 3 gives the 2022 dual-channel result [[2]](#ref-2).
- **M12.** Comparator read: [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [a-wearable-silent-text-input-system-using-emg-and-piezoelectric-sensors.bib](a-wearable-silent-text-input-system-using-emg-and-piezoelectric-sensors.bib).

1. <a id="ref-1"></a>Kang, J. S., Moon, K. S., Lee, S. Q., Satterlee, N., Zuo, X. “A Wearable Silent Text Input System Using EMG and Piezoelectric Sensors.” *Sensors*, 2025, 25(8), 2624. doi:[10.3390/s25082624](https://doi.org/10.3390/s25082624). [wiki: doi-10.3390-s25082624](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25082624/article.md) [wiki: pmc-12031478-emg-pzt-siltext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031478-emg-pzt-siltext/article.md)
2. <a id="ref-2"></a>Tian, H., Li, X., Wei, Y., Ji, S., Yang, Q., Gou, G., et al. “Bioinspired dual-channel speech recognition using graphene-based electromyographic and mechanical sensors.” *Cell Reports Physical Science*, 2022, 3(10), 101075. doi:[10.1016/j.xcrp.2022.101075](https://doi.org/10.1016/j.xcrp.2022.101075).
3. <a id="ref-3"></a>Lin, S., Lee, J., Tsai, H., Chen, Y., Zhang, M., Kuo, W., et al. “A silent speech interface with machine learning recognition model using microneedle array electrodes and polymer-based strain sensors.” *Sensors and Actuators Reports*, 2026, 11, 100407. doi:[10.1016/j.snr.2025.100407](https://doi.org/10.1016/j.snr.2025.100407). [later] [wiki: doi-10.1016-j.snr.2025.100407](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.snr.2025.100407/article.md)
4. <a id="ref-4"></a>Moon, K. S., Kang, J. S., Lee, S. Q., Thompson, J., Satterlee, N. “Wireless Mouth Motion Recognition System Based on EEG-EMG Sensors for Severe Speech Impairments.” *Sensors*, 2024, 24(13), 4125. doi:[10.3390/s24134125](https://doi.org/10.3390/s24134125). [wiki: doi-10.3390-s24134125](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s24134125/article.md) [wiki: pmc-11244127-eeg-emg-mouth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11244127-eeg-emg-mouth/article.md) [wiki: pmc-11244127-mouthmotion](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11244127-mouthmotion/article.md)
5. <a id="ref-5"></a>Meltzner, G. S., Heaton, J. T., Deng, Y., De Luca, G., Roy, S. H., Kline, J. C. “Development of sEMG sensors and algorithms for silent speech recognition.” *Journal of Neural Engineering*, 2018, 15(4), 046031. doi:[10.1088/1741-2552/aac965](https://doi.org/10.1088/1741-2552/aac965). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-semg-sensors-and-algorithms-for-silent-speech-recognition) [wiki: doi-10.1088-1741-2552-aac965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aac965/article.md)
6. <a id="ref-6"></a>Shafiq, U., Waris, A., Iqbal, J., Gilani, S. O. “A Fusion of EMG and IMU for an Augmentative Speech Detection and Recognition System.” *IEEE Access*, 2024, 12, 14027-14039. doi:[10.1109/ACCESS.2024.3356597](https://doi.org/10.1109/ACCESS.2024.3356597). [wiki: doi-10.1109-access.2024.3356597](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2024.3356597/article.md)

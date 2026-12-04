# All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics

Wang, Y., Tang, T., Xu, Y., Bai, Y., Yin, L., Li, G., Zhang, H., Liu, H., Huang, Y. · npj Flexible Electronics 5:20 · 2021 · [doi:10.1038/s41528-021-00119-7](https://doi.org/10.1038/s41528-021-00119-7)

## Verdict

The paper [[1]](#ref-1) changes the sensor (M05: 1.2 μm tattoo-like electrodes, four facial channels) and operation (M13: wireless, cloud classification, 10-hour wear tests); both are standard. The tattoo-like facial sEMG patch with wavelet decomposition, LDA and tenfold cross-validation is the same group's 2020 design [[2]](#ref-2); new are scale, 110 words at 92.64% against 11 instructions, and a wear test without prior in the Appendix population, on one subject and one phrase. The evaluation (M12) is behind typical practice: 14 of 16 prior sEMG closed-set classifiers test two or more speakers (Appendix), while every protocol passage here names "the subject" and the 92.64% is tenfold cross-validation within one recording. The strongest confound is session dependence: on 65 silent words, nine-speaker accuracy fell from 80.77% to 38.85% on a held-out session and wavelet features fell to chance [[3]](#ref-3), and this paper uses wavelet-packet energies. "All-weather" is supported by electrode noise and impedance and by 4- to 8-word subsets, not by the 110-word recognizer under sweat, motion or long wear.

## Against the field, component by component

### M05 Sensors: tattoo-like facial electrodes

**Usual approach:** 15 of 16 prior sEMG closed-set classifiers use conventional gel, bar, disc or grid electrodes (pattern match, Appendix) [[4]](#ref-4); the one prior skin patch is the same group's tattoo-like patch under 10 μm on three channels [[2]](#ref-2).

**State of the art:** a microneedle-array patch plus a jaw strain sensor reaches 8.5% WER on 1,396 words and 95.3% on 16 words over 5 subjects, random 7:1:2 split [[5]](#ref-5) [later] (2026).

The thinner film, serpentine layout and fourth channel are not priced in recognition: no condition runs gel electrodes on the 110 words, and the facial long-wear comparison uses a log-detector feature, not accuracy (Fig. 2h). The authors report forearm noise and impedance degrading over 10 hours for tattoo-like but not gel electrodes (Fig. 2g). "Enduringly comply with large deformation (~45%)" (Abstract) rests on a simulation with local strain of 4.1%, beyond the 0.3% yield of gold film, and one 30% stretch of a skin mimic (Fig. 2c–f); the authors call this "electricity-preferred", but no cyclic test supports "enduringly". Verdict: standard.

### M12 Evaluation: speakers and sessions

**Usual approach:** 14 of 16 prior sEMG closed-set classifiers test two or more speakers and 2 of 16 hold out a recording session [[6]](#ref-6), [[3]](#ref-3) (pattern match, Appendix). Here no participant count is given (Methods: "the subject"), and 92.64% is tenfold cross-validation over 1,100 trials without a separate test set.

**State of the art:** on a dry EMG neckband, silent accuracy on 8 commands over 4 subjects falls from 77.5% with sessions shared to 59.3% on an unseen day [[7]](#ref-7) [later] (2026).

Vocabulary is the real advance: 110 classes (chance 0.91%) against 65 words in the nine-speaker priors [[4]](#ref-4), [[3]](#ref-3). But Raugas et al. lost 41.92 points, 52% relative (inference), from same-session to held-out-session tests, with wavelet models at chance [[3]](#ref-3); SilentWear lost 18.2 points, 23% relative (inference) [[7]](#ref-7). With 15 wavelet-packet energies per channel here, the cross-session test decides the 110-word claim. The four channels were picked by accuracy (Supplementary Fig. 7) without stated selection data, which biases 92.64% upward (inference). Verdict: behind what is typical of the field (Appendix); the best comparable work [[3]](#ref-3) also holds out a session.

### M13 Operation: wear test and cloud decoding

**Usual approach:** 306 of 310 wearable non-acoustic speech studies give no wear or operating duration of hours (pattern match, Appendix), the group's prior included [[2]](#ref-2); decoding here runs on a cloud server.

**State of the art:** the longest duration in that population is 27.1 h of battery life with on-device inference, estimated from measured power, not tracked on the body [[7]](#ref-7) [later] (2026).

The 10-hour tests measure what wearables usually skip, but impedance was measured on the forearm and the facial test classified one phrase (95% mean, 90% minimum) with no trial count (Fig. 2h); a test shown once on one subject is standard by rule. No latency, power or battery figure is given for the wireless and cloud path (§ All-weather demonstration). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Ten silent repetitions of 110 words | Per-user cued repetitions | – | standard |
| M02 Training-only supervision | Word labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-user LDA; channels picked by accuracy | Per-user training | – | standard |
| M04 Use-time action | Silent articulation of isolated words | Silent or overt | – | standard |
| M05 Sensors | 1.2 um tattoo-like electrodes, 4 channels | Conventional electrodes (pattern match 15) | 8.5% WER, 1,396 words, microneedle patch [[5]](#ref-5) (2026) | standard |
| M06 Processing and decoding | Wavelet and time features, LDA | Handcrafted features and a classifier | – | standard |
| M07 Lexicon and LM | None (closed 110-class decision) | Lexicon or LM | – | standard |
| M08 Output | Word label on a phone | Word label | – | standard |
| M09 Confirmation | No confirmation step | Mostly absent | – | standard |
| M10 Correction | No correction step | Mostly absent | – | standard |
| M11 Reference construction | Prompted word labels | Prompt labels | – | standard |
| M12 Evaluation | One subject named; tenfold CV | Two or more speakers tested (pattern match 14) | 59.3% unseen day, 8 commands [[7]](#ref-7) (2026) | behind |
| M13 Device and cost | Wireless, cloud LDA, 10-h wear tests | No wear test of hours (pattern match 306) | 27.1 h battery, on-device [[7]](#ref-7) (2026) | standard |

## Where the claims outrun the evidence

- "All-weather" is scored on 8 greeting, 5 location, 5 food and 4 colour words with one subject named and no spread (Fig. 4b–e); the 110-word recognizer is not tested under motion, sweat or a later session (§ All-weather demonstration).
- For running at 5 m/s the text gives 86% and the Fig. 4c(ii) label 84%; with five words repeated ten times, one trial is 2 points (inference).
- SSRS at 100% against ASR at 20% at 80 dB names no ASR system or microphone (Fig. 4e); the darkness test gives no values (Fig. 4f).

## What the field needs next

- M12: the 110 words on a second day with re-attached electrodes and five or more speakers, scored without retraining, as in [[3]](#ref-3).
- M05: gel against tattoo-like electrodes on the 110 words, scored on accuracy, fresh and after hours of wear.
- M13: the 110-word recognizer tracked through a 10-hour day, with latency and power.

## Questions for the authors

- How many people took part in each experiment, and were the 1,100 trials recorded in one session?
- Was channel selection (Supplementary Fig. 7) run on the same trials as the tenfold cross-validation?
- Is the running value 86% or 84%?

## Appendix: literature search

Dated population (one setting across slots): surface-EMG closed-set classifiers of isolated words, phrases, syllables or commands, first public before 2021-02 (target first public 2021-08; [concurrent] 2021-02 to 2022-02); 16 unique prior studies after merging versions, with continuous recognizers, EMG-to-speech synthesis, non-decoders and reviews excluded. Named by citation: Jorgensen 2003, Lee 2008 (60 words), and the same group's Dong 2019 epidermal patch and Wang 2020 tattoo electrodes.

- **M05, conformal-facial-emg-electrodes-for-silent-speech.** Inclusion rule: sEMG closed-set speech classifiers, classified by electrode construction (thin conformal skin patch against conventional gel, bar, disc or grid electrodes); non-EMG wearables excluded. Ledger counts: slot-filled 7,329 unique studies; pattern match 5 unique studies. Dated population 16: conventional 15, tattoo-like patch 1 (same group) (pattern match; full-text pattern over the whole wiki, 33 hits, one prior decoder). Read in full: [[2]](#ref-2), [[5]](#ref-5).
- **M12, wearable-sensor-word-test-split** (reused published table). Inclusion rule: word or command classification with a wearable non-acoustic face or neck sensor, classified by how test samples are separated from training samples. Ledger counts: slot-filled 6,960 unique studies; pattern match 143 unique studies. Dated sEMG population 16: two or more speakers 14, one speaker 2; held-out recording session 2, within-session, pooled or random splits 14. Read in full: [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7). Known-item recall of the published table: 0.75.
- **M13, multi-hour-wear-test-of-silent-speech-wearables.** Inclusion rule: wearable non-acoustic speech decoders whose full text reports an on-body wear or operating duration of hours with signal or recognition tracked; dataset hours, battery estimates and bench endurance do not count. Ledger counts: slot-filled 6,075 unique studies; pattern match 310 unique studies. Duration wording 4 (the target; [later] battery life, sensor bench endurance, dataset hours), none 306; prior wear tests 0. Read in full: [[2]](#ref-2), [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics.bib](all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics.bib).

1. <a id="ref-1"></a>Wang, Y., Tang, T., Xu, Y., Bai, Y., Yin, L., Li, G., et al. “All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics.” *npj Flexible Electronics*, 2021, 5, 20. doi:[10.1038/s41528-021-00119-7](https://doi.org/10.1038/s41528-021-00119-7). [wiki: doi-10.1038-s41528-021-00119-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-021-00119-7/article.md)
2. <a id="ref-2"></a>Liu, H., Dong, W., Li, Y., Li, F., Geng, J., Zhu, M., et al. “An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice.” *Microsystems & Nanoengineering*, 2020, 6, 16. doi:[10.1038/s41378-019-0127-5](https://doi.org/10.1038/s41378-019-0127-5). [wiki: doi-10.1038-s41378-019-0127-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41378-019-0127-5/article.md) [wiki: pmc-8433406-episemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8433406-episemg/article.md)
3. <a id="ref-3"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
4. <a id="ref-4"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008, 2667-2670. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md) [wiki: isca-meltzner08_semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semg/article.md) [wiki: isca-meltzner08_semgsubvoc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semgsubvoc/article.md) [wiki: isca-meltzner08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_interspeech/article.md)
5. <a id="ref-5"></a>Lin, S., Lee, J., Tsai, H., Chen, Y., Zhang, M., Kuo, W., et al. “A silent speech interface with machine learning recognition model using microneedle array electrodes and polymer-based strain sensors.” *Sensors and Actuators Reports*, 2026, 11, 100407. doi:[10.1016/j.snr.2025.100407](https://doi.org/10.1016/j.snr.2025.100407). [later] [wiki: doi-10.1016-j.snr.2025.100407](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.snr.2025.100407/article.md)
6. <a id="ref-6"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
7. <a id="ref-7"></a>Spacone, G., Frey, S., Pollo, G., Burrello, A., Jahier Pagliari, D., Kartsch, V., et al. “SilentWear: an Ultra-Low Power Wearable System for EMG-based Silent Speech Recognition.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2603.02847](https://doi.org/10.48550/arXiv.2603.02847). arXiv:[2603.02847](https://arxiv.org/abs/2603.02847). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silentwear-an-ultra-low-power-wearable-system-for-emg-based-silent-speech-recognition) [wiki: arxiv-2603.02847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.02847/article.md)

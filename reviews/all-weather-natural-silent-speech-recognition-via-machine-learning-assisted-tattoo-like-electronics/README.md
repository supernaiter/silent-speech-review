# All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics

Wang, Y., Tang, T., Xu, Y., Bai, Y., Yin, L., Li, G., Zhang, H., Liu, H., Huang, Y. · npj Flexible Electronics 5:20 · 2021 · [doi:10.1038/s41528-021-00119-7](https://doi.org/10.1038/s41528-021-00119-7)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Ten silent repetitions of 110 words | Per-user cued repetitions |  | ● Standard (As in the 2020 patch.) |
| M02 Teacher signal | Word labels only | Class labels |  | ● Standard (No audio or text target.) |
| M03 Train / calibrate | Per-user LDA; channels picked by accuracy | Per-user training |  | ● Standard (Selection data not stated.) |
| M04 Use-time act | Silent articulation of isolated words | Silent or overt |  | ● Standard (Unchanged from EMG lineage.) |
| M05 Sensing | 1.2 μm tattoo-like electrodes, 4 channels | Conventional electrodes | 15 of 16 | ● Standard (Same-group patches in 2019 and 2020.) |
| M06 Decoding | Wavelet and time features, LDA | Handcrafted features and a classifier |  | ● Standard (2020 pipeline [@liu2020epidermal].) |
| M07 Runtime aids | None (closed 110-class decision) | Lexicon or LM |  | ● Standard (No use-time language aid.) |
| M08 Output | Word label on a phone | Word label |  | ● Standard (Display is integration.) |
| M09 Confirmation | No confirmation step | Mostly absent |  | ● Standard (Live demonstrations only.) |
| M10 Correction | No correction step | Mostly absent |  | ● Standard (No re-entry.) |
| M11 Eval reference | Prompted word labels | Prompt labels |  | ● Standard (No separate check.) |
| M12 Evaluation | No participant count; tenfold CV | Two or more speakers tested | 14 of 16 | ▼ Behind (One speaker set (inference); typical of the field.) |
| M13 Hardware & limits | Wireless, cloud LDA, 10-h wear tests | No on-body wear test of hours | 16 of 16 | ● Standard (Not supported well enough: one person, one phrase.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the sensor (M05: 1.2 μm tattoo-like electrodes, four channels) and operation (M13: wireless, cloud classification, 10-hour wear tests); both are standard. As the authors say (Introduction), the tattoo-like patch follows their own earlier work, and wavelet decomposition, LDA and tenfold cross-validation are those of [[2]](#ref-2); new are scale, 110 words at 92.64% against 5- and 6-instruction sets, and a wear test that no dated prior runs (Appendix), on one person and one phrase. The evaluation (M12) is behind typical practice: 14 of 16 prior sEMG closed-set classifiers test two or more speakers (Appendix), while no participant count is given and the 92.64% comes from a 1,100 × 101 matrix, one speaker's 110 × 10 set (inference), with no session split stated. The strongest confound is session dependence: on 65 silent words, nine-speaker accuracy fell from 80.77% to 38.85% on a held-out session [[3]](#ref-3). "All-weather" rests on electrode noise and impedance and on 4- to 8-word subsets, not on the 110-word recognizer under sweat, motion or long wear.

## Against the field, component by component

### M05 Sensors: tattoo-like facial electrodes

**Usual approach:** 15 of 16 prior sEMG closed-set classifiers use conventional gel, bar, disc or grid electrodes (pattern match, Appendix) [[4]](#ref-4); the prior skin patches are the same group's, a 2019 conference patch (Appendix) and a patch under 10 μm on three channels [[2]](#ref-2).

**State of the art:** a microneedle-array patch reaches 8.5% WER on a 1,396-word dataset with a CTC decoder over EMG plus a jaw strain sensor, 5 subjects pooled in a random 7:1:2 split [[5]](#ref-5) [later] (2026); it compares its electrodes with wet ones (Table 1), as this paper does not.

The thinner film and serpentine layout are not priced in recognition: no condition runs gel electrodes on the 110 words, and the facial long-wear comparison uses a log-detector feature, not accuracy (Fig. 2h). On the forearm, tattoo-like noise and impedance start above gel and fall to or below it only after hours and a run, which the authors attribute to sweat (Fig. 2g); when in the wear period the 110-word data were recorded is not stated, so early-wear noise is a confound (inference). "enduringly comply with large deformation (~45%)" (Abstract) rests on a simulation whose local strain the authors themselves place beyond the 0.3% gold yield (Fig. 2d–e), one 30% stretch of a skin mimic (Fig. 2c) and facial impedance across expressions (Supplementary Fig. 3); no cyclic or multi-day test supports "enduringly". Verdict: standard.

### M12 Evaluation: speakers and sessions

**Usual approach:** 14 of 16 prior sEMG closed-set classifiers test two or more speakers and 2 of 16 hold out a recording session [[6]](#ref-6), [[3]](#ref-3) (pattern match, Appendix). Here no participant count is given in the article or supplement, and 92.64% is tenfold cross-validation over 1,100 trials without a separate test set.

**State of the art:** on a dry EMG neckband, silent accuracy on 8 commands over 4 subjects falls from 77.5% with sessions shared to 59.3% on an unseen day [[7]](#ref-7) [later] (2026).

Vocabulary is the real advance: 110 classes (chance 0.91%) against 65 words in the nine-speaker priors [[4]](#ref-4), [[3]](#ref-3). Raugas et al. lost 41.92 points, 52% relative, on a held-out session [[3]](#ref-3), but with SVMs and less training data, so the size does not transfer (inference); SilentWear lost 18.2 points [[7]](#ref-7). A cross-session test decides the 110-word claim. Channels were chosen on an eight-muscle recording (Supplementary Figs. 6–7), not stated to share speaker or session with the 92.64% (inference). Verdict: behind what is typical of the field (14 of 16, Appendix).

### M13 Operation: wear test and cloud decoding

**Usual approach:** none of the 16 dated priors runs an on-body wear test of hours (pattern match and passages, Appendix), as the authors note for earlier work (Introduction); decoding here runs on a cloud server.

**State of the art:** the duration pattern finds no [later] tracked on-body wear test of hours up to 2026 (Appendix).

The 10-hour tests measure what others skip, but the facial test classified one phrase (95% mean, 90% minimum) with no trial count (Fig. 2h). Standard because the difference is not supported well enough to call: one person, one phrase, no repeat on another day or person. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Ten silent repetitions of 110 words | Per-user cued repetitions | – | standard |
| M02 Training-only supervision | Word labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-user LDA; channels picked by accuracy | Per-user training | – | standard |
| M04 Use-time action | Silent articulation of isolated words | Silent or overt | – | standard |
| M05 Sensors | 1.2 μm tattoo-like electrodes, 4 channels | Conventional electrodes (pattern match 15) | 8.5% WER, 1,396 words, CTC, EMG plus strain [[5]](#ref-5) (2026) | standard |
| M06 Processing and decoding | Wavelet and time features, LDA | Handcrafted features and a classifier | – | standard |
| M07 Lexicon and LM | None (closed 110-class decision) | Lexicon or LM | – | standard |
| M08 Output | Word label on a phone | Word label | – | standard |
| M09 Confirmation | No confirmation step | Mostly absent | – | standard |
| M10 Correction | No correction step | Mostly absent | – | standard |
| M11 Reference construction | Prompted word labels | Prompt labels | – | standard |
| M12 Evaluation | No participant count; tenfold CV | Two or more speakers tested (pattern match 14) | 59.3% unseen day, 8 commands [[7]](#ref-7) (2026) | behind |
| M13 Device and cost | Wireless, cloud LDA, 10-h wear tests | No on-body wear test of hours (pattern match 16) | – | standard |

## Where the claims outrun the evidence

- "All-weather" is scored on 8, 5, 5 and 4 words with no spread (Fig. 4b–e); the 110-word recognizer is not tested under motion, sweat or a later session (§ All-weather demonstration).
- Running at 5 m/s is 86% in the text and 84% in Fig. 4c(ii), and the stated 96% four-state average is 94% from the plotted values (inference).
- SSRS at 100% against ASR at 20% at 80 dB names no ASR system (Fig. 4e); darkness gives no values (Fig. 4f).

## What the field needs next

- M12: the 110 words on a second day with re-attached electrodes and five or more speakers, scored without retraining, as in [[3]](#ref-3).
- M05: gel against tattoo-like electrodes on the 110 words, scored on accuracy, fresh and after hours of wear.
- M13: the 110-word recognizer tracked through a 10-hour day.

## Questions for the authors

- How many people took part, and were the 1,100 trials recorded in one session and at what wear time?
- Were the scenario words (Fig. 4b–e) scored by the 110-word model or by separate small models?
- Is the running value 86% or 84%, and the average 96% or 94%?

## Appendix: literature search

Dated population (one setting across slots): surface-EMG closed-set classifiers of isolated words, phrases, syllables or commands, first public before 2021-02 (target first public 2021-08; [concurrent] 2021-02 to 2022-02); 16 unique prior studies after merging versions, with continuous recognizers, EMG-to-speech synthesis, non-decoders and reviews excluded. Named by citation in the target: Jorgensen 2003, Lee 2008 (60 words), and the authors' tattoo-electrode paper Wang 2020 (ref. 1), with no speech classifier design. Named in another paper's references (Ferreira 2021): Dong 2019, IEEE MEMS, the same group's epidermal sEMG patch for silent speech, counted as a same-group prior design.

- **M05, conformal-facial-emg-electrodes-for-silent-speech.** Inclusion rule: sEMG closed-set speech classifiers, classified by electrode construction (thin conformal skin patch against conventional gel, bar, disc or grid electrodes); non-EMG wearables excluded. Ledger counts: slot-filled 7,329 unique studies; pattern match 5 unique studies. Dated population 16: conventional 15, tattoo-like patch 1 (same group), plus Dong 2019 outside the population (pattern match; full-text pattern over the whole wiki, 33 hits, one prior decoder). Read in full: [[2]](#ref-2), [[5]](#ref-5).
- **M12, wearable-sensor-word-test-split** (reused published table). Inclusion rule: word or command classification with a wearable non-acoustic face or neck sensor, classified by how test samples are separated from training samples. Ledger counts: slot-filled 6,960 unique studies; pattern match 143 unique studies. Dated sEMG population 16: two or more speakers 14, one speaker 2; held-out recording session 2, within-session, pooled or random splits 14. Read in full: [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6), [[2]](#ref-2), [[7]](#ref-7). Known-item recall of the published table: 0.75.
- **M13, multi-hour-wear-test-of-silent-speech-wearables.** Inclusion rule: wearable non-acoustic speech decoders whose full text reports an on-body wear or operating duration of hours with signal or recognition tracked; dataset hours, battery estimates and bench endurance do not count. Dated population 16 (pattern match and passages): on-body wear test of hours 0, multi-day sessions with re-attached electrodes 1 [[6]](#ref-6). Wider boundary for [later] work, all years: 310 wearable non-acoustic speech studies (pattern match, unique studies); duration wording in 4 (the target; [later] a 27.1 h battery estimate, sensor bench endurance, dataset hours), all four read, none a tracked wear test; no duration wording 306 (pattern match). Slot-filled 6,075 unique studies. Read in full: [[2]](#ref-2), [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, Y., Tang, T., Xu, Y., Bai, Y., Yin, L., Li, G., et al. “All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics.” *npj Flexible Electronics*, 2021, 5, 20. doi:[10.1038/s41528-021-00119-7](https://doi.org/10.1038/s41528-021-00119-7). [wiki: doi-10.1038-s41528-021-00119-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41528-021-00119-7/article.md)
2. <a id="ref-2"></a>Liu, H., Dong, W., Li, Y., Li, F., Geng, J., Zhu, M., et al. “An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice.” *Microsystems & Nanoengineering*, 2020, 6, 16. doi:[10.1038/s41378-019-0127-5](https://doi.org/10.1038/s41378-019-0127-5). [wiki: doi-10.1038-s41378-019-0127-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41378-019-0127-5/article.md) [wiki: pmc-8433406-episemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8433406-episemg/article.md)
3. <a id="ref-3"></a>Raugas, M., Sridhar, V. K. R., Prasad, R., Natarajan, P. “Multi resolution discriminative models for subvocalic speech recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). [wiki: isca-raugas10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10/article.md) [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md) [wiki: isca-raugas10-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10-subvocal/article.md)
4. <a id="ref-4"></a>Meltzner, G. S., Sroka, J., Heaton, J. T., Gilmore, L. D., Colby, G., Roy, S., et al. “Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face.” *Proc. Interspeech 2008*, 2008, 2667-2670. doi:[10.21437/Interspeech.2008-661](https://doi.org/10.21437/Interspeech.2008-661). [wiki: isca-meltzner08-subvocal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08-subvocal/article.md) [wiki: isca-meltzner08_semg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semg/article.md) [wiki: isca-meltzner08_semgsubvoc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_semgsubvoc/article.md) [wiki: isca-meltzner08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meltzner08_interspeech/article.md)
5. <a id="ref-5"></a>Lin, S., Lee, J., Tsai, H., Chen, Y., Zhang, M., Kuo, W., et al. “A silent speech interface with machine learning recognition model using microneedle array electrodes and polymer-based strain sensors.” *Sensors and Actuators Reports*, 2026, 11, 100407. doi:[10.1016/j.snr.2025.100407](https://doi.org/10.1016/j.snr.2025.100407). [later] [wiki: doi-10.1016-j.snr.2025.100407](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.snr.2025.100407/article.md)
6. <a id="ref-6"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
7. <a id="ref-7"></a>Spacone, G., Frey, S., Pollo, G., Burrello, A., Jahier Pagliari, D., Kartsch, V., et al. “SilentWear: an Ultra-Low Power Wearable System for EMG-based Silent Speech Recognition.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2603.02847](https://doi.org/10.48550/arXiv.2603.02847). arXiv:[2603.02847](https://arxiv.org/abs/2603.02847). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silentwear-an-ultra-low-power-wearable-system-for-emg-based-silent-speech-recognition) [wiki: arxiv-2603.02847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.02847/article.md)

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
- [`components/M05/conformal-facial-emg-electrodes-for-silent-speech.csv`](../../components/M05/conformal-facial-emg-electrodes-for-silent-speech.csv): M05 topic "conformal-facial-emg-electrodes-for-silent-speech", every candidate paper with its decision (7329 slot-filled, 5 pattern match, usual design in 15, 4 read in full)
- [`components/M12/wearable-sensor-word-test-split.csv`](../../components/M12/wearable-sensor-word-test-split.csv): M12 topic "wearable-sensor-word-test-split", every candidate paper with its decision (6960 slot-filled, 143 pattern match, usual design in 65, 3 read in full)
- [`components/M13/multi-hour-wear-test-of-silent-speech-wearables.csv`](../../components/M13/multi-hour-wear-test-of-silent-speech-wearables.csv): M13 topic "multi-hour-wear-test-of-silent-speech-wearables", every candidate paper with its decision (6075 slot-filled, 310 pattern match, usual design in 16, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication](../decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication/) (2021). Metric-learning decoder (M06) and word addition (M03) are standard: the authors' 2020 Siamese+k-NN did the former, cited work the latter; the spectral input's own effect is unquantified.
- [EMA2S: An End-to-End Multimodal Articulatory-to-Speech System](../ema2s-an-end-to-end-multimodal-articulatory-to-speech-system/) (2021). Speech-latent target (M02) has a 2017 precedent and small, mixed gains with no spread reported; spectrogram-loss-only end-to-end loses to WORLD (M06); a preference test replaces listener transcription (M12).
- [High-performance brain-to-text communication via handwriting](../high-performance-brain-to-text-communication-via-handwriting/) (2021). Attempted handwriting (M04) is a new text-entry action, shown in one participant; label timing (M02) and decoder (M06) are standard and untested against alternatives.
- [Neuroprosthesis for decoding speech in a paralyzed person with anarthria](../neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria/) (2021). Sentence decoding from a person who cannot speak holds for 50 words and one participant; the decoder is standard for 2021, and an LM restricted to the test vocabulary drives the gain.
- [Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity](../real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi/) (2021). Closed-loop sEEG word synthesis (M06) and audible-to-imagined transfer (M04) are standard; one participant; imagined output gets no word-content test (M12 behind Martin 2014).
- [Silent EEG-Speech Recognition Using Convolutional and Recurrent Neural Network with 85% Accuracy of 9 Words Classification](../silent-eeg-speech-recognition-using-convolutional-and-recurrent-neural-network/) (2021). Standard CNN+GRU and a per-person-vs-pooled sweep; the 85% is one unnamed person's test with no spread reported, and out-of-sample transfer is not shown to exceed chance.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

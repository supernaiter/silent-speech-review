# Session-Independent EMG-Based Speech Recognition

Wand, M., Schultz, T. · Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2011) · 2011 · [doi:10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Audible read sentences | Audible training (group lineage) |  | ● Standard (Inherited.) |
| M02 Teacher signal | Sentence transcripts | Transcript labels |  | ● Standard (Inherited.) |
| M03 Train / calibrate | Pooled sessions, MLLR | Within one recording | 10 of 18 | ● Standard (Design of the 2005 prior.) |
| M04 Use-time act | Cross-modal testing | One speaking mode, no cross-modal test | 15 of 18 | ● Standard (Cross-modal precedent 3 of 18; size and sessions collinear.) |
| M05 Sensing | 5 channels, 600 Hz | 2005 electrode positions |  | ● Standard (Inherited; no placement aid stated.) |
| M06 Decoding | TD15, LDA, BDPF HMM | Group recognizer |  | ● Standard (Inherited.) |
| M07 Runtime aids | 108 and 2102 words | Test-word list, n-gram LM | 6 of 6 | ● Standard (Closed list, no OOV words.) |
| M08 Output | Word sequence | Word sequence |  | ● Standard (Inherited.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Read prompts | Read prompts |  | ● Standard (Inherited.) |
| M12 Evaluation | Session-averaged WER | Offline WER on BASE |  | ● Standard (Speaker 1 dominates.) |
| M13 Hardware & limits | Wired, offline | Wired, offline |  | ● Standard (Inherited.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes session handling (M03), cross-modal use (M04) and vocabulary size (M07); all three are standard for its time. M03 carries the held-out-session test, pooling and supervised adaptation the same group showed on ten digits [[2]](#ref-2) over to sentences, yet cites that paper as speaker adaptation (Sec. 2), though [[3]](#ref-3) credits it with the first across-session results. The headline 21.93% WER rests on two speakers, one supplying 24 of 32 sessions (Table 1), without spread; the group's later 7-session systems on an enlarged set give 34.9% [[4]](#ref-4) and 41.4% [[5]](#ref-5) (inference). The silent-speech claim (M04) compares 280 out-of-session sentences with a 40-sentence baseline, with size and session count rising together (Sec. 5.1, Fig. 5). The 2102-word list exceeds every earlier sEMG vocabulary (Appendix) but contains every test word (Sec. 4).

## Against the field, component by component

### M03 Training and adaptation: unseen electrode sessions

**Usual approach:** Of 18 earlier sEMG speech decoders (Appendix), 10 trained and tested within one recording, including all six WER-scored ones, all same-group [[6]](#ref-6), [[3]](#ref-3), [[7]](#ref-7), [[8]](#ref-8); one held out re-attached sessions [[2]](#ref-2). It adds MLLR.

**State of the art:** On an enlarged EMG-UKA set with the same block design (108 words, no transcribed target data), domain-adversarial training reaches 28.5% WER on evaluation sessions (15.6% development) [[5]](#ref-5) [later] (2018); with 40 transcribed sentences, MLLR gives 21.3% from 7 sessions and 17.5% from 15, against 20.5% session-dependent [[4]](#ref-4) [later] (2014). At equal size, 28.5% and 21.3% exceed the target's 21.93% and 15.66%.

Against 2005: five channels at the 2005 positions, no array, no placement aid stated (Sec. 3) where 2005 used a mask; digits become sentences, three speakers two, pooled sessions three to seven. Pooling at equal data gave 76.2% to 84.1% accuracy in 2005 [[2]](#ref-2); here 51.04% to 21.93% WER at 280 sentences (Fig. 3), against one large session per speaker (Sec. 5.1). MLLR, used on EMG for speakers before [[3]](#ref-3), gives 15.66% against 19.96% with 40 sentences (Sec. 5.2). In [concurrent] work on 65 words, speaker 1 fell from 87.69% to 43.85% accuracy, with part of the test session in training [[9]](#ref-9). Verdict: standard: the paper departs from the usual within-recording design (10 of 18), but its held-out-session design was already in [[2]](#ref-2) (1 of 18, Appendix), so it is not ahead.

### M04 Use-time action: audible-trained models on silent EMG

**Usual approach:** 15 of the 18 earlier sEMG decoders used one speaking mode; 3, all from the same group, tested audible-trained models on silent EMG [[2]](#ref-2), [[10]](#ref-10), [[8]](#ref-8), Janke et al. at 62.13% WER.

**State of the art:** Vocalized-only training gives 88.8% WER on silent EMG against 3.6% when audio targets are transferred (one speaker, closed set) [[11]](#ref-11) [later] (2020).

Against a 40-sentence baseline at 36.21%, SI-280 gives 28.45% and MS-280 19.04% (Sec. 5.3); MS training includes the test session's audible data, SI-40 sits near 78%, and SI sessions rise with size (Sec. 5.1), so session diversity is not isolated; the line drawn near 31% (Fig. 5) would cut SI-280's margin from 7.8 to about 2.6 points (inference). Silent/audible WER is 1.81 (SD-40), 1.82 (MS-280) and 1.30 (SI-280) (inference; 13 silent against 32 audible sessions, Table 1). Verdict: standard: 3 of 18 priors ran this test (Appendix).

### M07 Lexicon: decoding vocabulary size

**Usual approach:** All 6 earlier WER-scored sEMG decoders (Appendix), all from the same group, decode with the test-sentence words (101 or 108) and an n-gram LM [[6]](#ref-6), [[7]](#ref-7); the paper keeps this (108 words, perplexity 24.24, Sec. 4) and adds a 2102-word list.

**State of the art:** On the same 2102-word list, 7-session SI systems give 67.1% WER (61.1% after unsupervised MLLR) against the target's 50.48% [[4]](#ref-4) [later] (2014); open-vocabulary LLM rescoring reaches 12.2% on one speaker's silent EMG [[12]](#ref-12) [later] (2024).

The authors' size claim (Sec. 1) holds: none of 18 earlier sEMG decoders exceeds 108 words (Appendix). The larger list keeps every test word (Sec. 4); no LM change is stated. Verdict: standard: the decoding design is the usual one (6 of 6, Appendix), and the size step is one closed-list run on two speakers.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Audible read sentences | Audible training (group lineage) | – | standard |
| M02 Training-only supervision | Sentence transcripts | Transcript labels | – | standard |
| M03 Training and adaptation | Pooled sessions, MLLR | Within one recording (confirmed 10) | [[5]](#ref-5) (2018): 28.5% WER, held-out sessions | standard |
| M04 Use-time action | Cross-modal testing | One speaking mode, no cross-modal test (confirmed 15) | [[11]](#ref-11) (2020): 88.8 vs 3.6% WER | standard |
| M05 Sensors | 5 channels, 600 Hz | 2005 electrode positions | – | standard |
| M06 Processing and decoding | TD15, LDA, BDPF HMM | Group recognizer | – | standard |
| M07 Lexicon and LM | 108 and 2102 words | Test-word list, n-gram LM (confirmed 6) | [[4]](#ref-4) (2014): 56.3% WER, 2102 words | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Read prompts | Read prompts | – | standard |
| M12 Evaluation | Session-averaged WER | Offline WER on BASE | [[5]](#ref-5) (2018): 28.5% WER, held-out sessions | standard |
| M13 Device and cost | Wired, offline | Wired, offline | – | standard |

## Where the claims outrun the evidence

- "Our first session-independent and session-adaptive systems" (Sec. 1) and Sec. 2 mislabel as speaker adaptation the precedent that [[3]](#ref-3) credits with the first across-session results.
- "Significantly better" (Secs. 5.2, 5.3, 6) has no named test or spread, and the data used to tune LM weights is not stated (Sec. 4); averages weight speaker 1 three times (Table 1).
- "We additionally prove" robustness to speaking mode (Sec. 1) does not separate sessions from training size (Fig. 5).
- Fig. 5 baseline sits near 31% against 36.21%, the Fig. 6 SI bar near 55% against 50.48%, and the Fig. 6 SD 108-word bar near 14.4%, not 11.28% (read from figure).
- "Spontaneous conversation possible" (Sec. 6): 10 read sentences (Sec. 3) at 50.48% WER.

## What the field needs next

- M03: per-speaker WER with intervals, chronological blocks, equal-size session arms.
- M04: cross-modal tests at equal size, with a silent-trained reference.
- M07: a test with out-of-vocabulary words and an independent LM.

## Questions for the authors

- How were electrodes re-placed, and were session blocks chronological?
- Which test supports "significantly"?
- Which values do Figs. 5 and 6 plot, and which SD system does Fig. 6 use?
- On which data were LM weights tuned by lattice rescoring (Sec. 4)?
- Was any BASE sentence in the LM training text?

## Appendix: literature search

**M03 emg-cross-session-recalibration** (published table, extended). Inclusion rule: surface-EMG speech decoders tested on a recording session or day not used for training (electrodes re-attached), classified by how the session shift is handled; same-session splits, cross-speaker transfer without a session test, non-EMG sensors and reviews excluded; versions once. Ledger counts (all years): slot-filled 1,526 unique studies; pattern match 41 unique studies. Filtered population at the target's time (prior = before 2010-07): 18 sEMG speech decoders after merging versions and checking the target's reference list (14 in the ledger, 4 known through citations; reviews, models and non-decoders excluded): within one recording 10, pooled multi-session random split 2, token split without named sessions 3, held-out re-attached session 1 (Maier-Hein et al. 2005, same group), unresolved 2 (Manabe and Zhang 2004, Jorgensen and Binsted 2005). Same-group priors: [[2]](#ref-2), [[3]](#ref-3), Jou et al. 2004 (throat-microphone MLLR). [concurrent]: 3 (Raugas et al. 2010, Sridhar et al. 2010, Janke et al. 2010b). Read: [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8), [[9]](#ref-9); state of the art [[5]](#ref-5), [[4]](#ref-4). Known-item recall 1.0 (published).

**M04 overt-to-silent-transfer** (published table, extended). Inclusion rule: decoders trained only on overt speech and applied to silent speech without retraining, any signal; alignment-only use and reviews excluded; versions once. Ledger counts (all years): slot-filled 5,595 unique studies; pattern match 33 unique studies; confirmed 28. Before 2010-07: 3 confirmed, all sEMG and same group [[2]](#ref-2), [[10]](#ref-10), [[8]](#ref-8); 3 of 18 sEMG decoders; the other 15 used one speaking mode. [concurrent]: Florescu et al. 2010 (ultrasound and video). Known-item recall 1.0. State of the art [[11]](#ref-11).

**M07 emg-recognition-grammar-and-language-model** (published table, extended). Inclusion rule: surface-EMG decoders scored with WER or CER, classified by the use-time linguistic constraint their full text names; versions once. Ledger counts (all years): slot-filled 119 unique studies; pattern match 64 unique studies; usual design n-gram LM, 21 (pattern match). At the target's time: 6 of the 18 prior sEMG decoders are WER-scored, all with a test-word list of 101 or 108 words (trigram Broadcast News LM named in 5); the 12 others use 5 to 65 classes or none; none exceeds 108 words. Read: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8); state of the art [[4]](#ref-4), [[12]](#ref-12). Known-item recall 0.67 (published).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2011)*, 2011, 295-300. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
2. <a id="ref-2"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
3. <a id="ref-3"></a>Wand, M., Schultz, T. “Towards Speaker-Adaptive Speech Recognition Based on Surface Electromyography.” *Proc. BIOSIGNALS 2009, Porto*, 2009, 155-162. doi:[10.5220/0001549601550162](https://doi.org/10.5220/0001549601550162). [wiki: doi-10.5220-0001549601550162](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0001549601550162/article.md)
4. <a id="ref-4"></a>Wand, M., Schultz, T. “Towards Real-life Application of EMG-based Speech Recognition by using Unsupervised Adaptation.” *Proc. Interspeech 2014*, 2014, 1189-1193. doi:[10.21437/Interspeech.2014-301](https://doi.org/10.21437/Interspeech.2014-301). [later] [wiki: isca-wand14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand14_interspeech/article.md)
5. <a id="ref-5"></a>Wand, M., Schultz, T., Schmidhuber, J. “Domain-Adversarial Training for Session Independent EMG-based Speech Recognition.” *Proc. Interspeech 2018*, 2018. doi:[10.21437/Interspeech.2018-2318](https://doi.org/10.21437/Interspeech.2018-2318). [later] [wiki: isca-wand18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand18_interspeech/article.md)
6. <a id="ref-6"></a>Jou, S., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. “Towards Continuous Speech Recognition Using Surface Electromyography.” *Proc. Interspeech 2006*, 2006, 573-576. doi:[10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212). [wiki: isca-jou06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou06_interspeech/article.md)
7. <a id="ref-7"></a>Schultz, T., Wand, M. “Modeling Coarticulation in EMG-based Continuous Speech Recognition.” *Speech Communication*, 2010, 52(4), 341-353. doi:[10.1016/j.specom.2009.12.002](https://doi.org/10.1016/j.specom.2009.12.002). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/modeling-coarticulation-in-emg-based-continuous-speech-recognition) [wiki: doi-10.1016-j.specom.2009.12.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.12.002/article.md)
8. <a id="ref-8"></a>Janke, M., Wand, M., Schultz, T. “A Spectral Mapping Method for EMG-based Recognition of Silent Speech.” *Proc. 1st International Workshop on Bio-inspired Human-Machine Interfaces and Healthcare Applications (B-INTERFACE 2010)*, 2010, 22-31. doi:[10.5220/0002814100220031](https://doi.org/10.5220/0002814100220031). [wiki: doi-10.5220-0002814100220031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0002814100220031/article.md)
9. <a id="ref-9"></a>Raugas, M., Rangarajan Sridhar, V. K., Prasad, R., Natarajan, P. “Multi Resolution Discriminative Models for Subvocalic Speech Recognition.” *Proc. Interspeech 2010*, 2010, 2626-2629. doi:[10.21437/Interspeech.2010-382](https://doi.org/10.21437/Interspeech.2010-382). [concurrent] [wiki: isca-raugas10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-raugas10_interspeech/article.md)
10. <a id="ref-10"></a>Toth, A. R., Wand, M., Schultz, T. “Synthesizing Speech from Electromyography using Voice Transformation Techniques.” *Proc. Interspeech 2009*, 2009. doi:[10.21437/Interspeech.2009-229](https://doi.org/10.21437/Interspeech.2009-229). [wiki: isca-toth09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth09_interspeech/article.md)
11. <a id="ref-11"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proc. 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521-5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md)
12. <a id="ref-12"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [later] [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)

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
- [`components/M03/emg-cross-session-recalibration.csv`](../../components/M03/emg-cross-session-recalibration.csv): M03 topic "emg-cross-session-recalibration", every candidate paper with its decision (1526 slot-filled, 41 pattern match, usual design in 11, 3 read in full)
- [`components/M04/overt-to-silent-transfer.csv`](../../components/M04/overt-to-silent-transfer.csv): M04 topic "overt-to-silent-transfer", every candidate paper with its decision (5595 slot-filled, 33 pattern match, usual design in 23, 104 read in full)
- [`components/M07/emg-recognition-grammar-and-language-model.csv`](../../components/M07/emg-recognition-grammar-and-language-model.csv): M07 topic "emg-recognition-grammar-and-language-model", every candidate paper with its decision (119 slot-filled, 64 pattern match, usual design in 21, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex](../classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i/) (2011). 38-phoneme intracortical classification (M06) is standard: isolated-phoneme sets preceded it in EMG, one participant, no repetition; bins, not trials, were split into folds.
- [Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic Signals in Humans](../decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h/) (2011). Paired covert/overt vowel and consonant-class decoding on ECoG (M04) is ahead as a 2011 protocol; best-of-47–64-electrode selection and prompt-only covert labels make its gains upper bounds.
- [Using the electrocorticographic speech network to control a brain-computer interface in humans](../using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans/) (2011). Speech-task ECoG cursor control (M04) and 1-mm microgrid control (M05) are standard: closed-loop speech-cortex and word-task ECoG BCIs preceded it; imagined vowel pairs were never tested.
- [Reconstructing Speech from Human Auditory Cortex](../reconstructing-speech-from-human-auditory-cortex/) (2012). M06 ahead for 2012: earliest heard-speech spectrogram reconstruction from human ECoG in the ledger, above zero in all 15 patients; modulation result is a group effect; word readout uses one patient.
- [Decoding spoken words using local field potentials recorded from the cortical surface](../decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface/) (2010). Micro-ECoG closed-set word decoding (M05, M06) departs from 2009 intracortical formant decoding and clinical grids but stays standard: one patient, one split, selection on test data.
- [A Wireless Brain-Machine Interface for Real-Time Speech Synthesis](../a-wireless-brain-machine-interface-for-real-time-speech-synthesis/) (2009). Closed-loop formant decoding (M06) and F1/F2 output (M08) are standard: gesture-driven formant synthesis came first; one user learns vowels; hit rate lacks a chance level; no speech measured.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

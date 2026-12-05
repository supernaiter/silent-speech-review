# Towards Continuous Speech Recognition Using Surface Electromyography

Jou, S.-C., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. · Proc. Interspeech 2006 - ICSLP · 2006 · [doi:10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Audible read sentences | One speaking mode per study |  | ● Standard (Group corpus design.) |
| M02 Teacher signal | Audio-aligned phone labels, EMG delay | Prompted word labels |  | ● Standard (Shared with the [concurrent] same-data ICASSP 2006 study.) |
| M03 Train / calibrate | One speaker, one session | Within one recording |  | ● Standard (Speaker-dependent training.) |
| M04 Use-time act | Audible speech | One speaking mode |  | ● Standard (Group practice.) |
| M05 Sensing | 6 gel pairs, 5 used, 600 Hz | 2005 group electrode set |  | ● Standard (Electrode set of Maier-Hein et al. 2005.) |
| M06 Decoding | CI phone HMMs over E4 features | Isolated words or phonemes | 7 of 7 | ● Standard (Continuous phone decoding new to sEMG (2 priors classify isolated phonemes); articulatory phone recognition predates it; one speaker.) |
| M07 Runtime aids | 108 test words, trigram BN LM | Closed sets, no LM | 7 of 7 | ● Standard (Oracle list of test words; shown once.) |
| M08 Output | Word sequence | Word label |  | ● Standard (Group practice.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Read prompts | Read prompts |  | ● Standard (Group practice.) |
| M12 Evaluation | 1 speaker, 1 session, test-set WER | Two or more speakers | 4 of 7 | ▼ Behind (4 earlier sEMG decoders test 2-3 speakers; best read: Maier-Hein et al. 2005.) |
| M13 Hardware & limits | Wired, offline | Wired, offline |  | ● Standard (Group practice.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the surface-EMG recognizer (M06), from whole-word classifiers to context-independent phone HMMs over time-domain E4 features, and decodes with a trigram LM over 108 words (M07); both are standard. Continuous phone decoding is new to sEMG, where all 7 earlier decoders classify isolated words or phonemes (Appendix), but phone recognition with a bigram from articulatory data came first [[2]](#ref-2), and all results come from one speaker in one session (Sec. 2.1), behind four earlier sEMG decoders that test two or three speakers (M12). The headline 86.8% to 32.0% WER (Abstract) changes features and EMG delay together: 86.8% is plain spectra at 0 ms (Fig. 2, read from figure), while at 50 ms the best spectral-plus-temporal set, SSMR, is about 41% against 32% for E4 (Fig. 5, read from figure), about 9 points (inference). The decoding list holds exactly the words of the 12 test sentences (Sec. 2.3), so 32.0% is a closed-list result.

## Against the field, component by component

### M06 Processing and decoding: phone models over EMG features

**Usual approach:** All 7 sEMG decoders before 2006-03 classify isolated items (5 read, 2 cited; Appendix): whole words in 5, e.g. word HMMs on AR coefficients and integrated absolute value [[3]](#ref-3) or on delta STFT plus time-domain mean [[4]](#ref-4); isolated phonemes in 2, five vowels from RMS [[5]](#ref-5) and 41 phonemes by Jorgensen and Binsted, reported in [[6]](#ref-6). The paper trains phone HMMs from audio alignments (Sec. 2.3) on E4, time-domain statistics stacked over ±5 frames with LDA to 32 dimensions (Secs. 3, 4).

**State of the art:** On the one-speaker Gaddy benchmark, a 10-model neural ensemble with LLM rescoring reaches 3.7% WER on vocal EMG, open vocabulary [[7]](#ref-7) [later] (2024), against 32.0% here on audible EMG with a closed 108-word list and 45.9 minutes of training data.

The claim that earlier EMG work "was limited to isolated word recognition" (Abstract) holds for "isolated", not for "word": two priors classify phonemes (Appendix), so units "restrained to a whole utterance" (Sec. 1) overstates. Beyond EMG, speaker-dependent phone recognition from EMA, EPG and laryngograph data with a phone bigram reached 55% accuracy for one speaker in 2000 [[2]](#ref-2). Their own "first phoneme-based system" (Sec. 1) is [concurrent], on the same data, classifying articulatory features [[8]](#ref-8). Only 35 of the 108 decoding words occur in the 415-word training vocabulary (Sec. 2.3); the other 73 are out of reach for word models (inference). Verdict: standard: a new design shown on one speaker and one session.

### M07 Lexicon and language model: test-word list with a trigram LM

**Usual approach:** The 7 earlier sEMG decoders choose among 5 to 16 words or up to 41 isolated phonemes, with no LM, and report accuracy (5 read, 2 cited; Appendix), e.g. [[9]](#ref-9), [[10]](#ref-10). The paper decodes sentences with a trigram Broadcast News LM over the 108 words of its test sentences (Sec. 2.3).

**State of the art:** 12.2% WER on silent EMG, open vocabulary, LLM rescoring [[7]](#ref-7) [later] (2024); the target's audible EMG compares with the 3.7% vocal figure.

The authors' reason: large-vocabulary recognition "is still very difficult" for EMG, and the list serves to "better demonstrate the performance differences" between features (Sec. 2.3). The test sentences are absent from the LM text (Sec. 2.3). The cost is an oracle lexicon: no out-of-vocabulary error is possible, and no perplexity is given. Verdict: standard: new to sEMG (0 of 7 priors use an LM, Appendix), not to the setting (phone bigram in [[2]](#ref-2)), shown once.

### M12 Evaluation: one speaker, one session, twelve test sentences

**Usual approach:** Of 7 earlier sEMG decoders, 5 have a resolved speaker count; 4 test two or three speakers, each separately on isolated items [[3]](#ref-3), [[9]](#ref-9), [[5]](#ref-5), [[4]](#ref-4); one tests one [[10]](#ref-10) (Appendix). The paper tests one male speaker in one session (Sec. 2.1).

**State of the art:** The leading open-vocabulary benchmark [[7]](#ref-7) [later] (2024) is still one speaker; the behind verdict rests on the 2001-2005 priors.

The authors cite variability (Sec. 2.1) from their group's 2005 study, which had tested three speakers on held-out re-attached sessions [[4]](#ref-4); the target steps back from that protocol. The 120 test utterances are 12 news sentences read 10 times (Sec. 2.1), with no spread or test. Verdict: behind, against the best comparable work: 4 earlier sEMG decoders replicate over speakers, the best [[4]](#ref-4), read, also with held-out sessions (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Audible read sentences | One speaking mode per study | – | standard |
| M02 Training-only supervision | Audio-aligned phone labels, EMG delay | Prompted word labels | – | standard |
| M03 Training and adaptation | One speaker, one session | Within one recording | – | standard |
| M04 Use-time action | Audible speech | One speaking mode | – | standard |
| M05 Sensors | 6 gel pairs, 5 used, 600 Hz | 2005 group electrode set | – | standard |
| M06 Processing and decoding | CI phone HMMs over E4 features | Isolated words or phonemes (confirmed 7) | [[7]](#ref-7) (2024): 3.7% WER, vocal EMG | standard |
| M07 Lexicon and LM | 108 test words, trigram BN LM | Closed sets, no LM (confirmed 7) | [[7]](#ref-7) (2024): 12.2% WER, silent EMG | standard |
| M08 Output | Word sequence | Word label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Read prompts | Read prompts | – | standard |
| M12 Evaluation | 1 speaker, 1 session, test-set WER | Two or more speakers (confirmed 4) | [[7]](#ref-7) (2024): still one speaker | behind |
| M13 Device and cost | Wired, offline | Wired, offline | – | standard |

## Where the claims outrun the evidence

- The authors state that delay modelling helps (Abstract, Secs. 4.1, 5), yet the headline credits the whole drop to the features (Abstract): at 50 ms plain spectra give about 79% (Fig. 5, read from figure), so about 47 of the 54.8 points remain at a common delay (inference).
- Features, context width and delay are chosen by test-set WER (Figs. 2-5); E4 alone spans about 32% to 38% over delays (Fig. 4, read from figure).
- "Continuous speech recognition" (title) rests on a decoding list equal to the test words (Sec. 2.3).

## What the field needs next

- M12: E4 and phone models on several speakers and re-attached sessions, with delay and features chosen on held-out data.
- M07: a test with words outside the decoding list and LM perplexity.
- M06: channel-specific delays, which the authors plan (Sec. 5), set on development data.

## Questions for the authors

- On which data were delay, context width and feature set selected?
- What are the LM perplexity on the test sentences and the acoustic WER on the 120 audible test utterances?
- How much does WER vary across the 10 readings of each test sentence?

## Appendix: literature search

Setting for all topics: speech recognizers from non-acoustic speech-production signals measured on the speaker; usual approach, behind and the table counts use its surface-EMG subset, the task of the target; novelty is checked against every signal in the setting, lip-video-only recognizers excluded as in the published tables (including them can only add precedents). Dated population: prior = first public before 2006-03 (target 2006-09), [concurrent] 2006-03 to 2007-03. Seven prior sEMG decoders after merging versions and checking the target's reference list: [[3]](#ref-3), [[9]](#ref-9), [[5]](#ref-5), Manabe and Zhang 2004 and Jorgensen and Binsted 2005 (known through the citations of [[4]](#ref-4)), [[4]](#ref-4), [[10]](#ref-10) (HICSS 2006 version cited by the target). [concurrent]: [[8]](#ref-8), [[6]](#ref-6); in the setting, [[11]](#ref-11) (articulatory data, monophone and triphone HMMs). Excluded from the reference list: NAM-microphone and throat-microphone studies (acoustic).

**M06 articulatory-recognizer-unit-and-context-modeling** (published table, extended). Inclusion rule: recognizers of phones, words or sentences from non-acoustic speech-production signals, classified by acoustic-model unit. Ledger counts (all years): slot-filled 7,345 unique studies; pattern match 118 unique studies. At the target's time: 7 of 7 sEMG decoders classify isolated items, whole words 5 and isolated phonemes 2 (Manabe et al. 2003; Jorgensen and Binsted 2005, through [[4]](#ref-4) and [[6]](#ref-6)), continuous phone decoding 0 (3 read here, 2 read for the published M03 table, 2 known through citations); in the whole setting one prior recognizes phones in continuous speech with a phone bigram [[2]](#ref-2). Read: [[3]](#ref-3), [[5]](#ref-5), [[4]](#ref-4), [[2]](#ref-2), [[8]](#ref-8), [[6]](#ref-6); state of the art [[7]](#ref-7). Known-item recall 0.75 (published).

**M06 emg-speech-encoder-input-and-sequence-model** (published table, extended). Inclusion rule: surface-EMG speech decoders classified by input representation and sequence model; EMG as an auxiliary channel and reviews excluded. Ledger counts (all years): slot-filled 7,345 unique studies; pattern match 83 unique studies; hand-crafted time-domain features 18 (pattern match). At the target's time: time-domain features 2, delta STFT plus time-domain mean 1, unresolved 4 of 7; none stacks a ±5-frame context. The 18 all-years matches include 2 priors. Known-item recall 0.5 (published).

**M07 emg-recognition-grammar-and-language-model** (published table, extended). Inclusion rule: surface-EMG decoders scored with WER or CER, classified by the use-time linguistic constraint. Ledger counts (all years): slot-filled 119 unique studies; pattern match 64 unique studies; usual design n-gram LM, 21 (pattern match). At the target's time: 7 of 7 sEMG decoders use a closed set of 5 to 16 words or up to 41 isolated phonemes with no LM; 0 are WER-scored; in the setting, a phone bigram in [[2]](#ref-2). Later: 6 WER-scored sEMG decoders up to 2010 including the target, all with a test-word list. Known-item recall 0.67 (published).

**M12 emg-decoder-speaker-and-session-count** (new). Inclusion rule: surface-EMG speech decoders classified by the number of speakers tested and whether a re-attached session is held out; reviews, non-decoders and acoustic-microphone studies excluded; versions once; pattern-match counts are upper bounds. Ledger counts (all years): slot-filled 6,960 unique studies; pattern match 126 unique studies; two or more speakers named 80, one speaker 54, held-out or cross-session wording 25 (pattern match). At the target's time: two or more speakers 4, one speaker 1, unresolved 2 of 7; held-out re-attached session 1 [[4]](#ref-4). The yardstick is replication over speakers (each trained and tested separately), not cross-speaker generalization. Known-item recall 0.67.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jou, S., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. “Towards Continuous Speech Recognition Using Surface Electromyography.” *Proc. Interspeech 2006 - ICSLP*, 2006, 573-576. doi:[10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212). [wiki: isca-jou06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou06_interspeech/article.md)
2. <a id="ref-2"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
3. <a id="ref-3"></a>Chan, A. D. C., Englehart, K., Hudgins, B., Lovely, D. F. “Hidden Markov Model Classification of Myoelectric Signals in Speech.” *Proc. 23rd Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 2001, 1727-1730. doi:[10.1109/IEMBS.2001.1020550](https://doi.org/10.1109/IEMBS.2001.1020550). Conference version; the same title appeared in IEEE Engineering in Medicine and Biology Magazine 21 (2002), doi:10.1109/MEMB.2002.1044184, the version the target cites [wiki: dtic-ada410037](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/dtic-ada410037/article.md)
4. <a id="ref-4"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
5. <a id="ref-5"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Speech Recognition Using EMG; Mime Speech Recognition.” *Proc. Eurospeech 2003*, 2003, 2717-2720. doi:[10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524). The target cites the HFCS 2003 version of this study [wiki: isca-manabe03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-manabe03_eurospeech/article.md)
6. <a id="ref-6"></a>Walliczek, M., Kraft, F., Jou, S., Schultz, T., Waibel, A. “Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography.” *Proc. Interspeech 2006 - ICSLP*, 2006. doi:[10.21437/Interspeech.2006-425](https://doi.org/10.21437/Interspeech.2006-425). [concurrent] [wiki: isca-walliczek06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-walliczek06_interspeech/article.md)
7. <a id="ref-7"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A Cross-Modal Approach to Silent Speech with LLM-Enhanced Recognition.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2403.05583](https://doi.org/10.48550/arXiv.2403.05583). arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [later] [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
8. <a id="ref-8"></a>Jou, S., Maier-Hein, L., Schultz, T., Waibel, A. “Articulatory Feature Classification Using Surface Electromyography.” *Proc. IEEE ICASSP 2006*, 2006, I-605-I-608. doi:[10.1109/ICASSP.2006.1660093](https://doi.org/10.1109/ICASSP.2006.1660093). [concurrent] [wiki: doi-10.1109-icassp.2006.1660093](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2006.1660093/article.md)
9. <a id="ref-9"></a>Jorgensen, C., Lee, D. D., Agabon, S. “Sub Auditory Speech Recognition Based on EMG Signals.” *Proc. International Joint Conference on Neural Networks (IJCNN 2003)*, 2003, 3128-3133. doi:[10.1109/IJCNN.2003.1224072](https://doi.org/10.1109/IJCNN.2003.1224072).
10. <a id="ref-10"></a>Betts, B. J., Jorgensen, C. “Small Vocabulary Recognition Using Surface Electromyography in an Acoustically Harsh Environment.” *NASA Technical Memorandum NASA/TM-2005-213471*, 2005. <https://ntrs.nasa.gov/citations/20050242013> The target cites the HICSS 2006 version of this study
11. <a id="ref-11"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Proc. Interspeech 2006 - ICSLP*, 2006, 353-356. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). [concurrent] [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)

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
- [`components/M06/articulatory-recognizer-unit-and-context-modeling.csv`](../../components/M06/articulatory-recognizer-unit-and-context-modeling.csv): M06 topic "articulatory-recognizer-unit-and-context-modeling", every candidate paper with its decision (7345 slot-filled, 118 pattern match, usual design in 10, 6 read in full)
- [`components/M06/emg-speech-encoder-input-and-sequence-model.csv`](../../components/M06/emg-speech-encoder-input-and-sequence-model.csv): M06 topic "emg-speech-encoder-input-and-sequence-model", every candidate paper with its decision (7345 slot-filled, 83 pattern match, usual design in 18, 3 read in full)
- [`components/M07/emg-recognition-grammar-and-language-model.csv`](../../components/M07/emg-recognition-grammar-and-language-model.csv): M07 topic "emg-recognition-grammar-and-language-model", every candidate paper with its decision (119 slot-filled, 64 pattern match, usual design in 21, 2 read in full)
- [`components/M12/emg-decoder-speaker-and-session-count.csv`](../../components/M12/emg-decoder-speaker-and-session-count.csv): M12 topic "emg-decoder-speaker-and-session-count", every candidate paper with its decision (6960 slot-filled, 126 pattern match, usual design in 80, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Session Independent Non-Audible Speech Recognition Using Surface Electromyography](../session-independent-non-audible-speech-recognition-using-surface-electromyography/) (2005). Held-out-session sEMG testing with session pooling and adaptation (M03) is ahead for its time; the audible vs non-audible test (M04) is new but confounded with recording block.
- [Adaptation for Soft Whisper Recognition Using a Throat Microphone](../adaptation-for-soft-whisper-recognition-using-a-throat-microphone/) (2004). Paired-channel training data (M02) and stacked adaptation (M03) are standard; the evaluation (M12) is behind: quiet room only, about 420 test words, recipe chosen on test.
- [A Wireless Brain-Machine Interface for Real-Time Speech Synthesis](../a-wireless-brain-machine-interface-for-real-time-speech-synthesis/) (2009). Closed-loop formant decoding (M06) and F1/F2 output (M08) are standard: gesture-driven formant synthesis came first; one user learns vowels; hit rate lacks a chance level; no speech measured.
- [Decoding spoken words using local field potentials recorded from the cortical surface](../decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface/) (2010). Micro-ECoG closed-set word decoding (M05, M06) departs from 2009 intracortical formant decoding and clinical grids but stays standard: one patient, one split, selection on test data.
- [Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex](../classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i/) (2011). 38-phoneme intracortical classification (M06) is standard: isolated-phoneme sets preceded it in EMG, one participant, no repetition; bins, not trials, were split into folds.
- [Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic Signals in Humans](../decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h/) (2011). Paired covert/overt vowel and consonant-class decoding on ECoG (M04) is ahead as a 2011 protocol; best-of-47–64-electrode selection and prompt-only covert labels make its gains upper bounds.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

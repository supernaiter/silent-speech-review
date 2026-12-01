# Session Independent Non-Audible Speech Recognition Using Surface Electromyography

Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. · IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU) · 2005 · [doi:10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Non-audible; audible in Sec. 4.3 | Silent-mode training |  | ● Standard (Inherited.) |
| M02 Teacher signal | Prompted word labels | No training-only signal |  | ● Standard (Inherited.) |
| M03 Train / calibrate | Pooled sessions, VN, FSA | Session-dependent evaluation | 3 of 5 | ▲ Ahead (None of 3 read priors held out a session.) |
| M04 Use-time act | Cross-mode test, pooling | One mode per study | 3 of 5 | ● Standard (Mode confounded with block.) |
| M05 Sensing | 7 wet pairs, 600 Hz | Chan et al. muscle set |  | ● Standard (Inherited.) |
| M06 Decoding | Per-word HMM | Per-word HMM |  | ● Standard (Inherited.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed set of ten digits.) |
| M08 Output | Word label | Word label |  | ● Standard (Inherited.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted words | Prompted words |  | ● Standard (Inherited.) |
| M12 Evaluation | Within-session; all pairs | Within-recording accuracy |  | ● Standard (Backward pairs averaged.) |
| M13 Hardware & limits | Wet electrodes, offline | Wet electrodes, offline |  | ● Standard (Inherited.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes adaptation to a new electrode session (M03) and compares audible with non-audible speech (M04). M03 is ahead within a stated boundary, a held-out session of the same speaker after re-attaching contact sensors: none of the three earlier sEMG decoders read [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4) held out a session (Appendix), matching the authors' claim (Sec. 1), and pooling helps all three speakers on 4 held-out sessions each; ASR adaptation of non-air-conducted signals predates it, including the group's throat-microphone work [[5]](#ref-5). The 87.1% headline normalizes with the whole unlabeled test session, which the authors call impractical (Sec. 4.2); enrollment-only normalization gives 84.7%, against 84.1% from pooling alone (Table 3). M04 departs from single-mode designs (Appendix) but is standard: each speaker's one audible/non-audible pair was recorded in series, so the drop mixes mode with recording block. As the authors note, the accustomed-speaker claim rests on S2 (Sec. 4.3).

## Against the field, component by component

### M03 Training and adaptation: recovery after electrode repositioning

**Usual approach:** Of five earlier sEMG decoders (Appendix), the three read split one recording [[2]](#ref-2), [[3]](#ref-3) or drew test exemplars at random from six days of sessions [[4]](#ref-4); none of the three held out a session. The paper trains on one or three sessions, tests on another, and adapts.

**State of the art:** The best calibration-free cross-day result in the topic is 92.24% on 25 Mandarin sentences, six participants, three seeds, around-ear electrodes [[6]](#ref-6) [later] (2026). For sEMG, the same group's session-independent recognizer (280 utterances of 7 sessions) reached 21.93% WER on unseen sessions, against 19.96% for a session-dependent system on 40 sentences, and 15.66% after 40 adaptation sentences [[7]](#ref-7) [later].

Jorgensen et al. say their routines "compensate for changes in electrode position", yet test exemplars were "randomly drawn from the data recording sessions" (Sec. II-C) [[4]](#ref-4); the target adds the held-out-session protocol and a measured recovery. The group's 2004 study applied MLLR, FSA and SAT to throat-microphone whisper, with no session test [[5]](#ref-5). The [concurrent] NASA memorandum pooled four sessions with a random split and left placement sensitivity "not addressed" [[8]](#ref-8). Held-out sessions came later: radar [[9]](#ref-9), EEG [[10]](#ref-10), EEG-EMG [[11]](#ref-11), sEMG [[12]](#ref-12), [[13]](#ref-13), all [later]. Pooling at equal data lifts 76.2% to 84.1% (Table 3), 7.9 points or 10.4% relative (inference), in S1, S2 and S3. Verdict: ahead.

### M04 Use-time action: audible versus non-audible speech

**Usual approach:** Each earlier sEMG decoder read used one mode: audible digits [[2]](#ref-2), mimed vowels [[3]](#ref-3), sub-auditory words [[4]](#ref-4) (3 of 5 read; the authors claim no earlier comparison, Sec. 1). The paper crosses and pools modes.

**State of the art:** On one speaker's 67-word closed vocabulary, human transcription of synthesized audio gave 88.8% WER when training only on vocalized EMG and 3.6% for a model pooling both modes with transferred audio targets [[14]](#ref-14) [later] (2020).

The cross-mode drop is 96.8% to 73.8% (Table 5), 23.0 points or 23.8% relative (inference), in all three speakers. The parts were recorded in series with unmoved electrodes (Sec. 3.1) and no same-mode cross-block test exists, so 23.0 points is an upper bound on the mode effect; 73.8% is below the re-attached cross-session 76.2%, so block alone explains little (inference). Mixed training gives 95.3% and 96.0% (Table 5) on an unstated test set. Verdict: standard.

### M12 Evaluation: within-session headline and session pairs

**Usual approach:** Offline accuracy on exemplars from the training recording [[2]](#ref-2), [[3]](#ref-3); the headline 97.3% is such a round-robin result (Table 1).

**State of the art:** Later-day testing without test-day calibration: 92.24% [[6]](#ref-6) [later] (2026).

BASE rows average 12 ordered pairs including train-IV/test-I (Table 2), and SC tests each session with models partly trained on later ones: no deployment order. Chance level and whether silence is a test class are not stated (Sec. 4.1). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Non-audible; audible in Sec. 4.3 | Silent-mode training | – | standard |
| M02 Training-only supervision | Prompted word labels | No training-only signal | – | standard |
| M03 Training and adaptation | Pooled sessions, VN, FSA | Session-dependent evaluation (confirmed 3) | [[6]](#ref-6) (2026): 92.24%, cross-day | ahead |
| M04 Use-time action | Cross-mode test, pooling | One mode per study (confirmed 3) | [[14]](#ref-14) (2020): 88.8 vs 3.6% WER | standard |
| M05 Sensors | 7 wet pairs, 600 Hz | Chan et al. muscle set | – | standard |
| M06 Processing and decoding | Per-word HMM | Per-word HMM | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Word label | Word label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted words | Prompted words | – | standard |
| M12 Evaluation | Within-session; all pairs | Within-recording accuracy | [[6]](#ref-6) (2026): 92.24%, cross-day | standard |
| M13 Device and cost | Wet electrodes, offline | Wet electrodes, offline | – | standard |

## Where the claims outrun the evidence

- "Session independent" overstates: 87.1% uses the test session's own normalization vectors (Sec. 4.2, item 3), "impractical" in the authors' words; enrollment-only variants give 84.7% (Table 3) and at best 51.3% on one channel (Table 4).
- As the authors state, feature-space adaptation ran only on single channels (Sec. 4.2).
- "Comparable word error rate reductions" to conventional ASR (Sec. 4.2) has no acoustic figure in the paper.
- The cross-mode result is read as different muscle movement (Sec. 4.3), but mode is confounded with block (Sec. 3.1).
- With one speaker (S2, Table 5) and experience not varied, the accustomed-speaker claim (Sec. 4.3) is untested.
- Electrode counts rest on greedy selection scored on the same within-session data (Sec. 4.1, Table 1), and Sec. 4.1 (more than one) disagrees with Sec. 5 (more than two).

## What the field needs next

- M03: train on earlier days, test on later ones, with enrollment-only adaptation on all channels and chance stated.
- M04: same-mode tests across the block boundary, mode order counterbalanced.
- M05: rank electrodes by across-session accuracy.

## Questions for the authors

- Which data trained and tested the within-mode and mixed rows of Tables 5 and 6, and which mode came first?
- Is silence a test class, and what is chance?
- Are the enrollment examples removed from the scored test data (Sec. 4.2)?
- Do the χ² tests treat pooled test tokens as independent?
- Were electrodes and features tuned on these speakers (§3.1, §3.2)?

## Appendix: literature search

**M03 emg-cross-session-recalibration.** Inclusion rule: surface-EMG speech decoders tested on a recording session not used for training (electrodes re-attached), classified by how the session shift is handled; same-recording or pooled random splits count as session-dependent; reviews and non-decoders excluded; versions once. Boundary of the verdict: a held-out session of the same speaker after re-attaching contact sensors; held-out speakers and adaptation across speaking modes do not count. Ledger counts (all years, published table, including later work): slot-filled 1,526 unique studies; pattern match 41 unique studies, of which the target is the earliest. At the target's time (prior = before 2005-05): 5 sEMG speech decoders; 3 read (confirmed): within-recording split 2, pooled multi-day random split 1, held-out session 0; 2 unresolved, known only through the paper's own citations (its references 7 and 9). Older sEMG decoders named in Manabe et al. (Sugie and Tsunoda 1985; Morse et al. 1991) and Kumar et al. 2004 are not in the ledger; their session handling is unresolved. Same-group priors: Jou et al. 2004 [[5]](#ref-5) and 2005 [[15]](#ref-15), adaptation of throat-microphone whisper, no session test; the group's ICASSP 2006 paper is [concurrent] and single-session. Cross-signal priors applying ASR normalization or adaptation outside air-conducted audio, none with a re-attached-sensor session test: visual speech [[16]](#ref-16), [[17]](#ref-17), NAM microphone [[18]](#ref-18). Counterexample hunt over the whole wiki full text (session and re-attachment wording): 713 full-text-only folders; none dated before the target is a decoder with a held-out-session test; recall sample of 30, none prior. Known-item recall 1.0 (3 of 3). Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4) (NTRS copy, retrieved 2026-12-01), [[5]](#ref-5), [[8]](#ref-8) [concurrent]; state of the art [[6]](#ref-6), [[7]](#ref-7).

**M04 overt-to-silent-transfer.** Inclusion rule: decoders trained only on overt speech and applied to silent speech without retraining, any signal; studies that also train on silent data count when they report an overt-only condition; whisper-to-normal acoustic transfer, perception-to-inner-speech transfer and reviews excluded; versions once. Boundary: non-acoustic production signals; the NAM-microphone comparison of audible speech and murmur [[19]](#ref-19) is acoustic and outside it. Ledger counts (published table, all years): slot-filled 5,595 unique studies; pattern match 33 unique studies; confirmed 28 unique studies including the target; the earliest other than the target is from 2009. Before 2005-05 in the setting: 0 confirmed; of 5 sEMG decoders, the 3 read each use one mode and 2 are unresolved. Known-item recall 1.0. Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4); state of the art [[14]](#ref-14).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
2. <a id="ref-2"></a>Chan, A. D. C., Englehart, K., Hudgins, B., Lovely, D. F. “Hidden Markov Model Classification of Myoelectric Signals in Speech.” *Proc. 23rd Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 2001, 1727-1730. doi:[10.1109/IEMBS.2001.1020550](https://doi.org/10.1109/IEMBS.2001.1020550). Conference version; the same title appeared in IEEE Engineering in Medicine and Biology Magazine 21 (2002), doi:10.1109/MEMB.2002.1044184 [wiki: dtic-ada410037](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/dtic-ada410037/article.md)
3. <a id="ref-3"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Speech Recognition Using EMG; Mime Speech Recognition.” *Proc. Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524). [wiki: isca-manabe03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-manabe03_eurospeech/article.md)
4. <a id="ref-4"></a>Jorgensen, C., Lee, D. D., Agabon, S. “Sub Auditory Speech Recognition Based on EMG Signals.” *Proc. International Joint Conference on Neural Networks (IJCNN 2003)*, 2003, 3128-3133. doi:[10.1109/IJCNN.2003.1224072](https://doi.org/10.1109/IJCNN.2003.1224072). Locators refer to the NASA NTRS copy 20030018896 (https://ntrs.nasa.gov/citations/20030018896), titled "Subauditory Speech Recognition based on EMG/EPG Signals"
5. <a id="ref-5"></a>Jou, S., Schultz, T., Waibel, A. “Adaptation for Soft Whisper Recognition Using a Throat Microphone.” *Proc. Interspeech 2004 (ICSLP)*, 2004. doi:[10.21437/Interspeech.2004-318](https://doi.org/10.21437/Interspeech.2004-318). [wiki: isca-jou04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou04_interspeech/article.md)
6. <a id="ref-6"></a>Xu, X., Dong, M., Yan, Y., Wang, C., Jiao, Y., Chen, J. “AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.21436](https://doi.org/10.48550/arXiv.2609.21436). arXiv:[2609.21436](https://arxiv.org/abs/2609.21436). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat) [wiki: arxiv-2609.21436](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.21436/article.md)
7. <a id="ref-7"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2011)*, 2011, 295-300. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). [later] [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
8. <a id="ref-8"></a>Betts, B. J., Jorgensen, C. “Small Vocabulary Recognition Using Surface Electromyography in an Acoustically Harsh Environment.” *NASA Technical Memorandum NASA/TM-2005-213471*, 2005. <https://ntrs.nasa.gov/citations/20050242013> [concurrent]
9. <a id="ref-9"></a>Wagner, C., Schaffer, P., Amini Digehsara, P., Bärhold, M., Plettemeier, D., Birkholz, P. “Silent speech command word recognition using stepped frequency continuous wave radar.” *Scientific Reports*, 2022, 12, 4192. doi:[10.1038/s41598-022-07842-9](https://doi.org/10.1038/s41598-022-07842-9). [later] [wiki: pmc-8913675-sfcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8913675-sfcw-radar/article.md) [wiki: doi-10.1038-s41598-022-07842-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-07842-9/article.md)
10. <a id="ref-10"></a>Zhou, J., Cao, Z., Duan, Y., Barkley, C., Leong, D., Jiang, X., et al. “Pretraining Large Brain Language Model for Active BCI: Silent Speech.” *Proceedings of the 33rd ACM International Conference on Multimedia*, 2025, 5883-5892. doi:[10.1145/3746027.3754810](https://doi.org/10.1145/3746027.3754810). arXiv:[2504.21214](https://arxiv.org/abs/2504.21214). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pretraining-large-brain-language-model-for-active-bci-silent-speech) [wiki: arxiv-2504.21214](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.21214/article.md)
11. <a id="ref-11"></a>Inoue, M., Sato, M., Tomeoka, K., Nah, N., Hatakeyama, E., Arulkumaran, K., et al. “A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations.” *Proc. Interspeech 2025*, 2025, 5603–5607. doi:[10.21437/Interspeech.2025-1183](https://doi.org/10.21437/Interspeech.2025-1183). arXiv:[2506.13835](https://arxiv.org/abs/2506.13835). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations) [wiki: arxiv-2506.13835](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.13835/article.md) [wiki: isca-inoue25b-eegemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b-eegemg/article.md) [wiki: isca-inoue25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b_interspeech/article.md)
12. <a id="ref-12"></a>Meier, F., Spacone, G., Frey, S., Benini, L., Cossettini, A. “A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband.” *2025 IEEE SENSORS*, 2025. doi:[10.1109/SENSORS59705.2025.11330464](https://doi.org/10.1109/SENSORS59705.2025.11330464). arXiv:[2509.21964](https://arxiv.org/abs/2509.21964). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband) [wiki: arxiv-2509.21964](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.21964/article.md)
13. <a id="ref-13"></a>Spacone, G., Frey, S., Pollo, G., Burrello, A., Jahier Pagliari, D., Kartsch, V., et al. “SilentWear: an Ultra-Low Power Wearable System for EMG-based Silent Speech Recognition.” *arXiv preprint (IEEE Sensors Journal format)*, 2026. doi:[10.48550/arXiv.2603.02847](https://doi.org/10.48550/arXiv.2603.02847). arXiv:[2603.02847](https://arxiv.org/abs/2603.02847). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silentwear-an-ultra-low-power-wearable-system-for-emg-based-silent-speech-recognition) [wiki: arxiv-2603.02847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.02847/article.md)
14. <a id="ref-14"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proc. 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521-5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md)
15. <a id="ref-15"></a>Jou, S., Schultz, T., Waibel, A. “Whispery Speech Recognition using Adapted Articulatory Features.” *Proc. IEEE ICASSP 2005*, 2005. doi:[10.1109/ICASSP.2005.1415287](https://doi.org/10.1109/ICASSP.2005.1415287). [wiki: isca-whispery05](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-whispery05/article.md)
16. <a id="ref-16"></a>Vanegas, O., Tanaka, A., Tokuda, K., Kitamura, T. “HMM-based visual speech recognition using intensity and location normalization.” *Proc. ICSLP 1998*, 1998. doi:[10.21437/ICSLP.1998-270](https://doi.org/10.21437/ICSLP.1998-270). [wiki: isca-vanegas98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vanegas98_icslp/article.md)
17. <a id="ref-17"></a>Potamianos, G., Neti, C. “Automatic Speechreading of Impaired Speech.” *Proc. AVSP 2001*, 2001. <https://www.isca-archive.org/avsp_2001/potamianos01_avsp.html> [wiki: isca-potamianos01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_avsp/article.md)
18. <a id="ref-18"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Accurate Hidden Markov Models for Non-Audible Murmur (NAM) Recognition Based on Iterative Supervised Adaptation.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2003)*, 2003. <https://naist.repo.nii.ac.jp/record/4483/files/ASRU_2003_73.pdf> [wiki: asru2003-heracleous-iterative-mllr-nam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/asru2003-heracleous-iterative-mllr-nam/article.md)
19. <a id="ref-19"></a>Heracleous, P., Nakajima, Y., Lee, A., Saruwatari, H., Shikano, K. “Audible (normal) speech and inaudible murmur recognition using NAM microphone.” *Proc. EUSIPCO 2004*, 2004. <https://naist.repo.nii.ac.jp/records/4544> [wiki: naist-4544](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/naist-4544/article.md)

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


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Wireless Brain-Machine Interface for Real-Time Speech Synthesis](../a-wireless-brain-machine-interface-for-real-time-speech-synthesis/) (2009). Closed-loop formant decoding (M06) and F1/F2 output (M08) are standard: gesture-driven formant synthesis came first; one user learns vowels; hit rate lacks a chance level; no speech measured.
- [Decoding spoken words using local field potentials recorded from the cortical surface](../decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface/) (2010). Micro-ECoG closed-set word decoding (M05, M06) departs from 2009 intracortical formant decoding and clinical grids but stays standard: one patient, one split, selection on test data.
- [Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex](../classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i/) (2011). 38-phoneme intracortical classification (M06) is standard: isolated-phoneme sets preceded it in EMG, one participant, no repetition; bins, not trials, were split into folds.
- [Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic Signals in Humans](../decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h/) (2011). Paired covert/overt vowel and consonant-class decoding on ECoG (M04) is ahead as a 2011 protocol; best-of-47–64-electrode selection and prompt-only covert labels make its gains upper bounds.
- [Using the electrocorticographic speech network to control a brain-computer interface in humans](../using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans/) (2011). Speech-task ECoG cursor control (M04) and 1-mm microgrid control (M05) are standard: closed-loop speech-cortex and word-task ECoG BCIs preceded it; imagined vowel pairs were never tested.
- [Reconstructing Speech from Human Auditory Cortex](../reconstructing-speech-from-human-auditory-cortex/) (2012). M06 ahead for 2012: earliest heard-speech spectrogram reconstruction from human ECoG in the ledger, above zero in all 15 patients; modulation result is a group effect; word readout uses one patient.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

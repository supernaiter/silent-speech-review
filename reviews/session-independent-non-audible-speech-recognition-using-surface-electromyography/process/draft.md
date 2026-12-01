# Session Independent Non-Audible Speech Recognition Using Surface Electromyography

Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. · IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU) · 2005 · [doi:10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521)

## Verdict

The paper [[1]](#ref-1) changes adaptation to a new electrode session (M03) and compares audible with non-audible speech (M04). M03 departs from the session-dependent testing of its time and is ahead for EMG: none of the earlier sEMG decoders [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4) held out a session (Appendix), the authors state that only session-dependent systems existed (Sec. 1), and pooling sessions helps all three speakers over 12 session pairs each; the methods come from acoustic ASR (Sec. 5). The 87.1% headline normalizes with the whole unlabeled test session, which the authors call impractical (Sec. 4.2); enrollment-only normalization gives 84.7%, against 84.1% from pooling alone (Table 3). M04 departs from single-mode designs, none crossed in the ledger (Appendix), but is standard because each speaker's one audible/non-audible pair was recorded in series, so mode is confounded with recording block. The accustomed-speaker claim rests on one speaker (Table 5; Sec. 4.1).

## Against the field, component by component

### M03 Training and adaptation: recovery after electrode repositioning

**Usual approach:** Decoders scored exemplars from the recordings they were trained on. Of five earlier sEMG speech decoders (Appendix), the three read split one recording [[2]](#ref-2), [[3]](#ref-3) or drew test exemplars at random from six days of sessions [[4]](#ref-4); none held out a session. The paper trains on one or three sessions, tests on another, and adapts.

**State of the art:** The same group's session-independent recognizer reached 21.93% WER on unseen sessions (108-word test vocabulary, 7 training sessions), worse than a session-dependent system at 19.96%, and 15.66% after 40 adaptation sentences [[5]](#ref-5) [later]. The best calibration-free cross-day result in the topic is 92.24% on 25 sentence classes over three seeds, around-ear sensors [[6]](#ref-6) [later] (2026). Neither matches ten digits like-for-like.

Jorgensen et al. report 92% "under a wide variety of electrode placement and recording times", yet test exemplars were "randomly drawn from the data recording sessions" (Sec. II-C) [[4]](#ref-4): pooled sessions, the paper's session combination, without a held-out session. Manabe et al. left one of ten sets out (Sec. 5.2) [[3]](#ref-3). The [concurrent] NASA memorandum pooled four sessions with a random split and left placement sensitivity "not addressed" [[7]](#ref-7). Held-out sessions came later: radar [[8]](#ref-8), EEG [[9]](#ref-9), EEG-EMG [[10]](#ref-10), sEMG neckbands [[11]](#ref-11), [[12]](#ref-12), all [later]. Pooling at equal data lifts 76.2% to 84.1% (Table 3), 7.9 points or 10.4% relative (inference), in S1, S2 and S3. Verdict: ahead.

### M04 Use-time action: audible versus non-audible speech

**Usual approach:** Each earlier decoder used one mode: audible digits [[2]](#ref-2), mimed vowels [[3]](#ref-3), sub-auditory words [[4]](#ref-4) (3 of 3 read; the earliest confirmed overt-to-silent study is from 2009, Appendix). The paper crosses and pools them.

**State of the art:** On one speaker's closed vocabulary, training only on vocalized EMG gave 88.8% WER on silent EMG; training on silent EMG with transferred audio targets gave 3.6% [[13]](#ref-13) [later] (2020). Later work closes the gap by target transfer, not pooling.

The cross-mode drop is 96.8% to 73.8% (Table 5), 23.0 points or 23.8% relative (inference), in all three speakers. Audible and non-audible parts were recorded in series without moving electrodes (Sec. 3.1), so a cross-mode test also crosses a block, and no same-mode cross-block test is reported. Pooled training gives 95.3% (12 Gaussians) and 96.0% (24) against 96.8%. Verdict: standard; the design is new for EMG (Appendix), but the effect is not separated from block order.

### M12 Evaluation: within-session headline and session pairs

**Usual approach:** Offline accuracy on exemplars from the training recording [[2]](#ref-2), [[3]](#ref-3); the headline 97.3% is such a round-robin result (Table 1).

**State of the art:** Later-day testing without test-day calibration: 92.24% on 25 classes over three seeds [[6]](#ref-6) [later] (2026).

Tables 3 and 4 average all 12 ordered pairs, including train-IV/test-I (Table 2), not a deployment order. Chance level and whether silence is a test class are not stated (Sec. 4.1). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Non-audible; audible in Sec. 4.3 | Silent-mode training | – | standard |
| M02 Training-only supervision | Prompted word labels | No training-only signal | – | standard |
| M03 Training and adaptation | Pooled sessions, VN, FSA | Session-dependent evaluation (confirmed 3) | [[5]](#ref-5) (2011): 21.93% WER | ahead |
| M04 Use-time action | Cross-mode test, pooling | One mode per study (confirmed 3) | [[13]](#ref-13) (2020): 88.8 vs 3.6% WER | standard |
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

- "Session independent" overstates: the 87.1% uses the test session's own normalization vectors (Sec. 4.2, item 3), which the authors call "impractical"; enrollment variants give 84.7% (Table 3) and 51.0% on one channel (Table 4).
- As the authors state, feature-space adaptation ran only on single channels (Sec. 4.2), so no supervised enrollment adaptation is shown for seven channels.
- "Comparable word error rate reductions" to conventional ASR (Sec. 4.2) has no acoustic figure in the paper.
- The 73.8% cross-mode result is read as different muscle movement (Sec. 4.3), but mode is confounded with block (Sec. 3.1).
- Non-audible matching audible speech rests on S2 (99.8% vs 98.8%, Table 5), who had recorded non-audible sessions before (Sec. 4.1).
- "More than five electrodes" adding no gain (Sec. 5) comes from greedy selection scored on the same within-session data (Sec. 4.1, Table 1).

## What the field needs next

- M03: train on earlier days, test on later ones, with enrollment-only adaptation on all channels and chance stated.
- M04: same-mode tests across the block boundary, mode order counterbalanced.
- M05: rank electrodes by across-session accuracy.

## Questions for the authors

- Which data trained and tested the within-mode rows of Tables 5 and 6, and which mode came first?
- Is silence a test class, and what is chance?
- What is accuracy training on sessions I to III, testing on IV?
- Do the χ² tests treat pooled test tokens as independent?
- Were electrodes and features tuned on these speakers (§3.1, §3.2)?

## Appendix: literature search

**M03 emg-cross-session-recalibration.** Inclusion rule: surface-EMG speech decoders tested on a recording session not used for training (electrodes re-attached), classified by how the session shift is handled; same-recording or pooled random splits count as session-dependent; reviews and non-decoders excluded; versions once. Ledger counts (all years, published table, including later work): slot-filled 1,526 unique studies; pattern match 41 unique studies, of which the target is the earliest. At the target's time (prior = before 2005-05): 5 sEMG speech decoders; 3 read (confirmed): within-recording split 2, pooled multi-day random split 1, held-out session 0; 2 known only through the paper's own citations (its references 7 and 9). No earlier paper of the authors' group is in the ledger; the paper refers only to unreported earlier experiments (§3.1, §3.2); the group's ICASSP 2006 paper is [concurrent] and single-session. Counterexample hunt over the whole wiki full text: 713 full-text-only folders; none dated before the target is a decoder with a held-out-session test; recall sample of 30, none prior. Known-item recall 1.0 (3 of 3). Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[7]](#ref-7) [concurrent]; state of the art [[5]](#ref-5), [[6]](#ref-6).

**M04 overt-to-silent-transfer.** Inclusion rule: decoders trained only on overt speech and applied to silent speech without retraining, any signal; studies that also train on silent data count when they report an overt-only condition; whisper-to-normal acoustic transfer, perception-to-inner-speech transfer and reviews excluded; versions once. Ledger counts (published table, all years): slot-filled 5,595 unique studies; pattern match 33 unique studies; confirmed 23 unique studies, the earliest in 2009. Before 2005-05 in the setting of non-acoustic production signals: 0 confirmed; the 3 read priors each use one mode. Known-item recall 1.0. Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4); state of the art [[13]](#ref-13).

## References

Numbered by first citation. BibTeX in the same order and keys: [session-independent-non-audible-speech-recognition-using-surface-electromyography.bib](session-independent-non-audible-speech-recognition-using-surface-electromyography.bib).

1. <a id="ref-1"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
2. <a id="ref-2"></a>Chan, A. D. C., Englehart, K., Hudgins, B., Lovely, D. F. “Hidden Markov Model Classification of Myoelectric Signals in Speech.” *Proc. 23rd Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 2001, 1727-1730. doi:[10.1109/IEMBS.2001.1020550](https://doi.org/10.1109/IEMBS.2001.1020550). Conference version; the same title appeared in IEEE Engineering in Medicine and Biology Magazine 21 (2002), doi:10.1109/MEMB.2002.1044184 [wiki: dtic-ada410037](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/dtic-ada410037/article.md)
3. <a id="ref-3"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Speech Recognition Using EMG; Mime Speech Recognition.” *Proc. Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524). [wiki: isca-manabe03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-manabe03_eurospeech/article.md)
4. <a id="ref-4"></a>Jorgensen, C., Lee, D. D., Agabon, S. “Sub Auditory Speech Recognition Based on EMG Signals.” *Proc. International Joint Conference on Neural Networks (IJCNN 2003)*, 2003, 3128-3133. doi:[10.1109/IJCNN.2003.1224072](https://doi.org/10.1109/IJCNN.2003.1224072). Author copy: NASA NTRS 20030018896, titled "Sub Auditory Speech Recognition based on EMG/EPG Signals"
5. <a id="ref-5"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2011)*, 2011, 295-300. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). [later] [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
6. <a id="ref-6"></a>Xu, X., Dong, M., Yan, Y., Wang, C., Jiao, Y., Chen, J. “AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.21436](https://doi.org/10.48550/arXiv.2609.21436). arXiv:[2609.21436](https://arxiv.org/abs/2609.21436). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat) [wiki: arxiv-2609.21436](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.21436/article.md)
7. <a id="ref-7"></a>Betts, B. J., Jorgensen, C. “Small Vocabulary Recognition Using Surface Electromyography in an Acoustically Harsh Environment.” *NASA Technical Memorandum NASA/TM-2005-213471*, 2005. <https://ntrs.nasa.gov/citations/20050242013> [concurrent]
8. <a id="ref-8"></a>Wagner, C., Schaffer, P., Amini Digehsara, P., Bärhold, M., Plettemeier, D., Birkholz, P. “Silent speech command word recognition using stepped frequency continuous wave radar.” *Scientific Reports*, 2022, 12, 4192. doi:[10.1038/s41598-022-07842-9](https://doi.org/10.1038/s41598-022-07842-9). [later] [wiki: pmc-8913675-sfcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8913675-sfcw-radar/article.md) [wiki: doi-10.1038-s41598-022-07842-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-07842-9/article.md)
9. <a id="ref-9"></a>Zhou, J., Cao, Z., Duan, Y., Barkley, C., Leong, D., Jiang, X., et al. “Pretraining Large Brain Language Model for Active BCI: Silent Speech.” *Proceedings of the 33rd ACM International Conference on Multimedia*, 2025, 5883-5892. doi:[10.1145/3746027.3754810](https://doi.org/10.1145/3746027.3754810). arXiv:[2504.21214](https://arxiv.org/abs/2504.21214). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pretraining-large-brain-language-model-for-active-bci-silent-speech) [wiki: arxiv-2504.21214](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.21214/article.md)
10. <a id="ref-10"></a>Inoue, M., Sato, M., Tomeoka, K., Nah, N., Hatakeyama, E., Arulkumaran, K., et al. “A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations.” *Proc. Interspeech 2025*, 2025, 5603–5607. doi:[10.21437/Interspeech.2025-1183](https://doi.org/10.21437/Interspeech.2025-1183). arXiv:[2506.13835](https://arxiv.org/abs/2506.13835). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations) [wiki: arxiv-2506.13835](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.13835/article.md) [wiki: isca-inoue25b-eegemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b-eegemg/article.md) [wiki: isca-inoue25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b_interspeech/article.md)
11. <a id="ref-11"></a>Meier, F., Spacone, G., Frey, S., Benini, L., Cossettini, A. “A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband.” *2025 IEEE SENSORS*, 2025. doi:[10.1109/SENSORS59705.2025.11330464](https://doi.org/10.1109/SENSORS59705.2025.11330464). arXiv:[2509.21964](https://arxiv.org/abs/2509.21964). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband) [wiki: arxiv-2509.21964](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.21964/article.md)
12. <a id="ref-12"></a>Spacone, G., Frey, S., Pollo, G., Burrello, A., Jahier Pagliari, D., Kartsch, V., et al. “SilentWear: an Ultra-Low Power Wearable System for EMG-based Silent Speech Recognition.” *arXiv preprint (IEEE Sensors Journal format)*, 2026. doi:[10.48550/arXiv.2603.02847](https://doi.org/10.48550/arXiv.2603.02847). arXiv:[2603.02847](https://arxiv.org/abs/2603.02847). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silentwear-an-ultra-low-power-wearable-system-for-emg-based-silent-speech-recognition) [wiki: arxiv-2603.02847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.02847/article.md)
13. <a id="ref-13"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proc. 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521-5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md)

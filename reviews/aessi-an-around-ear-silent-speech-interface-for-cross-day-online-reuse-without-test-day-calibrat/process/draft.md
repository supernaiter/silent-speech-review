# AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration

Xu, X., Dong, M., Yan, Y., Wang, C., Jiao, Y., Chen, J. · arXiv preprint · 2026 · [arXiv:2609.21436](https://arxiv.org/abs/2609.21436)

## Verdict

AESSI [[1]](#ref-1) changes how a decoder survives electrode reapplication without test-day data (M03) and how that reuse is tested (M12). Both are standard across signals: 16 of 17 prior decoders in the filtered population score a later session with a model from the user's own earlier sessions (Appendix), pooled multi-user pretraining scored zero-shot on new-day data precedes it [[2]](#ref-2), and intracranial speech BCIs already run frozen models live on later days [[3]](#ref-3). Among the 8 non-invasive prior decoders only the intraoral SilentSpeller tests live on a later day [[4]](#ref-4), so AESSI is the only skin-electrode decoder in that population to do so (Appendix). The 98.00% live figure does not confirm the 92.24% holdout, because the live models were retrained on the held-out sessions with one seed (§3.11). The 50.57-point baseline margin is confounded by untuned baselines without augmentation or MCRP, and the four-branch decoder (M06) is standard.

## Against the field, component by component

### M03 Training and calibration: reuse without test-day data

**Usual approach:** 16 of the 17 prior decoders scored on a later session with no labels from it train on one user's own earlier sessions only (pattern match, filtered; Appendix), from session-independent EMG recognizers [[5]](#ref-5) to single-participant implants [[6]](#ref-6). AESSI adds 41 other-user sessions at sampling weight 1 against 8 for personal data, plus MCRP, a masked student regressing a frozen teacher.

**State of the art:** Metzger et al. (2023), 96.8% over 19 later sessions with the classifier frozen at day 40 (26 NATO code words plus hand-motor targets, ECoG, one participant) [[3]](#ref-3). The best non-invasive prior is 54±7% leave-one-session-out on 8 silent words from one volunteer [[7]](#ref-7); the [concurrent] SilentWear reaches 59.3±2.2% on 8 silent commands [[8]](#ref-8). AESSI's 92.24% (25 sentences, six participants, three seeds) leads non-invasive values, with a different vocabulary and pool.

Pooling is the paper's best-supported result: with one personal session, population data raise accuracy from 13.29% to 73.62%, with two from 35.07% to 88.58%, and with none the pipeline still gives 68.44% (§4.3). Inoue et al. already pretrained on many participants and scored new-day data zero-shot before calibrating [[2]](#ref-2); AESSI adds the controlled sweep. MCRP lifts 74.16% to 89.67% without augmentation (§4.2) but is never tested on a within-session split, so its link to session shift is open. The authors' earlier decoders are listening studies [[9]](#ref-9), [[10]](#ref-10). Verdict: standard.

### M12 Evaluation: live test on a later day

**Usual approach:** 7 of the 8 non-invasive prior decoders of the filtered population score the later session offline (pattern match; Appendix); live use of an earlier-trained model appears in 8 intracranial decoders and in SilentSpeller, whose seven participants reached 87% in live text entry with training collected days or months before [[4]](#ref-4). AlterEgo's continuous recognizer was tested live within the training session [[11]](#ref-11). AESSI adds a prospective live test 21 or more days later.

**State of the art:** Metzger et al. (2023), 96.8% over 19 later sessions, frozen classifier [[3]](#ref-3); Luo et al. (2023), 90.59% median over 35 online sessions on 6 commands without retraining [[6]](#ref-6). AESSI's 98.00% (245 of 250 trials, five participants) is in range, from one visit per person, not months.

The protocol is strictly online: fixed 3 s window, weights frozen before the visit (§3.11), unlike the [concurrent] around-ear system whose users completed 10 calibration runs on the test day [[12]](#ref-12). Verdict: standard; for skin electrodes it is the paper's strongest contribution.

### M06 Decoder: four-branch classifier (incidental)

**Usual approach:** Among 54 wearable silent-sentence studies (pattern match, mention counts), HMM decoding is named in 30 and whole-sentence classification in 1; for a closed set of 25, classifying the window is the natural choice, as in [[3]](#ref-3).

**State of the art:** Chen et al. (2023), 97.17% on 33 Chinese phrases with 256-channel HD-sEMG under a random 60/20/20 split [[13]](#ref-13); AESSI's held-out-session 92.24% is not comparable.

Each branch adds 0.13 to 0.58 points, and the authors claim none is important (§5.2). The like-for-like margin is sentence-only AESSI 74.16% against ATCNet 41.67% (Table 4), 32.49 points. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent articulation, Mandarin | Silent task | – | standard |
| M02 Training-only supervision | Sentence labels | Class labels | – | standard |
| M03 Training and adaptation | Own plus other users' sessions, MCRP | Own earlier sessions only (pattern match 16) | [[3]](#ref-3) (2023): 96.8%, frozen, ECoG | standard |
| M04 Use-time action | Silent, 3 s window | Silent articulation | – | standard |
| M05 Sensors | cEEGrid, 18 channels | Around-ear arrays | – | standard |
| M06 Processing and decoding | Four-branch classifier, 25 sentences | Sentence-as-class | [[13]](#ref-13) (2023): 97.17%, random split | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Sentence label | Class label | – | standard |
| M09 Confirmation | Space bar, 1/0 key | Keyboard | – | standard |
| M10 Correction | None | None | – | standard |
| M11 Reference construction | RANDOM.ORG targets, video | Cued targets | – | standard |
| M12 Evaluation | Holdout plus live test, 21+ days | Offline later session (non-invasive) (pattern match 7) | [[3]](#ref-3) (2023): 96.8%, 19 sessions | standard |
| M13 Device and cost | CPU 31.70 ms | Latency | – | standard |

## Where the claims outrun the evidence

- "98.0% overall accuracy ... support online reuse" (Abstract): live models include the LODO session and seed 42 only (§3.11); no LODO-model replay of the live trials is given (§4.5).
- Baselines get no augmentation, MCRP or tuning (§3.8, Appendix A), and InoueNet loses audio embeddings, mora supervision and pretraining; the authors concede the gaps may reflect this (§5.3).
- "Cross-day" has no interval: Table 2 gives session counts and rooms (27 shielded, 17 meeting), not days between sessions.
- The mixed signal is not separated by source, and fixation cannot exclude non-articulatory movement (§5.7); jaw EMG is the likely carrier (inference).
- No confidence interval or test accompanies baseline or live results (§4.1, §4.5).

## What the field needs next

- M12: repeated live sessions over weeks with models frozen at a fixed cut-off, reporting decay as Luo et al. did [[6]](#ref-6).
- M03: MCRP on within- and cross-session splits, with the pool truncated at each target date.
- M05: jaw, eye and scalp reference channels to identify the signal source.

## Questions for the authors

- How many days separate each target's historical and held-out sessions, and in which room?
- What do the LODO models score on the 250 live recordings?
- Does MCRP help within-session splits as much?
- How do baselines score with MCRP added?

## Appendix: literature search

- M12, topic "online-later-day-test-without-test-day-data". Inclusion rule: speech or language decoders (any signal) evaluated on a session or day later than all training data with no labeled data from the test day, classified as online or offline; reviews, non-speech BCIs, datasets, same-session tests and calls for such tests excluded; versions once; works within six months of 2026-09 are concurrent. Ledger counts: slot-filled 6,960 unique studies; pattern match 56 unique studies (66 folders) plus 239 full-text-only folders. Filtered population (one population for M03 and M12, merged with the 41 candidates of the M03 topic and the target's reference list): 17 prior decoders, 9 online (8 ECoG or intracortical, 1 electropalatography) and 8 offline (7 non-invasive, 1 intracortical); non-invasive online 1 of 8; 4 concurrent works excluded. Usual design: offline later-session test, 7 of 8 non-invasive (pattern match). Read in full: [[3]](#ref-3), [[6]](#ref-6), [[4]](#ref-4) (added from the target's reference list), [[11]](#ref-11), [[12]](#ref-12). Known-item recall 1.0 (3 known items).
- M03, topic "emg-cross-session-recalibration" (published table, reused). Inclusion rule: surface-EMG speech decoders tested on a session not used for training, classified by how the session shift is handled. Ledger counts: slot-filled 1,526 unique studies; pattern match 41 unique studies. Published all-years mention counts over the 41 (target included): unsupervised or feature-space adaptation 11, supervised new-session fine-tuning 5, no-recalibration wording 3. At the target's time, filtered population above: own-user training only 16 of 17, pooled other users 1. Read in full: [[5]](#ref-5), [[7]](#ref-7), [[2]](#ref-2), [[8]](#ref-8). Known-item recall 1.0 (5 known items).
- M06, topic "wearable-silent-sentence-decoding" (published table, reused). Inclusion rule: sentence or phrase recognition from silent articulation with body-worn non-video sensors, by decoder type. Ledger counts: slot-filled 7,345 unique studies; pattern match 54 unique studies; all-years mention counts: HMM 30, CTC 16, attention sequence-to-sequence 9, whole-sentence classification 1. State of the art read: [[13]](#ref-13). Known-item recall 1.0.
- Same group: the authors' earlier decoders are listening studies [[9]](#ref-9), [[10]](#ref-10).

## References

Numbered by first citation. BibTeX in the same order and keys: [aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat.bib](aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat.bib).

1. <a id="ref-1"></a>Xu, X., Dong, M., Yan, Y., Wang, C., Jiao, Y., Chen, J. “AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration.” *arXiv preprint*, 2026. arXiv:[2609.21436](https://arxiv.org/abs/2609.21436). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat) [wiki: arxiv-2609.21436](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.21436/article.md)
2. <a id="ref-2"></a>Inoue, M., Sato, M., Tomeoka, K., Nah, N., Hatakeyama, E., Arulkumaran, K., et al. “A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations.” *Interspeech 2025*, 2025, 5603-5607. doi:[10.21437/Interspeech.2025-1183](https://doi.org/10.21437/Interspeech.2025-1183). arXiv:[2506.13835](https://arxiv.org/abs/2506.13835). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations) [wiki: arxiv-2506.13835](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.13835/article.md) [wiki: isca-inoue25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b_interspeech/article.md) [wiki: isca-inoue25b-eegemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b-eegemg/article.md)
3. <a id="ref-3"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620(7976), 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md) [wiki: pmc-10826467-avatarnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10826467-avatarnp/article.md)
4. <a id="ref-4"></a>Kimura, N., Gemicioglu, T., Womack, J., Li, R., Zhao, Y., Bedri, A., et al. “SilentSpeller: Towards mobile, hands-free, silent speech text entry using electropalatography.” *CHI Conference on Human Factors in Computing Systems*, 2022, 1-19. doi:[10.1145/3491102.3502015](https://doi.org/10.1145/3491102.3502015). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silentspeller) [wiki: doi-10.1145-3491102.3502015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3491102.3502015/article.md)
5. <a id="ref-5"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2011)*, 2011, 295-300. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
6. <a id="ref-6"></a>Luo, S., Angrick, M., Coogan, C., Candrea, D. N., Wyse-Sookoo, K., Shah, S., et al. “Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months.” *Advanced Science*, 2023, 10(35), 2304853. doi:[10.1002/advs.202304853](https://doi.org/10.1002/advs.202304853). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stable-decoding-from-a-speech-bci-enables-control-for-an-individual-with-als) [wiki: doi-10.1002-advs.202304853](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-advs.202304853/article.md) [wiki: pmc-10724434-stablebci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10724434-stablebci/article.md)
7. <a id="ref-7"></a>Meier, F., Spacone, G., Frey, S., Benini, L., Cossettini, A. “A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband.” *2025 IEEE SENSORS*, 2025, 1-4. doi:[10.1109/SENSORS59705.2025.11330464](https://doi.org/10.1109/SENSORS59705.2025.11330464). arXiv:[2509.21964](https://arxiv.org/abs/2509.21964). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband) [wiki: arxiv-2509.21964](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.21964/article.md)
8. <a id="ref-8"></a>Spacone, G., Frey, S., Pollo, G., Burrello, A., Jahier Pagliari, D., Kartsch, V., et al. “SilentWear: an Ultra-Low Power Wearable System for EMG-based Silent Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2603.02847](https://arxiv.org/abs/2603.02847). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silentwear-an-ultra-low-power-wearable-system-for-emg-based-silent-speech-recognition) [wiki: arxiv-2603.02847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.02847/article.md)
9. <a id="ref-9"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *arXiv preprint*, 2023. arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
10. <a id="ref-10"></a>Yan, Y., Xu, X., Zhu, H., Tian, P., Ge, Z., Wu, X., et al. “Auditory Attention Decoding in Four-Talker Environment with EEG.” *Interspeech 2024*, 2024, 432-436. doi:[10.21437/Interspeech.2024-739](https://doi.org/10.21437/Interspeech.2024-739). [wiki: isca-yan24b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yan24b_interspeech/article.md)
11. <a id="ref-11"></a>Wadkins, E. J. “A Continuous Silent Speech Recognition System for AlterEgo, a Silent Speech Interface.” *Massachusetts Institute of Technology*, 2019. <https://dspace.mit.edu/handle/1721.1/123121> [wiki: oa-W2992647453](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2992647453/article.md)
12. <a id="ref-12"></a>Inoue, M., Hatakeyama, E., Kita, Y., Sasai, S. “Large-scale training data enhances silent speech decoding with around-ear EEG.” *Journal of Neural Engineering*, 2026, 23(2), 026027. doi:[10.1088/1741-2552/ae54d0](https://doi.org/10.1088/1741-2552/ae54d0). [concurrent] [wiki: doi-10.1088-1741-2552-ae54d0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ae54d0/article.md)
13. <a id="ref-13"></a>Chen, X., Zhang, X., Chen, X., Chen, X. “Decoding Silent Speech Based on High-Density Surface Electromyogram Using Spatiotemporal Neural Network.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2023, 31, 2069-2078. doi:[10.1109/TNSRE.2023.3266299](https://doi.org/10.1109/TNSRE.2023.3266299). [wiki: tnsre-3266299-hdsemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/tnsre-3266299-hdsemg/article.md) [wiki: doi-10.1109-tnsre.2023.3266299](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2023.3266299/article.md)

# AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration

Xu, X., Dong, M., Yan, Y., Wang, C., Jiao, Y., Chen, J. · arXiv preprint · 2026 · [arXiv:2609.21436](https://arxiv.org/abs/2609.21436)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent articulation, Mandarin | Silent task |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Sentence labels | Class labels |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Own plus other users' sessions, MCRP | Own earlier sessions only | 24 of 26 | ● Standard (Departs from own-user design; pooling has priors.) |
| M04 Use-time act | Silent, 3 s window | Silent articulation |  | ● Standard (Unchanged.) |
| M05 Sensing | cEEGrid, 18 channels | Around-ear arrays |  | ● Standard (Unchanged; sources not separated.) |
| M06 Decoding | Four-branch classifier, 25 sentences | HMM named (30 of 54 mentions) |  | ● Standard (Departs from HMM; branches add at most 0.58 points.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed set.) |
| M08 Output | Sentence label | Class label |  | ● Standard (Unchanged.) |
| M09 Confirmation | Space bar, 1/0 key | Keyboard |  | ● Standard (Authors name the gap.) |
| M10 Correction | None | None |  | ● Standard (Authors name the gap.) |
| M11 Eval reference | RANDOM.ORG targets, video | Cued targets |  | ● Standard (Independent targets.) |
| M12 Evaluation | Holdout plus live test, 21+ days | Offline later session (non-invasive) | 16 of 17 | ● Standard (Departs from offline testing; live reuse has 9 priors.) |
| M13 Hardware & limits | CPU 31.70 ms | Latency |  | ● Standard (Unchanged.) |

</details>

## Verdict

AESSI [[1]](#ref-1) changes how a decoder survives electrode reapplication without test-day data (M03) and how that reuse is tested (M12). It departs from the usual design on both: 24 of 26 prior decoders in the filtered population use only the user's own sessions, and 16 of 17 non-invasive ones test the later session offline (Appendix). Both are standard because priors already did each: pooled multi-participant pretraining before a later-session test [[2]](#ref-2), [[3]](#ref-3), and frozen models run live on later days in intracranial BCIs [[4]](#ref-4) and the intraoral SilentSpeller [[5]](#ref-5). The live test scores a different model (all history including the held-out session, seed 42), so its 98.00% cannot validate the 92.24% holdout (§3.11). The 50.57-point baseline margin rests on baselines without augmentation, MCRP or tuning; the four-branch decoder (M06) is standard.

## Against the field, component by component

### M03 Training and calibration: reuse without test-day data

**Usual approach:** 24 of 26 prior decoders scored on an unseen session train on one user's own sessions only (pattern match, filtered; Appendix), from session-independent EMG [[6]](#ref-6) to radar [[7]](#ref-7) and implants [[8]](#ref-8). AESSI adds 34–41 other-user sessions at sampling weight 1 against 8 for personal data, plus MCRP, a masked student regressing a frozen teacher.

**State of the art:** Metzger et al. (2023), 96.8% over 19 later sessions with the classifier frozen at day 40 (26 NATO code words plus hand-motor targets, ECoG, one participant) [[4]](#ref-4). The best non-invasive prior is 88.87% inter-session on 50 radar-sensed words, two speakers, offline, chance 2% [[7]](#ref-7); AESSI's 92.24% is on 25 sentences, chance 4%, six participants, three seeds: higher, on a different task.

Pooling is the best-supported result: with one personal session, population data lift accuracy from 13.29% to 73.62%, with two from 35.07% to 88.58%, and with none 68.44% (§4.3). Inoue et al. scored pooled pretraining zero-shot on new-day data [[2]](#ref-2), and Zhou et al. pretrained on unlabeled EEG from 12 participants before a held-out-session test [[3]](#ref-3); AESSI adds the controlled sweep. MCRP follows data2vec-style self-distillation, as the authors cite (§3.5), and lifts 74.16% to 89.67% without augmentation (§4.2), but is never tested on a within-session split, so its link to session shift is open. Verdict: standard.

### M12 Evaluation: live test on a later day

**Usual approach:** 16 of 17 non-invasive prior decoders of the filtered population score the later session offline (pattern match; Appendix). Live use of an earlier-trained model appears in 8 intracranial decoders and in SilentSpeller: seven participants reached 87% text-entry accuracy (1 − TER) on cued phrases with a word bigram, training collected days or months before [[5]](#ref-5). AlterEgo's recognizer was tested live within the training session [[9]](#ref-9).

**State of the art:** Metzger et al. (2023), 96.8% over 19 later sessions, frozen classifier [[4]](#ref-4); Luo et al. (2023), 90.59% median over 35 online sessions on 6 commands without retraining [[8]](#ref-8). AESSI's 98.00% (245 of 250 trials, five participants, 25 classes) is in range, from one visit, not months.

The protocol is strictly online: fixed 3 s window, weights frozen before the visit at least 21 days later (§3.11), unlike the [concurrent] around-ear system whose users completed 10 calibration runs on the test day [[10]](#ref-10). MindSpeak (EEG) paired a date-separated holdout with a real-time prototype (target §2.2) [[11]](#ref-11); no scored live later-day test is reported for it, so AESSI is the only skin-electrode decoder in the Appendix population with one. Verdict: standard.

### M06 Decoder: four-branch classifier (incidental)

**Usual approach:** Among 54 wearable silent-sentence studies (pattern match, all-years mention counts), HMM decoding is named in 30 and whole-sentence classification in 1; AESSI's window classifier departs from the HMM norm.

**State of the art:** Chen et al. (2023), 97.17% on 33 Chinese phrases with 256-channel HD-sEMG under a random 60/20/20 split [[12]](#ref-12).

Each branch adds 0.13 to 0.58 points, and the authors decline to claim any branch is important (§5.2). The like-for-like margin is sentence-only AESSI 74.16% against ATCNet 41.67% (Table 4), 32.49 points. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent articulation, Mandarin | Silent task | – | standard |
| M02 Training-only supervision | Sentence labels | Class labels | – | standard |
| M03 Training and adaptation | Own plus other users' sessions, MCRP | Own earlier sessions only (pattern match 24) | [[4]](#ref-4) (2023): 96.8%, frozen, ECoG | standard |
| M04 Use-time action | Silent, 3 s window | Silent articulation | – | standard |
| M05 Sensors | cEEGrid, 18 channels | Around-ear arrays | – | standard |
| M06 Processing and decoding | Four-branch classifier, 25 sentences | HMM named (30 of 54 mentions) | [[12]](#ref-12) (2023): 97.17%, random split | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Sentence label | Class label | – | standard |
| M09 Confirmation | Space bar, 1/0 key | Keyboard | – | standard |
| M10 Correction | None | None | – | standard |
| M11 Reference construction | RANDOM.ORG targets, video | Cued targets | – | standard |
| M12 Evaluation | Holdout plus live test, 21+ days | Offline later session (non-invasive) (pattern match 16) | [[4]](#ref-4) (2023): 96.8%, 19 sessions | standard |
| M13 Device and cost | CPU 31.70 ms | Latency | – | standard |

## Where the claims outrun the evidence

- "98.0% overall accuracy ... support online reuse" (Abstract): the live models add the held-out session and use seed 42 only (§3.11); no replay of the holdout models on the live trials is given (§4.5).
- Baselines get no augmentation, MCRP or tuning (§3.8, Appendix A), and InoueNet loses audio embeddings, mora supervision and pretraining; the authors concede only that task and adaptation mismatch may explain the gaps (§5.3).
- "Cross-day" has no interval: Table 2 gives session counts and rooms (27 shielded, 17 meeting), not days between sessions.
- The mixed signal is not separated by source, and fixation cannot exclude non-articulatory movement, as the authors state (§5.7).
- No confidence interval or test accompanies baseline or live results (§4.1, §4.5).

## What the field needs next

- M12: repeated live sessions over weeks with models frozen at a fixed cut-off, reporting decay as Luo et al. did [[8]](#ref-8).
- M03: MCRP on within- and cross-session splits, with the pool truncated at each target date.
- M05: jaw, eye and scalp reference channels to identify the signal source.

## Questions for the authors

- How many days separate each target's historical and held-out sessions, and in which room?
- What do the holdout models score on the 250 live recordings?
- Does MCRP help within-session splits as much?
- How do baselines score with MCRP added?

## Appendix: literature search

- M12, topic "online-later-day-test-without-test-day-data". Inclusion rule: speech-production decoders (any signal) evaluated on a session not used for training with no labeled data from it, classified as online or offline; reviews, non-speech BCIs, perception studies, datasets, same-session or random splits and test-day calibration excluded; versions once; works within six months of 2026-09 are concurrent. Ledger counts: slot-filled 6,960 unique studies; pattern match 56 unique studies (66 folders) plus 239 full-text-only folders. Filtered population (one population for M03 and M12, covering this topic's candidates, the 41 candidates of the M03 topic with a decision for each, and the target's reference list): 26 prior decoders, 9 online (8 ECoG or intracortical, 1 electropalatography) and 17 offline (16 non-invasive, 1 intracortical); non-invasive online 1 of 17; 4 concurrent works excluded. Usual design: offline later-session test, 16 of 17 non-invasive (pattern match). From the target's reference list: SilentSpeller [[5]](#ref-5) and the Gaddy 2022 thesis (four held-out sessions on different days, offline) are counted; MindSpeak [[11]](#ref-11) is not openly available and is not counted. Read in full: [[4]](#ref-4), [[8]](#ref-8), [[5]](#ref-5), [[9]](#ref-9), [[10]](#ref-10). Known-item recall 1.0 (3 known items).
- M03, topic "emg-cross-session-recalibration". Inclusion rule: surface-EMG speech decoders tested on a session not used for training, classified by how the session shift is handled. Ledger counts: slot-filled 1,526 unique studies; pattern match 41 unique studies. All-years mention counts over the 41 (target included): unsupervised or feature-space adaptation 11, supervised new-session fine-tuning 5, no-recalibration wording 3. At the target's time, filtered population above: own-user training only 24 of 26, pooled other participants 2. Read in full: [[6]](#ref-6), [[13]](#ref-13), [[2]](#ref-2), [concurrent] [[14]](#ref-14), [[7]](#ref-7), [[3]](#ref-3). Known-item recall 1.0 (5 known items).
- M06, topic "wearable-silent-sentence-decoding". Inclusion rule: sentence or phrase recognition from silent articulation with body-worn non-video sensors, by decoder type. Ledger counts: slot-filled 7,345 unique studies; pattern match 54 unique studies; all-years mention counts: HMM 30, CTC 16, attention sequence-to-sequence 9, whole-sentence classification 1. State of the art read: [[12]](#ref-12). Known-item recall 1.0.
- Same group: earlier decoders are listening studies [[15]](#ref-15), [[16]](#ref-16); an EEG methods paper on temporal autocorrelation and within-session splits [[17]](#ref-17) underpins the paper's cross-session argument (§2.2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Xu, X., Dong, M., Yan, Y., Wang, C., Jiao, Y., Chen, J. “AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration.” *arXiv preprint*, 2026. arXiv:[2609.21436](https://arxiv.org/abs/2609.21436). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat) [wiki: arxiv-2609.21436](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.21436/article.md)
2. <a id="ref-2"></a>Inoue, M., Sato, M., Tomeoka, K., Nah, N., Hatakeyama, E., Arulkumaran, K., et al. “A Silent Speech Decoding System from EEG and EMG with Heterogenous Electrode Configurations.” *Interspeech 2025*, 2025, 5603-5607. doi:[10.21437/Interspeech.2025-1183](https://doi.org/10.21437/Interspeech.2025-1183). arXiv:[2506.13835](https://arxiv.org/abs/2506.13835). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-silent-speech-decoding-system-from-eeg-and-emg-with-heterogenous-electrode-configurations) [wiki: arxiv-2506.13835](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.13835/article.md) [wiki: isca-inoue25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b_interspeech/article.md) [wiki: isca-inoue25b-eegemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-inoue25b-eegemg/article.md)
3. <a id="ref-3"></a>Zhou, J., Cao, Z., Duan, Y., Barkley, C., Leong, D., Jiang, X., et al. “Pretraining Large Brain Language Model for Active BCI: Silent Speech.” *Proceedings of the 33rd ACM International Conference on Multimedia*, 2025, 5883-5892. doi:[10.1145/3746027.3754810](https://doi.org/10.1145/3746027.3754810). arXiv:[2504.21214](https://arxiv.org/abs/2504.21214). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pretraining-large-brain-language-model-for-active-bci-silent-speech) [wiki: arxiv-2504.21214](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.21214/article.md)
4. <a id="ref-4"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620(7976), 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md) [wiki: pmc-10826467-avatarnp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10826467-avatarnp/article.md)
5. <a id="ref-5"></a>Kimura, N., Gemicioglu, T., Womack, J., Li, R., Zhao, Y., Bedri, A., et al. “SilentSpeller: Towards mobile, hands-free, silent speech text entry using electropalatography.” *CHI Conference on Human Factors in Computing Systems*, 2022, 1-19. doi:[10.1145/3491102.3502015](https://doi.org/10.1145/3491102.3502015). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silentspeller) [wiki: doi-10.1145-3491102.3502015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3491102.3502015/article.md)
6. <a id="ref-6"></a>Wand, M., Schultz, T. “Session-Independent EMG-Based Speech Recognition.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2011)*, 2011, 295-300. doi:[10.5220/0003169702950300](https://doi.org/10.5220/0003169702950300). [wiki: doi-10.5220-0003169702950300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003169702950300/article.md)
7. <a id="ref-7"></a>Wagner, C., Schaffer, P., Amini Digehsara, P., Bärhold, M., Plettemeier, D., Birkholz, P. “Silent speech command word recognition using stepped frequency continuous wave radar.” *Scientific Reports*, 2022, 12, 4192. doi:[10.1038/s41598-022-07842-9](https://doi.org/10.1038/s41598-022-07842-9). [wiki: pmc-8913675-sfcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8913675-sfcw-radar/article.md) [wiki: doi-10.1038-s41598-022-07842-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-07842-9/article.md)
8. <a id="ref-8"></a>Luo, S., Angrick, M., Coogan, C., Candrea, D. N., Wyse-Sookoo, K., Shah, S., et al. “Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months.” *Advanced Science*, 2023, 10(35), 2304853. doi:[10.1002/advs.202304853](https://doi.org/10.1002/advs.202304853). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stable-decoding-from-a-speech-bci-enables-control-for-an-individual-with-als) [wiki: doi-10.1002-advs.202304853](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-advs.202304853/article.md) [wiki: pmc-10724434-stablebci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10724434-stablebci/article.md)
9. <a id="ref-9"></a>Wadkins, E. J. “A Continuous Silent Speech Recognition System for AlterEgo, a Silent Speech Interface.” *Massachusetts Institute of Technology*, 2019. <https://dspace.mit.edu/handle/1721.1/123121> [wiki: oa-W2992647453](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2992647453/article.md)
10. <a id="ref-10"></a>Inoue, M., Hatakeyama, E., Kita, Y., Sasai, S. “Large-scale training data enhances silent speech decoding with around-ear EEG.” *Journal of Neural Engineering*, 2026, 23(2), 026027. doi:[10.1088/1741-2552/ae54d0](https://doi.org/10.1088/1741-2552/ae54d0). [concurrent] [wiki: doi-10.1088-1741-2552-ae54d0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ae54d0/article.md)
11. <a id="ref-11"></a>Zhou, J., Leong, D., Cao, Z., Do, T., Liang, S., Jung, T., et al. “MindSpeak: A Real-Time BCI System for Silent Speech.” *Proceedings of the 33rd ACM International Conference on Multimedia*, 2025, 13549-13551. doi:[10.1145/3746027.3754486](https://doi.org/10.1145/3746027.3754486).
12. <a id="ref-12"></a>Chen, X., Zhang, X., Chen, X., Chen, X. “Decoding Silent Speech Based on High-Density Surface Electromyogram Using Spatiotemporal Neural Network.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2023, 31, 2069-2078. doi:[10.1109/TNSRE.2023.3266299](https://doi.org/10.1109/TNSRE.2023.3266299). [wiki: tnsre-3266299-hdsemg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/tnsre-3266299-hdsemg/article.md) [wiki: doi-10.1109-tnsre.2023.3266299](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2023.3266299/article.md)
13. <a id="ref-13"></a>Meier, F., Spacone, G., Frey, S., Benini, L., Cossettini, A. “A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband.” *2025 IEEE SENSORS*, 2025, 1-4. doi:[10.1109/SENSORS59705.2025.11330464](https://doi.org/10.1109/SENSORS59705.2025.11330464). arXiv:[2509.21964](https://arxiv.org/abs/2509.21964). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-parallel-ultra-low-power-silent-speech-interface-based-on-a-wearable-fully-dry-emg-neckband) [wiki: arxiv-2509.21964](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.21964/article.md)
14. <a id="ref-14"></a>Spacone, G., Frey, S., Pollo, G., Burrello, A., Jahier Pagliari, D., Kartsch, V., et al. “SilentWear: an Ultra-Low Power Wearable System for EMG-based Silent Speech Recognition.” *arXiv preprint*, 2026. arXiv:[2603.02847](https://arxiv.org/abs/2603.02847). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silentwear-an-ultra-low-power-wearable-system-for-emg-based-silent-speech-recognition) [wiki: arxiv-2603.02847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.02847/article.md)
15. <a id="ref-15"></a>Wang, B., Xu, X., Zhang, L., Xiao, B., Wu, X., Chen, J. “Semantic reconstruction of continuous language from MEG signals.” *arXiv preprint*, 2023. arXiv:[2309.07701](https://arxiv.org/abs/2309.07701). [wiki: arxiv-2309.07701](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.07701/article.md)
16. <a id="ref-16"></a>Yan, Y., Xu, X., Zhu, H., Tian, P., Ge, Z., Wu, X., et al. “Auditory Attention Decoding in Four-Talker Environment with EEG.” *Interspeech 2024*, 2024, 432-436. doi:[10.21437/Interspeech.2024-739](https://doi.org/10.21437/Interspeech.2024-739). [wiki: isca-yan24b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yan24b_interspeech/article.md)
17. <a id="ref-17"></a>Xu, X., Wang, B., Xiao, B., Niu, Y., Wang, Y., Wu, X., et al. “The impacts of temporal autocorrelations on EEG decoding.” *Biomedical Signal Processing and Control*, 2026, 113, 108783. doi:[10.1016/j.bspc.2025.108783](https://doi.org/10.1016/j.bspc.2025.108783).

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
- [`components/M06/wearable-silent-sentence-decoding.csv`](../../components/M06/wearable-silent-sentence-decoding.csv): M06 topic "wearable-silent-sentence-decoding", every candidate paper with its decision (7345 slot-filled, 54 pattern match, usual design in 30, 6 read in full)
- [`components/M12/online-later-day-test-without-test-day-data.csv`](../../components/M12/online-later-day-test-without-test-day-data.csv): M12 topic "online-later-day-test-without-test-day-data", every candidate paper with its decision (6960 slot-filled, 56 pattern match, usual design in 16, 6 read in full)


## More reviews in Surface EMG

- [A 1000-hour EEG-EMG-audio dataset of Japanese speech production](../a-1000-hour-eeg-emg-audio-dataset-of-japanese-speech-production/) (2026). A 1020-hour EEG-EMG-audio dataset of Japanese overt speech from three participants, with signal-quality and physiological validation but no decoding benchmarks.
- [Affect Decoding in Phonated and Silent Speech Production from Surface EMG](../affect-decoding-in-phonated-and-silent-speech-production-from-surface-emg/) (2026). Affect decoded from silent-articulation EMG, a design absent from 99 ledger studies (M08, ahead); it works within subject, nears chance across speakers, and is not separated from facial expression.
- [Comparison of sEMG Encoding Accuracy Across Speech Modes Using Articulatory and Phoneme Features](../comparison-of-semg-encoding-accuracy-across-speech-modes-using-articulatory-and-phoneme-features/) (2026). Applies an ECoG articulatory-versus-phoneme encoding comparison (Chartier 2018) to sEMG in three speech modes; the gain is small, mode contrasts are confounded, and no decoder is tested.
- [Cross-Modal Masking for Robust Silent Speech Synthesis Using sEMG and Lipreading](../cross-modal-masking-for-robust-silent-speech-synthesis-using-semg-and-lipreading/) (2026). Speech synthesis from fused sEMG and lip video is new to the ledger (M05, ahead); span masking (M03) adds a non-significant clean gain; seen speakers only (M12, behind).
- [CS-ETS: Chaos-Inspired Samba-Based EMG-To-Speech Synthesis with Nonlinear Chaotic Losses](../cs-ets-chaos-inspired-samba-based-emg-to-speech-synthesis-with-nonlinear-chaotic-losses/) (2026). Smaller chaos-inspired Samba-based EMG-to-speech model with nonlinear losses; WER improves modestly from 42.20% to 41.26% while parameters drop from 54.10M to 32.03M.
- [DarijaEEG: An EEG Corpus of Imagined and Articulated Speech in Moroccan Darija, with a Reproducible Decoding Benchmark](../darijaeeg-an-eeg-corpus-of-imagined-and-articulated-speech-in-moroccan-darija-with-a-reproducible-decoding-ben/) (2026). M12 ahead: held-out days, nested selection and a permutation null, combined in no prior study (Appendix); imagined words stay at the 8.13% bound. M04 standard; M05 behind (no EMG); M06 standard.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

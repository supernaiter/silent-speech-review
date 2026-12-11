# Rapid Calibration for Cross-Subject Imagined Speech Decoding Toward Restoring Communication

Sanae Belfrouh, Rahhal Errattahi, Fatima Zahra Salmam. Odyssey 2026: The Speaker and Language Recognition Workshop, pp. 144-150, 2026. [doi:10.21437/Odyssey.2026-21](https://doi.org/10.21437/Odyssey.2026-21)

## Verdict

At publication the headline, 53.71% five-class accuracy on BCI Competition 2020 Track 3 after pretraining on 14 subjects and calibrating on 60 trials per class of the fifteenth [[1]](#ref-1), was below the best: per-subject decoders on the same data had reached 59.47% with 48 training trials per class [[2]](#ref-2) and 82.6% on the released test trials [[3]](#ref-3), still the best on that partition today.
The paper changes training and adaptation (M03), and the design is standard: 3 of 17 earlier held-out-subject EEG imagined-speech decoders already calibrate on the new subject's labelled trials (Appendix), one of them on Track 3, where pooled pretraining was dropped as ineffective [[4]](#ref-4).
The main overreach is the conclusion that well-fitting pretrained models are better starting points for calibration: no decoder trained on the same calibration trials without pretraining is reported, and per-subject training with 56 trials per class reached 54.8% on the same data [[4]](#ref-4), level with 53.71%.
Zero-shot chance (19.43-21.37%) and the 33.7 pp gain over it hold (Sec. 3.1-3.2); a gain over plain per-subject training is not shown.
The correlation of source fit with calibrated accuracy (r = 0.94) rests on six configurations that change architecture, channel count and head size together, as the authors concede (Sec. 3.3, 4.1).

## Against the field, component by component

### M03 Training and adaptation: pooled pretraining, then calibration

**Usual approach:** Of 17 earlier EEG decoders of imagined, inner or covert speech tested on held-out subjects (Appendix), 13 test zero-shot, 3 calibrate on the held-out subject's labelled trials after training on others (Cooney et al. 2019 [[5]](#ref-5), as summarised in [[6]](#ref-6); [[4]](#ref-4); [[7]](#ref-7)) and 1 adapts normalisation statistics. The paper takes the calibration design and sweeps 5 to 300 calibration trials and seven methods, against a zero-shot baseline only.

**State of the art:** Without pooled pretraining, the best earlier Track 3 result with similar labelled data is 59.47% (2020; 48 trials per class, released validation trials) [[2]](#ref-2), 5.76 pp above the paper<!--calc-->. A [concurrent] study reports 91.37% after transfer from three other corpora, against 57.33% for its own subject-specific baselines, on a split it defines [[8]](#ref-8).

The deciding prior, which the paper does not cite, is Jiang et al. [[4]](#ref-4): on its own covert-word data, pretraining on other subjects then fine-tuning reached 34.7% and beat an ablation without pretraining (Sec. VI, Fig. 8), but on Track 3 the authors found pooled pretraining ineffective with 15 subjects and trained per subject, reaching 54.8 ± 9.1% (Suppl. Sec. G, Table VII). The paper's 53.71 ± 9.75% (Table 3) is 1.09 pp lower, inside one subject-level standard deviation<!--calc-->. Ko et al. [[7]](#ref-7) found the same order for binary detection: subject-dependent training at 0.817 beat 10% calibration at 0.781 (Table I). The paper's real addition is the low-budget curve, 28.69% at 8 and 34.91% at 16 trials per class (Sec. 3.2); whether pretraining lifts it is untested. Verdict: standard.

### M12 Evaluation: the reference a calibrated decoder must beat

**Usual approach:** Of 15 earlier Track 3 studies (Appendix), 5 train per subject only [[2]](#ref-2), [[9]](#ref-9), [[4]](#ref-4), 4 pool all participants, 1 tests held-out subjects zero-shot, and none reports pretraining then calibration on the held-out subject (Appendix). The paper scores trials left after random calibration sampling (Sec. 2.5).

**State of the art:** 82.6% on the released test trials, 10 per class, by the best 2020 competition entry, reported in 2022 [[3]](#ref-3); the paper reports nothing on that partition (Sec. 2.1).

Verdict: behind, against the best comparable work. A decoder trained only on the test subject's trials is reported by Lee et al. 2020 (59.47%), Lee et al. 2021 (48.10%) [[9]](#ref-9) and Jiang et al. 2025 (54.8%), all on these trials; the paper compares its 53.71% only with a binary speech-versus-idle result (Sec. 4.3). This undoes the conclusion of Sec. 5: without a no-pretraining start at each budget, the ranking shows which pretrained model calibrates best, not that pretraining helps.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Imagined words, 15 healthy subjects (Track 3) | Recorded imagined-speech trials | – | standard |
| M02 Training-only supervision | Word class labels | Class labels | – | standard |
| M03 Training and adaptation | Pretraining on 14 subjects; 7 calibration methods, 1-60 trials/class | Zero-shot held-out-subject testing (13) | [[2]](#ref-2) (2020): 59.47%, per subject, 48 trials/class | standard |
| M04 Use-time action | Imagined speech, 5 words or phrases | Imagined or overt speech | – | standard |
| M05 Sensors | 64-channel EEG; 14-channel Emotiv-montage subset | Scalp EEG | – | standard |
| M06 Processing and decoding | Topographic maps with 3D-CNN, CNN-LSTM or CNN-Transformer | CNN classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of 5 word classes | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | None | None | – | not applicable |
| M12 Evaluation | Random calibration sample; remainder scored; 5 seeds | Per-subject training only, held-out trials (5) | [[3]](#ref-3) (2022): 82.6%, released test trials | behind |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- "Rapid calibration recovers performance substantially" (Abstract; Sec. 5) is measured against zero-shot chance only; per-subject training on the same data reached 54.8% [[4]](#ref-4) and 59.47% [[2]](#ref-2).
- The authors call their own memorization-adaptation label an overstatement and name head size as an alternative cause (Sec. 4.1), yet the Conclusion (Sec. 5) turns the six-point correlation (Table 4) into a design rule.
- The 14-channel condition is a subset of the 64-channel research cap, not the Emotiv headset it is meant to stand for (Sec. 2.2), so the 15.3 pp CNN loss (Sec. 3.2) does not measure that headset.

## What the field needs next

- M03: at every budget, train the same network from scratch on the calibration trials alone; budgets of 1 to 16 trials per class decide whether pooled pretraining earns its place.
- M12: calibrate from the 70 released trials per class and score the released test trials, beside the 82.6% entry [[3]](#ref-3).
- M03: compare with Euclidean alignment and meta-learning, listed as not compared (Sec. 4.4).

## Questions for the authors

- What does a 3D-CNN trained from scratch on the same calibration trials reach at 1, 8, 16 and 60 trials per class?
- What does the best configuration score on the released Track 3 test trials?
- Was the 15% validation split of the pooled training set drawn by trial or by subject?

## Appendix: literature search

**M03 / imagined-speech-eeg-cross-subject-calibration.** Inclusion rule: EEG decoders or detectors of imagined, inner or covert speech that report accuracy on a subject whose labelled trials were not in the pooled training set, first public before 2025-12, each labelled zero-shot, calibration (fine-tuning or re-fitting on labelled trials of the test subject after training on other subjects) or unlabelled adaptation; per-subject training, participants pooled with a cross-trial split, recalibration of the same user, other signals (MEG, intracranial, EMG), listened or read speech, reviews and datasets without a decoder excluded; versions counted once; every work the target cites was decided. Counts: 1,526 unique studies with the training slot filled (slot-filled); 141 unique studies match the topic keywords in the main text; all 143 candidate titles decided, versions merged. Prior population: 17 studies (confirmed labels): zero-shot 13, calibration 3 (Cooney et al. 2019, outside the collection; Jiang et al. 2025; Ko et al. 2025), unlabelled adaptation 1 (MultiDiffNet 2025). Usual design: zero-shot held-out-subject testing, 13 of 17 (confirmed). Read in full at the passages holding the design and value: [[4]](#ref-4), [[7]](#ref-7), [[6]](#ref-6), [[2]](#ref-2), [[8]](#ref-8). Known-item recall 1.0 (4 of 4: the three held-out-subject works the target cites and the deciding prior). Chronology: prior before 2025-12, [concurrent] 2025-12 to 2026-12, target first public 2026-06 (Odyssey 2026 proceedings, no earlier version).

**M12 / bci2020-imagined-speech-benchmark.** Inclusion rule: decoder studies reporting five-class results on the 2020 International BCI Competition Track 3 imagined-speech data (15 subjects, 64-channel EEG), plus the organisers' review of the entries, labelled by training scope and trials scored; versions merged. Counts: 6,960 unique studies with the evaluation slot filled (slot-filled); 16 unique studies match the Track 3 keywords. Prior population: 15 studies (confirmed labels): per-subject training only 5 (Lee et al. 2020, Lee et al. 2021, Rousis et al. 2024, Alharbi and Alotaibi 2024, Jiang et al. 2025), participants pooled 4 (CBraMod 2024, CSBrain 2025, LEAF 2025, NeuroTTT 2025), protocol or subject scope not stated 4, competition entries on the released test trials 1, held-out subjects zero-shot 1 (Duraisamy et al. 2025); pooled pretraining then calibration on the held-out subject 0. Usual design: per-subject training only, 5 of 15 (confirmed). Read in full: [[3]](#ref-3), [[2]](#ref-2), [[9]](#ref-9), [[4]](#ref-4). Known-item recall 0.6 (3 of 5; Lee et al. 2021 and Jiang et al. 2025 added from reference lists); 0.33 over the three seed studies of the topic table.

## References

Numbered by first citation. BibTeX in the same order and keys: [rapid-calibration-for-cross-subject-imagined-speech-decoding-toward-restoring-communication.bib](rapid-calibration-for-cross-subject-imagined-speech-decoding-toward-restoring-communication.bib).

1. <a id="ref-1"></a>Belfrouh, S., Errattahi, R., Salmam, F. Z. “Rapid Calibration for Cross-Subject Imagined Speech Decoding Toward Restoring Communication.” *Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026, 144-150. doi:[10.21437/Odyssey.2026-21](https://doi.org/10.21437/Odyssey.2026-21). Target. [wiki: isca-belfrouh26-xcalib](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26-xcalib/article.md) [wiki: isca-belfrouh26_odyssey](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26_odyssey/article.md)
2. <a id="ref-2"></a>Lee, B., Kwon, B., Lee, D., Jeong, J. “Speech Imagery Classification using Length-Wise Training based on Deep Learning.” *arXiv preprint*, 2020. doi:[10.48550/arXiv.2012.03632](https://doi.org/10.48550/arXiv.2012.03632). arXiv:[2012.03632](https://arxiv.org/abs/2012.03632). Prior; per-subject Track 3 decoder. [wiki: arxiv-2012.03632](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.03632/article.md)
3. <a id="ref-3"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International Brain-Computer Interface Competition: A Review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Prior; Track 3 competition outcome. [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md) [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md)
4. <a id="ref-4"></a>Jiang, M., Ding, Y., Zhang, W., Teo, K. A. C., Fong, L., Zhang, S., et al. “Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2504.03762](https://doi.org/10.48550/arXiv.2504.03762). arXiv:[2504.03762](https://arxiv.org/abs/2504.03762). Prior; deciding prior for M03 and M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-covert-speech-from-eeg-using-a-functional-areas-spatio-temporal-transformer) [wiki: arxiv-2504.03762](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.03762/article.md)
5. <a id="ref-5"></a>Cooney, C., Folli, R., Coyle, D. “Optimizing Layers Improves CNN Generalization and Transfer Learning for Imagined Speech Decoding from EEG.” *2019 IEEE International Conference on Systems, Man and Cybernetics (SMC)*, 2019. doi:[10.1109/SMC.2019.8914246](https://doi.org/10.1109/SMC.2019.8914246). Prior; inter-subject transfer to a new subject.
6. <a id="ref-6"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9, 135371-135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Prior; summarises Cooney et al. 2019. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
7. <a id="ref-7"></a>Ko, B., Kim, S., Lee, S. “Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2511.13739](https://doi.org/10.48550/arXiv.2511.13739). arXiv:[2511.13739](https://arxiv.org/abs/2511.13739). Prior; cited by the target as [13]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/subject-independent-imagined-speech-detection-via-cross-subject-generalization-and-calibration) [wiki: arxiv-2511.13739](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.13739/article.md)
8. <a id="ref-8"></a>Duhair, H. T. M., mat Ibrahim, M. b., Alsayaydeh, J. A. J., Bacarra, R., Ahmed, A. H. “Progressive transfer learning Unifies Multi-Corpus EEG for robust and scalable Imagined-Speech decoding.” *Biomedical Signal Processing and Control*, 2026, 116, 109475. doi:[10.1016/j.bspc.2026.109475](https://doi.org/10.1016/j.bspc.2026.109475). Concurrent. [concurrent] [wiki: doi-10.1016-j.bspc.2026.109475](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.bspc.2026.109475/article.md)
9. <a id="ref-9"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Prior; per-subject Track 3 decoder. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)

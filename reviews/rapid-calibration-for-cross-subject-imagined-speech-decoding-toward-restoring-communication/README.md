# Rapid Calibration for Cross-Subject Imagined Speech Decoding Toward Restoring Communication

Sanae Belfrouh, Rahhal Errattahi, Fatima Zahra Salmam. Odyssey 2026: The Speaker and Language Recognition Workshop, pp. 144-150, 2026. [doi:10.21437/Odyssey.2026-21](https://doi.org/10.21437/Odyssey.2026-21)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Imagined words, 15 healthy subjects (Track 3) | Recorded imagined-speech trials |  | ● Standard (Competition data, unchanged.) |
| M02 Teacher signal | Word class labels | Class labels |  | ● Standard (Competition labels, unchanged.) |
| M03 Train / calibrate | Pretraining on 14 subjects; 7 calibration methods, 1-60 trials/class | Held-out-subject training | 13 of 18 | ● Standard (Four priors; level with 5-fold per-subject training (54.8%).) |
| M04 Use-time act | Imagined speech, 5 words or phrases | Imagined or overt speech |  | ● Standard (Competition task, unchanged.) |
| M05 Sensing | 64-channel EEG; 14-channel Emotiv-montage subset | Scalp EEG |  | ● Standard (14-channel set is a cap subset.) |
| M06 Decoding | Topographic maps with 3D-CNN, CNN-LSTM or CNN-Transformer | CNN classifier |  | ● Standard (Representation from Bashivan et al.; CNN leads at every budget.) |
| M07 Runtime aids | None | None |  | – Not applicable (No text output.) |
| M08 Output | One of 5 word classes | Class label |  | ● Standard (Competition classes, unchanged.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | None | None |  | – Not applicable (Cue-locked class labels; no acoustic reference.) |
| M12 Evaluation | Random calibration sample; remainder scored; 5 seeds | Track 3 evaluation | 5 of 15 | ▼ Behind (No per-subject reference on the same trials.) |
| M13 Hardware & limits | Offline | Offline |  | – Not applicable (Offline study.) |

</details>

## Verdict

At publication the headline, 53.71% five-class accuracy on BCI Competition 2020 Track 3 after pretraining on 14 subjects and calibrating on 60 trials per class of the fifteenth [[1]](#ref-1), was below the best: on the released test trials, per-subject training with 60 trials per class had reached 66.93% [[2]](#ref-2) and the best competition entry 82.6% [[3]](#ref-3), still the best today; per-subject results under 5-fold splits of the same trials, 54.8% [[4]](#ref-4) and 59.47% with 48 trials per class [[5]](#ref-5), are level with it.
The paper changes training and adaptation (M03), and the design is standard: 4 of 18 earlier held-out-subject EEG imagined-speech decoders already calibrate on the new subject's labelled trials (Appendix), and one of them also tried pooled pretraining on Track 3 and dropped it as ineffective, reporting per-subject results only [[4]](#ref-4).
The main overreach is the conclusion that well-fitting pretrained models are better starting points for calibration: no decoder trained on the same calibration trials without pretraining is reported, although three earlier calibration studies report such a comparator (Appendix).
Zero-shot chance (19.43-21.37%) and the 33.7 pp gain over it hold (Sec. 3.1-3.2); a gain over plain per-subject training is not shown.

## Against the field, component by component

### M03 Training and adaptation: pooled pretraining, then calibration

**Usual approach:** Of 18 earlier EEG decoders of imagined, inner or covert speech tested on held-out subjects (Appendix), 13 test zero-shot, 4 fine-tune on the held-out subject's labelled trials after training on others (Cooney et al. 2019 [[6]](#ref-6), as summarised in [[7]](#ref-7); [[8]](#ref-8); [[4]](#ref-4); [[9]](#ref-9)) and 1 adapts normalisation statistics. The paper takes this design and sweeps 5 to 300 calibration trials and seven methods, against a zero-shot baseline only.

**State of the art:** Without pooled pretraining, the best earlier Track 3 result with matched labelled data is 66.93% (2024; per subject, 60 training and 10 validation trials per class, released test trials) [[2]](#ref-2), 13.22 pp above the paper<!--calc-->. A [concurrent] study reports 91.37% after transfer from other corpora, on a split it defines [[10]](#ref-10).

The deciding prior, which the paper does not cite, is [[4]](#ref-4): on its own covert-word data, pretraining on other subjects then fine-tuning reached 34.7% and beat an ablation without pretraining (Sec. VI, Fig. 8), but on Track 3 the authors found pooled pretraining ineffective with 15 subjects and trained per subject, reaching 54.8 ± 9.1% with 5-fold splits (Suppl. Sec. G, Table VII). The paper's 53.71 ± 9.75% (Table 3) is 1.09 pp lower, inside one subject-level standard deviation<!--calc-->. The real addition is the low-budget curve, 28.69% at 8 and 34.91% at 16 trials per class (Sec. 3.2); whether pretraining lifts it is untested. Verdict: standard.

### M12 Evaluation: the reference a calibrated decoder must beat

**Usual approach:** Of 15 earlier Track 3 studies (Appendix), 5 train per subject only [[5]](#ref-5), [[11]](#ref-11), [[2]](#ref-2), [[4]](#ref-4), 4 pool all participants, 1 tests held-out subjects zero-shot, and none reports pretraining then calibration on the held-out subject (Appendix).

**State of the art:** 82.6% on the released test trials, 10 per class, by the best 2020 competition entry, reported in 2022 [[3]](#ref-3); the paper reports nothing on that partition (Sec. 2.1).

Verdict: behind, against the best comparable work. Three earlier calibration studies report a no-pretraining or subject-dependent comparator ([[8]](#ref-8), Fig. 12; [[4]](#ref-4), Fig. 8; [[9]](#ref-9), Table I); the paper, which cites Ko et al., reports none. The values such a baseline must beat on these subjects are 66.93% on the released test trials [[2]](#ref-2) and 54.8% and 59.47% under 5-fold splits [[4]](#ref-4), [[5]](#ref-5); the paper instead sets 53.71% against a misquoted competition range (Sec. 1) and a binary detection result (Sec. 4.3). This undoes the conclusion of Sec. 5: without a no-pretraining start at each budget, the ranking shows which pretrained model calibrates best, not that pretraining helps.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Imagined words, 15 healthy subjects (Track 3) | Recorded imagined-speech trials | – | standard |
| M02 Training-only supervision | Word class labels | Class labels | – | standard |
| M03 Training and adaptation | Pretraining on 14 subjects; 7 calibration methods, 1-60 trials/class | Zero-shot held-out-subject testing (13) | [[2]](#ref-2) (2024): 66.93%, per subject, released test trials | standard |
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

- The Introduction states that "the top competition entries achieved subject-dependent accuracies in the range of 40-60%" on Track 3 (Sec. 1), citing a review that reports 82.6% for the winner and 75.5% for second place [[3]](#ref-3); the misquote places 53.71% inside the top range.
- "Rapid calibration recovers performance substantially" (Abstract; Sec. 5) is measured against zero-shot chance only; per-subject training on the same subjects reached 66.93% [[2]](#ref-2).
- The authors call their own memorization-adaptation label an overstatement and name head size as an alternative cause (Sec. 4.1), yet the Conclusion (Sec. 5) turns the correlation over six configurations (r = 0.94, Table 4) into a design rule.

## What the field needs next

- M03: at every budget, train the same network from scratch on the calibration trials alone; budgets of 1 to 16 trials per class decide whether pooled pretraining earns its place.
- M12: calibrate from the 70 released trials per class and score the released test trials, beside the 82.6% entry [[3]](#ref-3).
- M03: compare with Euclidean alignment and meta-learning, listed as not compared (Sec. 4.4).

## Questions for the authors

- What does a 3D-CNN trained from scratch on the same calibration trials reach at 1, 8, 16 and 60 trials per class?
- Was the 15% validation split of the pooled training set drawn by trial or by subject?

## Appendix: literature search

**M03 / imagined-speech-eeg-cross-subject-calibration.** Inclusion rule: EEG decoders or detectors of imagined, inner or covert speech that report accuracy on a subject whose labelled trials were not in the pooled training set, first public before 2025-12, each labelled zero-shot, calibration (fine-tuning or re-fitting on labelled trials of the test subject after training on other subjects) or unlabelled adaptation; per-subject training, participants pooled with a cross-trial split, recalibration of the same user, other signals (MEG, intracranial, EMG), listened or read speech, reviews and datasets without a decoder excluded; versions counted once; every work the target cites was decided. Counts: 1,526 unique studies with the training slot filled (slot-filled); 141 unique studies match the topic keywords in the main text; all 144 candidate titles decided, versions merged. Prior population: 18 studies (confirmed labels): zero-shot 13, calibration 4 (Cooney et al. 2019 and Tamm et al. 2020, outside the collection; Jiang et al. 2025; Ko et al. 2025), unlabelled adaptation 1 (MultiDiffNet 2025); a no-pretraining or subject-dependent comparator is reported by Tamm et al. (Fig. 12), Jiang et al. (Fig. 8) and Ko et al. (Table I). Usual design: zero-shot held-out-subject testing, 13 of 18 (confirmed). Read in full at the passages holding the design and value: [[4]](#ref-4), [[9]](#ref-9), [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2), [[10]](#ref-10). Known-item recall 1.0 (4 of 4: the three held-out-subject works the target cites and the deciding prior). Chronology: prior before 2025-12, [concurrent] 2025-12 to 2026-12, target first public 2026-06 (Odyssey 2026 proceedings, no earlier version).

**M12 / bci2020-imagined-speech-benchmark.** Inclusion rule: decoder studies reporting five-class results on the 2020 International BCI Competition Track 3 imagined-speech data (15 subjects, 64-channel EEG), plus the organisers' review of the entries, labelled by training scope and trials scored; versions merged. Counts: 6,960 unique studies with the evaluation slot filled (slot-filled); 16 unique studies match the Track 3 keywords. Prior population: 15 studies (confirmed labels): per-subject training only 5 (Lee et al. 2020, Lee et al. 2021, Rousis et al. 2024, Alharbi and Alotaibi 2024, Jiang et al. 2025), participants pooled 4 (CBraMod 2024, CSBrain 2025, LEAF 2025, NeuroTTT 2025), protocol or subject scope not stated 4, competition entries on the released test trials 1, held-out subjects zero-shot 1 (Duraisamy et al. 2025); pooled pretraining then calibration on the held-out subject 0. Usual design: per-subject training only, 5 of 15 (confirmed). Read in full: [[3]](#ref-3), [[5]](#ref-5), [[11]](#ref-11), [[2]](#ref-2), [[4]](#ref-4). Known-item recall 0.6 (3 of 5; Lee et al. 2021 and Jiang et al. 2025 added from reference lists); 0.33 over the three seed studies of the topic table.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Belfrouh, S., Errattahi, R., Salmam, F. Z. “Rapid Calibration for Cross-Subject Imagined Speech Decoding Toward Restoring Communication.” *Odyssey 2026: The Speaker and Language Recognition Workshop*, 2026, 144-150. doi:[10.21437/Odyssey.2026-21](https://doi.org/10.21437/Odyssey.2026-21). Target. [wiki: isca-belfrouh26-xcalib](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26-xcalib/article.md) [wiki: isca-belfrouh26_odyssey](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-belfrouh26_odyssey/article.md)
2. <a id="ref-2"></a>Rousis, G., Kalaganis, F. P., Nikolopoulos, S., Kompatsiaris, I., Petrantonakis, P. C. “Combining EEGNet with SPDNet Towards an End-To-End Architecture for Imagined Speech Decoding.” *2024 32nd European Signal Processing Conference (EUSIPCO)*, 2024, 1531-1535. doi:[10.23919/EUSIPCO63174.2024.10715364](https://doi.org/10.23919/EUSIPCO63174.2024.10715364). Prior; per-subject Track 3 decoder on the released test trials.
3. <a id="ref-3"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International Brain-Computer Interface Competition: A Review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Prior; Track 3 competition outcome. [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md) [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md)
4. <a id="ref-4"></a>Jiang, M., Ding, Y., Zhang, W., Teo, K. A. C., Fong, L., Zhang, S., et al. “Decoding Covert Speech From EEG by Functional Areas Spatio-Temporal Transformer.” *IEEE Journal of Biomedical and Health Informatics*, 2026, 30, 4974-4984. doi:[10.1109/JBHI.2026.3653025](https://doi.org/10.1109/JBHI.2026.3653025). arXiv:[2504.03762](https://arxiv.org/abs/2504.03762). Prior (arXiv v1 2025-04); deciding prior for M03 and M12. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-covert-speech-from-eeg-using-a-functional-areas-spatio-temporal-transformer) [wiki: arxiv-2504.03762](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.03762/article.md)
5. <a id="ref-5"></a>Lee, B., Kwon, B., Lee, D., Jeong, J. “Speech Imagery Classification using Length-Wise Training based on Deep Learning.” *2021 9th International Winter Conference on Brain-Computer Interface (BCI)*, 2021, 1-5. doi:[10.1109/BCI51272.2021.9385347](https://doi.org/10.1109/BCI51272.2021.9385347). arXiv:[2012.03632](https://arxiv.org/abs/2012.03632). Prior (arXiv v1 2020-12); per-subject Track 3 decoder. [wiki: arxiv-2012.03632](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2012.03632/article.md)
6. <a id="ref-6"></a>Cooney, C., Folli, R., Coyle, D. “Optimizing Layers Improves CNN Generalization and Transfer Learning for Imagined Speech Decoding from EEG.” *2019 IEEE International Conference on Systems, Man and Cybernetics (SMC)*, 2019. doi:[10.1109/SMC.2019.8914246](https://doi.org/10.1109/SMC.2019.8914246). Prior; inter-subject transfer to a new subject.
7. <a id="ref-7"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9, 135371-135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Prior; summarises Cooney et al. 2019. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
8. <a id="ref-8"></a>Tamm, M., Muhammad, Y., Muhammad, N. “Classification of Vowels from Imagined Speech with Convolutional Neural Networks.” *Computers*, 2020, 9(2), 46. doi:[10.3390/computers9020046](https://doi.org/10.3390/computers9020046). Prior; leave-one-subject-out training then fine-tuning, compared with no transfer learning.
9. <a id="ref-9"></a>Ko, B., Kim, S., Lee, S. “Subject-Independent Imagined Speech Detection via Cross-Subject Generalization and Calibration.” *2026 14th International Conference on Brain-Computer Interface (BCI)*, 2026, 1-5. doi:[10.1109/BCI69045.2026.11435045](https://doi.org/10.1109/BCI69045.2026.11435045). arXiv:[2511.13739](https://arxiv.org/abs/2511.13739). Prior (arXiv v1 2025-11); cited by the target as [13]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/subject-independent-imagined-speech-detection-via-cross-subject-generalization-and-calibration) [wiki: arxiv-2511.13739](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.13739/article.md)
10. <a id="ref-10"></a>Duhair, H. T. M., mat Ibrahim, M. b., Alsayaydeh, J. A. J., Bacarra, R., Ahmed, A. H. “Progressive transfer learning Unifies Multi-Corpus EEG for robust and scalable Imagined-Speech decoding.” *Biomedical Signal Processing and Control*, 2026, 116, 109475. doi:[10.1016/j.bspc.2026.109475](https://doi.org/10.1016/j.bspc.2026.109475). Concurrent. [concurrent] [wiki: doi-10.1016-j.bspc.2026.109475](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.bspc.2026.109475/article.md)
11. <a id="ref-11"></a>Lee, D., Lee, M., Lee, S. “Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2021, 29, 1363-1374. doi:[10.1109/TNSRE.2021.3096874](https://doi.org/10.1109/TNSRE.2021.3096874). Prior; per-subject Track 3 decoder. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication) [wiki: doi-10.1109-tnsre.2021.3096874](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2021.3096874/article.md)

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
- [`components/M03/imagined-speech-eeg-cross-subject-calibration.csv`](../../components/M03/imagined-speech-eeg-cross-subject-calibration.csv): M03 topic "imagined-speech-eeg-cross-subject-calibration", every candidate paper with its decision (1526 slot-filled, 141 pattern match, usual design in 61, 3 read in full)
- [`components/M12/bci2020-imagined-speech-benchmark.csv`](../../components/M12/bci2020-imagined-speech-benchmark.csv): M12 topic "bci2020-imagined-speech-benchmark", every candidate paper with its decision (6960 slot-filled, 16 pattern match, usual design in 10, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [A generalizable speech neuroprosthesis](../a-generalizable-speech-neuroprosthesis/) (2026). Lowest error on the T12 benchmark holdout (3.77% vs 5.10%), but with other users' copies of test sentences; 7.09% without them. Pooling beats per-user models for all six users.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

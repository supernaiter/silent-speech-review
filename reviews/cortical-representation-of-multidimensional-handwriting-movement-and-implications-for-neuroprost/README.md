# Cortical representation of multidimensional handwriting movement and implications for neuroprostheses

Wang, Xu, Yu, Xu, Zhu, Pan, Zhang, Wang, Hao. Nature Communications 2026. [doi:10.1038/s41467-026-70536-7](https://doi.org/10.1038/s41467-026-70536-7)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Video-cued attempted handwriting of digits and Chinese characters | Cued attempted handwriting |  | ● Standard (Same task and participant as the group's 2024 work.) |
| M02 Teacher signal | 3D pen velocity, grip force and pressure averaged over six healthy writers | Character labels, 6 of 11 earlier decoders with an assignable target | 6 of 11 | ▲ Ahead (29.22% to 49.96% over a 2D baseline from the same templates; no pen-down/pen-up control. 2D healthy-writer targets shown by the same group in 2024.) |
| M03 Train / calibrate | Per-session supervised LSTM; library excludes the training writer | Per-session supervised training |  | ● Standard (Hold-out of test characters for the recognition decoder not stated.) |
| M04 Use-time act | Attempted handwriting | Attempted handwriting |  | ● Standard (Unchanged.) |
| M05 Sensing | Two 96-channel Utah arrays, sorted single units | Intracortical arrays |  | ● Standard (Authors attribute low accuracy partly to single-unit input.) |
| M06 Decoding | LSTM regression of five pen variables; Kalman filters for analysis | Recurrent or Kalman regression of cue velocity |  | ● Standard (Separate stroke and pen-lift models decode better (Fig. 2f), as in Yang et al. 2024, but are not used for recognition.) |
| M07 Runtime aids | None | No language model in offline character decoding |  | ● Standard (Unchanged.) |
| M08 Output | Nearest template by DTW in a closed 190-character library | Template matching or classification over trained characters |  | ● Standard (Every test character is in the library.) |
| M09 Confirmation | None | Offline study |  | – Not applicable (Offline.) |
| M10 Correction | None | Offline study |  | – Not applicable (Offline.) |
| M11 Eval reference | 190 Chinese characters, one participant; six healthy writers | Single-participant cued data |  | ● Standard (Writer ages given as 25-39 and as 20-30 years.) |
| M12 Evaluation | Recognition split not stated; 42 writer-session pairs, one participant | Held-out evaluation with a stated split |  | ✕ Not reported (Split for the recognition decoder not stated.) |
| M13 Hardware & limits | Offline | Offline evaluation |  | ● Standard (No closed-loop test (authors).) |

</details>

## Verdict

On offline recognition of one participant's attempted Chinese handwriting, the best rate here, 49.96% in a 190-character library [[1]](#ref-1), sits 41.14 points below the 91.1% the same group reached on the same participant in a 1000-character library with a multi-day decoder, and 31.74 points below its single-day 81.7% in a 180-character library [[2]](#ref-2)<!--calc-->; no later study reports this task. The earlier rates used a richer neural feature, held-out characters and a one-writer library, and their single-day script selects checkpoints on the test character, so the gap measures the pipeline, not the new targets. The one changed component, the training targets (M02), is ahead by design: none of the 11 earlier handwriting decoders with an assignable training target (Appendix) decodes out-of-plane pen motion, grip force or pressure, and adding them lifts recognition from 29.22% to 49.96% over a two-dimensional baseline built from the same healthy-writer templates (Fig. 5c); training on healthy writers' movements was already shown in two dimensions by the same group [[3]](#ref-3). What carries the gain is not settled: the best combination, 3D velocity plus pressure, adds the two channels that mark pen lifts, since pressure is zero during them (Methods) and z velocity is flat during strokes (Results), and no control supplies an explicit pen-down/pen-up signal alone. The encoding claim is thinner: pen-lift tuning fits rise from R² 0.24 to 0.34, which the authors call "marginally better modelling" (Fig. 4c).

## Against the field, component by component

### M02 Training targets: out-of-plane and kinetic pen variables from healthy writers

**Usual approach:** 6 of the 11 earlier handwriting decoders with an assignable target train on character labels [[4]](#ref-4) [[5]](#ref-5); 3 decode two-dimensional trajectories, from the visual cue [[6]](#ref-6) [[2]](#ref-2) or with strokes and pen lifts decoded separately [[7]](#ref-7); 1 uses healthy writers' two-dimensional movements [[3]](#ref-3) and 1 the participants' own executed kinematics [[8]](#ref-8) (Appendix). The paper adds 3D pen velocity, grip force and pressure averaged over six healthy writers.
**State of the art:** no earlier or [concurrent] handwriting decoder decodes such variables (Appendix); the best recognition on this participant remains 91.1% (2024) in a 1000-character library from two-dimensional velocity [[2]](#ref-2).

Xu et al. concede their model "still considered handwriting as a 2D plane movement" [[2]](#ref-2), and in Qi et al.'s online demonstration the transitions between strokes "were predefined" [[6]](#ref-6). Force is already decodable from motor cortex in tetraplegia during grasping [[9]](#ref-9); new is out-of-plane motion, force and pressure as handwriting targets. Both sides use the same templates, neural data and LSTM (Fig. 5a); the gain is 20.74 points, 71% relative<!--calc-->, over 42 writer-session pairs with one neural participant (Fig. 5c). Verdict: ahead by design; the single participant and the open mechanism are separate findings.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Video-cued attempted handwriting of digits and Chinese characters | Cued attempted handwriting | – | standard |
| M02 Training-only supervision | 3D pen velocity, grip force and pressure averaged over six healthy writers | Character labels, 6 of 11 earlier decoders with an assignable target (6) | – | ahead |
| M03 Training and adaptation | Per-session supervised LSTM; library excludes the training writer | Per-session supervised training | – | standard |
| M04 Use-time action | Attempted handwriting | Attempted handwriting | – | standard |
| M05 Sensors | Two 96-channel Utah arrays, sorted single units | Intracortical arrays | – | standard |
| M06 Processing and decoding | LSTM regression of five pen variables; Kalman filters for analysis | Recurrent or Kalman regression of cue velocity | – | standard |
| M07 Lexicon and LM | None | No language model in offline character decoding | – | standard |
| M08 Output | Nearest template by DTW in a closed 190-character library | Template matching or classification over trained characters | – | standard |
| M09 Confirmation | None | Offline study | – | not applicable |
| M10 Correction | None | Offline study | – | not applicable |
| M11 Reference construction | 190 Chinese characters, one participant; six healthy writers | Single-participant cued data | – | standard |
| M12 Evaluation | Recognition split not stated; 42 writer-session pairs, one participant | Held-out evaluation with a stated split | – | not reported |
| M13 Device and cost | Offline | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- **The gain may be a contact signal.** Strokes and pen lifts are segmented by pressure, "pen lifts have zero pressure" (Methods), and z velocity is flat during strokes (Results); the authors report grip force and pressure as redundant (Fig. 5c). Separate stroke and pen-lift decoding already improved reconstruction [[7]](#ref-7), as does the paper's own dual model (Fig. 2f). The 2D baseline holds in-air motion but no explicit pen-down/pen-up signal; adding one is the missing control (Fig. 5c).
- **The label effect is small beside the pipeline effect.** Two-dimensional velocity reached 81.7% in the earlier single-day pipeline [[2]](#ref-2) and 29.22% here, a 52.48-point difference<!--calc--> against a 20.74-point gain from the new targets. The authors attribute rates below 50% to single-unit input and a unified decoder (Discussion); the targets are untested at a competitive operating point.
- **Template validity rests on stated assumptions.** The authors assume healthy kinematics "can serve as a valid ground-truth reference" (Results). The writers are aged 25-39 years in one Methods passage and 20-30 in another, the participant was in his 70s, and grip-force and pressure correlations across writers have standard deviations of 0.61 and 0.58 (Fig. 3f). EMG agrees at 0.08 across writers yet enters the encoding models; the Discussion cites Fig. 3d for this, but the correlations are in Fig. 3f.
- **Closed set and offline.** All 190 test characters are in the library (Methods; Fig. 5c), so chance is 0.53%<!--calc-->; the authors state that no closed-loop test was run (Discussion).

## What the field needs next

1. M02: two-dimensional velocity plus a pen-down/pen-up signal against z velocity plus pressure, on the same split.
2. M05 and M06: the new targets on the pipeline that reached 91.1% [[2]](#ref-2).
3. M08: an open-set test with characters absent from the library.
4. M11: templates from age-matched writers, with per-writer recognition reported.

## Questions for the authors

- For the recognition decoder (Fig. 5), were all trials of a test character held out of training, and how was training stopped?
- What is the recognition rate with 3D velocity alone, and with 2D velocity plus a pen-down/pen-up signal?
- Which age range applies to the healthy writers?
- Were the EMG envelopes in the encoding models per writer or averaged?

## Appendix: literature search


**M02, handwriting-decoder-training-targets.** Inclusion rule: decoders that turn neural activity (any signal) during attempted, imagined or executed handwriting into characters, text or pen kinematics, first public before 2025-09 (target first public 2026-03; [concurrent] 2025-09 to 2026-09); reviews, typing, speech, grasp-force and non-decoder studies excluded; versions counted once; the handwriting decoders cited by the target (refs 6-10) and by [[2]](#ref-2) included. Counts: 31 slot-filled (unique studies); 32 keyword matches in the main text (unique studies) plus 56 records matched only on pen-lift, grip-force or pressure terms; every candidate has an include or exclude decision. Population: 13 prior decoders, 6 [concurrent]. Design, confirmed per study: character labels 6 of 11 classifiable prior decoders [[4]](#ref-4) [[5]](#ref-5) [[10]](#ref-10) (one with an auxiliary embedding of the participant's own trajectory; Willett et al. also decode 2D pen velocity from trial-averaged activity); two-dimensional trajectory targets 3 of 11, from the cue [[6]](#ref-6) [[2]](#ref-2) or with strokes and pen lifts decoded separately [[7]](#ref-7) (abstract); healthy writers' two-dimensional movements 1 of 11 [[3]](#ref-3) (same group, abstract); own executed kinematics 1 of 11 [[8]](#ref-8) (abstract); out-of-plane or kinetic targets 0 of 11; 2 unclassified (Tripathi 2024, Ding 2024, through the reference list of [[2]](#ref-2)). [Concurrent]: 5 of 6 train on character labels, 1 on aligned imagined two-dimensional kinematics [[11]](#ref-11). A sample of 30 keyword matches over the whole collection held no handwriting decoder; grasp-force decoding [[9]](#ref-9) is named as a boundary case. Read: [[4]](#ref-4) Fig. 1d, [[5]](#ref-5) Sec. 4, [[6]](#ref-6) Methods and Results, [[2]](#ref-2) Sec. 2.1, 2.4 and Discussion, [[9]](#ref-9) Discussion. Known-item recall: 4 of 4 handwriting decoders cited by the target and present in the collection were found (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, Z., Xu, G., Yu, B., Xu, K., Zhu, J., Pan, G., et al. “Cortical representation of multidimensional handwriting movement and implications for neuroprostheses.” *Nature Communications*, 2026, 17, 3966. doi:[10.1038/s41467-026-70536-7](https://doi.org/10.1038/s41467-026-70536-7). [wiki: doi-10.1038-s41467-026-70536-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-026-70536-7/article.md) [wiki: pmc-13133357-handwmv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13133357-handwmv/article.md) [wiki: pmc-13133357-handwriting3d](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13133357-handwriting3d/article.md)
2. <a id="ref-2"></a>Xu, G., Wang, Z., Xu, K., Zhu, J., Zhang, J., Wang, Y., et al. “Decoding Handwriting Trajectories from Intracortical Brain Signals for Brain-to-Text Communication.” *Advanced Science*, 2025, 12(40), e05492. doi:[10.1002/advs.202505492](https://doi.org/10.1002/advs.202505492). First public as medRxiv preprint doi:10.1101/2024.07.02.24309802 (2024-07-05) [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-handwriting-trajectories-from-intracortical-brain-signals-for-brain-to-text-communication) [wiki: doi-10.1002-advs.202505492](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-advs.202505492/article.md) [wiki: pmc-12561361-b2text](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12561361-b2text/article.md) [wiki: pmc-12561361-handtraj](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12561361-handtraj/article.md) [wiki: pmc-12561361-handwrite-b2t](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12561361-handwrite-b2t/article.md) [wiki: doi-10.1101-2024.07.02.24309802](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.07.02.24309802/article.md)
3. <a id="ref-3"></a>Wang, Z., Xu, G., Wang, Y., Hao, Y. “Neural encoding of multidimensional handwriting movements for brain-computer interfaces.” *Proceedings of the 11th International Conference on Biomedical and Bioinformatics Engineering (ICBBE 2024)*, 2024. doi:[10.1145/3707127.3707144](https://doi.org/10.1145/3707127.3707144).
4. <a id="ref-4"></a>Willett, F. R., Avansino, D. T., Hochberg, L. R., Henderson, J. M., Shenoy, K. V. “High-performance brain-to-text communication via handwriting.” *Nature*, 2021, 593(7858), 249-254. doi:[10.1038/s41586-021-03506-2](https://doi.org/10.1038/s41586-021-03506-2). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-performance-brain-to-text-communication-via-handwriting) [wiki: doi-10.1038-s41586-021-03506-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-021-03506-2/article.md) [wiki: pmc-8163299-b2thand](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8163299-b2thand/article.md)
5. <a id="ref-5"></a>Fan, C., Hahn, N., Kamdar, F., Avansino, D., Wilson, G. H., Hochberg, L., et al. “Plug-and-Play Stability for Intracortical Brain-Computer Interfaces: A One-Year Demonstration of Seamless Brain-to-Text Communication.” *Advances in Neural Information Processing Systems (NeurIPS 2023)*, 2023. arXiv:[2311.03611](https://arxiv.org/abs/2311.03611). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/plug-and-play-stability-for-intracortical-brain-computer-interfaces-a-one-year-demonstration-of-seam) [wiki: arxiv-2311.03611](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.03611/article.md) [wiki: pmc-pmc11086983](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11086983/article.md) [wiki: pmc-11086983-plugplay](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11086983-plugplay/article.md)
6. <a id="ref-6"></a>Qi, Y., Zhu, X., Xiong, X., Yang, X., Ding, N., Wu, H., et al. “Human motor cortex encodes complex handwriting through a sequence of stable neural states.” *Nature Human Behaviour*, 2025, 9(6), 1260-1271. doi:[10.1038/s41562-025-02157-x](https://doi.org/10.1038/s41562-025-02157-x). First public as bioRxiv preprint doi:10.1101/2024.02.05.578548 (2024-02-06) [wiki: pmc-12185313-hwstates](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12185313-hwstates/article.md)
7. <a id="ref-7"></a>Yang, X., Xiong, X., Li, X., Lian, Q., Zhu, J., Zhang, J., et al. “Reconstructing Multi-Stroke Characters From Brain Signals Toward Generalizable Handwriting Brain-Computer Interfaces.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2024, 32, 4230-4239. doi:[10.1109/TNSRE.2024.3492191](https://doi.org/10.1109/TNSRE.2024.3492191).
8. <a id="ref-8"></a>Crell, M. R., Müller-Putz, G. R. “Handwritten character classification from EEG through continuous kinematic decoding.” *Computers in Biology and Medicine*, 2024, 182, 109132. doi:[10.1016/j.compbiomed.2024.109132](https://doi.org/10.1016/j.compbiomed.2024.109132). bioRxiv 10.1101/2024.04.26.591369
9. <a id="ref-9"></a>Rastogi, A., Vargas-Irwin, C. E., Willett, F. R., Abreu, J., Crowder, D. C., Murphy, B. A. “Neural Representation of Observed, Imagined, and Attempted Grasping Force in Motor Cortex of Individuals with Chronic Tetraplegia.” *Scientific Reports*, 2020, 10, 1429. doi:[10.1038/s41598-020-58097-1](https://doi.org/10.1038/s41598-020-58097-1). [wiki: pmc-6989675-graspforce](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6989675-graspforce/article.md)
10. <a id="ref-10"></a>Pei, L., Ouyang, G. “Online recognition of handwritten characters from scalp-recorded brain activities during handwriting.” *Journal of Neural Engineering*, 2021, 18, 046070. doi:[10.1088/1741-2552/ac01a0](https://doi.org/10.1088/1741-2552/ac01a0).
11. <a id="ref-11"></a>Ravishankar, S., de Sa, V. “Conserved Kinematic Representations enable Zero-Shot Decoding in Handwriting BCIs.” *arXiv preprint*, 2026. arXiv:[2605.19048](https://arxiv.org/abs/2605.19048). [concurrent]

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
- [`components/M02/handwriting-decoder-training-targets.csv`](../../components/M02/handwriting-decoder-training-targets.csv): M02 topic "handwriting-decoder-training-targets", every candidate paper with its decision (31 slot-filled, 32 pattern match, usual design in 6, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech

Manuel Hons, Silvia Erika Kober, Selina Christin Wriessnegger, Guilherme Wood. Frontiers in Neuroergonomics 7:1696865, 2026. [doi:10.3389/fnrgo.2026.1696865](https://doi.org/10.3389/fnrgo.2026.1696865)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Visual cue; imagery at 1 Hz for 5 s; listening | Cued trials |  | ● Standard (Imagery cue visual only.) |
| M02 Teacher signal | Class labels only | Class labels |  | ● Standard (No training-only signal.) |
| M03 Train / calibrate | Per-subject models; pooled-subject variant | Per-subject classifiers |  | ● Standard (Pooled split shares participants.) |
| M04 Use-time act | Four phonemes, imagined and heard, in single-phoneme blocks | Imagined phonemes or syllables |  | ● Standard (Blocks hold one phoneme.) |
| M05 Sensing | 45-channel EEG; 18 fNIRS + 8 short channels | EEG and fNIRS classifiers or subnetworks fused | 2 of 3 | ● Standard (Hybrid 77.29% vs EEG 79.74%.) |
| M06 Decoding | Band power and mean Hb; mutual-information ranking; MLP | Per-modality classifiers or subnetworks fused |  | ● Standard (fNIRS 5.40% of selected features.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed-set classification.) |
| M08 Output | One of four phoneme labels | Class label |  | ● Standard (–) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No user loop.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No user loop.) |
| M11 Eval reference | Cue identity as label | Cue identity |  | ● Standard (No check of imagery.) |
| M12 Evaluation | Random 80/20 split of single-phoneme blocks | Classes interleaved within each block or run | 4 of 7 | ▼ Behind (Test trials share blocks with training.) |
| M13 Hardware & limits | Offline; scikit-learn MLP | Offline |  | – Not applicable (–) |

</details>

## Verdict

At publication the 77.29% four-phoneme within-subject accuracy [[1]](#ref-1) sat below the 96.4% of Jahangiri and Sepulveda on four covert syllables with the same protocol type, one class per run and random folds [[2]](#ref-2), and far above the 34.29% of the best earlier four-class hybrid EEG–fNIRS decoder, which interleaved its classes [[3]](#ref-3); no later hybrid EEG–fNIRS speech decoder exists (Appendix). The hybrid recording (M05) is standard and adds nothing: 77.29% hybrid against 79.74% for EEG alone (p = 0.12) and 27.75% for fNIRS alone (Table 2), as the authors concede (§ 4.3). The feature ranking and MLP (M06) are standard. The evaluation (M12) is behind and leaves the headline untested: each block holds 20 trials of one phoneme (§ 2.3) and the 80/20 split draws test trials from those same blocks (§ 2.7), whereas 4 of the 7 distinct recording designs among the cited decoders interleave classes (Appendix). The claim to have outperformed comparable studies (§ 4.2, § 6) therefore rests on comparisons across protocols.

## Against the field, component by component

### M05 Sensors: simultaneous EEG and fNIRS

**Usual approach:** of the 3 earlier hybrid EEG–fNIRS speech decoders, the 2 with available methods interleave all classes and fuse separate EEG and fNIRS classifiers or subnetworks [[4]](#ref-4), [[3]](#ref-3); the third is a conference paper [[5]](#ref-5) (Appendix).

**State of the art:** Cooney et al. (2022), 34.29% on four imagined words or word pairs (chance 25%), 1.59 points above EEG alone [[3]](#ref-3); Rezazadeh Sereshkeh et al. (2019), 70.45% on yes, no and rest [[6]](#ref-6) (68.9% in the thesis chapter [[4]](#ref-4)). No later hybrid speech decoder exists (Appendix).

Unlike both earlier studies, fusion gains nothing here: 2.45 and 0.74 points below EEG alone (p = 0.12 and 0.45), with different regularization for the two models (§ 2.8)<!--calc-->. Its fNIRS alone reaches 27.75%, against 63.6% with 15 s trials in the ternary study (chance 25% and 33%) [[4]](#ref-4). The authors trace this to 5 s trials and short rests (§ 4.3). Verdict: standard.

### M06 Processing: mutual-information ranking and an MLP

**Usual approach:** the 2 earlier hybrid speech decoders with available methods fuse at decision level [[4]](#ref-4) or inside a two-branch CNN [[3]](#ref-3) (Appendix). The paper concatenates 243 features and ranks them by mutual information on training data (§ 2.6), after Deligani et al. [[7]](#ref-7).

**State of the art:** fusion gains of more than 5 points on three classes (2019) [[4]](#ref-4) and 1.59 points on four (2022) [[3]](#ref-3).

The ranking keeps fNIRS at 5.40% of selected hybrid features and EEG gamma at 84.36% (§ 3.1), so the hybrid model is in effect an EEG gamma model. Verdict: standard.

### M12 Evaluation: class order and test split

**Usual approach:** 4 of the 7 distinct recording designs among the 8 cited decoders with available methods interleave classes [[8]](#ref-8), [[9]](#ref-9), [[4]](#ref-4), [[3]](#ref-3); (Panachakel and Ganesan reuse Nguyen's [[10]](#ref-10)). The 2 that record one class per run and split trials at random [[2]](#ref-2), [[11]](#ref-11) report the highest accuracies in the set, 96.4% and 85.66% (Appendix).

**State of the art:** with classes interleaved, 85% on the same four covert syllables (EEG, 2018), as Jahangiri and Sepulveda report for their earlier mixed-order study [[2]](#ref-2); 34.29% for the only four-class hybrid design (2022) [[3]](#ref-3).

Porbadnigk et al. (2009), as Nguyen et al. report, found block-recorded words decoded well and randomly ordered ones at chance [[8]](#ref-8); Jahangiri and Sepulveda found a smaller drop for syllables, 96.4% blocked against 85% mixed with a different headset [[2]](#ref-2). Here each phoneme-task pair fills four 20-trial blocks (§ 2.3), so a random 80/20 split leaves about 15 trials of each test trial's own block in training<!--calc-->. Gamma power at 30–70 Hz, the band most exposed to muscle activity, carries 84.36% of the selected features (§ 3.1), the recorded EMG went unused (§ 2.4.1), and the authors warn that PO8 may reflect the visual cue (§ 4.4). Block drift, muscle activity and visual cue differences could produce this pattern without phoneme imagery; the paper has no control that separates them. Verdict: behind the best comparable work, met by 4 earlier recording designs that interleave classes; the best one read is Cooney et al. [[3]](#ref-3), the closest hybrid four-class design.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Visual cue; imagery at 1 Hz for 5 s; listening | Cued trials | – | standard |
| M02 Training-only supervision | Class labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-subject models; pooled-subject variant | Per-subject classifiers | – | standard |
| M04 Use-time action | Four phonemes, imagined and heard, in single-phoneme blocks | Imagined phonemes or syllables | – | standard |
| M05 Sensors | 45-channel EEG; 18 fNIRS + 8 short channels | EEG and fNIRS classifiers or subnetworks fused (2) | [[3]](#ref-3) (2022): 34.29%, four classes, interleaved | standard |
| M06 Processing and decoding | Band power and mean Hb; mutual-information ranking; MLP | Per-modality classifiers or subnetworks fused | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of four phoneme labels | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Cue identity as label | Cue identity | – | standard |
| M12 Evaluation | Random 80/20 split of single-phoneme blocks | Classes interleaved within each block or run (4) | [[2]](#ref-2) (2018 study as reported): 85%, four syllables, mixed order | behind |
| M13 Device and cost | Offline; scikit-learn MLP | Offline | – | not applicable |

## Where the claims outrun the evidence

- § 4.2 gives improvements of 8.52% and 44.68% over 70.45% and 34.29%; the stated numbers give 6.84 and 43.00 points<!--calc-->.
- Cooney et al.'s accuracy is 32.21% in § 1 (one task), 34.29% in § 4.2 (mean) [[3]](#ref-3).
- Sarmiento et al.'s method is set aside as binary (§ 4.2, § 4.5), but their pairwise CNNs vote to one five-class decision [[11]](#ref-11), so 85.66% over five vowels (one of their two databases) is a multiclass accuracy above the paper's 77.29%.
- § 3 reports fNIRS beta coefficients lifting hybrid accuracy to 80.16% (+2.87, p = 0.10); § 4.3 calls them worse.
- Pooled perceived-speech EEG accuracy: 67.69% in Table 2, 77.69% in § 4.5.
- The § 4.5 cross-subject claim rests on a split that keeps each test participant's other trials in training.

## What the field needs next

- M12: rerun the released data (OSF) with whole blocks held out and a within-block label-permutation null.
- M06: repeat the ranking without gamma power or with the EMG regressed out.

## Questions for the authors

- Does the recorded cervical EMG differ between phonemes in the 30–70 Hz band?
- Was the 80/20 split drawn once per participant, and with which seed?

## Appendix: literature search

- **M05 / imagined-speech-hybrid-eeg-fnirs-decoder** (also used for M06). Inclusion rule: decoders that classify speech items (imagined, covert, overt or perceived phonemes, syllables, words or phrases) from simultaneously recorded scalp EEG and fNIRS, first public before 2025-08 (prior); 2025-08 to 2026-08 is [concurrent]; versions once, a thesis chapter counting with its article; task-versus-rest or workload classification (word generation versus baseline, mental arithmetic, motor imagery), datasets without a decoder, single-modality decoders and reviews are excluded; hybrid speech decoders cited by the target are included without available text. Collection counts: 7,329 studies with the slot filled; 41 unique studies from the record keyword pattern and 104 further entries from the main-text pattern; all 157 candidate entries given an include or exclude decision. Prior population: 3 (Rezazadeh Sereshkeh et al. 2019b [[6]](#ref-6), read as the thesis chapter [[4]](#ref-4); Cooney et al. 2022 [[3]](#ref-3); Preedapirat and Wongsawat 2022 [[5]](#ref-5), unclassified). Design counts (confirmed, 2 with available text): classes interleaved within each block 2 of 2; four or more speech classes 1 of 2; phoneme classes 0 of 2; perceived-speech condition 0 of 2; decision-level fusion 1 of 2; feature-level fusion in one network 1 of 2. Usual design: interleaved speech classes with separate EEG and fNIRS classifiers or subnetworks fused, 2 of 3. No [concurrent] or [later] hybrid speech decoder among the candidates. Known-item recall 1.0 (2 seeds). Read in full: [[3]](#ref-3), [[4]](#ref-4).
- **M12 / imagined-speech-class-order-and-test-split.** Inclusion rule: decoders of imagined or covert speech items from scalp EEG, fNIRS or both that the target cites (§ 1, § 4.2–4.3), first public before 2025-08; versions once; perception-only decoders (Kim et al. 2014; Moinnereau et al. 2018), intracranial (Martin et al. 2016), MEG (Orpella et al. 2022), fMRI and a dataset cited for a channel finding (Nieto et al. 2022) excluded. Collection counts: 6,960 studies with the slot filled; 7 unique studies from the record keyword pattern plus 2 cited studies added by identifier; every candidate given a decision. Prior population: 15 (8 with available text; 7 unclassified: DaSalla et al. 2009, Matsumoto and Hori 2014, Rezazadeh Sereshkeh et al. 2017, Lee et al. 2020, Sharon et al. 2020, Preedapirat and Wongsawat 2022, Guo and Chen 2023). Design counts (confirmed, 8 decoders, 7 distinct recording designs; Panachakel and Ganesan 2021 reuse the recordings of Nguyen et al. 2018): classes interleaved within each block or run 4 of 7 designs (5 of 8 decoders); one class per block or run 2; order not stated 1 (Chengaiyan et al. 2020); random trial split or k-fold within subject 5; later blocks held out 2; held-out subjects 1; one class per block with a random split, the target's design, 2. Usual design: classes interleaved, 4 of 7. [concurrent]: Zhu et al. 2025, phonemes in random order [[12]](#ref-12). Deciding priors outside the population: Porbadnigk et al. 2009, as reported by Nguyen et al. [[8]](#ref-8); Jahangiri et al. 2018 (EMBC, mixed order, 85%), as reported by Jahangiri and Sepulveda [[2]](#ref-2). Known-item recall 1.0 (8 seeds). Read in full or at the matching passage: [[8]](#ref-8), [[3]](#ref-3), [[4]](#ref-4), [[11]](#ref-11), [[2]](#ref-2), [[9]](#ref-9), [[10]](#ref-10), [[12]](#ref-12).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hons, M., Kober, S. E., Wriessnegger, S. C., Wood, G. “Hybrid EEG-fNIRS phoneme classification based on imagined and perceived speech.” *Frontiers in Neuroergonomics*, 2026, 7, 1696865. doi:[10.3389/fnrgo.2026.1696865](https://doi.org/10.3389/fnrgo.2026.1696865). Target; received 2025-09-01, accepted 2026-01-20, published 2026-02-10 (PMC12929534) [wiki: doi-10.3389-fnrgo.2026.1696865](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnrgo.2026.1696865/article.md) [wiki: pmc-12929534-fnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12929534-fnirs/article.md) [wiki: pmc-12929534-hybrideegfnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12929534-hybrideegfnirs/article.md)
2. <a id="ref-2"></a>Jahangiri, A., Sepulveda, F. “The Relative Contribution of High-Gamma Linguistic Processing Stages of Word Production, and Motor Imagery of Articulation in Class Separability of Covert Speech Tasks in EEG Data.” *Journal of Medical Systems*, 2019, 43, 20. doi:[10.1007/s10916-018-1137-9](https://doi.org/10.1007/s10916-018-1137-9). [wiki: doi-10.1007-s10916-018-1137-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10916-018-1137-9/article.md) [wiki: pmc-6299054-highgammastage](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6299054-highgammastage/article.md)
3. <a id="ref-3"></a>Cooney, C., Folli, R., Coyle, D. “A Bimodal Deep Learning Architecture for EEG-fNIRS Decoding of Overt and Imagined Speech.” *IEEE Transactions on Biomedical Engineering*, 2022, 69(6), 1983–1994. doi:[10.1109/TBME.2021.3132861](https://doi.org/10.1109/TBME.2021.3132861). [wiki: doi-10.1109-tbme.2021.3132861](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tbme.2021.3132861/article.md)
4. <a id="ref-4"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
5. <a id="ref-5"></a>Preedapirat, S., Wongsawat, Y. “Significant Neurophysiological Features for fNIRS-EEG Brain-Computer Interfacing of Imagined Speech.” *37th International Technical Conference on Circuits/Systems, Computers and Communications (ITC-CSCC)*, 2022, 1–4. doi:[10.1109/ITC-CSCC55581.2022.9894920](https://doi.org/10.1109/ITC-CSCC55581.2022.9894920).
6. <a id="ref-6"></a>Rezazadeh Sereshkeh, A., Yousefi, R., Wong, A. T., Rudzicz, F., Chau, T. “Development of a ternary hybrid fNIRS-EEG brain-computer interface based on imagined speech.” *Brain-Computer Interfaces*, 2019, 6, 128–140. doi:[10.1080/2326263X.2019.1698928](https://doi.org/10.1080/2326263X.2019.1698928).
7. <a id="ref-7"></a>Deligani, R. J., Borgheai, S. B., McLinden, J., Shahriari, Y. “Multimodal fusion of EEG-fNIRS: a mutual information-based hybrid classification framework.” *Biomedical Optics Express*, 2021, 12, 1635. doi:[10.1364/BOE.413666](https://doi.org/10.1364/BOE.413666).
8. <a id="ref-8"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features.” *Journal of Neural Engineering*, 2018, 15, 016002. doi:[10.1088/1741-2552/aa8235](https://doi.org/10.1088/1741-2552/aa8235). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features) [wiki: doi-10.1088-1741-2552-aa8235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aa8235/article.md)
9. <a id="ref-9"></a>Rezazadeh Sereshkeh, A., Yousefi, R., Wong, A. T., Chau, T. “Online classification of imagined speech using functional near-infrared spectroscopy signals.” *Journal of Neural Engineering*, 2019, 16, 016005. doi:[10.1088/1741-2552/aae4b9](https://doi.org/10.1088/1741-2552/aae4b9). arXiv:[1809.00395](https://arxiv.org/abs/1809.00395). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/online-classification-of-imagined-speech-using-functional-near-infrared-spectroscopy-signals) [wiki: arxiv-1809.00395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.00395/article.md)
10. <a id="ref-10"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9, 135371–135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
11. <a id="ref-11"></a>Sarmiento, L. C., Villamizar, S., López, O., Collazos, A. C., Sarmiento, J., Rodríguez, J. B. “Recognition of EEG Signals from Imagined Vowels Using Deep Learning Methods.” *Sensors*, 2021, 21, 6503. doi:[10.3390/s21196503](https://doi.org/10.3390/s21196503). [wiki: pmc-8512781-vowels](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8512781-vowels/article.md) [wiki: doi-10.3390-s21196503](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s21196503/article.md)
12. <a id="ref-12"></a>Zhu, Z., Patel, R., Kelly, M., Garrison-Hooks, E., Cho, Y., Carlson, T. “EEG-based Neural Representation and Decoding of Imagined Phonemes.” *2025 IEEE International Conference on Systems, Man, and Cybernetics (SMC)*, 2025, 6899–6904. doi:[10.1109/SMC58881.2025.11342466](https://doi.org/10.1109/SMC58881.2025.11342466). [concurrent] [wiki: ucl-smc25-1960-phonemes](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ucl-smc25-1960-phonemes/article.md) [wiki: doi-10.1109-smc58881.2025.11342466](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-smc58881.2025.11342466/article.md)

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
- [`components/M05/imagined-speech-hybrid-eeg-fnirs-decoder.csv`](../../components/M05/imagined-speech-hybrid-eeg-fnirs-decoder.csv): M05 topic "imagined-speech-hybrid-eeg-fnirs-decoder", every candidate paper with its decision (7329 slot-filled, 41 pattern match, usual design in 2, 2 read in full)
- [`components/M12/imagined-speech-class-order-and-test-split.csv`](../../components/M12/imagined-speech-class-order-and-test-split.csv): M12 topic "imagined-speech-class-order-and-test-split", every candidate paper with its decision (6960 slot-filled, 7 pattern match, usual design in 4, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

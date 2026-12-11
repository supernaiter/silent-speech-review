# Optimal positioning and size of high-density electrocorticography grids for speech brain-computer interfaces

Offenberg, Berezutskaya, Müller, Freudenburg, Ramsey, Vansteensel · Clinical Neurophysiology 190, 2111940 · 2026 · [doi:10.1016/j.clinph.2026.2111940](https://doi.org/10.1016/j.clinph.2026.2111940) · bioRxiv v1, 2025-03 [doi:10.1101/2025.03.13.643127](https://doi.org/10.1101/2025.03.13.643127)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 12 overt Dutch words, 10 repetitions | Prompted overt words |  | ● Standard (The group's earlier word task; data of 5 of 8 participants reported before.) |
| M02 Teacher signal | Word labels only | Class labels |  | ● Standard (No auxiliary acoustic target.) |
| M03 Train / calibrate | Per participant; one repetition per word for validation | Per participant |  | ● Standard (Validation repetition tunes the SVM constant and the elimination step.) |
| M04 Use-time act | Overt speech, able-bodied, offline | Overt speech |  | ● Standard (No attempted speech in paralysis; the authors concede it.) |
| M05 Sensing | Contiguous 4x8 HD-ECoG subgrid by exhaustive search | Data-driven filter (of 41 prior) | 16 of 41 | ● Standard (Contiguous sub-array sweeps: 2 of 41 prior, one by the same group (2019).) |
| M06 Decoding | High-frequency-band power, linear one-vs-one SVM | Band-power features, linear classifier |  | ● Standard (Fixed decoder so that only the footprint varies.) |
| M07 Runtime aids | None | None |  | ● Standard (Closed set of 12 words.) |
| M08 Output | One of 12 word labels | Closed word set |  | ● Standard (Isolated words only.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No interaction.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No interaction.) |
| M11 Eval reference | Voice onset and offset from microphone | Acoustic alignment |  | ● Standard (Manual marking for six participants, forced alignment for two.) |
| M12 Evaluation | Best 4x8 placement per fold; selection data not stated (reported on test sets) | Selection data not stated (of 24 prior) | 8 of 24 | ▼ Behind (8 of 24 earlier subset decoders do not state the selection data and 4 state a training-only choice; the target reports the best subgrid across test sets.) |
| M13 Hardware & limits | Temporary clinical HD-ECoG grids | Clinical grids |  | ● Standard (Footprint of 325-561 mm2 proposed for burr-hole implants; not implanted.) |

</details>

## Verdict

On its 12-word overt Dutch task the paper [[1]](#ref-1) reports 76±16% from the best 32-electrode subgrid against 75±17% from the full 64-128-electrode grid (Sec. 3.3); no earlier footprint result exists on this task (Appendix), and the group's 92%-100% on five of the same participants [[2]](#ref-2) comes from audio-trained reconstruction, not a label-only word classifier, so there is no shared measure at publication or today. The one changed component, the sensor footprint (M05), is standard: contiguous sub-array sweeps appear in 2 of 41 earlier channel-subset speech decoders, one by the same group [[3]](#ref-3), [[4]](#ref-4) (Appendix); the addition is 12 words, eight participants and placements in a common brain space. The headline equality is not established: the 76% is reported as the best 4×8 placement across test sets, and unlike regularisation and feature elimination the placement is not said to be chosen on the validation repetition (Secs. 2.5-2.7); on that reading the evaluation (M12) is behind the 4 of 24 earlier subset decoders that state a training-only choice (Appendix). What survives is the electrode count: validation-selected feature elimination reached 80±20% with 23±8 electrodes (Sec. 3.4), within a 32-electrode cap that was itself read off accuracy over all subgrids (Sec. 2.6).

## Against the field, component by component

### M05 Sensors: contiguous 4×8 footprint chosen by exhaustive search

**Usual approach:** Of 41 earlier channel-subset speech decoders from neural recordings, 16 filter channels on data, 9 take an anatomical subset, 7 rank single channels, 4 search with the decoder, and 2 sweep contiguous sub-arrays (Appendix). The target sweeps every rectangle, then every 4×8 placement (Secs. 2.6, 3.3).

**State of the art:** Duraivel et al. (2023) swept rectangular micro-ECoG subgrids from 2×4 to 8×16 electrodes for phonemes, and "decoding performance improved with increased coverage" [[4]](#ref-4). Uncited by the target, it differs in pitch, task and unit, so the target's plateau is bounded to 3-4 mm pitch and 12 words.

The design is the group's own: Salari et al. grew square subgrids "step-by-step" and found about 1 cm² enough for articulator movements [[3]](#ref-3), work the authors extend "to a larger number of classes (twelve words)" (Sec. 4). A subset already beat a full array on spoken words: the five best of 16 micro-ECoG electrodes gained up to 20 points (48% on ten words), though chosen on the scored data [[5]](#ref-5). Verdict: standard. The vertical placement over the central sulcus (Sec. 3.3, Fig. 7) is the useful surgical result.

### M12 Evaluation: footprint selection data not stated, reported on test sets

**Usual approach:** Of the 24 earlier subset decoders through 2021, 8 do not state the selection data, 6 use anatomy, 4 state a training-only choice, 2 a choice on scored data and 4 other (Appendix).

**State of the art:** Salari et al. (2019) kept selection inside each training fold for their main accuracies [[3]](#ref-3), as the target does for its feature elimination ("the validation set", Sec. 2.7).

For the subgrid, "each of the 10 folds could yield a different best-performing subgrid based on classification performance" (Sec. 2.6), and the reported value is "the best-performing subgrids across cross-validation test sets" (Sec. 3.3), and Fig. 9 shows "Individual 32-electrode subgrids across 10 cross-validation test folds". Each fold scores at most about 12 trials (Secs. 2.2, 2.5), and a grid offers 10 to 58 placements of a 4×8 block<!--calc-->; a maximum over that many placements scored on so few trials can by itself exceed a 1-point lead at p = 0.22 (Sec. 3.3). Verdict: behind, against the best comparable work, resting on the Sec. 3.3 and Fig. 9 wording; if the validation repetition was used, the cell is not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 12 overt Dutch words, 10 repetitions | Prompted overt words | – | standard |
| M02 Training-only supervision | Word labels only | Class labels | – | standard |
| M03 Training and adaptation | Per participant; one repetition per word for validation | Per participant | – | standard |
| M04 Use-time action | Overt speech, able-bodied, offline | Overt speech | – | standard |
| M05 Sensors | Contiguous 4x8 HD-ECoG subgrid by exhaustive search | Data-driven filter (of 41 prior) (16) | – | standard |
| M06 Processing and decoding | High-frequency-band power, linear one-vs-one SVM | Band-power features, linear classifier | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | One of 12 word labels | Closed word set | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Voice onset and offset from microphone | Acoustic alignment | – | standard |
| M12 Evaluation | Best 4x8 placement per fold; selection data not stated (reported on test sets) | Selection data not stated (of 24 prior) (8) | – | behind |
| M13 Device and cost | Temporary clinical HD-ECoG grids | Clinical grids | – | standard |

## Where the claims outrun the evidence

- "A 32-electrode ECoG grid placed optimally can be sufficient" (Abstract) rests on placements found on each participant's own data; none is chosen in advance, though the authors propose fMRI for it (Sec. 4).
- Non-significance (Z = -1.2, p = 0.22, Sec. 3.3) is read as equality, with no equivalence margin.
- Placement "stayed consistent across cross-validation test folds" (Sec. 3.3), yet only 21% of P1's electrodes were chosen in every fold, and P7 had two subgrids tied at four folds each with one kept (Fig. 6).
- Feature elimination against full grids was 80±20% against 75±17%, raw p = 0.04 (Sec. 3.4), non-significant only after correction, which leaves open that fewer non-contiguous electrodes do better.
- The authors themselves concede eight able-bodied participants with 40-100% accuracy, a closed set of 12 words, and no test in people with paralysis (Sec. 4).

## What the field needs next

- M05: choose the 4×8 footprint from training data, from other participants or from preoperative fMRI, then score it on held-out sessions against random 4×8 placements.
- M05: cross pitch with coverage on one task [[4]](#ref-4).
- M12: nested selection with an equivalence margin for subgrid against full grid.
- M04: the same sweep on attempted speech in people with paralysis and on larger vocabularies, as the authors propose (Sec. 4).

## Questions for the authors

- On which data was each fold's best 4×8 subgrid chosen: the validation repetition or the test repetition?
- On which data were the ten best subgrids that fixed the 32-electrode size chosen (Sec. 2.6, Fig. 5)?
- What does the most frequent subgrid score when fixed for all folds?
- How many sessions did each participant contribute, and were seeds fixed?

## Appendix: literature search

Prior means first public before 2024-09; [concurrent] 2024-09 to 2025-09 (target first public 2025-03, bioRxiv v1).

- M05 and M12, neural-speech-channel-subset-selection. Inclusion rule: decoders of produced, attempted, imagined or covert speech (including articulator movements) from EEG, MEG, ECoG, sEEG or intracortical recordings that decode from a channel subset smaller than the recorded array or rank channels by decoding accuracy; perception-only decoding, reviews, analyses with no decoder on the subset, artifact-only removal, non-speech tasks and non-neural sensors excluded; a hardware-fixed montage is not a subset; versions once. Counts: 7,329 unique studies slot-filled for M05; 37 unique studies pattern match on the record text, plus 410 keyword matches in the main text; every candidate decided. Prior: 41 unique studies (the 24 of the earlier population with cutoff 2021-12, plus 17 first public 2021-12 to 2024-08); data-driven filter 16, anatomical subset 9, single-channel ranking 7, wrapper search 4, channel-count sweep over fixed montages 2, embedded sparsity 1, methods compared 1, contiguous sub-array sweep 1 as primary label and 2 in all (pattern match, designs read). Selection data are counted on the earlier 24, which carry that label; of these, 4 state a training-only subset choice, 2 a choice on scored data, 6 an anatomical choice without data, 8 not stated, 4 other (screening before closed-loop use, selection inside cross-validation without holdout, no data-driven selection, not applicable). [concurrent]: 6. Read: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2). Known-item recall 1.0 (5 of 5 seeds for this target; 0.71 for the topic table's earlier seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Offenberg, E. C., Berezutskaya, J., Müller, L., Freudenburg, Z. V., Ramsey, N. F., Vansteensel, M. J. “Optimal positioning and size of high-density electrocorticography grids for speech brain-computer interfaces.” *Clinical Neurophysiology*, 2026, 190, 2111940. doi:[10.1016/j.clinph.2026.2111940](https://doi.org/10.1016/j.clinph.2026.2111940). Target. First public as bioRxiv 10.1101/2025.03.13.643127 (2025-03-13); journal version online 2026-06-01. [wiki: doi-10.1016-j.clinph.2026.2111940](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.clinph.2026.2111940/article.md)
2. <a id="ref-2"></a>Berezutskaya, J., Freudenburg, Z. V., Vansteensel, M. J., Aarnoutse, E. J., Ramsey, N. F., van Gerven, M. A. J. “Direct speech reconstruction from sensorimotor brain activity with optimized deep learning models.” *Journal of Neural Engineering*, 2023, 20(5), 056010. doi:[10.1088/1741-2552/ace8be](https://doi.org/10.1088/1741-2552/ace8be). Prior; same group and same 12-word task; bioRxiv 10.1101/2022.08.02.502503. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/direct-speech-reconstruction-from-sensorimotor-brain-activity-with-optimized-deep-learning) [wiki: doi-10.1088-1741-2552-ace8be](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ace8be/article.md) [wiki: pmc-10510111-berezutskaya](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10510111-berezutskaya/article.md) [wiki: pmc-10510111-recon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10510111-recon/article.md)
3. <a id="ref-3"></a>Salari, E., Freudenburg, Z. V., Branco, M. P., Aarnoutse, E. J., Vansteensel, M. J., Ramsey, N. F. “Classification of Articulator Movements and Movement Direction from Sensorimotor Cortex Activity.” *Scientific Reports*, 2019, 9, 14165. doi:[10.1038/s41598-019-50834-5](https://doi.org/10.1038/s41598-019-50834-5). Prior; same group; square-subgrid size sweep; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/classification-of-articulator-movements-and-movement-direction-from-se) [wiki: doi-10.1038-s41598-019-50834-5](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-019-50834-5/article.md) [wiki: pmc-6775133-artic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6775133-artic/article.md) [wiki: pmc-6775133-articulclass](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6775133-articulclass/article.md) [wiki: pmc-6775133-smcartic](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6775133-smcartic/article.md)
4. <a id="ref-4"></a>Duraivel, S., Rahimpour, S., Chiang, C., Trumpis, M., Wang, C., Barth, K., et al. “High-resolution neural recordings improve the accuracy of speech decoding.” *Nature Communications*, 2023, 14, 6938. doi:[10.1038/s41467-023-42555-1](https://doi.org/10.1038/s41467-023-42555-1). Prior; rectangular micro-ECoG subgrid sweep; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/high-resolution-neural-recordings-improve-the-accuracy-of-speech-decoding) [wiki: doi-10.1038-s41467-023-42555-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-023-42555-1/article.md) [wiki: pmc-10628285-uecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10628285-uecog/article.md)
5. <a id="ref-5"></a>Kellis, S., Miller, K., Thomson, K., Brown, R., House, P., Greger, B. “Decoding spoken words using local field potentials recorded from the cortical surface.” *Journal of Neural Engineering*, 2010, 7(5), 056007. doi:[10.1088/1741-2560/7/5/056007](https://doi.org/10.1088/1741-2560/7/5/056007). Prior; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spoken-words-using-local-field-potentials-recorded-from-the-cortical-surface) [wiki: doi-10.1088-1741-2560-7-5-056007](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-5-056007/article.md) [wiki: pmc-2970568-lfpwords](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2970568-lfpwords/article.md)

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
- [`components/M05/neural-speech-channel-subset-selection.csv`](../../components/M05/neural-speech-channel-subset-selection.csv): M05 topic "neural-speech-channel-subset-selection", every candidate paper with its decision (7329 slot-filled, 37 pattern match, usual design in 7, 8 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

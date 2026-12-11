# Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study

Ouyang, Walmsley, Luo, Tippett, Wyse-Sookoo, Fifer, Vansteensel, Angrick, Ramsey, Crone. Research Square preprint v1 (2026). [doi:10.21203/rs.3.rs-9156039/v1](https://doi.org/10.21203/rs.3.rs-9156039/v1)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt repetition of 12 cued syllables | Cued overt or attempted speech |  | ● Standard (Same task as in 2024.) |
| M02 Teacher signal | Cued syllable identity as label | Cued class labels |  | ● Standard (–) |
| M03 Train / calibrate | Fixed models from months 1-6 and 7-11, tested on all later days | Refit or retrained, 11 of 17 earlier decoders | 11 of 17 | ● Standard (Separate fixed windows on identical later days in 1 of 17 earlier decoders (2024, same participant); here tested on different periods; span 554 days.) |
| M04 Use-time act | Offline replay of overt syllable trials | Online or offline cued trials |  | ● Standard (–) |
| M05 Sensing | Two 8x8 ECoG grids, 60 ventral electrodes, high gamma | Chronic ECoG or intracortical arrays |  | ● Standard (–) |
| M06 Decoding | EEGNet-based CNN with residual and attention blocks | Neural network, 5 of 6 earlier ECoG classifiers | 5 of 6 | ▲ Ahead (About 22 points above the best 2024 held-out decoder on the same task; channels, epoch and selection rule also differ; no linear baseline.) |
| M07 Runtime aids | No language model or lexicon | No lexicon for small closed sets |  | ● Standard (–) |
| M08 Output | One of 12 syllable classes per trial | Class label, text or audio |  | ● Standard (–) |
| M09 Confirmation | None (offline) | – |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | – |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue identity | Cue identity or transcribed speech |  | ● Standard (–) |
| M12 Evaluation | Per-day accuracy, trend tests, chance 8.33% | Per-session accuracy against chance |  | ● Standard (Seeds and selection rule not in the main text.) |
| M13 Hardware & limits | Chronic percutaneous ECoG, one participant with slow bulbar ALS | Chronic implant, one or two participants |  | ● Standard (Single participant, as the authors state.) |

</details>

## Verdict

On the 12-syllable overt repetition task of this ALS participant, a decoder trained on months 7–11 scored 65.9% on months 12–25 (chance 8.33%) [[1]](#ref-1), against about 43% on held-out sessions at days 341–393 for the best 2024 decoder on the same participant and task (Fig. 5a) [[2]](#ref-2); no later result exists, so 65.9% stands. The gain comes with a new decoding pipeline whose main change is the CNN (M06, ahead on result); no same-split linear baseline separates the classifier from the changes in channels and epoch. The training-window design (M03) is standard: the same group tested fixed windows of months 0–5 and 6–10 on identical later days in 2024 [[2]](#ref-2), and Moses 2021 scored accumulating week ranges across 81 weeks [[3]](#ref-3). New is the second year, in which the early-trained model declines (−0.0193%/day); whether later training helps by stabilization or by recency is not separated.

## Against the field, component by component

### M03 Training and adaptation: training window by time since implant

**Usual approach:** 11 of 17 earlier speech decoders from chronic implants in paralysis with an assignable cross-day regime refit or retrain on the day of use or on accumulated data (Appendix); 5 test one fixed decoder at least a month after training, e.g. 19 sessions after freezing at day 40 (2023) [[4]](#ref-4) or 48 days without recalibration (2024) [[5]](#ref-5). The paper fixes models trained on months 1–6 and 7–11 and tests every later day.

**State of the art:** The longest earlier gap between a fixed speech decoder's training data and its test days was in this participant (2024): windows of months 0–5 and 6–10 tested at days 341–393, no significant trend [[2]](#ref-2). The months 1–6 model here spans a 554-day test period, about 18 months past its training data<!--calc-->.

Testing separate fixed windows on identical later days was done by 1 of 17 earlier decoders, the 2024 study of this participant (Appendix); Moses 2021 scored cross-validated, accumulating week ranges on weeks 79–81 [[3]](#ref-3). Unlike 2024, the target tests its two models on different periods (months 7–25 and 12–25), so its 8.8-point difference (Fig. 5C) is not comparable with the 2024 same-day gains of 4.5 (LDA) and 0.1 (NCA) points. The longer span shows the early model losing about 10.7 points over 554 days and the late one about 3 points over months 12–25 (about 13 months)<!--calc-->. Verdict: standard.

### M06 Decoding: convolutional syllable classifier

**Usual approach:** A neural-network classifier in 5 of 6 earlier discrete-unit ECoG speech classifiers in paralysis (Appendix), including a CNN on this participant's commands [[6]](#ref-6); the only earlier decoder on this task used LDA or NCA with k-nearest neighbours (k = 30) on 68 channels and 0–3.5 s epochs [[2]](#ref-2). The paper uses an EEGNet-based CNN with residual and squeeze-and-excitation blocks on 60 channels.

**State of the art:** On held-out later sessions of this task, about 43% (LDA, months 6–10 window, days 341–393; 2024, Fig. 5a) [[2]](#ref-2); this paper 65.9% (months 12–25). No other group reports this task (Appendix).

The lead is about 22 points, about 50% relative<!--calc-->, and the target's mean lies above every 2024 12-class session (highest about 54%, Fig. 5a). It rests on the late model, whose window and test lag match the 2024 months 6–10 model; recency does not explain it, since the target's test span after training is the longer one. The early model is not lag-matched, and run-to-run spread is not reported. The 2024 authors aimed at "decoding stability rather than achieving the highest possible accuracy" (Sec. 4) and tuned k on the first test session [[2]](#ref-2), so the baseline was not optimised. Verdict: ahead on result, one participant.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt repetition of 12 cued syllables | Cued overt or attempted speech | – | standard |
| M02 Training-only supervision | Cued syllable identity as label | Cued class labels | – | standard |
| M03 Training and adaptation | Fixed models from months 1-6 and 7-11, tested on all later days | Refit or retrained, 11 of 17 earlier decoders (11) | Months 0-5 and 6-10 models tested at days 341-393, no trend [[2]](#ref-2) | standard |
| M04 Use-time action | Offline replay of overt syllable trials | Online or offline cued trials | – | standard |
| M05 Sensors | Two 8x8 ECoG grids, 60 ventral electrodes, high gamma | Chronic ECoG or intracortical arrays | – | standard |
| M06 Processing and decoding | EEGNet-based CNN with residual and attention blocks | Neural network, 5 of 6 earlier ECoG classifiers (5) | About 43% (12 classes, LDA) at days 341-393 [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | No language model or lexicon | No lexicon for small closed sets | – | standard |
| M08 Output | One of 12 syllable classes per trial | Class label, text or audio | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity or transcribed speech | – | standard |
| M12 Evaluation | Per-day accuracy, trend tests, chance 8.33% | Per-session accuracy against chance | – | standard |
| M13 Device and cost | Chronic percutaneous ECoG, one participant with slow bulbar ALS | Chronic implant, one or two participants | – | standard |

## Where the claims outrun the evidence

- Stabilization versus recency. "Training data after 6 months supported more stable and reliable decoding models" [[1]](#ref-1) compares a model tested from month 7 with one tested from month 12, each trained just before its test period. Δ = 8.8% (Fig. 5C) differs from the 10.23-point gap of the reported means<!--calc-->, and its test days are not stated.
- Stability as non-significance. "Generalized robustly to data recorded over a year later" rests on P = 0.231 for a slope of −0.0074%/day (Fig. 5B), with no interval on the slope or equivalence margin.
- Framing. "At most one-year observation windows" [[1]](#ref-1) passes over the 81-week analysis [[3]](#ref-3), which the paper cites only for decoding.
- The authors themselves note one slowly progressing participant, offline decoding, a closed syllable task and possible impedance effects [[1]](#ref-1).

## What the field needs next

- M03: training windows compared at equal lag to the test day, and a frozen versus a periodically retrained decoder on the same days, with an equivalence margin.
- M06: a linear decoder on the same splits, so the classifier's share of the 22-point gain is measured<!--calc-->.
- M04 and M13: a fixed decoder used online for over a year, in faster progression.

## Questions for the authors

- On which test days was Δ = 8.8% computed, and how do the two models compare on months 12–25 alone?
- How many training runs or seeds per model, and was model selection limited to the 10 validation days?
- How do the 40 training "days" map to the 166 sessions, and which 6 sessions were excluded as anomalous?

## Appendix: literature search

Chronology: target first public 2026-03 (Research Square v1); prior = first public before 2025-09; [concurrent] 2025-09 to 2026-09. Versions and multiple reports of one experiment merged by title; every candidate given an include or exclude decision.

- M03 chronic-intracranial-speech-decoder-across-months. Inclusion rule: speech decoders built from chronically implanted intracranial electrodes (ECoG, intracortical, sEEG) in people with paralysis or a speech impairment, offline or online; acute or epilepsy-monitoring recordings, non-speech BCIs, neuroscience-only analyses, hardware, reviews and non-invasive signals excluded; classified by cross-day regime. Counts: 1,526 slot-filled and 476 keyword matches (unique studies, all years) plus 64 in the main text only; 622 candidates decided<!--calc-->, 21 prior studies included. Design labels (confirmed, unique studies): 6 refit, retrained or adapted on the test day or within days; 5 retrained on accumulated data; 5 one fixed decoder tested at least one month after training; 1 one fixed decoder tested only within the following month; 1 of 17 tests separate fixed windows on identical later days; 4 unassigned. Usual design: refit or retrained, 11 of 17. Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7), [[6]](#ref-6). Known-item recall 0.75. Non-speech long-term ECoG studies cited by the target (click and exoskeleton BCIs) excluded from the count.
- M06 chronic-ecog-discrete-speech-classifier. Inclusion rule: classifiers of discrete speech units (words, syllables, commands, letters) from chronically implanted ECoG in people with paralysis; intracortical, sEEG, epilepsy-monitoring ECoG, continuous synthesis and speech detection excluded. Counts: 7,345 slot-filled and 69 keyword matches (unique studies, all years); 95 candidates decided, 6 prior studies included. Design labels (confirmed): neural network 5 of 6; LDA or NCA with k-nearest neighbours 1 of 6. Read: [[2]](#ref-2), [[6]](#ref-6), [[3]](#ref-3). Known-item recall 0.25.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ouyang, Z., Walmsley, K., Luo, S., Tippett, D., Wyse-Sookoo, K., Fifer, M., et al. “Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-9156039/v1](https://doi.org/10.21203/rs.3.rs-9156039/v1). [wiki: doi-10.21203-rs.3.rs-9156039-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9156039-v1/article.md) [wiki: doi-10.21203-rs.3.rs-9156039.v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9156039.v1/article.md) [wiki: pmc-13042181-alsspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13042181-alsspeech/article.md) [wiki: pmc-13042181-ecog-als-longitudinal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13042181-ecog-als-longitudinal/article.md) [wiki: pmc-13042181-stableals](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13042181-stableals/article.md)
2. <a id="ref-2"></a>Wyse-Sookoo, K., Luo, S., Candrea, D., Schippers, A., Tippett, D. C., Wester, B., et al. “Stability of ECoG high gamma signals during speech and implications for a speech BCI system in an individual with ALS: a year-long longitudinal study.” *Journal of Neural Engineering*, 2024, 21(4), 046016. doi:[10.1088/1741-2552/ad5c02](https://doi.org/10.1088/1741-2552/ad5c02). [wiki: doi-10.1088-1741-2552-ad5c02](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad5c02/article.md) [wiki: pmc-11245360-ecogstab](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11245360-ecogstab/article.md) [wiki: pmc-PMC11245360](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-PMC11245360/article.md)
3. <a id="ref-3"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385, 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md)
4. <a id="ref-4"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620, 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md)
5. <a id="ref-5"></a>Silva, A. B., Liu, J. R., Metzger, S. L., Bhaya-Grossman, I., Dougherty, M. E., Seaton, M. P., et al. “A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages.” *Nature Biomedical Engineering*, 2024, 8, 977-991. doi:[10.1038/s41551-024-01207-5](https://doi.org/10.1038/s41551-024-01207-5). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages) [wiki: pmc-pmc11554235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11554235/article.md) [wiki: pmc-11554235-bilingual](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11554235-bilingual/article.md)
6. <a id="ref-6"></a>Luo, S., Angrick, M., Coogan, C., Candrea, D. N., Wyse-Sookoo, K., Shah, S., et al. “Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months.” *Advanced Science*, 2023, 10(35), 2304853. doi:[10.1002/advs.202304853](https://doi.org/10.1002/advs.202304853). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stable-decoding-from-a-speech-bci-enables-control-for-an-individual-with-als) [wiki: doi-10.1002-advs.202304853](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-advs.202304853/article.md) [wiki: pmc-10724434-stablebci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10724434-stablebci/article.md)
7. <a id="ref-7"></a>Wairagkar, M., Card, N. S., Singer-Clark, T., Hou, X., Iacobacci, C., Miller, L. M., et al. “An instantaneous voice-synthesis neuroprosthesis.” *Nature*, 2025, 644, 145-152. doi:[10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3). First public as bioRxiv preprint doi:10.1101/2024.08.14.607690 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-instantaneous-voice-synthesis-neuroprosthesis) [wiki: pmc-12369848-voice-synth-np](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voice-synth-np/article.md)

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
- [`components/M03/chronic-intracranial-speech-decoder-across-months.csv`](../../components/M03/chronic-intracranial-speech-decoder-across-months.csv): M03 topic "chronic-intracranial-speech-decoder-across-months", every candidate paper with its decision (1526 slot-filled, 476 pattern match, usual design in 11, 6 read in full)
- [`components/M06/chronic-ecog-discrete-speech-classifier.csv`](../../components/M06/chronic-ecog-discrete-speech-classifier.csv): M06 topic "chronic-ecog-discrete-speech-classifier", every candidate paper with its decision (7345 slot-filled, 69 pattern match, usual design in 5, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

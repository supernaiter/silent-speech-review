# Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study

Ouyang, Walmsley, Luo, Tippett, Wyse-Sookoo, Fifer, Vansteensel, Angrick, Ramsey, Crone. Research Square preprint v1 (2026). [doi:10.21203/rs.3.rs-9156039/v1](https://doi.org/10.21203/rs.3.rs-9156039/v1)

## Verdict

On the 12-syllable overt repetition task of this ALS participant, a decoder trained on months 7–11 scored 65.9% on months 12–25 (chance 8.33%) [[1]](#ref-1), against a best earlier 12-class value of 40% (cross-validated) and held-out sessions near 40% at days 341–393 on the same participant and task [[2]](#ref-2); no later result exists, so 65.9% stands. The gain belongs to the classifier (M06, ahead on result): a neural network replaces the linear and nearest-neighbour decoders of 2024, the one non-network design among 6 earlier ECoG speech classifiers in paralysis (Appendix). The training-window design (M03) is standard: the same group compared months 0–5 with 6–10 on later days [[2]](#ref-2), and Moses 2021 trained on week ranges across 81 weeks [[3]](#ref-3). What is new is the second year: the early-trained model now declines (−0.0193%/day). The strongest confound is recency: the late model was trained closer to its test days, so stabilization and elapsed time are not separated, and "generalized robustly" rests on a non-significant slope.

## Against the field, component by component

### M03 Training and adaptation: training window by time since implant

**Usual approach:** 11 of 17 earlier speech decoders from chronic implants in paralysis with an assignable cross-day regime refit or retrain on the day of use or on accumulated data (Appendix); 6 test one fixed decoder at least a month after training, e.g. 19 sessions after freezing at day 40 (2023) [[4]](#ref-4) or 48 days without recalibration (2024) [[5]](#ref-5). The paper fixes models trained on months 1–6 and 7–11 and tests every later day.

**State of the art:** The longest earlier gap between a fixed speech decoder's training data and its test days was in this participant (2024): windows of months 0–5 and 6–10 tested at days 341–393, no significant trend [[2]](#ref-2). The months 1–6 model here spans a 554-day test period, about 18 months past its training data<!--calc-->.

Comparing training windows on the same later days was done by 2 of 17 earlier decoders (Appendix): the 2024 study with this task and participant, and Moses 2021 with week ranges tested on weeks 79–81 [[3]](#ref-3). In 2024 the later window added 4.5 points (LDA) and 0.1 (NCA) [[2]](#ref-2); here it adds 8.8 points (Fig. 5C). The longer span shows the early model losing about 10.7 points over 554 days and the late one about 3 points<!--calc-->. Verdict: standard.

### M06 Decoding: convolutional syllable classifier

**Usual approach:** A neural-network classifier in 5 of 6 earlier discrete-unit ECoG speech classifiers in paralysis (Appendix), including a CNN on this participant's commands [[6]](#ref-6); the only earlier decoder on this task used LDA or NCA with k-nearest neighbours (k = 30) [[2]](#ref-2). The paper uses an EEGNet-based CNN with residual and squeeze-and-excitation blocks.

**State of the art:** On held-out later sessions of this task, about 40% at days 341–393 (2024, Fig. 5a) [[2]](#ref-2); this paper 65.9% (months 12–25) and 55.67% (months 7–25). No other group reports this task (Appendix).

The lead is about 26 points, a 65% relative gain<!--calc-->, beyond the day-to-day spread of both studies (95% CI 64.20–67.59% here; 2024 sessions within roughly 35–55%, Fig. 5a), with comparable training data (40 sessions per window in 2024, 40 days here). It repeats in two independently trained models, both above the 2024 centre near 40%. Verdict: ahead on result, one participant; with no linear baseline on the same splits, the share of the residual and attention blocks is open.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt repetition of 12 cued syllables | Cued overt or attempted speech | – | standard |
| M02 Training-only supervision | Cued syllable identity as label | Cued class labels | – | standard |
| M03 Training and adaptation | Fixed models from months 1-6 and 7-11, tested on all later days | Refit or retrained, 11 of 17 earlier decoders (11) | Months 0-5 and 6-10 models tested at days 341-393, no trend [[2]](#ref-2) | standard |
| M04 Use-time action | Offline replay of overt syllable trials | Online or offline cued trials | – | standard |
| M05 Sensors | Two 8x8 ECoG grids, 60 ventral electrodes, high gamma | Chronic ECoG or intracortical arrays | – | standard |
| M06 Processing and decoding | EEGNet-based CNN with residual and attention blocks | Neural network, 5 of 6 earlier ECoG classifiers (5) | About 40% (12 classes) at days 341-393 [[2]](#ref-2) | ahead |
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
- M06: a linear decoder on the same splits, so the classifier's share of the 26-point gain is measured<!--calc-->.
- M04: the same fixed decoder used online for more than a year; M13: participants with faster progression.

## Questions for the authors

- On which test days was Δ = 8.8% computed, and how do the two models compare on months 12–25 alone?
- How many training runs or seeds per model, and was model selection limited to the 10 validation days?
- How do the 40 training "days" map to the 166 sessions, and which 6 sessions were excluded as anomalous?
- What does the CNN score when trained on the 2024 windows (months 0–5 and 6–10) and tested on days 341–393?

## Appendix: literature search

Chronology: target first public 2026-03 (Research Square v1); prior = first public before 2025-09; [concurrent] 2025-09 to 2026-09. Versions and multiple reports of one experiment merged by title; every candidate given an include or exclude decision.

- M03 chronic-intracranial-speech-decoder-across-months. Inclusion rule: speech decoders built from chronically implanted intracranial electrodes (ECoG, intracortical, sEEG) in people with paralysis or a speech impairment, offline or online; acute or epilepsy-monitoring recordings, non-speech BCIs, neuroscience-only analyses, hardware, reviews and non-invasive signals excluded; classified by cross-day regime. Counts: 1,526 slot-filled and 476 keyword matches (unique studies, all years) plus 64 in the main text only; 622 candidates decided<!--calc-->, 21 prior studies included. Design labels (confirmed, unique studies): 6 refit, retrained or adapted on the test day or within days; 5 retrained on accumulated data; 6 one fixed decoder tested at least one month after training; 2 of 17 compare training windows on the same later days; 4 unassigned. Usual design: refit or retrained, 11 of 17. Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[7]](#ref-7), [[6]](#ref-6). Known-item recall 0.75. Non-speech long-term ECoG studies cited by the target (click and exoskeleton BCIs) excluded from the count.
- M06 chronic-ecog-discrete-speech-classifier. Inclusion rule: classifiers of discrete speech units (words, syllables, commands, letters) from chronically implanted ECoG in people with paralysis; intracortical, sEEG, epilepsy-monitoring ECoG, continuous synthesis and speech detection excluded. Counts: 7,345 slot-filled and 69 keyword matches (unique studies, all years); 95 candidates decided, 6 prior studies included. Design labels (confirmed): neural network 5 of 6; LDA or NCA with k-nearest neighbours 1 of 6. Read: [[2]](#ref-2), [[6]](#ref-6), [[3]](#ref-3). Known-item recall 0.25.

## References

Numbered by first citation. BibTeX in the same order and keys: [stable-speech-bci-performance-during-slow-progression-of-als-a-longitudinal-ecog-study.bib](stable-speech-bci-performance-during-slow-progression-of-als-a-longitudinal-ecog-study.bib).

1. <a id="ref-1"></a>Ouyang, Z., Walmsley, K., Luo, S., Tippett, D., Wyse-Sookoo, K., Fifer, M., et al. “Stable speech BCI performance during slow progression of ALS: A longitudinal ECoG study.” *Research Square (preprint)*, 2026. doi:[10.21203/rs.3.rs-9156039/v1](https://doi.org/10.21203/rs.3.rs-9156039/v1). [wiki: doi-10.21203-rs.3.rs-9156039-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9156039-v1/article.md) [wiki: doi-10.21203-rs.3.rs-9156039.v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9156039.v1/article.md) [wiki: pmc-13042181-alsspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13042181-alsspeech/article.md) [wiki: pmc-13042181-ecog-als-longitudinal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13042181-ecog-als-longitudinal/article.md) [wiki: pmc-13042181-stableals](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-13042181-stableals/article.md)
2. <a id="ref-2"></a>Wyse-Sookoo, K., Luo, S., Candrea, D., Schippers, A., Tippett, D. C., Wester, B., et al. “Stability of ECoG high gamma signals during speech and implications for a speech BCI system in an individual with ALS: a year-long longitudinal study.” *Journal of Neural Engineering*, 2024, 21(4), 046016. doi:[10.1088/1741-2552/ad5c02](https://doi.org/10.1088/1741-2552/ad5c02). [wiki: doi-10.1088-1741-2552-ad5c02](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ad5c02/article.md) [wiki: pmc-11245360-ecogstab](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11245360-ecogstab/article.md) [wiki: pmc-PMC11245360](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-PMC11245360/article.md)
3. <a id="ref-3"></a>Moses, D. A., Metzger, S. L., Liu, J. R., Anumanchipalli, G. K., Makin, J. G., Sun, P. F., et al. “Neuroprosthesis for Decoding Speech in a Paralyzed Person with Anarthria.” *New England Journal of Medicine*, 2021, 385, 217-227. doi:[10.1056/NEJMoa2027540](https://doi.org/10.1056/NEJMoa2027540). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neuroprosthesis-for-decoding-speech-in-a-paralyzed-person-with-anarthria) [wiki: doi-10.1056-nejmoa2027540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1056-nejmoa2027540/article.md) [wiki: pmc-8972947-nejmspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8972947-nejmspeech/article.md)
4. <a id="ref-4"></a>Metzger, S. L., Littlejohn, K. T., Silva, A. B., Moses, D. A., Seaton, M. P., Wang, R., et al. “A high-performance neuroprosthesis for speech decoding and avatar control.” *Nature*, 2023, 620, 1037-1046. doi:[10.1038/s41586-023-06443-4](https://doi.org/10.1038/s41586-023-06443-4). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control) [wiki: doi-10.1038-s41586-023-06443-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-023-06443-4/article.md)
5. <a id="ref-5"></a>Silva, A. B., Liu, J. R., Metzger, S. L., Bhaya-Grossman, I., Dougherty, M. E., Seaton, M. P., et al. “A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages.” *Nature Biomedical Engineering*, 2024, 8, 977-991. doi:[10.1038/s41551-024-01207-5](https://doi.org/10.1038/s41551-024-01207-5). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages) [wiki: pmc-pmc11554235](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11554235/article.md) [wiki: pmc-11554235-bilingual](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11554235-bilingual/article.md)
6. <a id="ref-6"></a>Luo, S., Angrick, M., Coogan, C., Candrea, D. N., Wyse-Sookoo, K., Shah, S., et al. “Stable Decoding from a Speech BCI Enables Control for an Individual with ALS without Recalibration for 3 Months.” *Advanced Science*, 2023, 10(35), 2304853. doi:[10.1002/advs.202304853](https://doi.org/10.1002/advs.202304853). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stable-decoding-from-a-speech-bci-enables-control-for-an-individual-with-als) [wiki: doi-10.1002-advs.202304853](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-advs.202304853/article.md) [wiki: pmc-10724434-stablebci](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10724434-stablebci/article.md)
7. <a id="ref-7"></a>Wairagkar, M., Card, N. S., Singer-Clark, T., Hou, X., Iacobacci, C., Miller, L. M., et al. “An instantaneous voice-synthesis neuroprosthesis.” *Nature*, 2025, 644, 145-152. doi:[10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3). First public as bioRxiv preprint doi:10.1101/2024.08.14.607690 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-instantaneous-voice-synthesis-neuroprosthesis) [wiki: pmc-12369848-voice-synth-np](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voice-synth-np/article.md)

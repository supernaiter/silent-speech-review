# Spatiotemporal encoding signatures of covert speech revealed by source-localized EEG and fMRI

Zhang, Jiang, Teo, Bhuvanakantham, Guo, et al. Communications Biology, 2026. [doi:10.1038/s42003-026-11102-1](https://doi.org/10.1038/s42003-026-11102-1)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Covert production of five printed command phrases | Cued imagined words or phrases |  | ● Standard (Same task and phrases as FAST [@jiang2025fast].) |
| M02 Teacher signal | Phrase class labels | Class labels |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | Per-participant SVM; cross-participant test at chance (20.56%) | Per-participant training |  | ● Standard (Held-out-participant training on the same recordings reached 23.9% [@jiang2025fast].) |
| M04 Use-time act | First of five utterances, 0-600 ms after text onset, 100 trials per participant | One production per trial |  | ● Standard (Discards four utterances; five gave 34.7% in FAST [@jiang2025fast].) |
| M05 Sensing | 64-channel EEG, individual MRI, fMRI in a separate session (49 of 57) | EEG alone | 78 of 8,995 | ● Standard (Same-cohort fMRI precedes it [@yoshimura2016covert] [@liwicki2022bimodal]; largest such cohort behind a decoder.) |
| M06 Decoding | sLORETA currents in 148 regions, linear SVM | Sensor-space input | 82 of 8,995 | ● Standard (Precedent [@yoshimura2016covert]; own channel-level SVM 26.23%, not significantly lower (Supp. S2).) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed set.) |
| M08 Output | One of five phrase labels | Class label |  | ● Standard (Closed set.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Printed phrase at t = 0 for 1.5 s | Cued class |  | ● Standard (Window starts at text onset; ocular components alone decode 25.91% (Supp. S12).) |
| M12 Evaluation | Leave-one-block-out; within-block permutation null (20.01%) | Per-participant cross-validation against chance |  | ● Standard (Within-block permutation null; no count of participants above chance.) |
| M13 Hardware & limits | Offline; 57 healthy male adults | Offline, healthy participants |  | ● Standard (Authors note the male-only sample.) |

</details>

## Verdict

At publication the five-phrase covert-speech decoder stood below the best earlier result reported for the same 57 participants: 27.26% from the first utterance of each trial (per-participant SVM, chance 20.01%) [[1]](#ref-1), against 28.4% from one utterance and 34.7% from all five for the same group's FAST [[2]](#ref-2); no later result on these recordings exists. Both changed components are standard: source-space input (M06) and same-participant EEG and fMRI (M05) were combined in 2016 [[3]](#ref-3) and fused in 2022 [[4]](#ref-4) (Appendix), though 49 participants is the largest such cohort behind a decoder. The paper's own channel-level SVM reaches 26.23%, not significantly below 27.26% (Supplementary Note S2): localization buys interpretability, not accuracy, unlike the 19-point gain in 2016<!--calc-->. "Predominantly individual-specific" encoding rests on a chance-level cross-participant SVM (20.56%), while FAST, trained on other participants of the same recordings, reached 23.9% from one utterance [[2]](#ref-2). The decoded window opens with the printed phrase and ocular components alone decode the phrases (Supplementary Note S12), so reading is bounded, not excluded, as the authors concede.

## Against the field, component by component

### M06 Decoder input: source-localized cortical time courses

**Usual approach:** 82 of 83 earlier scalp-EEG covert-speech classifiers use sensor signals (Appendix); the exception is Yoshimura et al. 2016, three classes, cortical currents with an fMRI prior [[3]](#ref-3). The paper feeds sLORETA currents in 148 regions to a linear SVM.

**State of the art:** on the same recordings, the sensor-space FAST (2025) reached 28.4% from one utterance and 34.7% from five [[2]](#ref-2), 1.1 and 7.4 points above the source-space SVM<!--calc-->, with 2-s inputs and pretraining on other participants.

The authors ran the matched test themselves: a channel-level SVM gives 26.23% against 27.26%, paired p = .079, with per-participant accuracies correlated at r = 0.79 (Supplementary Note S2). Localization adds 1.03 points<!--calc-->, against 58.5% versus 39.5% when Yoshimura et al. held the classifier fixed [[3]](#ref-3). Two caveats: the channel-level script averages twelve 50-ms windows per channel instead of 150 samples (authors' code), and the paper drops the fMRI constraint on the inverse that the 2016 precedent and the group's own 2024 EEG and fMRI study used [[5]](#ref-5). Verdict: standard.

### M05 Sensors: fMRI from the same cohort as a validation channel

**Usual approach:** 78 of 83 earlier studies record EEG alone; 5, on two datasets, add same-task fMRI from the same participants (Appendix): ten participants with fMRI as a source prior [[3]](#ref-3), and a four-participant bimodal set fused in the decoder [[4]](#ref-4). The paper keeps fMRI out of the decoder and compares 5 by 5 dissimilarity matrices (RSA).

**State of the art:** fused EEG and fMRI gave 71.72% against 62.81% for EEG alone (binary, 4 subjects, 2022) [[4]](#ref-4); the paper has no fused decoder to compare.

Cohort size is the strength: 49 participants against 10 and 4 behind earlier decoders, and 32 in the group's 2024 mapping study [[5]](#ref-5). The validation is thin: each matrix has 10 phrase pairs<!--calc-->, the left-sensorimotor correlation is 0.094 (one-tailed p = 0.039) and the right cluster's 0.081 (p = 0.064) a "trend", so anatomical specificity rests on a difference of p-values that is never tested [[1]](#ref-1). fMRI patterns span five utterances, EEG patterns 600 ms of the first (Methods, RSA procedure). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Covert production of five printed command phrases | Cued imagined words or phrases | – | standard |
| M02 Training-only supervision | Phrase class labels | Class labels | – | standard |
| M03 Training and adaptation | Per-participant SVM; cross-participant test at chance (20.56%) | Per-participant training | – | standard |
| M04 Use-time action | First of five utterances, 0-600 ms after text onset, 100 trials per participant | One production per trial | – | standard |
| M05 Sensors | 64-channel EEG, individual MRI, fMRI in a separate session (49 of 57) | EEG alone (78) | – | standard |
| M06 Processing and decoding | sLORETA currents in 148 regions, linear SVM | Sensor-space input (82) | 28.4% from one utterance on the same recordings (2025) [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of five phrase labels | Class label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Printed phrase at t = 0 for 1.5 s | Cued class | – | standard |
| M12 Evaluation | Leave-one-block-out; within-block permutation null (20.01%) | Per-participant cross-validation against chance | – | standard |
| M13 Device and cost | Offline; 57 healthy male adults | Offline, healthy participants | – | standard |

## Where the claims outrun the evidence

- Individual specificity: the leave-one-participant-out SVM gives 20.56%, read as phrase patterns being "predominantly individual-specific" [[1]](#ref-1). Held-out-participant training on the same recordings gave 23.9% from one utterance and 26.9% from five (Table III of [[2]](#ref-2)), cited only for a "two-tier strategy". The null holds for a linear SVM on a 600-ms window; FAST's 2-s input also spans reading, so what transfers is unresolved.
- Reading confound: the phrase is shown from t = 0 and the window is 0 to 600 ms. Dropping 34 visual regions lowers accuracy from 27.26% to 25.74%, and the authors note that the fixed inverse leaves activity of deleted parcels in the rest (Supplementary Note S11). Ocular components alone reach 25.91%, and adding back lateral eye-movement components adds 3.44 points (Supplementary Note S12); the authors removed them per participant and concede their controls "bound, but do not eliminate, this reading-related contribution" [[1]](#ref-1).
- Articulation: no EMG was recorded, and muscle-classified components alone decode above their permutation null, as the authors report [[1]](#ref-1).

## What the field needs next

- M06: the channel-level control at the same 150-sample resolution, and source estimation with an fMRI constraint as in [[3]](#ref-3).
- M03: cross-participant tests of the SVM and FAST on one window, separating classifier from encoding.
- M11: a delay between the printed phrase and a go signal.
- M05: a fused EEG and fMRI decoder at this cohort size, scored against [[4]](#ref-4).

## Questions for the authors

- Why does the channel-level control average twelve 50-ms windows while the source-space SVM uses 150 samples?
- How many of the 57 participants (individual range 13 to 51%) exceed chance individually?
- What box constraint does the linear SVM use, and are the source-space z-scoring statistics taken from training folds only?
- Why is the cross-participant null not compared with earlier held-out-participant results on these recordings?

## Appendix: literature search

- Window: target first public 2026-10 (Article in Press, online 2026-10-06); prior before 2026-04; [concurrent] 2026-04 to 2027-04.
- M06 and M05, noninvasive-speech-decoding-source-space-features (topic table, appended). Inclusion rule: closed-set decoders of imagined, covert or inner speech from scalp EEG, taken from the 167 unique titles of the imagined-speech EEG word-classification topic table plus covert-speech EEG decoders with source-space input found by a source-term keyword scan over the whole collection; reviews, the competition report, intracranial recordings, analyses and data descriptors without a decoder, and subject identification excluded; versions merged by title. Designs: source-space versus sensor-space classifier input (a source term used only for display, related work or references does not count), and EEG with fMRI recorded from the same participants on the same task, counted per study whether or not the decoder uses the fMRI. Counts: 7,345 unique studies slot-filled and 655 unique studies by pattern match in the topic table (all years); 168 candidates decided: 36 excluded, 21 merged as versions, 110 included (83 prior, 12 [concurrent], 15 date unresolved). Design labels per study for the 83 prior: sensor-space 82, source-space 1 [[3]](#ref-3), none unclassified; 28 of the 83 contain a source term and each was labelled from its context. EEG with fMRI from the same participants: 5 of 83, on two datasets (the four-participant bimodal set in four papers, one of which decodes its EEG only). Source-term keyword matches over the whole collection: 397 records. Recall sample: 20 priors without a source term drawn at random (seed 11), none with source-space input. Known-item recall: 1.0 (2 of 2) for this review's seeds; 1.0 in the topic table. Read: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2) (same group, same recordings, Table III).
- Same-group work not included in the counts: the 2024 simultaneous EEG and fMRI mapping study (32 participants, fMRI-constrained sources, no decoder) [[5]](#ref-5); a 2025 knowledge-transfer decoder on a 54-participant version of the recordings whose abstract states no accuracy, unclassified [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, W., Jiang, M., Teo, K. A. C., Bhuvanakantham, R., Guo, Z., Zhang, S., et al. “Spatiotemporal encoding signatures of covert speech revealed by source-localized EEG and fMRI.” *Communications Biology*, 2026. doi:[10.1038/s42003-026-11102-1](https://doi.org/10.1038/s42003-026-11102-1). Target. Article in Press (received 2026-05-20, accepted 2026-09-23). [wiki: commsbio-11102-covtsig](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/commsbio-11102-covtsig/article.md) [wiki: doi-s42003-026-11102-1-covtsig](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-s42003-026-11102-1-covtsig/article.md)
2. <a id="ref-2"></a>Jiang, M., Ding, Y., Zhang, W., Teo, K. A. C., Fong, L., Zhang, S., et al. “Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer.” *arXiv preprint (eess.SP)*, 2025. doi:[10.48550/arXiv.2504.03762](https://doi.org/10.48550/arXiv.2504.03762). arXiv:[2504.03762](https://arxiv.org/abs/2504.03762). Prior; same group and same 57-participant recordings (five phrases, five covert blocks of 20 trials, five utterances per trial). Later version: IEEE Journal of Biomedical and Health Informatics 30(6):4974-4984, 2026, doi:10.1109/JBHI.2026.3653025. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-covert-speech-from-eeg-using-a-functional-areas-spatio-temporal-transformer) [wiki: arxiv-2504.03762](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.03762/article.md)
3. <a id="ref-3"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; EEG cortical currents with an fMRI prior from the same participants. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
4. <a id="ref-4"></a>Simistira Liwicki, F., Gupta, V., Saini, R., De, K., Abid, N., Rakesh, S., et al. “Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI.” *bioRxiv preprint*, 2022. doi:[10.1101/2022.05.24.492109](https://doi.org/10.1101/2022.05.24.492109). Prior; v1 posted 2022-05-25 under this title; v3 (2022-11-30) retitled "Bimodal electroencephalography-functional magnetic resonance imaging dataset for inner-speech recognition". Same-task EEG and fMRI from the same four participants, fused decoders. [wiki: biorxiv-2022.05.24.492109](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2022.05.24.492109/article.md)
5. <a id="ref-5"></a>Zhang, W., Jiang, M., Teo, K. A. C., Bhuvanakantham, R., Fong, L., Sim, W. K. J. “Revealing the spatiotemporal brain dynamics of covert speech compared with overt speech: A simultaneous EEG-fMRI study.” *NeuroImage*, 2024, 293, 120629. doi:[10.1016/j.neuroimage.2024.120629](https://doi.org/10.1016/j.neuroimage.2024.120629). Prior; same group; cited by the target as ref. 26; mapping study without a decoder. Author list truncated to the first six.
6. <a id="ref-6"></a>Guo, Z., Jiang, M., Liu, C., Wu, M., Lu, J., Gulyás, B., et al. “Enhancing EEG-based Covert Speech Decoding through Knowledge Transfer.” *ICASSP 2025 - 2025 IEEE International Conference on Acoustics, Speech and Signal Processing*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10889189](https://doi.org/10.1109/ICASSP49660.2025.10889189). Prior; same group; cited by the target as ref. 50; 54-participant covert and overt EEG data.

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
- [`components/M06/noninvasive-speech-decoding-source-space-features.csv`](../../components/M06/noninvasive-speech-decoding-source-space-features.csv): M06 topic "noninvasive-speech-decoding-source-space-features", every candidate paper with its decision (7345 slot-filled, 655 pattern match, usual design in 8, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models](../brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models/) (2026). Below BrainLLM's Narratives score (0.128 vs 0.138 BLEU-1, larger LLM, random split). Atlas region means beat PCA only when PCA lacks warm-up, and an earlier decoder already used them.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

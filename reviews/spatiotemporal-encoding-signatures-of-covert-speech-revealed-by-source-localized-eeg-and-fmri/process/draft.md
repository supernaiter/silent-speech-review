# Spatiotemporal encoding signatures of covert speech revealed by source-localized EEG and fMRI

Zhang, Jiang, Teo, Bhuvanakantham, Guo, et al. Communications Biology, 2026. [doi:10.1038/s42003-026-11102-1](https://doi.org/10.1038/s42003-026-11102-1)

## Verdict

At publication the five-phrase covert-speech decoder stood below the best earlier result on its own recordings: 27.26% from the first utterance of each trial (linear SVM, per participant, leave-one-block-out, chance 20.01%) [[1]](#ref-1), against 28.4% from one utterance and 34.7% from all five for the same group's FAST on the same 57 participants [[2]](#ref-2), and no later result has changed that. Both changed components are standard: source-space decoder input (M06) and same-cohort EEG and fMRI (M05) were both used in 2016 [[3]](#ref-3), and fused EEG and fMRI in 2022 [[4]](#ref-4) (Appendix), although 57 and 49 participants far exceed their 10 and 4. No sensor-space classifier with the same features and window is reported, so what localization adds to decoding is unmeasured, whereas the 2016 precedent ran that control [[3]](#ref-3). The conclusion that phrase encoding is "predominantly individual-specific" rests on a chance-level cross-participant SVM (20.56%), while FAST, trained on the other participants of the same recordings, reached 23.9% from one utterance [[2]](#ref-2). The decoding window opens when the printed phrase appears, so reading and production planning are mixed in the decoded signal, as the authors concede (Limitations).

## Against the field, component by component

### M06 Decoder input: source-localized cortical time courses

**Usual approach:** 82 of 83 earlier scalp-EEG covert-speech classifiers use sensor signals (Appendix); the exception is Yoshimura et al. 2016, three classes, cortical currents with an fMRI prior [[3]](#ref-3). The paper feeds sLORETA currents in 148 regions to a linear SVM.

**State of the art:** on the same recordings, the sensor-space FAST (2025) reached 28.4% from one utterance and 34.7% from five [[2]](#ref-2), 1.1 and 7.4 points above the source-space SVM<!--calc-->; FAST uses 2-s inputs and pretraining on other participants, so this is not a matched test of input space.

The Introduction motivates source space by volume conduction at "the sensor level" [[1]](#ref-1), yet its alternative decoder, EEGNet (Supplementary Note S2), changes the classifier, not the space. Yoshimura et al. held the classifier fixed and found currents ahead of sensors, 58.5% against 39.5%, chance 33.3% [[3]](#ref-3). Without that control no part of the 27.26% can be credited to localization [[1]](#ref-1). Verdict: standard.

### M05 Sensors: fMRI from the same cohort as a validation channel

**Usual approach:** 78 of 83 earlier studies record EEG alone; 5, from two groups, add fMRI from the same participants on the same task (Appendix): as a source prior [[3]](#ref-3) or fused in a four-participant inner-speech decoder [[4]](#ref-4). The paper keeps fMRI out of the decoder and compares 5 by 5 dissimilarity matrices (RSA).

**State of the art:** fused EEG and fMRI gave 71.72% against 62.81% for EEG alone (binary, 4 subjects, 2022) [[4]](#ref-4); the paper has no fused decoder to compare.

Cohort size is the real advance: 49 participants with both modalities against 10 and 4 before. The validation is thin: each matrix has 10 phrase pairs<!--calc-->, the left-sensorimotor correlation is 0.094 (one-tailed p = 0.039) and the right cluster's 0.081 (p = 0.064) a "trend", so anatomical specificity rests on a difference of p-values that is never tested [[1]](#ref-1). fMRI patterns span all five utterances (10-s regressor), EEG patterns the first 600 ms of the first (Methods, RSA procedure). Verdict: standard.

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

- Individual specificity: the leave-one-participant-out SVM gives 20.56%, read as phrase patterns being "predominantly individual-specific" [[1]](#ref-1). Held-out-participant training on the same recordings gave 23.9% from one utterance and 26.9% from five (Table III of [[2]](#ref-2)), a work the paper cites only for a "two-tier strategy". The null belongs to a linear SVM on a 600-ms window, not to the encoding.
- Reading confound: the phrase is shown for 1.5 s from t = 0 and the decoded window is 0 to 600 ms; the authors concede that their controls "bound, but do not eliminate, this reading-related contribution" [[1]](#ref-1). Dropping visual regions (Supplementary Note S11) can leave visual signal that the inverse solution spreads into neighbouring regions<!--calc-->.
- Articulation: no EMG was recorded, and muscle-classified components alone decode above their permutation null, as the authors report [[1]](#ref-1).
- Individual accuracies range 13 to 51% around 20% chance, with no count of participants above chance [[1]](#ref-1).

## What the field needs next

- M06: the same SVM and window in sensor and in source space, and with an fMRI prior as in [[3]](#ref-3).
- M03: cross-participant tests of the SVM and of FAST on the same window, separating classifier capacity from individual encoding.
- M11: a delay between the printed phrase and a go signal, so that reading and planning separate.
- M05: a fused EEG and fMRI decoder at this cohort size, scored against [[4]](#ref-4).

## Questions for the authors

- What is the sensor-space SVM accuracy with the same 0 to 600 ms window and cross-validation?
- How many of the 57 participants exceed chance individually?
- Were SVM regularization and feature scaling fixed in advance or tuned, and inside which folds?
- Why is the cross-participant null not compared with the held-out-participant results reported earlier for these recordings?

## Appendix: literature search

- Window: target first public 2026-10 (Article in Press, online 2026-10-06); prior before 2026-04; [concurrent] 2026-04 to 2027-04.
- M06 and M05, noninvasive-speech-decoding-source-space-features (topic table, appended). Inclusion rule: closed-set decoders of imagined, covert or inner speech from scalp EEG, taken from the 167 unique titles of the imagined-speech EEG word-classification topic table plus covert-speech EEG decoders with source-space input found by a source-term keyword scan over the whole collection; reviews, the competition report, intracranial recordings, analyses and data descriptors without a decoder, and subject identification excluded; versions merged by title. Designs: source-space versus sensor-space classifier input (a source term used only for display, related work or references does not count), and EEG with fMRI from the same participants on the same task. Counts: 7,345 unique studies slot-filled and 655 unique studies by pattern match in the topic table (all years); 168 candidates decided: 36 excluded, 21 merged as versions, 110 included (83 prior, 12 [concurrent], 15 date unresolved). Design labels per study for the 83 prior: sensor-space 82, source-space 1 [[3]](#ref-3), none unclassified; 28 of the 83 contain a source term and each was labelled from its context. EEG with fMRI from the same participants: 5 of 83, two groups. Source-term keyword matches over the whole collection: 397 records. Recall sample: 20 priors without a source term drawn at random (seed 11), none with source-space input. Known-item recall: 1.0 (2 of 2) for this review's seeds; 1.0 in the topic table. Read: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2) (same group, same recordings, Table III).

## References

Numbered by first citation. BibTeX in the same order and keys: [spatiotemporal-encoding-signatures-of-covert-speech-revealed-by-source-localized-eeg-and-fmri.bib](spatiotemporal-encoding-signatures-of-covert-speech-revealed-by-source-localized-eeg-and-fmri.bib).

1. <a id="ref-1"></a>Zhang, W., Jiang, M., Teo, K. A. C., Bhuvanakantham, R., Guo, Z., Zhang, S., et al. “Spatiotemporal encoding signatures of covert speech revealed by source-localized EEG and fMRI.” *Communications Biology*, 2026. doi:[10.1038/s42003-026-11102-1](https://doi.org/10.1038/s42003-026-11102-1). Target. Article in Press (received 2026-05-20, accepted 2026-09-23). [wiki: commsbio-11102-covtsig](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/commsbio-11102-covtsig/article.md) [wiki: doi-s42003-026-11102-1-covtsig](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-s42003-026-11102-1-covtsig/article.md)
2. <a id="ref-2"></a>Jiang, M., Ding, Y., Zhang, W., Teo, K. A. C., Fong, L., Zhang, S., et al. “Decoding Covert Speech from EEG Using a Functional Areas Spatio-Temporal Transformer.” *arXiv preprint (eess.SP)*, 2025. doi:[10.48550/arXiv.2504.03762](https://doi.org/10.48550/arXiv.2504.03762). arXiv:[2504.03762](https://arxiv.org/abs/2504.03762). Prior; same group and same 57-participant recordings (five phrases, five covert blocks of 20 trials, five utterances per trial). Later version: IEEE Journal of Biomedical and Health Informatics 30(6):4974-4984, 2026, doi:10.1109/JBHI.2026.3653025. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-covert-speech-from-eeg-using-a-functional-areas-spatio-temporal-transformer) [wiki: arxiv-2504.03762](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.03762/article.md)
3. <a id="ref-3"></a>Yoshimura, N., Nishimoto, A., Belkacem, A. N., Shin, D., Kambara, H., Hanakawa, T., et al. “Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents.” *Frontiers in Neuroscience*, 2016, 10, 175. doi:[10.3389/fnins.2016.00175](https://doi.org/10.3389/fnins.2016.00175). Prior; EEG cortical currents with an fMRI prior from the same participants. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents) [wiki: doi-10.3389-fnins.2016.00175](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2016.00175/article.md) [wiki: pmc-4853397-covertvowel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4853397-covertvowel/article.md)
4. <a id="ref-4"></a>Simistira Liwicki, F., Gupta, V., Saini, R., De, K., Abid, N., Rakesh, S., et al. “Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI.” *bioRxiv preprint*, 2022. doi:[10.1101/2022.05.24.492109](https://doi.org/10.1101/2022.05.24.492109). Prior; same-task EEG and fMRI from the same four participants, fused decoders. [wiki: biorxiv-2022.05.24.492109](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2022.05.24.492109/article.md)

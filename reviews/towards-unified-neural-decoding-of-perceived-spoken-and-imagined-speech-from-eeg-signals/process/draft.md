# Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals

Jung-Sun Lee, Ha-Na Jo, Seo-Hyun Lee. arXiv preprint (cs.AI), 2024. [arXiv:2411.09243](https://arxiv.org/abs/2411.09243)

## Verdict

The headline, 56.94% accuracy for EEGNet on phase-lag-index input over all bands (Table I) [[1]](#ref-1), has no comparable result before or since: the recording is private, Table I never states which classes it scores, and the group's 2025 re-analysis of the same ten participants and 20 classes reports connectivity, not accuracy [[2]](#ref-2) [later]. The recording (M04) puts heard, overt, whispered and imagined speech on the same words, but its parts predate it: heard, overt and imagined speech from the same group in 2021 [[3]](#ref-3), whispered and unspoken speech on EEG in 2006 [[4]](#ref-4); standard. The decoder input (M06), phase locking value (PLV) and phase lag index (PLI) per band fed to three published networks, is standard: 11 of 87 classified earlier imagined-speech EEG decoders used cross-channel input, one of them phase coherence per band [[5]](#ref-5) (Appendix). The title's unified decoding is untested: no result separates the four speech states and no chance level is given (Table I, §III-A), and the abstract's model ranking contradicts Table I.

## Against the field, component by component

### M04 Task and recording: four speech modes on the same words

**Usual approach:** None of 32 earlier scalp-EEG imagined-speech decoders with source text records whispered speech (Appendix); the closest design is the same group's 2021 recording of imagined speech, overt speech, speech perception and rest on 12 words [[3]](#ref-3). The paper adds whispered speech and a 1.5-s listening interval before production in each trial (Fig. 1).

**State of the art:** No scalp-EEG study in the population reports accuracy per mode across heard, overt, whispered and imagined speech (Appendix); the furthest whispered-and-imagined test is intracranial, real-time synthesis in one participant with depth electrodes (2021) [[6]](#ref-6).

Whispered speech was not new to EEG: Alsaleh describes Wester's 2006 recordings, in which "the author also studied whispering, silent speech, and silent mumbling" alongside unspoken speech [[4]](#ref-4). It joins two existing designs, and no result decodes the modes against each other (Table I): standard. Listening precedes production within each trial (Fig. 1), so heard-versus-produced is also early-versus-late. Overt and whispered speech move the face, and the 30-45 Hz gamma band carries muscle activity, yet only channels with eye artifacts are rejected (§II-C). The authors concede that high frequencies "may include noise artifacts from physical activities such as eyebrow and head movements" (§III-B), yet gamma carries their model ranking and imagined-versus-overt contrast.

### M06 Decoder input: phase connectivity per band into published networks

**Usual approach:** 76 of 87 classified imagined-speech EEG decoders first public before 2024-05 used per-channel features; 11 used cross-channel input (Appendix). The paper passes PLV and PLI per band (§II-D) to EEGNet, ShallowConvNet and FBCNet unchanged.

**State of the art:** The closest design feeds mean phase coherence and magnitude-squared coherence in the alpha, beta and gamma bands to ResNet-50, at 79.7% to 95.5% on binary and ternary prompt sets of the ASU imagined-speech data (2021) [[5]](#ref-5); learned connectivity graphs followed in 2022 [[7]](#ref-7). Neither shares the target's task, so no matched gap exists.

Per-channel band power is extracted (§II-C) but not scored, so whether connectivity beats per-channel features is unanswered. PLI against PLV does not answer it: over all bands EEGNet gains 3.74 points with PLI (56.94 ± 1.60% against 53.20 ± 1.84%) while FBCNet loses 0.40 (54.51 ± 1.86% against 54.91 ± 1.37%) (Table I)<!--calc-->. The graph-based models the authors plan next (§IV) were tried in 2022 [[7]](#ref-7). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 20 words, five categories of four | Closed word or command set | – | standard |
| M02 Training-only supervision | Class labels only | Class labels without audio | – | standard |
| M03 Training and adaptation | Trained from scratch, 100 epochs | Per-subject training from scratch | – | standard |
| M04 Use-time action | Heard, overt, whispered, imagined; same words | No whispered condition (32) | – | standard |
| M05 Sensors | 128-channel scalp EEG, 1,000 Hz | Multichannel scalp EEG | – | standard |
| M06 Processing and decoding | PLV or PLI per band into three published CNNs | Per-channel features (76) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Class set of Table I not stated | One label per trial from a stated class set | – | not reported |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue-locked trial labels | Cue-locked trial labels | – | standard |
| M12 Evaluation | One 70/20/10 split, seed 123 | Random trial-level split or k-fold over pooled trials | – | standard |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- Table I gives one accuracy per network, band and measure, with no class set, per-state accuracy or chance level (§II-D, §III-A); chance would be 5% for 20 words and 25% for four states<!--calc-->. The group's 2021 study stated chance, 11.11%, and used five-fold cross-validation [[3]](#ref-3).
- The abstract and §IV credit "the spatial conventional neural network module". Table I's highest cell is EEGNet with PLI over all bands, 56.94 ± 1.60% against 54.51 ± 1.86% for FBCNet; in gamma with PLV, FBCNet leads EEGNet by 0.53 points (49.05 ± 1.45% against 48.52 ± 1.69%), inside either spread<!--calc-->. §III-A assigns EEGNet's 48.52% to the beta band, where Table I lists 48.42.
- All results rest on one 70/20/10 split with seed 123 (§II-D).
- §III-B reports imagined-speech connectivity "high in the γ band" (t(9) = 2.45, p = 0.037), then "lower γ PLV" in imagined than overt speech (t(9) = 1.69, p = 0.048); t = 1.69 on 9 degrees of freedom gives p of about 0.063 one-sided<!--calc-->.
- 2,000 trials were recorded (§II-B) but 1,200 analysed (§II-C), with no word on which. The ShallowConvNet citation is a saliency-prediction paper (References), and §IV calls whispered speech "mimed".

## What the field needs next

- M08 and M12: four-state and within-state word classification scored separately, with chance levels and a held-out recording day.
- M06: per-channel band power against PLV and PLI under the same, repeated splits.
- M04: EMG checks on overt and whispered trials; listening in separate trials.

## Questions for the authors

- Which classes does Table I score: 20 words, four speech states, or word-state pairs?
- Is the split per participant, does it mix recording days, and what does ± denote?
- Which 1,200 of the 2,000 recorded trials enter the analysis?
- Which network is "the spatial CNN module", and was the t(9) = 1.69 test one-sided?

## Appendix: literature search

**M04 imagined-speech-eeg-sessions-and-paired-overt-condition.** Inclusion rule: scalp-EEG studies that record imagined, covert or inner speech and decode it, first public before 2024-05-14 (target first public 2024-11-14; [concurrent] 2024-05-14 to 2025-05-14), from the topic population (5,595 slot filled unique studies; 167 pattern match unique studies, all years), plus the decoders the target cites and one decoder known through a citation in a read prior; versions merged by title. Design compared: speech modes recorded on the same items (imagined only, with overt, with heard, with whispered speech). Excluded: reviews, intracranial recordings, synthetic data, analyses without a decoder, and studies first public from 2024-05 or with a 2024 month unresolved. Target-time population: 40 prior unique studies, 32 with source text. Whispered condition: 0 of 32 with source text (the term appears in three only in related work); 1 known through its citation, Wester 2006 [[4]](#ref-4); 7 without source text unclassified. Heard, overt and imagined speech together: Lee et al. 2021 [[3]](#ref-3). Outside the population and read as a deciding prior: [[6]](#ref-6) (intracranial). Read at the deciding passage: [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6) (priors); [[2]](#ref-2) ([later], at its methods passage). Known-item recall 0.5 (2 of 4 imagined-speech EEG decoders the target cites: Lee 2023 and Kim 2023 found; Saha 2019 and Lee 2019 added).

**M06 imagined-speech-eeg-connectivity-feature-decoder.** Inclusion rule: scalp-EEG decoders of imagined, covert or inner speech first public before 2024-05-14: 71 decoders first public before 2021-12 classified in the topic table, plus 19 first public 2021-12 to 2024-05-13 from the M04 topic population and Lee et al. 2019, cited by the target, without source text. Design compared: per-channel features against cross-channel input (covariance, coherence, phase synchrony or learned connectivity). Boundary: common spatial patterns count as per-channel input; connectivity reported only as analysis does not count. Counts: topic table 7,345 slot filled unique studies and 21 pattern match unique studies (all years); target-time population 91 prior unique studies, 87 classified at the methods passage, 4 unclassified: per-channel 76, cross-channel 11 (time-domain covariance 7, coherence or spectral 2, phase synchrony per band 1, learned graph connectivity 1). Read at the deciding passage: [[5]](#ref-5), [[7]](#ref-7) (priors). Known-item recall 0.75 (3 of 4 imagined-speech EEG decoders the target cites).

## References

Numbered by first citation. BibTeX in the same order and keys: [towards-unified-neural-decoding-of-perceived-spoken-and-imagined-speech-from-eeg-signals.bib](towards-unified-neural-decoding-of-perceived-spoken-and-imagined-speech-from-eeg-signals.bib).

1. <a id="ref-1"></a>Lee, J., Jo, H., Lee, S. “Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals.” *arXiv preprint (cs.AI)*, 2024. doi:[10.48550/arXiv.2411.09243](https://doi.org/10.48550/arXiv.2411.09243). arXiv:[2411.09243](https://arxiv.org/abs/2411.09243). Target; arXiv v1 2024-11-14, the only version. [wiki: arxiv-2411-09243-unifieddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411-09243-unifieddec/article.md) [wiki: arxiv-2411-09243-unifpar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411-09243-unifpar/article.md) [wiki: arxiv-2411.09243](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.09243/article.md)
2. <a id="ref-2"></a>Lee, J., Jo, H., Ko, E. “Distinct Theta Synchrony across Speech Modes: Perceived, Spoken, Whispered, and Imagined.” *arXiv preprint*, 2025. arXiv:[2511.07918](https://arxiv.org/abs/2511.07918). Later, same group; the same ten participants and 20 classes re-analysed for theta connectivity. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/distinct-theta-synchrony-across-speech-modes-perceived-spoken-whispered-and-imagined) [wiki: arxiv-2511.07918](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.07918/article.md) [wiki: arxiv-2511.07918-thetasynch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.07918-thetasynch/article.md)
3. <a id="ref-3"></a>Lee, S., Lee, Y., Lee, S. “Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG.” *arXiv preprint*, 2021. arXiv:[2105.14787](https://arxiv.org/abs/2105.14787). Prior, same group; imagined, overt and perceived speech plus rest on 12 words. [wiki: arxiv-2105.14787](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.14787/article.md)
4. <a id="ref-4"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *PhD thesis, University of Sheffield*, 2019. <https://etheses.whiterose.ac.uk/24588/> Prior; describes Wester (2006), EEG of whispered, mouthed, mumbled and unspoken speech (Sec. 3.5.1). [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)
5. <a id="ref-5"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9, 135371–135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Prior; mean phase coherence and magnitude-squared coherence per band as CNN input. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
6. <a id="ref-6"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior; whispered and imagined speech decoded in real time from depth electrodes, one participant. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md)
7. <a id="ref-7"></a>Einizade, A., Mozafari, M., Jalilpour, S., Bagheri, S., Hajipour Sardouie, S. “Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques.” *Neuroscience Informatics*, 2022, 2(3), 100091. doi:[10.1016/j.neuri.2022.100091](https://doi.org/10.1016/j.neuri.2022.100091). Prior; graph-learned functional connectivity as decoder input. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-decoding-of-imagined-speech-from-eeg-signals-using-the-fusion-of-graph-signal-processing-and-g) [wiki: doi-10.1016-j.neuri.2022.100091](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.neuri.2022.100091/article.md)

# Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals

Jung-Sun Lee, Ha-Na Jo, Seo-Hyun Lee. arXiv preprint (cs.AI), 2024. [arXiv:2411.09243](https://arxiv.org/abs/2411.09243)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 20 words, five categories of four | Closed word or command set |  | ● Standard (Private recording; words listed in Sec. II-B.) |
| M02 Teacher signal | Class labels only | Class labels without audio |  | ● Standard (No audio target.) |
| M03 Train / calibrate | Trained from scratch, 100 epochs | Per-subject training from scratch |  | ● Standard (Whether models are per participant is not stated.) |
| M04 Use-time act | Heard, overt, whispered, imagined; same words | No whispered condition | 55 of 55 | ● Standard (Adds whispered speech to the heard-imagined-overt design of KARA ONE, FEIS and the group's 2021 study.) |
| M05 Sensing | 128-channel scalp EEG, 1,000 Hz | Multichannel scalp EEG |  | ● Standard (Channel rejection described only by example (eye artifacts); no EMG handling.) |
| M06 Decoding | PLV or PLI per band into three published CNNs | Per-channel features | 65 of 77 | ● Standard (Phase coherence per band was already a CNN input; no per-channel baseline reported.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed set.) |
| M08 Output | Class set of Table I not stated | One label per trial from a stated class set |  | ✕ Not reported (Neither the classes nor the chance level are given.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue-locked trial labels | Cue-locked trial labels |  | ● Standard (Perception epoch precedes production in each trial.) |
| M12 Evaluation | One 70/20/10 split, seed 123 | Random trial-level split or k-fold over pooled trials |  | ● Standard (Spread undefined; no chance level; split may mix days.) |
| M13 Hardware & limits | Offline | Offline |  | – Not applicable (No online use.) |

</details>

## Verdict

The headline, 56.94% accuracy for EEGNet on phase-lag-index input over all bands (Table I) [[1]](#ref-1), has no comparable result before or since: the recording is private, Table I never states which classes it scores, and the group's 2025 re-analysis of the same ten participants and 20 classes reports connectivity, not accuracy [[2]](#ref-2) [later]. The recording (M04) puts heard, overt, whispered and imagined speech on the same words, but listening before imagined and overt speech goes back to KARA ONE and FEIS [[3]](#ref-3) and the group's 2021 study [[4]](#ref-4), and whispering to Wester's 2006 EEG, as described by Alsaleh [[5]](#ref-5); standard. The decoder input (M06), phase locking value (PLV) and phase lag index (PLI) per band fed to three published networks, is standard: 12 of 77 classified earlier scalp-EEG imagined-speech decoders used cross-channel input, two of them phase synchrony per band [[6]](#ref-6), [[7]](#ref-7) (Appendix). The title's unified decoding is untested: no result separates the four speech states and no chance level is given (Table I, §III-A), and the abstract credits an unnamed "spatial" network although Table I's highest cell is EEGNet's.

## Against the field, component by component

### M04 Task and recording: four speech modes on the same words

**Usual approach:** None of 55 earlier scalp-EEG imagined-speech decoders with source text records whispered speech (Appendix). Listening before production on the same items is established: FEIS participants hear a phone, then imagine and speak it, a design adapted from KARA ONE (2015) [[3]](#ref-3), [[8]](#ref-8), and the group's 2021 study played each word's audio before imagined or overt trials [[4]](#ref-4). The paper adds whispering.

**State of the art:** No scalp-EEG study in the population reports accuracy per mode across heard, overt, whispered and imagined speech (Appendix). The furthest whispered-and-imagined test is intracranial, real-time synthesis in one participant with depth electrodes (2021) [[9]](#ref-9).

Whispering was not new to EEG either: Alsaleh describes Wester's 2006 block-recorded EEG, where "the author also studied whispering, silent speech, and silent mumbling" [[5]](#ref-5). No result decodes the modes against each other (Table I): standard. Listening precedes production within each trial (Fig. 1), so heard-versus-produced is also early-versus-late. Overt and whispered speech move the face, and 30-45 Hz gamma carries muscle activity, yet channel rejection is described only by example, eye artifacts, and no EMG handling is reported (§II-C). The authors concede high frequencies "may include noise artifacts from physical activities such as eyebrow and head movements" (§III-B).

### M06 Decoder input: phase connectivity per band into published networks

**Usual approach:** 65 of 77 classified scalp-EEG imagined-speech decoders first public before 2024-05 used per-channel features; 12 used cross-channel input (Appendix). The paper passes PLV and PLI per band (§II-D) to EEGNet, ShallowConvNet and FBCNet unchanged.

**State of the art:** The closest designs feed phase-locking values per band to a parallel CNN (2022) [[7]](#ref-7) (described in a 2025 review [[10]](#ref-10) [later]) and mean phase coherence per band to ResNet-50, with per-subject accuracies from 79.7% (vowels) to 95.5% (short-long words) on the ASU data (2021) [[6]](#ref-6). None shares the target's task, so no matched gap exists.

Per-channel band power is extracted (§II-C) but not scored, so connectivity is never tested against it; PLI against PLV is no substitute: over all bands EEGNet gains 3.74 points with PLI (56.94 ± 1.60% against 53.20 ± 1.84%) while FBCNet loses 0.40 (54.51 ± 1.86% against 54.91 ± 1.37%) (Table I)<!--calc-->. Learned connectivity graphs, the authors' next step (§IV), were tried in 2022 [[11]](#ref-11). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 20 words, five categories of four | Closed word or command set | – | standard |
| M02 Training-only supervision | Class labels only | Class labels without audio | – | standard |
| M03 Training and adaptation | Trained from scratch, 100 epochs | Per-subject training from scratch | – | standard |
| M04 Use-time action | Heard, overt, whispered, imagined; same words | No whispered condition (55) | – | standard |
| M05 Sensors | 128-channel scalp EEG, 1,000 Hz | Multichannel scalp EEG | – | standard |
| M06 Processing and decoding | PLV or PLI per band into three published CNNs | Per-channel features (65) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Class set of Table I not stated | One label per trial from a stated class set | – | not reported |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue-locked trial labels | Cue-locked trial labels | – | standard |
| M12 Evaluation | One 70/20/10 split, seed 123 | Random trial-level split or k-fold over pooled trials | – | standard |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- Table I gives one accuracy per network, band and measure, with no class set, per-state accuracy or chance level (§II-D, §III-A); chance would be 5% for 20 words and 25% for four states<!--calc-->. The group's 2021 study stated chance, 11.11% for nine-way speaker identification, and used five-fold cross-validation [[4]](#ref-4).
- The abstract and §IV credit an unnamed "spatial conventional neural network module"; §III-A's "FBCNet generally outperforms" holds in 10 of 12 cells against EEGNet<!--calc-->. But the highest cell is EEGNet with PLI over all bands (56.94 ± 1.60% against 54.51 ± 1.86%), and FBCNet's gamma leads, 0.53 points with PLV (49.05 ± 1.45% against 48.52 ± 1.69%) and 0.59 with PLI (51.43 ± 1.37% against 50.84 ± 1.97%), lie inside either spread<!--calc-->. §III-A assigns EEGNet's 48.52% to the beta band, where Table I lists 48.42.
- All results rest on one 70/20/10 split, seed 123 (§II-D).
- §III-B reports imagined-speech connectivity "high in the γ band" (t(9) = 2.45, p = 0.037), then "lower γ PLV" in imagined than overt speech (t(9) = 1.69, p = 0.048); t = 1.69 on 9 degrees of freedom gives p of about 0.063 one-sided<!--calc-->.
- 2,000 trials were recorded (§II-B) but 1,200 analysed (§II-C), unexplained. The ShallowConvNet citation is a saliency-prediction paper (References), and §IV calls whispered speech "mimed".

## What the field needs next

- M08 and M12: four-state and within-state word classification, with chance levels and a held-out day.
- M06: per-channel band power against PLV and PLI on the same splits.
- M04: EMG checks on overt and whispered trials.

## Questions for the authors

- Which classes does Table I score: 20 words, four speech states, or word-state pairs?
- Is the split per participant, does it mix recording days, and what does ± denote?
- Which network is "the spatial CNN module"?
- Was the t(9) = 1.69 test one-sided?

## Appendix: literature search

One population serves both topics: scalp-EEG decoders of imagined, covert or inner speech first public before 2024-05-14 (target first public 2024-11-14; [concurrent] 2024-05-14 to 2025-05-14), the union of 71 decoders first public before 2021-12 classified in the M06 topic table (less 12 MEG or intracranial studies), the scalp-EEG imagined-speech population of the M04 topic table dated before 2024-05-14, every imagined-speech EEG decoder the target cites, and two decoders known through descriptions in read papers (Wester 2006 [[5]](#ref-5); Wang and Wang 2022 [[7]](#ref-7), [[10]](#ref-10) [later review]); versions merged by title. Excluded: reviews, MEG, ECoG, depth or intracortical recordings, synthetic data, voice-activity detection, analyses without a decoder, and studies first public from 2024-05 or with a 2024 month unresolved. Result: 82 prior unique studies, 55 with source text. Known-item recall 0.75 (3 of 4 imagined-speech EEG decoders the target cites; Lee 2019 added).

**M04 imagined-speech-eeg-sessions-and-paired-overt-condition.** Inclusion rule: the shared population; design compared: speech modes recorded on the same items (imagined only, with overt, with heard, with whispered speech). Topic table: 5,595 slot filled unique studies; 167 pattern match unique studies (all years). Whispered condition: 0 of 55 with source text (four mention the term only in related work or as a general remark); 1 known through its description, Wester 2006; 26 without source text unclassified. Heard, imagined and overt speech on the same items, examples (not counted): KARA ONE [[8]](#ref-8), FEIS [[3]](#ref-3), Lee et al. 2021 [[4]](#ref-4). Outside the population and read as a deciding prior: [[9]](#ref-9) (intracranial). Read at the deciding passage: [[4]](#ref-4), [[3]](#ref-3), [[8]](#ref-8), [[5]](#ref-5), [[9]](#ref-9) (priors); [[2]](#ref-2) ([later], at its methods passage).

**M06 imagined-speech-eeg-connectivity-feature-decoder.** Inclusion rule: the shared population; design compared: per-channel features against cross-channel input (covariance, coherence, phase synchrony or learned connectivity). Boundary: common spatial patterns count as per-channel input; connectivity used only as analysis does not count. Topic table: 7,345 slot filled unique studies and 21 pattern match unique studies (all years). Labels at the methods passage: 77 classified, 5 unclassified; per-channel 65, cross-channel 12 (time-domain covariance 7, coherence or spectral 2, phase synchrony per band 2, learned graph connectivity 1). Read at the deciding passage: [[6]](#ref-6), [[11]](#ref-11), [[10]](#ref-10) (for Wang and Wang 2022).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Lee, J., Jo, H., Lee, S. “Towards Unified Neural Decoding of Perceived, Spoken and Imagined Speech from EEG Signals.” *arXiv preprint (cs.AI)*, 2024. doi:[10.48550/arXiv.2411.09243](https://doi.org/10.48550/arXiv.2411.09243). arXiv:[2411.09243](https://arxiv.org/abs/2411.09243). Target; arXiv v1 2024-11-14, the only version. [wiki: arxiv-2411-09243-unifieddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411-09243-unifieddec/article.md) [wiki: arxiv-2411-09243-unifpar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411-09243-unifpar/article.md) [wiki: arxiv-2411.09243](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2411.09243/article.md)
2. <a id="ref-2"></a>Lee, J., Jo, H., Ko, E. “Distinct Theta Synchrony across Speech Modes: Perceived, Spoken, Whispered, and Imagined.” *arXiv preprint*, 2025. arXiv:[2511.07918](https://arxiv.org/abs/2511.07918). Later, same group; the same ten participants and 20 classes re-analysed for theta connectivity. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/distinct-theta-synchrony-across-speech-modes-perceived-spoken-whispered-and-imagined) [wiki: arxiv-2511.07918](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.07918/article.md) [wiki: arxiv-2511.07918-thetasynch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.07918-thetasynch/article.md)
3. <a id="ref-3"></a>Clayton, J., Wellington, S., Valentini-Botinhao, C., Watts, O. “Decoding Imagined, Heard, and Spoken Speech: Classification and Regression of EEG Using a 14-Channel Dry-Contact Mobile Headset.” *Proc. Interspeech 2020*, 2020, 4886–4890. doi:[10.21437/Interspeech.2020-2745](https://doi.org/10.21437/Interspeech.2020-2745). Prior; FEIS: listen, imagine, then speak each phone; describes KARA ONE. [wiki: isca-clayton20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-clayton20_interspeech/article.md)
4. <a id="ref-4"></a>Lee, S., Lee, Y., Lee, S. “Voice of Your Brain: Cognitive Representations of Imagined Speech, Overt Speech, and Speech Perception Based on EEG.” *arXiv preprint*, 2021. arXiv:[2105.14787](https://arxiv.org/abs/2105.14787). Prior, same group; imagined, overt and perceived speech plus rest on 12 words. [wiki: arxiv-2105.14787](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.14787/article.md)
5. <a id="ref-5"></a>Alsaleh, M. M. “Toward an Imagined Speech-Based Brain Computer Interface Using EEG Signals.” *PhD thesis, University of Sheffield*, 2019. <https://etheses.whiterose.ac.uk/24588/> Prior; describes Wester (2006), EEG of whispered, mouthed, mumbled and unspoken speech (Sec. 3.5.1). [wiki: oa-W2975100131](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2975100131/article.md)
6. <a id="ref-6"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9, 135371–135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Prior; mean phase coherence and magnitude-squared coherence per band as CNN input. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
7. <a id="ref-7"></a>Wang, J., Wang, L. “Parallel Convolutional Neural Network Based on Multi-Band Brain Networks for EEG Classification.” *2022 5th International Conference on Advanced Electronic Materials, Computers and Software Engineering (AEMCSE)*, 2022, 49–53. doi:[10.1109/AEMCSE55572.2022.00016](https://doi.org/10.1109/AEMCSE55572.2022.00016). Prior; phase-locking values per band into a parallel CNN, known through Su and Tian 2025.
8. <a id="ref-8"></a>Saha, P., Abdul-Mageed, M., Fels, S. “Speak Your Mind! Towards Imagined Speech Recognition With Hierarchical Deep Learning.” *Proc. Interspeech 2019*, 2019, 141–145. arXiv:[1904.05746](https://arxiv.org/abs/1904.05746). Prior, cited by the target as [3]; uses KARA ONE (heard stimulus, imagined and articulated states). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speak-your-mind-towards-imagined-speech-recognition-with-hierarchical-deep-learning) [wiki: arxiv-1904.05746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.05746/article.md) [wiki: isca-saha19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-saha19_interspeech/article.md)
9. <a id="ref-9"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior; whispered and imagined speech decoded in real time from depth electrodes, one participant. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md)
10. <a id="ref-10"></a>Su, K., Tian, L. “Systematic review: progress in EEG-based speech imagery brain-computer interface decoding and encoding research.” *PeerJ Computer Science*, 2025, 11, e2938. doi:[10.7717/peerj-cs.2938](https://doi.org/10.7717/peerj-cs.2938). Later review; describes Wang and Wang 2022. [later] [wiki: pmc-12453656-eegsirev](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12453656-eegsirev/article.md) [wiki: peerj-40989443-eegimgrev](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/peerj-40989443-eegimgrev/article.md)
11. <a id="ref-11"></a>Einizade, A., Mozafari, M., Jalilpour, S., Bagheri, S., Hajipour Sardouie, S. “Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques.” *Neuroscience Informatics*, 2022, 2(3), 100091. doi:[10.1016/j.neuri.2022.100091](https://doi.org/10.1016/j.neuri.2022.100091). Prior; graph-learned functional connectivity as decoder input. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neural-decoding-of-imagined-speech-from-eeg-signals-using-the-fusion-of-graph-signal-processing-and-g) [wiki: doi-10.1016-j.neuri.2022.100091](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.neuri.2022.100091/article.md)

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
- [`components/M04/imagined-speech-eeg-sessions-and-paired-overt-condition.csv`](../../components/M04/imagined-speech-eeg-sessions-and-paired-overt-condition.csv): M04 topic "imagined-speech-eeg-sessions-and-paired-overt-condition", every candidate paper with its decision (5595 slot-filled, 167 pattern match, usual design in 100, 5 read in full)
- [`components/M06/imagined-speech-eeg-connectivity-feature-decoder.csv`](../../components/M06/imagined-speech-eeg-connectivity-feature-decoder.csv): M06 topic "imagined-speech-eeg-connectivity-feature-decoder", every candidate paper with its decision (7345 slot-filled, 21 pattern match, usual design in 3, 1 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A hybrid neural network based on the small-world network for inner speech recognition](../a-hybrid-neural-network-based-on-the-small-world-network-for-inner-speech-recognition/) (2024). Below the best of its time: 27.66% on four inner-speech words vs 36.1% before; its spiking small-world front end is never shown to add anything, and its comparison table mixes recordings.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables](../adaptive-lda-classifier-enhances-real-time-control-of-an-eeg-brain-computer-interface-for-decoding-i/) (2024). Online EEG control of two imagined syllables: 55.7% adaptive vs 52.3% static per 500-ms window, no prior on the same measure; first controlled online test, but per-person tuning is scored in-sample.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

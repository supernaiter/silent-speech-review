# The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings

Pedram Z. Soroush, Christian Herff, Stephanie K. Ries, Jerry J. Shih, Tanja Schultz, Dean J. Krusienski. bioRxiv, 2022 (published in NeuroImage 269:119913, 2023). [doi:10.1101/2022.08.04.502829](https://doi.org/10.1101/2022.08.04.502829)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Sentence shown and narrated, then spoken, mouthed and imagined in fixed order; 25-50 Harvard sentences | Cued task trials |  | ● Standard (Fixed mode order chosen for patient compliance (Sec. II.B); order and behavioural output are confounded.) |
| M02 Teacher signal | Overt intervals from manual word-boundary transcription of the audio, 10 ms frames | Audio-derived speech/silence labels |  | ● Standard (Training-only audio labels for the overt mode.) |
| M03 Train / calibrate | Each mode trained and tested on the other two, all six directions | Within-participant, within-mode training | 10 of 10 | ▲ Ahead (No earlier detector trained on one mode and tested on another; earlier overt-to-covert transfers trained only on overt speech.) |
| M04 Use-time act | Overt, mouthed and imagined sentences, offline | Cued overt or attempted speech |  | ● Standard (Offline sentence trials.) |
| M05 Sensing | Clinical sEEG, 7 participants, 70-232 channels; auditory-responsive channels removed | Clinical ECoG grids |  | ● Standard (Sparse, inconsistent coverage named by the authors (Sec. IV.B).) |
| M06 Decoding | Per-participant L1 logistic regression on causal four-band log energy, single and multi-channel | Overt or attempted speech detected from ECoG | 8 of 8 | ● Standard (The group's 2021 sEEG design applied to mouthed and imagined speech.) |
| M07 Runtime aids | None | None |  | – Not applicable (Binary detection, no lexicon.) |
| M08 Output | Speech or non-speech per 10 ms frame | Speech/non-speech state |  | ● Standard (Frame-level output.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Mouthed and imagined labels from mean overt latency and the sentence's overt duration | No common practice (2 earlier imagined-speech detectors, two different timing sources) |  | ● Standard (Detections start before the surrogate onset (Sec. III.C).) |
| M12 Evaluation | 10-fold non-shuffled cross-validation per participant; balanced accuracy; 1,000 label permutations | Within-participant cross-validation with a chance level |  | ● Standard (Accuracies given only in figures.) |
| M13 Hardware & limits | Offline; data on request, code promised | Offline |  | – Not applicable (No public code with the preprint.) |

</details>

## Verdict

When posted in August 2022, this paper [[1]](#ref-1) was the first speech activity detector trained on each of overt, mouthed and imagined speech and tested on the others (Appendix); its imagined-speech median of about 0.70 balanced accuracy over 7 sEEG participants (Fig. 10) tops the only earlier intracranial imagined balanced accuracy, 61% in the better of two ECoG patients with paced single words [[2]](#ref-2), under different labels and sensors, and no later intracranial detector reports a higher participant-level median (Appendix). Cross-mode training (M03) is ahead: earlier overt-to-covert transfers trained only on overt speech [[3]](#ref-3), [[4]](#ref-4). The detector (M06) and the overt-timed labels for mouthed and imagined speech (M11) are standard [[2]](#ref-2), [[5]](#ref-5). The title claim of nested channel subsets outruns its evidence: the Fig. 7 groups are defined only as overt-first nested sets (§III.A.2), lower-output modes have coarser labels (§III.B), and a later ECoG study did not find imagined-speech electrodes to be strict subsets [[6]](#ref-6) [later].

## Against the field, component by component

### M03 Training: transfer across speech modes

**Usual approach:** 10 of the 11 earlier speech detectors examined train and test within one participant and one mode [[2]](#ref-2); the remaining one tests an EEG pipeline on held-out subjects [[5]](#ref-5) (Appendix).

**State of the art:** de Borman et al. 2024 [later] repeat the cross-mode matrix per electrode in ECoG for performed, perceived and imagined speech, "in a way similar to Soroush et al.", and add between-subject transfer [[6]](#ref-6); they report no participant-level multi-channel median.

Overt-to-imagined transfer was not new: Martin et al. held that covert speech "prevents building a decoding model directly" and used overt-trained ECoG models [[3]](#ref-3), as did the same group's sEEG synthesis [[4]](#ref-4). The paper trains on the covert side: imagined-trained models transferred upward better than the reverse, and cross-mode models tested on imagined speech were the worst (§III.B), overt-to-imagined near 0.55 (Fig. 10). The authors' conclusion that "with proper consideration and treatment" overt recordings "can serve as viable surrogates" (§V) leaves that treatment unspecified. Verdict: ahead, by design, over 7 participants; overt-to-lower transfers failed in Participant 3 (§III.B).

### M06 Detection: mouthed and imagined speech from sEEG

**Usual approach:** 8 of the 11 earlier detectors examined detect overt or attempted speech from ECoG; 2 include imagined speech [[2]](#ref-2), [[5]](#ref-5); none of the 11 uses mouthed speech or sEEG, and the group's own 2021 sEEG detector (target ref. 2) is the direct predecessor (Appendix).

**State of the art:** Overt speech from sEEG: 60.13-93.79% balanced accuracy in 30 participants, Verwoert et al. 2025 (preprint 2024) [later] [[7]](#ref-7). Imagined speech: best single ECoG electrodes up to 86.81%, selected on the same cross-validation, de Borman et al. 2024 [later] [[6]](#ref-6).

Removing 40 auditory-responsive channels (§II.F, Table I; §II.H.2) is a control worth copying. Verdict: standard.

### M11 Ground truth: overt-timed surrogate labels

**Usual approach:** Of the 2 earlier imagined-speech detectors, 1 copies labels from the preceding heard trial [[5]](#ref-5) and 1 paces imagery with scrolling text [[2]](#ref-2) (Appendix). The paper uses mean overt latency and sentence duration (§II.E).

**State of the art:** de Borman et al. 2024 [later] adopt the same timing "as done in Soroush et al." [[6]](#ref-6).

The authors concede that surrogate labels inflate detected speech (§IV.C). Mouthed and imagined detections start before the surrogate onset (§III.C), Verdict: standard, and the main confound of the title claim.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Sentence shown and narrated, then spoken, mouthed and imagined in fixed order; 25-50 Harvard sentences | Cued task trials | – | standard |
| M02 Training-only supervision | Overt intervals from manual word-boundary transcription of the audio, 10 ms frames | Audio-derived speech/silence labels | – | standard |
| M03 Training and adaptation | Each mode trained and tested on the other two, all six directions | Within-participant, within-mode training (10) | – | ahead |
| M04 Use-time action | Overt, mouthed and imagined sentences, offline | Cued overt or attempted speech | – | standard |
| M05 Sensors | Clinical sEEG, 7 participants, 70-232 channels; auditory-responsive channels removed | Clinical ECoG grids | – | standard |
| M06 Processing and decoding | Per-participant L1 logistic regression on causal four-band log energy, single and multi-channel | Overt or attempted speech detected from ECoG (8) | Overt, sEEG, 30 participants: 60.13-93.79% balanced accuracy [[7]](#ref-7) [later] | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Speech or non-speech per 10 ms frame | Speech/non-speech state | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Mouthed and imagined labels from mean overt latency and the sentence's overt duration | No common practice (2 earlier imagined-speech detectors, two different timing sources) | – | standard |
| M12 Evaluation | 10-fold non-shuffled cross-validation per participant; balanced accuracy; 1,000 label permutations | Within-participant cross-validation with a chance level | – | standard |
| M13 Device and cost | Offline; data on request, code promised | Offline | – | not applicable |

## Where the claims outrun the evidence

- Nesting by construction: the authors report no channel better in a lower mode than in overt and a hierarchy "also consistent" when grouping by mouthed and imagined only (§III.A.2), but Fig. 7 groups are overt-first nested sets, Fig. 8 uses only Fig. 7a channels, and no check counts channels above chance in a lower mode but not in overt.
- Not replicated: a later ECoG study found imagined-speech electrodes were not strict subsets of the others, and imagined-to-performed transfer far below within-mode accuracy [[6]](#ref-6) [later].
- Label precision: coarser mouthed and imagined labels (§III.B, §IV.C) could by themselves lower accuracies and so the number of channels passing significance, without any difference in neural substrate<!--calc-->.
- Order: imagery comes after hearing and speaking the same sentence (§II.B), so output level and position are inseparable.
- The overt-only share is "roughly a third" (§IV.A), yet Fig. 7b gives 27 of 106 channels, about a quarter<!--calc-->.

## What the field needs next

- M11: imagery with its own timing marker, then the nesting test repeated.
- M03: counts of channels relevant to a lower mode but not a higher one.
- M01: counterbalanced mode order.

## Questions for the authors

- How many channels were above chance for imagined or mouthed speech but not overt speech?
- What are the 50 samples in the cross-mode tests (§III.B)?

## Appendix: literature search

One population serves all three topics: detectors that decide speech present versus absent over time from EEG, MEG, ECoG, sEEG, intracortical or fNIRS recordings, any speech mode, taken from the existing topic tables (289 candidate records, each with an include or exclude decision) and re-dated to this paper (first public 2022-08; prior before 2022-02, [concurrent] 2022-02 to 2023-02, [later] after). Prior: 18 detectors, 11 with source text (Matthews 2012, Kanas et al. 2014 TBME, Lotte et al. 2015, Wang et al. 2016, Martin 2017, Bocquelet et al. 2017, Milsap et al. 2019, Moses et al. 2019, Dash et al. 2020, Sharon and Murthy 2020, Moses et al. 2021) and 7 without (Kanas et al. 2014 DSP, Alasfour et al. 2019, Koctúrová and Juhár 2018, 2019 and 2021, Hamilton and Tewfik 2021, Soroush et al. 2021 SMC, same group). [Concurrent] 3 (Soroush et al. 2022 EMBC, same group; Stuart et al. 2022; Metzger et al. 2022); [later] 31; date unresolved 0. References of the target screened: refs. 2, 7, 27, 28 and 29 included; Meng et al. 2021 (ref. 30, phonetic-feature classification), Angrick et al. 2021 (ref. 8, synthesis) and Martin et al. 2014 (ref. 21, reconstruction) excluded as decoders of another kind and used as boundary priors for M03. Known-item recall 1.0 (2 of 2 cited detectors in the collection).

**M03 neural-speech-detector-transfer.** Inclusion rule: same population; design classified as within-participant within-mode training only, cross-mode transfer, or held-out-subject testing. Counts: slot-filled 1,526 unique studies; keyword matches 22 unique studies in slot records plus source-text keyword matches, 289 candidate records. Prior with source text 11: within-participant within-mode only 10, held-out-subject testing 1, cross-mode transfer 0; 7 unclassified. Boundary priors (not detectors): overt-trained models applied to covert speech, 2 [[3]](#ref-3), [[4]](#ref-4); none trains on covert speech (for speech; Martin's thesis already ran cross-condition music reconstruction between perception and imagery, Sec. 5.4.4 [[2]](#ref-2)). Read in full: [[2]](#ref-2), [[5]](#ref-5), [[3]](#ref-3), [[4]](#ref-4), [[6]](#ref-6).

**M06 neural-speech-event-detection.** Inclusion rule: as above. Counts: slot-filled 7,345 unique studies; keyword matches 22 unique studies, 289 candidate records. Prior with source text 11: overt or attempted 10 (ECoG 8), imagined 2, perceived 3, mouthed 0; signals ECoG 8, intracortical 1, MEG 1, EEG 1, sEEG 0. Usual design: overt or attempted speech from ECoG, 8 of 11. Same-group earlier detector: 1 (Soroush et al. 2021, no source text). Later intracranial imagined-speech detectors: 1 (de Borman et al. 2024), reporting best electrodes per subject, not participant-level medians. Read in full: [[2]](#ref-2), [[5]](#ref-5), [[7]](#ref-7), [[6]](#ref-6).

**M11 imagined-speech-detection-label-timing.** Inclusion rule: same population, imagined-speech detectors only; design classified by the source of imagined timing labels. Counts: slot-filled 234 unique studies; keyword matches 22 unique studies, 289 candidate records. Prior imagined detectors 2: paired heard condition 1, visual pacing 1. Read in full: [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Soroush, P. Z., Herff, C., Ries, S. K., Shih, J. J., Schultz, T., Krusienski, D. J. “The Nested Hierarchy of Overt, Mouthed, and Imagined Speech Activity Evident in Intracranial Recordings.” *bioRxiv*, 2022. doi:[10.1101/2022.08.04.502829](https://doi.org/10.1101/2022.08.04.502829). Target. Version posted 6 August 2022; later published in NeuroImage 269:119913 (2023), doi:10.1016/j.neuroimage.2023.119913. [wiki: doi-10.1101-2022.08.04.502829](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.08.04.502829/article.md)
2. <a id="ref-2"></a>Martin, S. “Understanding and Decoding Imagined Speech using Electrocorticographic Recordings in Humans.” *École Polytechnique Fédérale de Lausanne, PhD thesis 7740*, 2017. doi:[10.5075/epfl-thesis-7740](https://doi.org/10.5075/epfl-thesis-7740). Prior; deciding prior for M03, M06 and M11 (ECoG speech versus silence within listening, overt and imagined speech, Sec. 3.4.2; visual pacing, Sec. 3.1). [wiki: doi-10.5075-epfl-thesis-7740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5075-epfl-thesis-7740/article.md)
3. <a id="ref-3"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Prior; cited by the target; deciding prior for M03 (overt-trained reconstruction applied to covert speech). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: pmc-4034498-spectemp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4034498-spectemp/article.md) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md)
4. <a id="ref-4"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior; cited by the target; same group; deciding prior for M03 (audible-trained sEEG synthesis applied to whispered and imagined speech). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
5. <a id="ref-5"></a>Sharon, R. A., Murthy, H. A. “The "Sound of Silence" in EEG -- Cognitive Voice Activity Detection.” *Proc. Interspeech 2020*, 2020, 2767-2771. doi:[10.21437/Interspeech.2020-2383](https://doi.org/10.21437/Interspeech.2020-2383). arXiv:[2010.05497](https://arxiv.org/abs/2010.05497). Prior; deciding prior for M03, M06 and M11 (EEG speech and non-speech states in heard and imagined phrases; imagined labels copied from the preceding heard trial). [wiki: isca-sharon20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharon20_interspeech/article.md) [wiki: arxiv-2010.05497](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.05497/article.md)
6. <a id="ref-6"></a>de Borman, A., Wittevrongel, B., Dauwe, I., Carrette, E., Meurs, A., Van Roost, D., et al. “Imagined speech event detection from electrocorticography and its transfer between speech modes and subjects.” *Communications Biology*, 2024, 7, 818. doi:[10.1038/s42003-024-06518-6](https://doi.org/10.1038/s42003-024-06518-6). Later; state of the art for M03 and M06 (imagined speech); does not replicate strict nesting of imagined-speech electrodes; adopts the overt-timed imagined labels (M11). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/imagined-speech-event-detection-from-electrocorticography-and-its-transfer-between-speech-modes-and) [wiki: doi-10.1038-s42003-024-06518-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-024-06518-6/article.md) [wiki: pmc-11226700-ecogevent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11226700-ecogevent/article.md) [wiki: pmc-11226700-imagineddetect](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11226700-imagineddetect/article.md)
7. <a id="ref-7"></a>Verwoert, M., Ottenhoff, M. C., Tousseyn, S., van Dijk, J. P., Kubben, P. L., Herff, C. “Moving beyond the motor cortex: A brain-wide evaluation of target locations for intracranial speech neuroprostheses.” *Cell Reports*, 2025, 44(9), 116241. doi:[10.1016/j.celrep.2025.116241](https://doi.org/10.1016/j.celrep.2025.116241). Later (preprint 2024-12, journal 2025); state of the art for M06 (overt speech detection from sEEG, 30 participants); bioRxiv preprint doi:10.1101/2024.11.29.626019. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/moving-beyond-the-motor-cortex-a-brain-wide-evaluation-of-target-locations-for-intracranial-speech-n) [wiki: doi-10.1016-j.celrep.2025.116241](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.celrep.2025.116241/article.md)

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
- [`components/M03/neural-speech-detector-transfer.csv`](../../components/M03/neural-speech-detector-transfer.csv): M03 topic "neural-speech-detector-transfer", every candidate paper with its decision (1526 slot-filled, 22 pattern match, usual design in 15, 3 read in full)
- [`components/M06/neural-speech-event-detection.csv`](../../components/M06/neural-speech-event-detection.csv): M06 topic "neural-speech-event-detection", every candidate paper with its decision (7345 slot-filled, 22 pattern match, usual design in 15, 6 read in full)
- [`components/M11/imagined-speech-detection-label-timing.csv`](../../components/M11/imagined-speech-detection-label-timing.csv): M11 topic "imagined-speech-detection-label-timing", every candidate paper with its decision (234 slot-filled, 22 pattern match, usual design in 2, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Decoding grasp and speech signals from the cortical grasp circuit in a tetraplegic human](../decoding-grasp-and-speech-signals-from-the-cortical-grasp-circuit-in-a-tetraplegic-human/) (2022). First word classification from single neurons in the supramarginal gyrus (about 90% and 76% over two five-word sets), but the words were spoken aloud with no acoustic or silent control.
- [EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech](../eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech/) (2022). Self-attention standard: no attention-free baseline. Channel subset standard: 4 of 33 priors. Evaluation behind: 11.11% chance for 13 classes, no spread.
- [Generalizable spelling using a speech neuroprosthesis in an individual with severe limb and vocal paralysis](../generalizable-spelling-using-a-speech-neuroprosthesis-in-an-individual-with-severe-limb-and-vocal-pa/) (2022). Silent NATO code-word spelling, closed-lexicon beam search and a hand-squeeze stop are standard; one participant, and >9,000 words only offline.
- [Imagined speech can be decoded from low- and cross-frequency intracranial EEG features](../imagined-speech-can-be-decoded-from-low-and-cross-frequency-intracranial-eeg-features/) (2022). Adds low-frequency power (precedent: Pei 2011, Ikeda 2014) and phase-amplitude coupling (new) to imagined-speech ECoG decoding; CFC effect unshown: 12 of 144 uncorrected tests.
- [Inner speech recognition through electroencephalographic signals](../inner-speech-recognition-through-electroencephalographic-signals/) (2022). Decoding standard: LSTM decoders predate it (3 read; recurrent terms in up to 15 of 55 priors). Evaluation standard; four-class trial counts exceed the inner-speech trials.
- [Neural decoding of imagined speech from EEG signals using the fusion of graph signal processing and graph learning techniques](../neural-decoding-of-imagined-speech-from-eeg-signals-using-the-fusion-of-graph-signal-processing-and-g/) (2022). Level with, not above, the earlier 51.90% on the same four imagined-speech classes (50.10%); first graph Fourier and learned-graph features, but no ablation shows they add accuracy.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# A note on decoding elicited and self-generated inner speech

Oiwi Parker Jones, Natalie L. Voets. bioRxiv, 2021. DOI: [10.1101/2021.05.23.445249](https://doi.org/10.1101/2021.05.23.445249)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Covert reading and repeating, 9 syllables, 1574 trials | Cued items (35 of 35 prior) | 35 of 35 | ● Standard (Cued training, as in every earlier decoder in the search (Appendix); sessions from the authors' earlier work (Methods).) |
| M02 Teacher signal | Consonant and vowel labels | Class labels from the cue |  | ● Standard (No auxiliary targets.) |
| M03 Train / calibrate | Per-participant DNNs, leave-one-visit-out, 3 seeds | Within-participant cross-validation |  | ● Standard (Hyperparameters fixed on an independent subject in earlier work; the control is not label-matched.) |
| M04 Use-time act | Self-chosen syllable under identical cues, 50 trials | Cued test items (34 of 35 prior); self-chosen with labels 0 | 0 of 35 | ▲ Ahead (First decoder trained on cued inner speech and scored on self-chosen, reported items; closest priors [@martin2014decoding; @arsenault2017what].) |
| M05 Sensing | 7T fMRI, one participant | Scalp EEG (25 of 35 prior); fMRI 1 | 25 of 35 | ● Standard (fMRI departs from the usual EEG but is not a claimed contribution; the authors note BOLD is too slow.) |
| M06 Decoding | 4000 voxels, occipital mask, two-layer DNN | Classifier on per-trial features |  | ● Standard (Occipital masking limits orthographic decoding.) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (Closed set of 3 plus 3 classes.) |
| M08 Output | 3 consonants, 3 vowels | One of the cued classes |  | ● Standard (The authors note the set was chosen to be maximally distinct.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue identity; button-box report | Cue identity |  | ● Standard (Report mapping randomised per trial, so button presses cannot be planned.) |
| M12 Evaluation | 48 training runs on one 50-trial set; no trial-level test | Held-out trials as the unit |  | ✕ Not reported (With trials as the unit the transfer misses the adopted alpha of 0.001 and is weak against the majority baseline.) |
| M13 Hardware & limits | Offline; no data or code statement | Offline analysis |  | ✕ Not reported (No availability statement.) |

</details>

## Verdict

When it appeared (bioRxiv, 2021), no earlier decoder had been trained only on cued inner speech and scored on items the participant chose and reported: none of the 35 earlier inner, imagined or covert speech decoders in the Appendix was tested this way, and its 47% median for three-way consonant or vowel decoding (chance 33.33%, majority-class baseline 38%) [[1]](#ref-1) has no later non-invasive counterpart, since a [later] EEG study of its paradigm trained and tested within self-chosen trials, reached 23.2% for five words (chance 20%) and did not test transfer [[2]](#ref-2). That design is ahead as a first demonstration in this narrow sense; the closest priors moved from overt or mimed speech to cued covert speech [[3]](#ref-3), [[4]](#ref-4), and a locked-in study that applied known-answer training to open questions had no verified labels for those answers and was retracted [[5]](#ref-5). The significance is overstated: all 48 transfer scores are measured on the same 50 trials, and with the predictions on those trials as the unit the transfer stays above chance at 0.05 but misses the authors' alpha of 0.001, with a weak lead over the majority baseline<!--calc-->.

## Against the field, component by component

### M04 Use-time action: self-chosen inner speech, decoder trained on cued trials

**Usual approach:** 34 of the 35 earlier decoders (Appendix) test on items the experimenter cued: 32 train and test on one cued task, from ECoG word pairs [[6]](#ref-6) to surface-EMG nonwords [[7]](#ref-7) and yes or no answers fixed by the question, as a [concurrent] review describes [[8]](#ref-8), and 2 apply a model from reading aloud or miming to cued covert speech [[3]](#ref-3), [[4]](#ref-4). The paper keeps cued training (1574 trials) but tests on 50 trials in which the participant picked one of 9 syllables under cues held constant across trials and reported it afterwards (Fig. 2).

**State of the art:** –; no later study (2022-2026) scores this transfer with a non-invasive recording. The [later] EEG and MEG study that took over the paradigm trained and tested within self-chosen trials, 23.2% for five words (chance 20%), without a transfer test [[2]](#ref-2); [later] intracortical work applied a decoder trained on instructed inner speech to uninstructed thought and recovered no complete, intelligible sentences [[9]](#ref-9).

Verdict: ahead, as the first decoder trained on cued inner speech and scored on self-chosen items with reported labels. The one earlier study that applied known-answer training to open questions, fNIRS yes or no thoughts in four locked-in patients [[5]](#ref-5), had no verified labels for the open answers and was retracted in 2019; the [concurrent] sEEG system evaluated prompted words only [[10]](#ref-10). It repeats over 8 training splits and 3 seeds, in one participant and one test session. The design also removes a confound of cued tests: the written syllable is on screen during covert reading, which the authors counter with an occipital mask, and a decoder that transfers to trials with a constant cue (Fig. 2) is decoding no displayed syllable.

### M12 Evaluation: the test unit behind the significance claims

**Usual approach:** Held-out trials are the unit of test accuracy, as in the paper's own replication analysis; every transfer score instead comes from a different training run scored on the same 50 self-generated trials.

**State of the art:** –; no later study (2022-2026) gives a comparable test (Appendix).

The 48 transfer scores measure training variability, yet the Wilcoxon tests against chance and the 38% baseline treat them as independent samples. Taking the 100 consonant and vowel predictions on the 50 trials at the 47% median, one-sided binomial p is about 0.003 against chance and 0.04 against 38%<!--calc-->. Transfer therefore stays above chance at the conventional 0.05 level the authors also mention, but neither value reaches their alpha of 0.001, the p-value below 0.001 reported against the majority baseline [[1]](#ref-1) does not hold at trial level, and the lead over guessing the most frequent class is weak. Per classifier against its own majority rate, 36% for consonants and 40% for vowels (Table 2), 24 of 50 correct gives about 0.05 and 0.16<!--calc-->. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Covert reading and repeating, 9 syllables, 1574 trials | Cued items (35 of 35 prior) (35) | – | standard |
| M02 Training-only supervision | Consonant and vowel labels | Class labels from the cue | – | standard |
| M03 Training and adaptation | Per-participant DNNs, leave-one-visit-out, 3 seeds | Within-participant cross-validation | – | standard |
| M04 Use-time action | Self-chosen syllable under identical cues, 50 trials | Cued test items (34 of 35 prior); self-chosen with labels 0 (0) | – | ahead |
| M05 Sensors | 7T fMRI, one participant | Scalp EEG (25 of 35 prior); fMRI 1 (25) | – | standard |
| M06 Processing and decoding | 4000 voxels, occipital mask, two-layer DNN | Classifier on per-trial features | – | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | 3 consonants, 3 vowels | One of the cued classes | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cue identity; button-box report | Cue identity | – | standard |
| M12 Evaluation | 48 training runs on one 50-trial set; no trial-level test | Held-out trials as the unit | – | not reported |
| M13 Device and cost | Offline; no data or code statement | Offline analysis | – | not reported |

## Where the claims outrun the evidence

- "Statistically equivalent" to replication rests on p = 0.26 from a difference test, not an equivalence test; transfer spans 24% to 62% against 37.78% to 58.67%, as the authors note (Fig. 4).
- The control differs in model and training size: DNNs trained on 1574 cued trials against a linear SVM on 49 self-generated trials; its 32% shows that 49 trials are too few, which the authors concede [[1]](#ref-1).
- One participant with about 8 hours of practice on the same 9 syllables chose among them; the authors list the single subject and the small phoneme set as limitations [[1]](#ref-1). This is closer to cued imagery than to spontaneous inner speech.

## What the field needs next

- M12: per-classifier transfer accuracy against its own majority baseline, with a label-permutation test over the self-generated trials and more than one test session.
- M04: the transfer in several participants with a larger, freely chosen item set.
- M05: the transfer in a recording fast enough for a prosthesis, where no transfer result exists yet [[2]](#ref-2).

## Questions for the authors

- What are the consonant and vowel transfer accuracies separately?
- On how many of the 50 trials were both consonant and vowel correct?
- Could activity from the picking period enter the beta maps of the imagery period?
- Will the data and code be released?

## Appendix: literature search

Window: prior = first public before 2020-11; [concurrent] 2020-11 to 2021-11; [later] after 2021-11. The target was first public on bioRxiv in May 2021; no later version exists. Read in full or at the deciding passage besides the target: Martin et al. 2014, Martin et al. 2016, Arsenault 2017, Chaudhary et al. 2017, Nalborczyk et al. 2020, Angrick et al. 2021, Panachakel and Ramakrishnan 2021, Kunz et al. 2025 and Csaky et al. 2025.

- M04, inner-speech-decoder-tested-on-self-generated-content. Inclusion rule: decoders of inner, imagined or covert speech content from any recording (scalp EEG, MEG, fMRI, fNIRS, EMG, ECoG, sEEG, intracortical): all earlier decoders whose title names imagined, covert, inner, silent or subvocal speech, speech imagery or yes/no thoughts, screened study by study; keyword matches for self-generated, spontaneous, freely chosen, uncued or uninstructed inner speech and covert generation in the main text of the whole collection; the inner-speech decoders the target cites; a counterexample search for cross-task transfer and yes/no answer decoders. Reviews, studies without a decoder, overt-only and perception-only decoders excluded; versions merged. Slot-filled: 5,595 unique studies; keyword match: 18 unique studies, plus 53 records from main-text keyword matches, 2 decoders cited by the target, 2 from the counterexample search and 32 from the title screen; 107 records (84 unique titles) screened, each included or excluded, unclassified 0. Designs: (A) items chosen by the participant under identical cues and reported, decoder trained only on cued trials; (B) decoder trained on another cued task and applied to cued inner speech; (C) cued inner speech trained and tested on one task, including yes/no answers fixed by the question; (D) self-chosen items trained and tested on that task; (E) known-answer training applied to open questions without verified labels. Prior decoders: 35; A 0, B 2 [[3]](#ref-3), [[4]](#ref-4), C 32, D 0, E 1 (retracted [[5]](#ref-5)). Recording among the 35: scalp EEG 25, fMRI 1, other 9. [Concurrent]: 1, B [[10]](#ref-10). [Later]: A 1 [[9]](#ref-9), C 4, D 2 (including [[2]](#ref-2)). The target's other cited decoders (overt syllables and heard vowels, fMRI) are outside the inner-speech population. Known-item recall 1.0 (2 of 2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Parker Jones, O., Voets, N. L. “A note on decoding elicited and self-generated inner speech.” *bioRxiv preprint*, 2021. doi:[10.1101/2021.05.23.445249](https://doi.org/10.1101/2021.05.23.445249). Target. Preprint posted 25 May 2021. [wiki: doi-10.1101-2021.05.23.445249](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2021.05.23.445249/article.md)
2. <a id="ref-2"></a>Csaky, R., van Es, M. W. J., Parker Jones, O., Woolrich, M. “Towards decoding inner speech from EEG and MEG.” *bioRxiv preprint*, 2025. doi:[10.1101/2025.10.13.682161](https://doi.org/10.1101/2025.10.13.682161). First public April 2024 as Chapter 6 of the first author's DPhil thesis (Oxford ORA); preprint October 2025. Same group as the target; decoders trained and tested within each task. [later] [wiki: doi-10.1101-2025.10.13.682161](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2025.10.13.682161/article.md) [wiki: arxiv-2510.24733](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.24733/article.md)
3. <a id="ref-3"></a>Martin, S., Brunner, P., Holdgraf, C., Heinze, H., Crone, N. E., Rieger, J., et al. “Decoding spectrotemporal features of overt and covert speech from the human cortex.” *Frontiers in Neuroengineering*, 2014, 7, 14. doi:[10.3389/fneng.2014.00014](https://doi.org/10.3389/fneng.2014.00014). Published 27 May 2014. Cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-spectrotemporal-features-of-overt-and-covert-speech-from-the-human-cortex) [wiki: doi-10.3389-fneng.2014.00014](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fneng.2014.00014/article.md)
4. <a id="ref-4"></a>Arsenault, J. S. “What was I thinking? Using multi-voxel pattern analysis to identify shared neural representations between external and internal speech.” *PhD thesis, University of Toronto*, 2017. <https://utoronto.scholaris.ca/bitstreams/6b86bea6-053d-425f-a5bf-3f801441669b/download> Doctoral thesis; Chapter 4 cross-decodes from miming to inner speech. [wiki: oa-W2778189107](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W2778189107/article.md)
5. <a id="ref-5"></a>Chaudhary, U., Xia, B., Silvoni, S., Cohen, L. G., Birbaumer, N. “Brain-computer interface-based communication in the completely locked-in state.” *PLOS Biology*, 2017, 15(1), e1002593. doi:[10.1371/journal.pbio.1002593](https://doi.org/10.1371/journal.pbio.1002593). Published 31 January 2017; retracted 16 December 2019 (doi:10.1371/journal.pbio.3000607). [wiki: pmc-5283652-clisfnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5283652-clisfnirs/article.md)
6. <a id="ref-6"></a>Martin, S., Brunner, P., Iturrate, I., Millán, J. d. R., Schalk, G., Knight, R. T., et al. “Word pair classification during imagined speech using direct brain recordings.” *Scientific Reports*, 2016, 6, 25803. doi:[10.1038/srep25803](https://doi.org/10.1038/srep25803). Published 11 May 2016. Cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/word-pair-classification-during-imagined-speech-using-direct-brain-recordings) [wiki: doi-10.1038-srep25803](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-srep25803/article.md)
7. <a id="ref-7"></a>Nalborczyk, L., Grandchamp, R., Koster, E. H. W., Perrone-Bertolotti, M., Lœvenbruck, H. “Can we decode phonetic features in inner speech using surface electromyography?.” *PLOS ONE*, 2020, 15(5), e0233282. doi:[10.1371/journal.pone.0233282](https://doi.org/10.1371/journal.pone.0233282). Published 27 May 2020. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/can-we-decode-phonetic-features-in-inner-speech-using-surface-electromyography) [wiki: pmc7252628_innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc7252628_innerspeech/article.md)
8. <a id="ref-8"></a>Panachakel, J. T., Ramakrishnan, A. G. “Decoding covert speech from EEG: a comprehensive review.” *Frontiers in Neuroscience*, 2021, 15, 642251. doi:[10.3389/fnins.2021.642251](https://doi.org/10.3389/fnins.2021.642251). Published 29 April 2021; review, cited for the yes/no answer protocols of earlier EEG studies. [concurrent] [wiki: pmc-8116487-coverteeg-review](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8116487-coverteeg-review/article.md) [wiki: pmc-8116487-covertrev](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8116487-covertrev/article.md)
9. <a id="ref-9"></a>Kunz, E. M., Abramovich Krasa, B., Kamdar, F., Avansino, D. T., Hahn, N., Yoon, S., et al. “Inner speech in motor cortex and implications for speech neuroprostheses.” *Cell*, 2025, 188(17), 4658-4673.e17. doi:[10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015). bioRxiv October 2024 as 'Representation of verbal thought in motor cortex and implications for speech neuroprostheses'. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses) [wiki: doi-10.1016-j.cell.2025.06.015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.cell.2025.06.015/article.md) [wiki: doi-10.1101-2024.10.04.616375](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.10.04.616375/article.md) [wiki: cell-40816265-innersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cell-40816265-innersp/article.md) [wiki: pmc-12360486-inner-motor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-inner-motor/article.md) [wiki: pmc-12360486-innercell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innercell/article.md) [wiki: pmc-12360486-innermtrcx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innermtrcx/article.md)
10. <a id="ref-10"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Published 23 September 2021. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)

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
- [`components/M04/inner-speech-decoder-tested-on-self-generated-content.csv`](../../components/M04/inner-speech-decoder-tested-on-self-generated-content.csv): M04 topic "inner-speech-decoder-tested-on-self-generated-content", every candidate paper with its decision (5595 slot-filled, 18 pattern match, usual design in 32, 10 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A dual-channel language decoding from brain activity with progressive transfer training](../a-dual-channel-language-decoding-from-brain-activity-with-progressive-transfer-training/) (2021). No shared benchmark: a mean word-vector similarity of about 0.62 on unreleased data cannot be ranked. Its gradual image-to-brain training schedule helps slightly but extends known designs.
- [All-weather, natural silent speech recognition via machine-learning-assisted tattoo-like electronics](../all-weather-natural-silent-speech-recognition-via-machine-learning-assisted-tattoo-like-electronics/) (2021). Tattoo-like electrodes and 10-h wear tests are standard; 92.64% on 110 words is tenfold CV, no participant count or held-out session (evaluation, behind); all-weather rests on 4-8 word subsets.
- [Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition](../cross-modal-knowledge-distillation-method-for-automatic-cued-speech-recognition/) (2021). 79% French cued speech accuracy on one split of unstated sentence handling, against 61.5% over ten sentence-disjoint splits; a CTC student gives 77% without the audio teacher.
- [Decoding EEG Brain Activity for Multi-Modal Natural Language Processing](../decoding-eeg-brain-activity-for-multi-modal-natural-language-processing/) (2021). No shared measure: 0.723 F1 on ternary ZuCo sentiment vs 60.3% for the group's 2019 EEG system on other folds. Not the first EEG-for-NLP study; gains not significance-tested against noise.
- [Decoding Imagined Speech and Computer Control using Brain Waves](../decoding-imagined-speech-and-computer-control-using-brain-waves/) (2021). Below an earlier deep-network result on the same EEG data on all four tasks, with folds that split each trial; the computer control replayed recorded trials instead of running online.
- [Decoding Imagined Speech Based on Deep Metric Learning for Intuitive BCI Communication](../decoding-imagined-speech-based-on-deep-metric-learning-for-intuitive-bci-communication/) (2021). Metric-learning decoder and word addition are standard: the authors' 2020 Siamese+k-NN did the former, cited work the latter; the spectral input's own effect is unquantified.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

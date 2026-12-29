# Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data

Ahmad H. Milyani, Eyad Talal Attar. Frontiers in Human Neuroscience 19:1668935, 2025 (published 21 October 2025). DOI: [10.3389/fnhum.2025.1668935](https://doi.org/10.3389/fnhum.2025.1668935)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent repetition of a visually presented word | Silent repetition of a cued word |  | ● Standard (Same protocol as the public recordings.) |
| M02 Teacher signal | Word labels only | Class labels only |  | ● Standard (No auxiliary training targets.) |
| M03 Train / calibrate | Train on three participants, test on the fourth | Within-participant folds; held-out participants once before (fusion model) |  | ● Standard (Precedent: Qin et al. 2024 held out participants for EEG-fMRI fusion [@qin2024exploring].) |
| M04 Use-time act | Offline inner speech, 8 words, 4 participants | Offline inner speech, closed word set |  | ● Standard (Window covers the first 0.5 s after the word appears.) |
| M05 Sensing | 73 recorded channels (64 scalp plus external) | 64-channel scalp EEG |  | ✕ Not reported (Whether eye electrodes enter the model is not stated.) |
| M06 Decoding | Morlet wavelet tokens into a 4-block transformer | Of 3 prior on these recordings: shallow classifier on EEG features (main or baseline) | 3 of 8,995 | ● Standard (EEG-Transformer for imagined speech since 2021 [@lee2021eegtransformer].) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (Closed set.) |
| M08 Output | Ten classes in Methods; eight words in Figs. 6-7 | One of the presented words |  | ✕ Not reported (Output label set inconsistent.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Event codes of the recordings | Event codes |  | ● Standard (Fixation and rest codes sit beside the word codes.) |
| M12 Evaluation | Ten classes declared, eight shown in Figs. 6-7; no chance level | Of 3 prior on these recordings: one stated class set | 3 of 8,995 | ▼ Behind (Label set inconsistent across text and figures; chance stated by 2 of 3 priors.) |
| M13 Hardware & limits | Offline; parameter and MAC counts; no code | Offline analysis |  | ● Standard (Authors concede no online test.) |

</details>

## Verdict

The reported 82.4% leave-one-subject-out accuracy [[1]](#ref-1) has no shared measure: the best earlier EEG result on the same recordings is 22.19% for eight words within each participant [[2]](#ref-2), no later study reports a matched eight-word figure, and the paper leaves its own label set undetermined, declaring ten classes for an eight-word task while its per-class figures show eight words. The one changed component, a transformer over wavelet tokens, is standard: an imagined-speech EEG transformer appeared in 2021 [[3]](#ref-3), and the target cites it. Evaluation is behind the three earlier studies on these recordings, each of which scores one stated set of word classes [[4]](#ref-4), [[5]](#ref-5); here the text, Fig. 6, Fig. 7 and the macro-F1 disagree, and no chance level is given. The epoch counts, about three per trial, fit epoching of the fixation, word and rest events the recordings carry [[6]](#ref-6), one reading under which non-word epochs inflate the score<!--calc-->. Until the label set is fixed, neither the lead over EEGNet (82 against 36 to 42 percent) nor the ablation drops (13.4 and 21.4 points) shows an advantage on inner-speech words.

## Against the field, component by component

### M06 Decoder: transformer over wavelet tokens

**Usual approach:** On these recordings all three earlier studies run hand-crafted EEG features through a shallow classifier, as main decoder or baseline, and two use convolutional networks: EEGNet [[4]](#ref-4) and a CNN on Markov transition field images with attention fusion [[5]](#ref-5) (Appendix).

**State of the art:** The best matched result remains 22.19% for eight words within each participant, chance 12.5% (2022) [[2]](#ref-2); the best [concurrent] subject-independent figures are 52% (social) and 53% (numeric) for four words per category (2025) [[7]](#ref-7).

The design is not new for inner speech: the 2021 EEG-Transformer classified 12 imagined words plus rest at 35.07% over 13 classes [[3]](#ref-3), and the target cites it (Introduction), so the Conclusion's "first demonstration" does not hold. On the same recordings EEGNet did not exceed the baseline for any participant within-subject [[4]](#ref-4); here it reaches 36% across participants (Fig. 1). The comparison is uncontrolled: 513-sample windows against 359, different epoch sets, and an EEGNet-lite (42%, Fig. 1) absent from Methods. Verdict: standard.

### M12 Evaluation: label set and chance

**Usual approach:** All three earlier studies on these recordings score one stated set of word classes, and two state chance, 12.5% for eight words [[2]](#ref-2), [[4]](#ref-4) (Appendix). The paper states no chance level (Secs. 2-4).

**State of the art:** Within participants, 22.19% for eight words from EEG (2022) [[2]](#ref-2); for four words per category, the prior EEG random-forest baseline gives 30.2% (social) and 19.5% (numeric, below the 25% chance) (2024) [[5]](#ref-5), and the [concurrent] dual-branch model 96.88% and 96.17% within participants (2025) [[7]](#ref-7).

Sec. 2 and Fig. 2 give ten classes, while Figs. 6 and 7 show eight words. The confusion matrix puts six words at 1.00, a diagonal mean near 0.94<!--calc-->; the recall bars average near 0.82 and Table 2 gives macro-F1 0.70<!--calc-->. Four participants give 1,280 word trials, yet the paper keeps 3,227 epochs, 620 to 940 per participant (Fig. 5)<!--calc-->. Each trial has a fixation, a word and a rest event [[6]](#ref-6), so epoching all three allows at most 960 per participant<!--calc-->. Verdict: behind the best comparable work: all three earlier studies score one stated class set, and the best was read.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent repetition of a visually presented word | Silent repetition of a cued word | – | standard |
| M02 Training-only supervision | Word labels only | Class labels only | – | standard |
| M03 Training and adaptation | Train on three participants, test on the fourth | Within-participant folds; held-out participants once before (fusion model) | – | standard |
| M04 Use-time action | Offline inner speech, 8 words, 4 participants | Offline inner speech, closed word set | – | standard |
| M05 Sensors | 73 recorded channels (64 scalp plus external) | 64-channel scalp EEG | – | not reported |
| M06 Processing and decoding | Morlet wavelet tokens into a 4-block transformer | Of 3 prior on these recordings: shallow classifier on EEG features (main or baseline) (3) | 22.19% for 8 words, within participants [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | Ten classes in Methods; eight words in Figs. 6-7 | One of the presented words | – | not reported |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Event codes of the recordings | Event codes | – | standard |
| M12 Evaluation | Ten classes declared, eight shown in Figs. 6-7; no chance level | Of 3 prior on these recordings: one stated class set (3) | 22.19% for 8 words, within participants [[2]](#ref-2) | behind |
| M13 Device and cost | Offline; parameter and MAC counts; no code | Offline analysis | – | standard |

## Where the claims outrun the evidence

- Eight words in the Abstract, ten classes in Sec. 2 and Fig. 2, eight in Figs. 6 and 7, which disagree with each other and with the macro-F1 of 0.70 (Table 2).
- Dataset identity: the text names OpenNeuro ds003626 and ds003657 and the University of Alberta, the data statement ds006033. The recordings described (BioSemi files, 73 channels, sub-04 dropped) match the Luleå dataset ds004196 [[6]](#ref-6); ds006033 is a simultaneous recording of three participants [[8]](#ref-8). Participant labels differ between Sec. 2 and Fig. 5; the mean age, 27.8 years, falls outside the dataset's 33 to 51.
- Table 2 gives p < 0.01 without a test or unit; with four folds an exact sign test cannot go below 0.125<!--calc-->.
- The −0.2 to 0.5 s window (Sec. 2) covers only the first 0.5 s of the 2 s task period, where the visual response to the word dominates; the authors concede that fixed windows may miss the imagined word (Discussion).
- Table 2 lists 10 Morlet bands; Sec. 2 and Table 1 give five.

## What the field needs next

- M12: re-run on the eight word codes only, held-out participants, stated 12.5% chance and a label-permutation baseline.
- M05: repeat with scalp channels only, without external and trigger channels.
- M06: compare EEGNet and the transformer on identical windows and epochs, with repeated runs.

## Questions for the authors

- Which ten classes does the classifier output, and why do Figs. 6 and 7 show eight?
- Which OpenNeuro accession and which four participants were used?
- Which 73 channels enter the models? Was the Status (trigger) channel among them?
- What test gives p < 0.01 in Table 2, over which unit, and how many runs?

## Appendix: literature search

Window: prior = first public before 2025-04; [concurrent] 2025-04 to 2026-04 (target first public 2025-10, version of record); [later] after 2026-04. Both topics use one population: word-level decoders evaluated on the Luleå eight-word social and numerical inner-speech recordings (separately recorded EEG and fMRI, OpenNeuro ds004196, and the simultaneous EEG-fMRI set, ds006033), any modality and class subset, versions merged; dataset descriptors without a decoding result, reviews and analyses without a decoder excluded. Candidates: 16 unique studies by keyword match on dataset names and the word categories, plus 30 records from a main-text search for the dataset names and descriptors; 52 records (29 unique titles) screened, each included or excluded, unclassified 0. Known-item recall 1.0 (3 of 3). Prior population: 3 unique studies, all read: Simistira Liwicki et al., bioRxiv 2022-05 [[2]](#ref-2), later the 2023 dataset descriptor [[6]](#ref-6); Wilson et al. 2023 [[4]](#ref-4); Qin et al. 2024 [[5]](#ref-5). [Concurrent]: the target and Abdalla et al. 2025 [[7]](#ref-7). [Later]: one thesis with pairwise word classification (2026). The target's reference list cites none of the three prior studies; the decoders it cites use other recordings, among them the EEG-Transformer [[3]](#ref-3), read as the deciding prior for the transformer claim. Read in full or at the deciding passage besides the target: the four prior works named above, the [concurrent] decoder and the simultaneous dataset descriptor [[8]](#ref-8).

- M06, luleaa-inner-speech-word-set-decoder-family. Inclusion rule: the population above; design compared: EEG decoder family: hand-crafted features with a shallow classifier, convolutional network, or a network with an attention or transformer layer (fusion-only attention counts). Slot-filled: 7,345 unique studies; keyword match: 16 unique studies. Prior designs (of 3, labelled study by study): shallow classifier 3 (main decoder in 2, baseline in 1), convolutional network 2 (EEGNet 1, CNN on Markov transition field images 1), attention layer 1 (fusion), transformer over EEG tokens 0.
- M12, luleaa-inner-speech-word-set-class-set-and-chance. Inclusion rule: the population above; design compared: class set scored and whether chance is stated. Slot-filled: 6,960 unique studies; keyword match: 16 unique studies. Prior designs (of 3, labelled study by study): one stated class set consistent across text and figures 3 (eight words 2, four words per category 1, two categories 1; overlapping), chance stated 2, held-out participants 1 (fusion model). Behind rule: all three earlier studies score one stated class set; the target's text and figures disagree on it and give no chance level; best comparable work: Simistira Liwicki et al., read.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Milyani, A. H., Attar, E. T. “Deep learning for inner speech recognition: a pilot comparative study of EEGNet and a spectro-temporal Transformer on bimodal EEG-fMRI data.” *Frontiers in Human Neuroscience*, 2025, 19, 1668935. doi:[10.3389/fnhum.2025.1668935](https://doi.org/10.3389/fnhum.2025.1668935). Target. Version of record, 21 October 2025. [wiki: doi-10.3389-fnhum.2025.1668935](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2025.1668935/article.md) [wiki: fhn-41209398-eegnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/fhn-41209398-eegnet/article.md) [wiki: pmc-12589180-egx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12589180-egx/article.md) [wiki: pmc-12589180-innersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12589180-innersp/article.md)
2. <a id="ref-2"></a>Simistira Liwicki, F., Gupta, V., Saini, R., De, K., Abid, N., Rakesh, S., et al. “Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI.” *bioRxiv preprint*, 2022. doi:[10.1101/2022.05.24.492109](https://doi.org/10.1101/2022.05.24.492109). Version 1 (May 2022); later versions carry the title of the 2023 dataset descriptor. [wiki: biorxiv-2022.05.24.492109](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2022.05.24.492109/article.md)
3. <a id="ref-3"></a>Lee, Y., Lee, S. “EEG-Transformer: Self-attention from Transformer Architecture for Decoding EEG of Imagined Speech.” *arXiv preprint*, 2021. arXiv:[2112.09239](https://arxiv.org/abs/2112.09239). arXiv v1. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-transformer-self-attention-from-transformer-architecture-for-decoding-eeg-of-imagined-speech) [wiki: arxiv-2112.09239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.09239/article.md)
4. <a id="ref-4"></a>Wilson, H., Wellington, S., Simistira Liwicki, F., Gupta, V., Saini, R., De, K., et al. “Performance of data-driven inner speech decoding with same-task EEG-fMRI data fusion and bimodal models.” *arXiv preprint*, 2023. arXiv:[2306.10854](https://arxiv.org/abs/2306.10854). arXiv v1. [wiki: arxiv-2306.10854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.10854/article.md)
5. <a id="ref-5"></a>Qin, J., Zong, L., Liu, F. “Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI.” *Applied Sciences*, 2024, 14(17), 7720. doi:[10.3390/app14177720](https://doi.org/10.3390/app14177720). Published 31 August 2024. [wiki: doi-10.3390-app14177720](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app14177720/article.md) [wiki: applsci-14177720-crossperc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/applsci-14177720-crossperc/article.md)
6. <a id="ref-6"></a>Simistira Liwicki, F., Gupta, V., Saini, R., De, K., Abid, N., Rakesh, S., et al. “Bimodal electroencephalography-functional magnetic resonance imaging dataset for inner-speech recognition.” *Scientific Data*, 2023, 10, 378. doi:[10.1038/s41597-023-02286-w](https://doi.org/10.1038/s41597-023-02286-w). Dataset descriptor (OpenNeuro ds004196); an earlier bioRxiv version (May 2022) reported the decoding baselines. [wiki: doi-10.1038-s41597-023-02286-w](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-023-02286-w/article.md) [wiki: pmc-10264396-bimodal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10264396-bimodal/article.md) [wiki: pmc-10264396-bimodal-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10264396-bimodal-innerspeech/article.md)
7. <a id="ref-7"></a>Elnoor M. Abdalla, H., Basri, H., Aris, I., Yusof Khan, A. H. K., Natarajan, S., Adha, M. S., et al. “EEG-Based Inner Speech Decoding Using Phase-Locking and Spatial Features with a Dual-Branch Deep Learning Model.” *Open Research Africa*, 2025, 8, 26. doi:[10.12688/openresafrica.16257.1](https://doi.org/10.12688/openresafrica.16257.1). Version 1, 7 November 2025 (numbers cited from v1); version 3, 5 October 2026 (10.12688/openresafrica.16257.3). [concurrent] [wiki: doi-10.12688-openresafrica.16257.1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.1/article.md) [wiki: openresafrica-16257-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-innerspeech/article.md) [wiki: ora-16257-phaseinner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-16257-phaseinner/article.md) [wiki: ora-8-26-dualbranch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ora-8-26-dualbranch/article.md) [wiki: openresafrica-16257-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openresafrica-16257-3/article.md) [wiki: doi-10.12688-openresafrica-16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica-16257.3/article.md) [wiki: doi-10.12688-openresafrica.16257.3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.12688-openresafrica.16257.3/article.md)
8. <a id="ref-8"></a>Simistira Liwicki, F., Saini, R., Chakladar, D. D., Rakesh, S., Gupta, V., Liwicki, M., et al. “Simultaneous electroencephalography (EEG) and functional magnetic resonance imaging (fMRI) data during an inner speech task.” *Data in Brief*, 2025, 63, 112258. doi:[10.1016/j.dib.2025.112258](https://doi.org/10.1016/j.dib.2025.112258). Dataset descriptor for OpenNeuro ds006033. [concurrent] [wiki: doi-10.1016-j.dib.2025.112258](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.dib.2025.112258/article.md) [wiki: pmc-12681749-eegfmri](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12681749-eegfmri/article.md) [wiki: pmc-12681749-eegfmriis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12681749-eegfmriis/article.md)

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
- [`components/M06/luleaa-inner-speech-word-set-decoder-family.csv`](../../components/M06/luleaa-inner-speech-word-set-decoder-family.csv): M06 topic "luleaa-inner-speech-word-set-decoder-family", every candidate paper with its decision (7345 slot-filled, 16 pattern match, usual design in 3, 5 read in full)
- [`components/M12/luleaa-inner-speech-word-set-class-set-and-chance.csv`](../../components/M12/luleaa-inner-speech-word-set-class-set-and-chance.csv): M12 topic "luleaa-inner-speech-word-set-class-set-and-chance", every candidate paper with its decision (6960 slot-filled, 16 pattern match, usual design in 3, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

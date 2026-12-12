# Performance of data-driven inner speech decoding with same-task EEG-fMRI data fusion and bimodal models

Holly Wilson, Scott Wellington, Foteini Simistira Liwicki, et al. arXiv preprint, 2023 (v1, 19 June 2023). arXiv: [2306.10854](https://arxiv.org/abs/2306.10854)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued silent repetition of a visually presented word | Cued inner speech |  | ● Standard (–) |
| M02 Teacher signal | Word labels only | Class labels only |  | ● Standard (–) |
| M03 Train / calibrate | Per-participant models; same-word EEG-fMRI re-pairing | Per-participant training, no augmentation |  | ● Standard (Also applied to test sets.) |
| M04 Use-time act | Offline, 8 words, 4 participants, separate EEG and fMRI sessions | Offline cued inner speech, closed word set |  | ● Standard (–) |
| M05 Sensing | 64-channel EEG; 3T fMRI, recorded separately | 64-channel EEG and fMRI |  | ● Standard (–) |
| M06 Decoding | EEG random forest, fMRI linear SVM; decision- and feature-level fusion | Of 1 prior: probability vectors fused by a second classifier | 1 of 8,995 | ● Standard (Mean below the earlier fused result.) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable (–) |
| M08 Output | One of eight words | Class label |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Cue identity | Cue identity |  | ● Standard (–) |
| M12 Evaluation | 4-fold; chance stated; augmented test set; test pairing unstated | Of 1 prior: 5-fold, chance stated, no synthetic test items | 1 of 8,995 | ✕ Not reported (Pairing unstated.) |
| M13 Hardware & limits | Offline; code promised, no link | Offline analysis |  | ● Standard (–) |

</details>

## Verdict

At publication the paper's best fused mean for eight words, 26.81% [[1]](#ref-1), was below the 30.29% of the same group's earlier fusion on the same four participants [[2]](#ref-2), and 30.29% is still the best eight-word EEG-fMRI result on these recordings; the [later] attention fusion of Qin et al. reports 47.2% and 36.5% only for four words per category, where chance is 25%<!--calc--> [[3]](#ref-3). The changed decoder is standard: decision-level fusion was the earlier design (Appendix), feature-level fusion lowers the mean, and the fMRI rise from 17.50% to 26.40% is optimistic, since Fig. 2 draws voxel selection on all 320 trials before the 4-fold split<!--calc-->; re-pairing augmentation is standard. Evaluation is not reported: EEG and fMRI come from separate sessions, so a fused test item joins two trials of one word, by an unstated pairing. In no participant does the best fused model beat the best unimodal model by more than 1.82 points, within the reported spread<!--calc-->. The Abstract's claim that fusion improves decoding is unsupported, as the authors' own Discussion concedes.

## Against the field, component by component

### M06 Decoder: fusion stage and per-modality classifiers

**Usual approach:** The one earlier decoder on these recordings fuses per-modality probability vectors in a random forest, over a random forest for EEG and k-nearest neighbours for fMRI [[2]](#ref-2) (Appendix). The paper adds feature-level fusion and a linear SVM on ANOVA-selected fMRI voxels. Across signals, feature fusion for imagined speech came earlier: EEG-fNIRS reached 34.29% for four classes, chance 25%, above EEG alone [[4]](#ref-4).

**State of the art:** 30.29% for eight words, within participants, 5-fold, chance 12.5% (2022) [[2]](#ref-2).

Against the earlier fused mean, late fusion falls 3.88 points (13% relative)<!--calc-->. The fMRI rise, 26.40% against 17.50% (Table 1), is the largest change, but Fig. 2 draws the 1-percentile ANOVA selection on all 320 trials (320 x 2168) before the 4-fold box, so test trials likely chose the voxels<!--calc-->; subj-01 falls to 9.69%, below chance. The fusion comparison is uncontrolled: the paper's own EEG random forest averages 14.78% against the 22.19% the earlier study reported on the same participants (Table 1), an unexplained loss of 7.41 points<!--calc-->, and the earlier rows are 5-fold, these 4-fold (Sec. 3.2). Verdict: standard. Feature-level fusion is new on these recordings (0 of 1 earlier study, Appendix) but lowers the mean.

### M03 Training: re-pairing augmentation

**Usual approach:** The earlier study trains per-participant models without augmentation (Appendix).

**State of the art:** The earlier un-augmented 30.29% (2022) [[2]](#ref-2).

Re-pairing lifts the mean from 26.40% to 26.81% (Table 1), inside per-participant deviations of 1.80 to 6.80<!--calc-->. Verdict: standard.

### M12 Evaluation: test pairing and augmented test sets

**Usual approach:** 5-fold, chance stated, no synthetic test items (Appendix).

**State of the art:** That protocol (2022) [[2]](#ref-2) remains the reference.

With the modalities recorded at different times (Sec. 1), only the word label can link an EEG trial to an fMRI trial<!--calc-->. The augmented version makes 15 pairs per label instance "independently for the train and test sets" (Sec. 3.2.2): 2906 test items against 160 stated unaugmented ones (Sec. 3.2), 80 per fold if 320 trials are split 4-fold<!--calc-->. Fusion beats the best unimodal model by 0.49, 1.26 and 1.82 points in subj-02, subj-03 and subj-05, against deviations of 1.80 to 9.10, and loses in subj-01<!--calc-->. This undoes the Abstract's conclusion. Verdict: not reported; the pairing rule is absent, as in the earlier study (Appendix), and Fig. 2 places feature selection before the folds.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued silent repetition of a visually presented word | Cued inner speech | – | standard |
| M02 Training-only supervision | Word labels only | Class labels only | – | standard |
| M03 Training and adaptation | Per-participant models; same-word EEG-fMRI re-pairing | Per-participant training, no augmentation | – | standard |
| M04 Use-time action | Offline, 8 words, 4 participants, separate EEG and fMRI sessions | Offline cued inner speech, closed word set | – | standard |
| M05 Sensors | 64-channel EEG; 3T fMRI, recorded separately | 64-channel EEG and fMRI | – | standard |
| M06 Processing and decoding | EEG random forest, fMRI linear SVM; decision- and feature-level fusion | Of 1 prior: probability vectors fused by a second classifier (1) | 30.29% for 8 words, fused, within participants [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | One of eight words | Class label | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Cue identity | Cue identity | – | standard |
| M12 Evaluation | 4-fold; chance stated; augmented test set; test pairing unstated | Of 1 prior: 5-fold, chance stated, no synthetic test items (1) | – | not reported |
| M13 Device and cost | Offline; code promised, no link | Offline analysis | – | standard |

## Where the claims outrun the evidence

- Abstract: fusion improves decoding. Sec. 5: "no robust recommendation can be made to use one fusion strategy over another or indeed to use fusion at all". The authors' caveat is right; the Abstract overstates.
- Sec. 4.3 gives 44.96% for subj-03 late fusion; in Table 1 that is augmented early fusion, late fusion being 47.50%.
- Sec. 4.1 finds EEG structure only for subj-05; Sec. 5 finds it in subj-01 and subj-05.
- Sec. 5 says fusion "notably boosted performance" for subj-05: 29.00% against 27.18%, deviations 1.80 and 2.00 (Table 1).
- Sec. 3.2 limits re-pairing to the training set; Sec. 3.2.2 applies it to train and test sets.
- Sec. 3.2 gives 480 training and 160 test items per fold; 320 trials split 4-fold give 240 and 80<!--calc-->.

## What the field needs next

- M06: pair two EEG trials, or two fMRI trials, of one word as the bimodal pairs are formed, to separate complementarity from second-trial evidence.
- M12: the earlier 5-fold protocol with feature selection inside each training fold, no synthetic test items, repeated runs and permutation chance.

## Questions for the authors

- How are EEG and fMRI test trials paired in the non-augmented fusion models; is the word label used?
- Fig. 2 shows ANOVA selection on all 320 trials; is it fitted inside each training fold?
- Why does the EEG random forest fall from 22.19% to 14.78% on the same participants?
- Is subj-03 late fusion 44.96% or 47.50%, and where are the code and seeds?

## Appendix: literature search

Window: prior = first public before 2022-12-19; [concurrent] 2022-12-19 to 2023-12-19; [later] after 2023-12-19 (target first public 2023-06-19, arXiv v1). Both topics use one population, appended to existing topic tables: word-level decoders evaluated on the Lulea eight-word social and numerical inner-speech recordings (separately recorded EEG and fMRI, OpenNeuro ds004196; simultaneous EEG-fMRI, ds006033), any modality and class subset, versions merged; dataset descriptors without a decoding result, reviews and analyses without a decoder excluded. Candidates: 52 records (29 unique titles), each included or excluded, unclassified 0. Known-item recall 1.0 (3 of 3). Prior population: 1 unique study, read: Simistira Liwicki et al., bioRxiv 2022-05, same group, cited by the target as refs. 21 and 23 [[2]](#ref-2). [Concurrent]: the target only. [Later]: Qin et al. 2024 [[3]](#ref-3), Milyani and Attar 2025, Abdalla et al. 2025, one 2026 thesis. The other decoders the target cites use EEG recordings without fMRI and are excluded. Counts stay on these recordings because only they share task, words and participants with the target; across signals, the earlier EEG-fNIRS feature fusion [[4]](#ref-4) is named. Read besides the target: the prior study, Qin et al. and Cooney et al.

- M06, luleaa-inner-speech-word-set-decoder-family. Inclusion rule: the population above; design compared: fusion stage of EEG and fMRI (decision-level probability vectors or feature-level concatenation) and the per-modality classifier. Slot-filled: 7,345 unique studies; keyword match: 16 unique studies. Prior designs (of 1, labelled study by study): decision-level fusion of probability vectors into a random forest 1; feature-level fusion 0; shallow classifier per modality 1; eight-word accuracy for EEG, fMRI and fused models 1.
- M12, luleaa-inner-speech-word-set-class-set-and-chance. Inclusion rule: the population above; design compared: class set and chance stated, folds, synthetic items in the test set, stated pairing of separately recorded test trials. Slot-filled: 6,960 unique studies; keyword match: 16 unique studies. Prior designs (of 1): one stated class set 1; chance stated 1; 5-fold within participant 1; synthetic test items 0; pairing rule stated 0.
- M03 (no topic table): the same prior population; augmentation of training data 0 of 1.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wilson, H., Wellington, S., Simistira Liwicki, F., Gupta, V., Saini, R., De, K., et al. “Performance of data-driven inner speech decoding with same-task EEG-fMRI data fusion and bimodal models.” *arXiv preprint*, 2023. arXiv:[2306.10854](https://arxiv.org/abs/2306.10854). Target. arXiv v1, 19 June 2023. [wiki: arxiv-2306.10854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.10854/article.md)
2. <a id="ref-2"></a>Simistira Liwicki, F., Gupta, V., Saini, R., De, K., Abid, N., Rakesh, S., et al. “Bimodal pilot study on inner speech decoding reveals the potential of combining EEG and fMRI.” *bioRxiv preprint*, 2022. doi:[10.1101/2022.05.24.492109](https://doi.org/10.1101/2022.05.24.492109). Version 1 (May 2022); later versions carry the title of the 2023 dataset descriptor (Scientific Data 10, 378, doi:10.1038/s41597-023-02286-w). Same group as the target. [wiki: biorxiv-2022.05.24.492109](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2022.05.24.492109/article.md) [wiki: doi-10.1038-s41597-023-02286-w](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-023-02286-w/article.md) [wiki: pmc-10264396-bimodal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10264396-bimodal/article.md) [wiki: pmc-10264396-bimodal-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10264396-bimodal-innerspeech/article.md)
3. <a id="ref-3"></a>Qin, J., Zong, L., Liu, F. “Exploring Inner Speech Recognition via Cross-Perception Approach in EEG and fMRI.” *Applied Sciences*, 2024, 14(17), 7720. doi:[10.3390/app14177720](https://doi.org/10.3390/app14177720). Published 31 August 2024. [later] [wiki: applsci-14177720-crossperc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/applsci-14177720-crossperc/article.md) [wiki: doi-10.3390-app14177720](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app14177720/article.md)
4. <a id="ref-4"></a>Cooney, C., Folli, R., Coyle, D. “A Bimodal Deep Learning Architecture for EEG-fNIRS Decoding of Overt and Imagined Speech.” *IEEE Transactions on Biomedical Engineering*, 2022, 69(6), 1983-1994. doi:[10.1109/TBME.2021.3132861](https://doi.org/10.1109/TBME.2021.3132861). Published online 7 December 2021. [wiki: doi-10.1109-tbme.2021.3132861](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tbme.2021.3132861/article.md)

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

- [A high-performance neuroprosthesis for speech decoding and avatar control](../a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/) (2023). Text, voice and avatar from ECoG in one participant hold as a demonstration; sensor and decoder are standard, and an LM trained on the test pool inflates the text result.
- [A high-performance speech neuroprosthesis](../a-high-performance-speech-neuroprosthesis/) (2023). First online large-vocabulary decoder of attempted speech: 23.8% WER on 125,000 words, one participant; the same design now reaches 2.5%. Its credit to spiking resolution is untested.
- [BrainTalker: Low-Resource Brain-to-Speech Synthesis with Transfer Learning using Wav2Vec 2.0](../braintalker-low-resource-brain-to-speech-synthesis-with-transfer-learning-using-wav2vec-2-0/) (2023). No shared benchmark: 0.90 correlation on 13 mel bins from one patient, not comparable to earlier 0.69; first frozen speech-pretrained front end on raw ECoG, but its benefit is within error bars.
- [Cross-Modal Mutual Learning for Cued Speech Recognition](../cross-modal-mutual-learning-for-cued-speech-recognition/) (2023). First recogniser for Mandarin cued speech (9.7% character error, one cuer); on French (24.9% vs 20.37% earlier) and British English it trails earlier results the paper leaves out.
- [Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation](../cuing-without-sharing-a-federated-cued-speech-recognition-framework-via-mutual-knowledge-distillatio/) (2023). Lowest error on the Mandarin four-cuer cued speech set when published (14.8% vs 24.5%), since superseded; first federated cued speech recogniser, but plain federated averaging already reached 17.8%.
- [Decoding and synthesizing tonal language speech from brain activity](../decoding-and-synthesizing-tonal-language-speech-from-brain-activity/) (2023). Separate tone and syllable streams are standard: tone sub-networks and recognize-then-synthesize exist in earlier interfaces. Synthesis evaluation is behind: no decoder-level null.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

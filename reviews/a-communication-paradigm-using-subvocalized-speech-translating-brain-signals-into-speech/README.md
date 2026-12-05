# A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech

Kusuma Mohanchandra, Snehanshu Saha. Augmented Human Research, 1, article 3, 2016. [doi:10.1007/s41133-016-0001-z](https://doi.org/10.1007/s41133-016-0001-z)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued trials; subject 1 BCI-trained | Cued trials |  | ● Standard (Field default.) |
| M02 Teacher signal | Prompt labels only | Class labels |  | ● Standard (Field default.) |
| M03 Train / calibrate | Per-subject or pooled training unstated | Per-subject training |  | ✕ Not reported (Table 3 pools three subjects by an unstated rule.) |
| M04 Use-time act | Word subvocalized five times to a beep rhythm; no check | Cued covert production, no check, of 3 ledger prior | 2 of 3 | ● Standard (Same action as silently saying a word; 7 of 7 with the 4 cited priors cue covert production; EMG in 1 of 3 ledger priors.) |
| M05 Sensing | 64-channel EEG, 0.5–40 Hz, blinks removed only | Scalp EEG |  | ● Standard (FPZ carries the largest first-component coefficient; no EMG.) |
| M06 Decoding | Covariance eigen-variances, linear one-vs-rest SVM | Hand-crafted features + shallow classifier, of 3 ledger prior | 3 of 3 | ● Standard (SVM 1 of 3; trial averaging 1 of 3; feature count chosen on accuracy (Fig. 6); Table 2 spread inconsistent with Table 3 recall.) |
| M07 Runtime aids | None (five words) | None |  | ● Standard (Field default.) |
| M08 Output | Word label; synthesizer in Fig. 1 only | Class label |  | ● Standard (No synthesizer, audio or listening test reported.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted word | Cue as reference |  | ● Standard (Field default.) |
| M12 Evaluation | Random folds, subjects pooled, no chance level | Chance and per-subject results, of 3 ledger prior | 3 of 3 | ▼ Behind (3 of 3 ledger priors report per-subject accuracy against chance (rule met); best comparable Suppes 1997; 4 cited priors unclassified.) |
| M13 Hardware & limits | Offline lab analysis | Offline |  | ● Standard (Field default.) |

</details>

## Verdict

The paper changes the use-time action (M04), called subvocalized speech, and the decoder (M06), channel-covariance eigen-variances with a linear SVM [[1]](#ref-1); both are standard against all 3 ledger priors (Appendix). Its claim that noninvasive teams decode "only the phonemes and syllables" (Related Work) is contradicted by its Table 4, listing silently spoken words [[2]](#ref-2) and five unspoken words [[3]](#ref-3). Evaluation (M12) is behind: all 3 ledger priors report each subject against a stated or tested chance level; the paper gives a qualitative ROC claim (Fig. 7) and pools three subjects (Table 3). The headline "80–92 %" (Conclusion) is one-against-rest accuracy per word, where always answering "not this word" scores 0.80; the implied five-class accuracy is 0.44 against a chance of 0.20 (inference). The speech output (M08) is a block in Fig. 1, and no EMG check separates subvocalization from muscle activity.

## Against the field, component by component

### M04 Use-time action: subvocalized speech with a rhythm cue

**Usual approach:** All 3 ledger priors cue covert production of a shown or heard item, 7 of 7 with the 4 priors the paper cites (pattern match, Appendix): a displayed word said silently [[2]](#ref-2), a syllable imagined in a rhythm set by clicks [[4]](#ref-4), five unspoken words [[5]](#ref-5). Its subject "talks silently in his mind" (Data Acquisition Paradigm), as in [[2]](#ref-2).

**State of the art:** Zhang et al. (2026) [later] cue five covert phrases and show no audible production by microphone, but record no EMG [[6]](#ref-6); the muscle-level check remains the EMG of [[2]](#ref-2).

"Nobody has reported about decoding a complete meaningful word using EEG signals during subvocalized speech production, so we claim that the present work is novel" (Related Work) fails the Appendix count: 2 of 3 ledger priors decode whole words, one at 91% on seven words, chance 1/7 [[2]](#ref-2). The authors name electromyography as a main technique for studying subvocalization and define it as "subconscious motor activity" (Introduction), yet record none. Verdict: standard.

### M06 Decoder: covariance eigen-variances and a linear SVM

**Usual approach:** All 3 ledger priors use hand-crafted features with a shallow classifier (pattern match, Appendix): least squares on averaged waveforms [[2]](#ref-2), spectral features after covariance-based source separation [[4]](#ref-4), wavelets with SVM [[5]](#ref-5).

**State of the art:** Zhang et al. (2026) [later] reach 27.26% ± 6.97% (SD) on five covert phrases with a linear SVM on source-localized time courses (22200 features), leave-one-block-out, chance 20% [[6]](#ref-6); the top ledger value, 99.67% on four words (2022, Table 6) [later], tests on part of each subject after training on all [[7]](#ref-7).

Table 2 Feature 1 means of 143.12 to 807.84 with SDs of 0.09 to 0.34 over 50 trials would separate the words, yet Table 3 recall is 0.20 to 0.60 (inference). Four features were chosen where accuracy stopped rising (Fig. 6, word 1), with no nested folds. Verdict: standard.

### M08 Output: a word label, not speech

**Usual approach:** All 3 ledger priors output a class label, none audio (pattern match, Appendix); so does Table 3, though the Abstract says the signals "drive a speech synthesizer".

**State of the art:** Xiong et al. (2025) [later] synthesize Chinese words from imagined-speech EEG of 13 subjects, within-subject, with listener intelligibility above 90% per word after alignment to reference speech [[8]](#ref-8).

No synthesizer or listening test is reported (Fig. 1). Verdict: standard.

### M12 Evaluation: chance, subjects and split

**Usual approach:** All 3 ledger priors report each subject against chance (pattern match, Appendix): a test against 1/7, plus prototypes of one subject tested on another [[2]](#ref-2), a binomial bound [[4]](#ref-4), 20% for five words [[5]](#ref-5).

**State of the art:** Zhang et al. (2026) [later] hold out blocks, permute labels (null 20.01%) and test held-out participants, who fall to 20.56% [[6]](#ref-6).

Eq. (19) makes Table 3 one-against-rest accuracy: on a balanced test set the trivial answer scores 0.80, and only word 4 (0.92) exceeds it (inference). Five-class accuracy is mean recall, 0.44 (inference); the authors set 60 to 92% beside five-class rates such as 45.50% [[3]](#ref-3) (Table 4). Random folds pool two sessions; no session is held out. Behind: 3 of 3 ledger priors report per-subject accuracy against chance, which the paper does not; best comparable work [[2]](#ref-2). Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued trials; subject 1 BCI-trained | Cued trials | – | standard |
| M02 Training-only supervision | Prompt labels only | Class labels | – | standard |
| M03 Training and adaptation | Per-subject or pooled training unstated | Per-subject training | – | not reported |
| M04 Use-time action | Word subvocalized five times to a beep rhythm; no check | Cued covert production, no check, of 3 ledger prior (pattern match 2) | Microphone check, no EMG [[6]](#ref-6) [later] | standard |
| M05 Sensors | 64-channel EEG, 0.5–40 Hz, blinks removed only | Scalp EEG | – | standard |
| M06 Processing and decoding | Covariance eigen-variances, linear one-vs-rest SVM | Hand-crafted features + shallow classifier, of 3 ledger prior (pattern match 3) | Five phrases, 27.26%, block folds [[6]](#ref-6) [later] | standard |
| M07 Lexicon and LM | None (five words) | None | – | standard |
| M08 Output | Word label; synthesizer in Fig. 1 only | Class label | Listener intelligibility above 90% [[8]](#ref-8) [later] | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompted word | Cue as reference | – | standard |
| M12 Evaluation | Random folds, subjects pooled, no chance level | Chance and per-subject results, of 3 ledger prior (pattern match 3) | Permutation null 20.01%, held-out participants [[6]](#ref-6) [later] | behind |
| M13 Device and cost | Offline lab analysis | Offline | – | standard |

## Where the claims outrun the evidence

- "80–92 %" (Conclusion) drops the 0.76 and 0.60 of Table 3.
- Frontal activity read as speech production (Fig. 5) is subject 1 only; FPZ has the largest first-component coefficient, 0.6193 (Table 1); only blinks were removed (Preprocessing).
- The synthesizer (Abstract; Fig. 1) is not built. The authors concede accuracy "needs improvement" and the need for a mechanism to capture the subject's focus (Conclusion).

## What the field needs next

- M12: per-subject five-class accuracy, permutation null, session-held-out folds [[6]](#ref-6).
- M04: EMG during subvocalization.
- M06: feature count chosen in training folds.
- M08: a synthesizer scored by listeners [[8]](#ref-8).

## Questions for the authors

- How were the three subjects combined in Table 3, and is it one fold?
- Was the PRF basis shared across trials or fit per trial?
- What does "±" in Table 2 denote?
- Were words blocked within a session?

## Appendix: literature search

Setting for all topics: scalp-EEG decoders of imagined, covert, unspoken, internal or subvocalized speech into a closed set, the population of the published scalp-EEG imagined-speech tables, cut at the target date. Target first public 2016-10; prior before 2016-04, [concurrent] 2016-04 to 2017-04. Ledger prior: 3 unique studies [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), each read for the designs below; [concurrent] 2 (Yoshimura et al. 2016-05, Min et al. 2016-12); nearest [later] arXiv 1705.07771; Cited by the target (Table 4, Related Work) with no ledger entry: 4, DaSalla et al. 2009, D'Zmura et al. 2009, Brigham and Kumar 2010 and [[3]](#ref-3), all covert tasks by the target's description; counted for M04, unclassified for M06 and M12. Same-group priors named by citation: Mohanchandra and Saha 2014 (channel selection), Mohanchandra, Saha and Lingaraju 2015 (book chapter on EEG speech BCIs), Mohanchandra et al. 2013 (EEG biometrics); none is described as a speech decoder in the target.

M04, noninvasive-text-production-action (published table, appended). Inclusion rule: scalp-EEG covert-speech decoders of the setting; design compared is the use-time action and cue, and any check of covert production. Published table population: slot-filled 5595, pattern match 1458 unique studies. Among the 3 ledger prior (pattern match): cued covert production 3 (7 of 7 with the 4 cited); whole words 2; rhythm cue 1; EMG during covert production 1; no check 2. Read: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5) (prior), [[6]](#ref-6) ([later]). Known-item recall for this target 0.64 (7 of 11; seeds are the target's 11 cited wiki works, mostly intracortical or ECoG decoders and reviews outside the setting); published table 1.0.

M06, elm-classifier-imagined-speech-eeg (published table, appended). Inclusion rule: the same population; design compared is feature extraction, classifier family, trial averaging and output. Ledger population, all years: pattern match 167 unique studies. Among the 3 ledger prior (pattern match; 4 cited unclassified): hand-crafted features with a shallow classifier 3; SVM 1; covariance-based decomposition 1; trial averaging 1; class-label output 3, synthesized audio 0. Read: the three priors, [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8) ([later]). Known-item recall for this target 0.09 (1 of 11, same seeds); published table 0.4.

M12, imagined-speech-eeg-chance-reference (published table, appended). Inclusion rule: the same population; design compared is the chance reference, per-subject results, test partition and EMG during covert production. Ledger population, all years: pattern match 167 unique studies. Among the 3 ledger prior (pattern match; 4 cited unclassified): chance referenced 3 (tested 2, stated 1); per-subject results 3; within-subject trial split 3; held-out subject 1 (Suppes); held-out session 0; EMG 1. Read: the three priors and [[6]](#ref-6). Known-item recall for this target 0.09 (1 of 11, same seeds); published table 0.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Mohanchandra, K., Saha, S. “A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech.” *Augmented Human Research*, 2016, 1, 3. doi:[10.1007/s41133-016-0001-z](https://doi.org/10.1007/s41133-016-0001-z). Target. [wiki: doi-10.1007-s41133-016-0001-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s41133-016-0001-z/article.md)
2. <a id="ref-2"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; silently said words, EMG recorded, chance 1/7 tested, subject-independent predictions; best comparable work for M12; cited by the target (ref. 13). [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
3. <a id="ref-3"></a>Porbadnigk, A., Wester, M., Calliess, J., Schultz, T. “EEG-based speech recognition: impact of temporal effects.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2009)*, 2009, 376–381. doi:[10.5220/0001554303760381](https://doi.org/10.5220/0001554303760381). Prior; named by citation in the target (ref. 27, Table 4: five unspoken words).
4. <a id="ref-4"></a>Deng, S., Srinivasan, R., Lappas, T., D'Zmura, M. “EEG classification of imagined syllable rhythm using Hilbert spectrum methods.” *Journal of Neural Engineering*, 2010, 7(4), 046006. doi:[10.1088/1741-2560/7/4/046006](https://doi.org/10.1088/1741-2560/7/4/046006). Prior; rhythm-cued imagined syllables, random trial partition, binomial chance bound. [wiki: doi-10.1088-1741-2560-7-4-046006](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-7-4-046006/article.md)
5. <a id="ref-5"></a>Torres García, A. A., Reyes García, C. A., Villaseñor Pineda, L. “Toward a silent speech interface based on unspoken speech.” *Proceedings of the International Conference on Bio-inspired Systems and Signal Processing (BIOSIGNALS 2012)*, 2012, 370–373. doi:[10.5220/0003769603700373](https://doi.org/10.5220/0003769603700373). Prior; five unspoken words, 21 subjects, per-subject 10-fold cross-validation, chance 20% stated. [wiki: doi-10.5220-0003769603700373](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0003769603700373/article.md)
6. <a id="ref-6"></a>Zhang, W., Jiang, M., Teo, K. A. C., Bhuvanakantham, R., Guo, Z., Zhang, S., et al. “Spatiotemporal encoding signatures of covert speech revealed by source-localized EEG and fMRI.” *Communications Biology*, 2026. doi:[10.1038/s42003-026-11102-1](https://doi.org/10.1038/s42003-026-11102-1). Later; state of the art for M04, M06 and M12: five covert phrases, microphone check, leave-one-block-out, permutation null, held-out participants. [later] [wiki: commsbio-11102-covtsig](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/commsbio-11102-covtsig/article.md)
7. <a id="ref-7"></a>Wei, X., Surjana, A. I., Söffker, D. “Inner speech classification based on electroencephalography (EEG) signals and support vector machine (SVM).” *Research Square (preprint)*, 2022. doi:[10.21203/rs.3.rs-2287259/v1](https://doi.org/10.21203/rs.3.rs-2287259/v1). Later; four inner-speech words, training data from all subjects (M06). [later] [wiki: doi-10.21203-rs.3.rs-2287259-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-2287259-v1/article.md)
8. <a id="ref-8"></a>Xiong, W., Ma, L., Li, H. “Synthesizing intelligible utterances from EEG of imagined speech.” *Frontiers in Neuroscience*, 2025, 19, 1565848. doi:[10.3389/fnins.2025.1565848](https://doi.org/10.3389/fnins.2025.1565848). Later; speech synthesized from imagined-speech scalp EEG with a listening test (M08). [later] [wiki: doi-10.3389-fnins.2025.1565848](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2025.1565848/article.md)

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
- [`components/M04/noninvasive-text-production-action.csv`](../../components/M04/noninvasive-text-production-action.csv): M04 topic "noninvasive-text-production-action", every candidate paper with its decision (5595 slot-filled, 1458 pattern match, usual design in 784, 3 read in full)
- [`components/M06/elm-classifier-imagined-speech-eeg.csv`](../../components/M06/elm-classifier-imagined-speech-eeg.csv): M06 topic "elm-classifier-imagined-speech-eeg", every candidate paper with its decision (7345 slot-filled, 167 pattern match, usual design in 4, 5 read in full)
- [`components/M12/imagined-speech-eeg-chance-reference.csv`](../../components/M12/imagined-speech-eeg-chance-reference.csv): M12 topic "imagined-speech-eeg-chance-reference", every candidate paper with its decision (6960 slot-filled, 167 pattern match, usual design in 95, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents](../decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents/) (2016). M06 standard: fMRI-prior EEG source currents, new against 11 prior speech decoders, beat raw sensors in 10 people, with no filtered baseline; own fMRI alone adds nothing over others' (M03).
- [Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS](../fully-implanted-brain-computer-interface-in-a-locked-in-patient-with-als/) (2016). Skin-closed ECoG implant used at home without investigators (M13): standard, one user, skin-closed telemetry predates it; main-text 89% spelling accuracy pools inactive steps, no chance level.
- [Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity](../neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human/) (2016). ASR decoding (M06) and phoneme LM (M07) on heard-speech ECoG: standard, with ECoG precedents of 2015. Electrodes chosen on the test set (M12); LM effect not isolated from smoothing.
- [Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces](../real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces/) (2016). Closed-loop EMA synthesis (M06) and linear speaker calibration (M03) extend the authors' uncited one-speaker 2015 pilot to four speakers; closed-loop output is scored only by forced choice (M12).
- [Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram](../vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram/) (2016). ELM decoder (M06) is standard: new to imagined-speech EEG but beats an at-chance SVM and LDA (by ~2 points); evaluation (M12) is behind: no test against chance, which 3 of 4 priors ran.
- [Word pair classification during imagined speech using direct brain recordings](../word-pair-classification-during-imagined-speech-using-direct-brain-recordings/) (2016). Whole-word output (M08) is new only to intracranial recordings (Suppes 1997, EEG/MEG); DTW kernel (M06) gain unshown; imagery window confounded by heard and upcoming overt word.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

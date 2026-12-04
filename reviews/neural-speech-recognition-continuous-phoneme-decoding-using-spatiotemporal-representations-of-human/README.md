# Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity

Moses, D. A., Mesgarani, N., Leonard, M. K., Chang, E. F. · Journal of Neural Engineering · 2016 · [doi:10.1088/1741-2560/13/5/056004](https://doi.org/10.1088/1741-2560/13/5/056004)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening, 3 epilepsy patients | Speech task |  | ● Standard (Inherited (perceived-speech ECoG lineage of the same group).) |
| M02 Teacher signal | Aligned phoneme labels, 39 classes | Stimulus labels |  | ● Standard (Inherited; stimulus timing gives labels for heard speech.) |
| M03 Train / calibrate | Per-subject LDA; pooled upper bound | Per-subject |  | ● Standard (Pooling is offline only (§4).) |
| M04 Use-time act | Heard speech | Production or perception |  | ● Standard (Inherited (perception task).) |
| M05 Sensing | 256-electrode ECoG, 70-150 Hz | High-gamma ECoG |  | ● Standard (Inherited (clinical high-density grids).) |
| M06 Decoding | LDA, HMM/Viterbi, multi-lag windows | Closed-set classification (of 12 routes) | 8 of 20 | ● Standard (Same chain on ECoG in 1 prior experiment; 8 of 12 recorded routes) |
| M07 Runtime aids | Phoneme 4-gram, exact Gump sequences excluded | No LM | 18 of 20 | ● Standard (LM effect not isolated from HMM smoothing) |
| M08 Output | Phoneme sequence | Label or acoustics |  | ● Standard (No words; word-level LM proposed (§4).) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | TIMIT; Gump, two speakers | Corpora |  | ● Standard (Two test speakers only.) |
| M12 Evaluation | 10 stimulus folds; cross-speaker test; electrodes chosen on Gump | k-fold CV | 11 of 20 | ● Standard (Selection on evaluation data) |
| M13 Hardware & limits | Clinical grids | Implanted arrays |  | ● Standard (Inherited.) |

</details>

## Verdict

The paper changes the decoder (M06) and language model (M07) of heard-speech ECoG decoding [[1]](#ref-1): LDA likelihoods, a phoneme 4-gram and Viterbi search over multi-lag high-gamma windows (HGWs). Both are standard: the same ASR chain ran on ECoG of read speech in one 2015 experiment reported twice [[2]](#ref-2), [[3]](#ref-3), multi-lag features predate it in the authors' group [[4]](#ref-4), and the authors cite a same-group phone recognizer for heard multi-speaker speech (their reference 10), so their priority rests on "perceived" and "single-speaker" (§1). Against the usual design then, closed-set classification of segmented trials (8 of the 12 prior decoders with a recorded route, Appendix), open-vocabulary phoneme output is the step. The main confound for the decoding gain is its baseline: framewise estimation PERs above 100%, which the authors include "for completeness" (§3.1.1). L = 0 never won the TIMIT tuning (Table 4), but no Gump result separates the LM from HMM smoothing.

## Against the field, component by component

### M06 Decoding: phoneme search over high-gamma windows

**Usual approach:** Of 20 intracranial speech decoders first public before 2016-02 (Appendix), 12 have a ledger decoder route: 8 classify segmented trials, 2 reconstruct acoustics, 1 (Herff/Heger) runs HMM search with an n-gram LM (slot-filled); none of the 5 perception-only decoders in the ledger uses an HMM or LM (Appendix). The authors draw the closed-set contrast (§4).

**State of the art:** heard speech: Abdelaziz et al. (2019, [later], same group), 56.75% single-speaker PER, ECoG, one subject, HMMs with a biphone LM [[5]](#ref-5), against the paper's 70.47% from pooled, averaged responses (Table 5). Attempted speech, intracortical, not like-for-like: 7.86% PER [[6]](#ref-6).

Herff et al. join ECoG phone models, a dictionary and an n-gram model by Viterbi search [[2]](#ref-2), [[3]](#ref-3). Abdelaziz et al. enhance "our recently published framework" [[5]](#ref-5), which suggests reference 10 already covered single-speaker heard speech (inference). The group later returned to closed sets: ten heard sentences, 98% with an HMM phoneme scheme offline, one subject [[7]](#ref-7). HGWs beat single time points (p < 0.005, §3.2; the "temporal information" claim, §4), but multi-lag features were not new: 100 lags of 10 ms in Pasley et al. [[4]](#ref-4), 200 ms context per side in Herff et al. [[2]](#ref-2), 8 of 20 prior decoders (pattern match, Appendix). Verdict: standard.

### M07 Language model: phoneme 4-gram from subtitles

**Usual approach:** 18 of the 20 prior decoders name no LM (pattern match, Appendix); Herff/Heger use word bigrams from the read texts [[2]](#ref-2), [[3]](#ref-3). The paper's phoneme 4-gram uses about 4.3 million SUBTLEX-US sentences, removing sequences that exactly match a Gump stimulus (§2.2.2).

**State of the art:** heard speech: a biphone LM, effect not isolated [[5]](#ref-5); decoded questions as priors on answers "significantly improves answer decoding" (2019, [later]) [[8]](#ref-8). Attempted speech, intracortical: a 6-gram phoneme LM lowers PER from 10.62% to 9.98%, about 6% relative (inference) [[6]](#ref-6).

Decoding lowers PER for pooled averaged HGWs from 142.96% to 70.47%, against a baseline the authors set aside (§3.1.1); confusion accuracy moves from 24.02% to 25.03%, posteriogram accuracy from 28.36% to 29.26% (Table 5). The authors call temporal smoothing "the primary benefit" (§4). L = 0 lost the TIMIT grid for every feature set (L = 2 or 3, Table 4), so the LM helps on tuning data; no Gump PER at L = 0 is reported. Verdict: standard.

### M12 Evaluation: stimulus folds, selection on test data

**Usual approach:** 11 of the 20 prior decoders use k-fold cross-validation (pattern match, Appendix), as do the paper's ten Gump folds (§2.1.5); TIMIT is a separate tuning set (§2.1.6).

**State of the art:** Chen et al. (2024, [later]) test on held-out participants, produced speech (spectrogram PCC 0.765) [[9]](#ref-9); the paper holds out stimuli and, in §3.4, each of its two Gump speakers in turn.

Electrodes (95, 89 and 74 per subject) were selected by a speech-versus-silence t-test on the whole Gump set (§2.1.4); Herff et al. and the same group's Chang et al. select features inside training folds [[2]](#ref-2), [[10]](#ref-10). The labels mark speech presence, not phonemes, and one electrode set serves every comparison, so the overlap bears on absolute PER only (inference). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening, 3 epilepsy patients | Speech task | – | standard |
| M02 Training-only supervision | Aligned phoneme labels, 39 classes | Stimulus labels | – | standard |
| M03 Training and adaptation | Per-subject LDA; pooled upper bound | Per-subject | – | standard |
| M04 Use-time action | Heard speech | Production or perception | – | standard |
| M05 Sensors | 256-electrode ECoG, 70-150 Hz | High-gamma ECoG | – | standard |
| M06 Processing and decoding | LDA, HMM/Viterbi, multi-lag windows | Closed-set classification (of 12 routes) (slot-filled 8) | [[5]](#ref-5) (2019): PER 56.75%, heard speech, ECoG, one subject, biphone LM | standard |
| M07 Lexicon and LM | Phoneme 4-gram, exact Gump sequences excluded | No LM (pattern match 18) | [[6]](#ref-6) (2026): PER 10.62% to 9.98% with 6-gram LM, attempted speech, intracortical | standard |
| M08 Output | Phoneme sequence | Label or acoustics | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | TIMIT; Gump, two speakers | Corpora | – | standard |
| M12 Evaluation | 10 stimulus folds; cross-speaker test; electrodes chosen on Gump | k-fold CV (pattern match 11) | [[9]](#ref-9) (2024): held-out subjects, produced speech, PCC 0.765 | standard |
| M13 Device and cost | Clinical grids | Implanted arrays | – | standard |

## Where the claims outrun the evidence

- The decoding gain in PER is measured against estimation PERs above 100% (Table 5), a baseline the authors themselves set aside (§3.1.1).
- Single-trial HGW decoding PER per subject is 85.71–90.63% against a 97.12% chance PER (Table 5); 70.47% needs averaging and pooling, an upper limit in the authors' words (§4).
- "Speaker identity does not significantly affect our system" (§4) rests on two stimulus speakers, one male and one female (§2.1.2, §3.4).

## What the field needs next

- M07: report Gump PER at L = 0 and with a uniform phoneme prior under the same HMM.
- M12: select electrodes and fit z-scoring inside training folds; hold out subjects and sessions.
- M06: compare HGWs with multi-lag regression features [[4]](#ref-4) at a fixed electrode set, beyond the sub-phone, recurrent and reconstruction comparisons the authors propose (§4).

## Questions for the authors

- How does PER change when electrodes are selected on training folds only?
- How many sessions per subject, and was z-scoring fitted on training data only (§2.1.4)?
- How variable are results over repeated fold assignments?

## Appendix: literature search

- M06, intracranial-continuous-speech-sequence-decoder. Inclusion rule: human studies decoding speech content (phonemes, syllables, words, sentences, acoustics or speech activity) from intracranial recordings during produced, attempted, imagined or perceived speech; design of interest: how a continuous neural series becomes an output sequence (closed-set classification of segmented trials, regression to acoustics, HMM/Viterbi search with an n-gram LM), and whether features span several time lags; reviews, mapping or encoding studies without a decoder, off-task decoders and scalp-EEG papers removed; versions and repeated reports of one experiment once. Counts: M06 slot-filled 7,345 unique studies; ledger pattern match 618 unique studies (all years); prior decoder population 20 unique studies (first public before 2016-02; Herff 2015 and Heger 2015 merged; Mesgarani and Chang 2012 added from outside the pattern). Usual design: closed-set classification of segmented trials, 8 of the 12 with a recorded decoder route (slot-filled); acoustic reconstruction 2; HMM/Viterbi with an n-gram LM 1; other 1; by ledger text of all 20, classification 12 and acoustic regression 7. Full-text pattern match: HMM or Viterbi named 6 (upper bound), time lags or stacked context 8; perception-only decoders 5, none with an HMM or LM. Same-group priors: Chang 2010, Pasley 2012, Mesgarani and Chang 2012, Bouchard and Chang 2014; outside the ledger, Chang et al. 2015, ICSI technical report (the target's reference 10). Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[7]](#ref-7) (prior or [later]); [[5]](#ref-5), [[6]](#ref-6) (state of the art). Known-item recall 1.0.
- M07, intracranial-decoder-use-time-language-model. Inclusion rule: the M06 population; design of interest: language information applied at use time (none, word n-gram with dictionary, phoneme n-gram, LLM rescoring); a study counts under every design its full text names. Counts: M07 slot-filled 119; ledger pattern match 618 unique studies (all years); prior population 20. Usual design: no language model named, 18 (pattern match); n-gram LM 2 (Herff/Heger word bigrams, read; one names an LM only for audio recognition); phoneme-level LM 0; LLM rescoring 0. Read: [[2]](#ref-2), [[3]](#ref-3) (prior); [[8]](#ref-8) ([later]); [[5]](#ref-5), [[6]](#ref-6) (state of the art). Known-item recall 1.0.
- M12, intracranial-speech-test-partition (published table, reused). Inclusion rule: intracranial speech or language decoding studies; design of interest: how test data are separated from training data (k-fold, leave-one-out, held-out session, day or subject). Counts: M12 slot-filled 6,960; pattern match 618 unique studies; all-years usual design k-fold cross-validation 132 (pattern match). For this review, the 20 prior decoders of the M06 topic: k-fold 11, leave-one-out 4 (pattern match). Read: [[2]](#ref-2), [[10]](#ref-10) (fold-internal selection); [[9]](#ref-9) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Moses, D. A., Mesgarani, N., Leonard, M. K., Chang, E. F. “Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity.” *Journal of Neural Engineering*, 2016, 13(5), 056004. doi:[10.1088/1741-2560/13/5/056004](https://doi.org/10.1088/1741-2560/13/5/056004). Target. [wiki: doi-10.1088-1741-2560-13-5-056004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-13-5-056004/article.md) [wiki: pmc-5031534-nsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5031534-nsr/article.md) [wiki: pmc-5031534-phoneme](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5031534-phoneme/article.md)
2. <a id="ref-2"></a>Herff, C., Heger, D., de Pesters, A., Telaar, D., Brunner, P., Schalk, G., et al. “Brain-to-text: decoding spoken phrases from phone representations in the brain.” *Frontiers in Neuroscience*, 2015, 9, 217. doi:[10.3389/fnins.2015.00217](https://doi.org/10.3389/fnins.2015.00217). Prior; deciding prior for M06 and M07. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/brain-to-text-decoding-spoken-phrases-from-phone-representations-in-the-brain) [wiki: doi-10.3389-fnins.2015.00217](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2015.00217/article.md) [wiki: pmc-4464168-brain2text](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4464168-brain2text/article.md) [wiki: pmc-4464168-brain2text15](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-4464168-brain2text15/article.md)
3. <a id="ref-3"></a>Heger, D., Herff, C., de Pesters, A., Telaar, D., Brunner, P., Schalk, G., et al. “Continuous Speech Recognition from ECoG.” *Interspeech 2015*, 2015. doi:[10.21437/Interspeech.2015-428](https://doi.org/10.21437/Interspeech.2015-428). Prior; second report of the Herff et al. 2015 experiment. [wiki: isca-heger15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heger15_interspeech/article.md)
4. <a id="ref-4"></a>Pasley, B. N., David, S. V., Mesgarani, N., Flinker, A., Shamma, S. A., Crone, N. E., et al. “Reconstructing Speech from Human Auditory Cortex.” *PLoS Biology*, 2012, 10(1), e1001251. doi:[10.1371/journal.pbio.1001251](https://doi.org/10.1371/journal.pbio.1001251). Prior (same group); multi-lag features, M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-speech-from-human-auditory-cortex) [wiki: doi-10.1371-journal.pbio.1001251](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pbio.1001251/article.md) [wiki: pmc-3269422-pasley](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3269422-pasley/article.md) [wiki: pmc-3269422-speechrecon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3269422-speechrecon/article.md)
5. <a id="ref-5"></a>Abdelaziz, A. H., Chang, S., Morgan, N., Edwards, E., Kolossa, D., Ellis, D., et al. “On Neural Phone Recognition of Mixed-Source ECoG Signals.” *arXiv*, 2019. arXiv:[1912.05869](https://arxiv.org/abs/1912.05869). Same group; heard-speech state of the art for M06 and M07. [later] [wiki: arxiv-1912.05869](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1912.05869/article.md)
6. <a id="ref-6"></a>Cha, Y., Chun, D., Park, S. “iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding.” *arXiv*, 2026. arXiv:[2604.16441](https://arxiv.org/abs/2604.16441). Attempted-speech intracortical reference for M06 and M07 (not like-for-like). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/iphoneme-brain-to-text-communication-for-als-using-conformerxl-decoding) [wiki: arxiv-2604-16441-iphoneme](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604-16441-iphoneme/article.md) [wiki: arxiv-2604.16441](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.16441/article.md) [wiki: arxiv-2604.16441-iphoneme](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.16441-iphoneme/article.md)
7. <a id="ref-7"></a>Moses, D. A., Leonard, M. K., Chang, E. F. “Real-time classification of auditory sentences using evoked cortical activity in humans.” *Journal of Neural Engineering*, 2018, 15(3), 036005. doi:[10.1088/1741-2552/aaab6f](https://doi.org/10.1088/1741-2552/aaab6f). Same group; later continuation, M06. [later] [wiki: doi-10.1088-1741-2552-aaab6f](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-aaab6f/article.md) [wiki: pmc-10560396-rtsent](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10560396-rtsent/article.md)
8. <a id="ref-8"></a>Moses, D. A., Leonard, M. K., Makin, J. G., Chang, E. F. “Real-time decoding of question-and-answer speech dialogue using human cortical activity.” *Nature Communications*, 2019, 10, 3096. doi:[10.1038/s41467-019-10994-4](https://doi.org/10.1038/s41467-019-10994-4). Same group; context priors at use time, M07. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-decoding-of-question-and-answer-speech-dialogue-using-human-cortical-activity) [wiki: doi-10.1038-s41467-019-10994-4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-019-10994-4/article.md) [wiki: pmc-6667454-qa](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qa/article.md) [wiki: pmc-6667454-qadecode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadecode/article.md) [wiki: pmc-6667454-qadialogue](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6667454-qadialogue/article.md)
9. <a id="ref-9"></a>Chen, J., Chen, X., Wang, R., Le, C., Khalilian-Gourtani, A., Jensen, E., et al. “Subject-Agnostic Transformer-Based Neural Speech Decoding from Surface and Depth Electrode Signals.” *bioRxiv*, 2024. doi:[10.1101/2024.03.11.584533](https://doi.org/10.1101/2024.03.11.584533). State of the art for M12 (published table). [later] [wiki: doi-10.1101-2024.03.11.584533](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.03.11.584533/article.md) [wiki: pmc-10980022-satrans-decode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10980022-satrans-decode/article.md) [wiki: pmc-10980022-subjagn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10980022-subjagn/article.md)
10. <a id="ref-10"></a>Chang, E. F., Rieger, J. W., Johnson, K., Berger, M. S., Barbaro, N. M., Knight, R. T. “Categorical speech representation in human superior temporal gyrus.” *Nature Neuroscience*, 2010, 13(11), 1428–1432. doi:[10.1038/nn.2641](https://doi.org/10.1038/nn.2641). Prior (same group); fold-internal feature selection, M12. [wiki: doi-10.1038-nn.2641](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-nn.2641/article.md) [wiki: pmc-2967728-categoricalstg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2967728-categoricalstg/article.md)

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
- [`components/M06/intracranial-continuous-speech-sequence-decoder.csv`](../../components/M06/intracranial-continuous-speech-sequence-decoder.csv): M06 topic "intracranial-continuous-speech-sequence-decoder", every candidate paper with its decision (7345 slot-filled, 618 pattern match, usual design in 8, 6 read in full)
- [`components/M07/intracranial-decoder-use-time-language-model.csv`](../../components/M07/intracranial-decoder-use-time-language-model.csv): M07 topic "intracranial-decoder-use-time-language-model", every candidate paper with its decision (119 slot-filled, 618 pattern match, usual design in 18, 5 read in full)
- [`components/M12/intracranial-speech-test-partition.csv`](../../components/M12/intracranial-speech-test-partition.csv): M12 topic "intracranial-speech-test-partition", every candidate paper with its decision (6960 slot-filled, 618 pattern match, usual design in 132, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS](../fully-implanted-brain-computer-interface-in-a-locked-in-patient-with-als/) (2016). Skin-closed ECoG implant used at home without investigators (M13): standard, one user, skin-closed telemetry predates it; main-text 89% spelling accuracy pools inactive steps, no chance level.
- [Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces](../real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces/) (2016). Closed-loop EMA synthesis (M06) and linear speaker calibration (M03) extend the authors' uncited one-speaker 2015 pilot to four speakers; closed-loop output is scored only by forced choice (M12).
- [Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram](../vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram/) (2016). ELM decoder (M06) is standard: new to imagined-speech EEG but beats an at-chance SVM and LDA (by ~2 points); evaluation (M12) is behind: no test against chance, which 3 of 4 priors ran.
- [Word pair classification during imagined speech using direct brain recordings](../word-pair-classification-during-imagined-speech-using-direct-brain-recordings/) (2016). Whole-word output (M08) is new only to intracranial recordings (Suppes 1997, EEG/MEG); DTW kernel (M06) gain unshown; imagery window confounded by heard and upcoming overt word.
- [High performance communication by people with paralysis using an intracortical brain-computer interface](../high-performance-communication-by-people-with-paralysis-using-an-intracortical-brain-computer-interf/) (2017). ReFIT-KF + HMM click (M06) and ccpm/bitrate protocol (M12) are standard for 2017; 1.4-4.2x record gains are cross-study and the HMM is never isolated; later decoders reach 110 chars/min.
- [Speaker-Independent Silent Speech Recognition From Flesh-Point Articulatory Movements Using an LSTM Neural Network](../speaker-independent-silent-speech-recognition-from-flesh-point-articulatory-movements-using-an-lstm/) (2017). All three changes are standard: the 2015 same-group normalization, BLSTM after earlier BLSTM lipreaders, and a new laryngectomee test resting on one pooled value from two patients.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

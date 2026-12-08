# Online classification of imagined speech using functional near-infrared spectroscopy signals

Alborz Rezazadeh Sereshkeh, Rozhin Yousefi, Andrew T. Wong, Tom Chau. *Journal of Neural Engineering*, 16(1):016005, 2019. [doi:10.1088/1741-2552/aae4b9](https://doi.org/10.1088/1741-2552/aae4b9) · [arXiv:1809.00395](https://arxiv.org/abs/1809.00395)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued covert yes/no and rest | Cued imagined speech |  | ● Standard (36 offline trials, 12 per class.) |
| M02 Teacher signal | Class labels | Class labels |  | ● Standard (No auxiliary target.) |
| M03 Train / calibrate | RLDA retrained after each block | Retrained between blocks |  | ● Standard (Same scheme as the group's EEG prior; data and user learning not separated.) |
| M04 Use-time act | Online yes, no, rest | Two-class online | 4 of 7,388 | ▲ Ahead (None of 5 earlier online imagined-speech BCIs has two speech classes plus rest.) |
| M05 Sensing | 44-ch fNIRS, 3 cm pairs only | fNIRS or EEG |  | ● Standard (No short-separation channel; EEG recorded, not analysed.) |
| M06 Decoding | Trial-mean HbO, RLDA | Linear classifier |  | ● Standard (Feature and classifier chosen in pilot sessions.) |
| M07 Runtime aids | None | None |  | – Not applicable (Closed three-class task.) |
| M08 Output | One of three labels | Class label |  | ● Standard (Binary in the priors.) |
| M09 Confirmation | Label after each trial | Outcome shown, no confirmation | 4 of 7,388 | ● Standard (Asynchronous switch proposed, not run.) |
| M10 Correction | None | None |  | – Not applicable (Cued known-answer trials.) |
| M11 Eval reference | Cue-defined labels | Cue-defined labels |  | ● Standard (Yes and no differ in letter case; speech and rest in cue.) |
| M12 Evaluation | Chance limits, no confound control | Chance reference | 3 of 7,388 | ● Standard (Confound control in 2 of 4 priors, one since retracted.) |
| M13 Hardware & limits | At least 33 s per trial, no ITR | Lab system |  | ✕ Not reported (No information transfer rate.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the use-time task (M04): one online decoder separates two imagined-speech classes (covert "yes", "no") and rest, which none of five earlier online imagined-speech BCIs did (Appendix): four were binary, and a real-time fMRI BCI had one covert-speech class among four [[2]](#ref-2). That is ahead at its time, but it adds a class, not speed: 64.1% over the last three blocks is 0.28 bits per trial, 1.1 bits/min over the 15 s task, level with the 0.94 to 1.08 bits/min the group's [concurrent] thesis computes the same way for three binary yes/no BCIs [[3]](#ref-3) (inference). Feedback (M09) and evaluation (M12) are standard. The strongest confound is physiological: only 3 cm channels, co-recorded EEG unanalysed (§2.2), while the EEG prior re-scored without motor channels and EMG [[4]](#ref-4). The Abstract's 83.8% averages only the nine participants above chance (Table 1), and the "***" at 62.5% of 24 trials claims more than an exact test supports.

## Against the field, component by component

### M04 Use-time task: two imagined-speech classes plus rest online

**Usual approach:** Of six closed-loop speech-task BCIs before 2018-03 (Appendix), five used imagined or covert speech. Four were binary: imagined phoneme vs rest by ECoG [[5]](#ref-5), "yes" vs "no" thinking by fNIRS [[6]](#ref-6), [[7]](#ref-7), and separate "no" vs rest and "yes" vs "no" EEG BCIs [[4]](#ref-4). The fifth had one covert-speech class among four fMRI tasks [[2]](#ref-2); the sixth used attempted speech [[8]](#ref-8).

**State of the art:** Wandelt et al. (2024) [later] decode eight internal-speech words online at 79% and 23% (chance 12.5%), two intracortical participants [[9]](#ref-9); Kunz et al. (2025) [later] reach 14 to 33% WER on inner-speech sentences from 50 words [[10]](#ref-10). Non-invasively, Ko et al. (2025) [later] reach 65% top-1 on four classes in one participant [[11]](#ref-11). The gap to eight words and sentences is set by intracortical versus fNIRS signals (inference).

The group's ternary fNIRS BCI [[12]](#ref-12) [concurrent] used verbal fluency, Stroop and rest (§4.1), not imagined speech. The authors concede yes/no separation may reflect affirmative versus negative intent (§4.4). Speech trials open with a judged question, rest trials with the word "rest", and yes and no differ in letter case (§2.3); unlike the EEG prior, which classified the question period at chance [[4]](#ref-4), there is no cue-period control. Verdict: ahead (0 of 5 earlier online imagined-speech BCIs have this design, Appendix; the deciding priors were read; 9 of 12 participants above chance over the last three blocks, Table 1).

### M09 Feedback: decision shown after each trial

**Usual approach:** All four prior online speech-task BCIs with text (of six) show the outcome without confirmation or undo (Appendix): a class label [[4]](#ref-4), a spoken "recognized as" message gated on above-chance accuracy [[7]](#ref-7), cursor movement [[5]](#ref-5) or synthesized sound [[8]](#ref-8).

**State of the art:** Ko et al. (2025) [later] scale visual and auditory feedback by decoder confidence in a 3 s phase [[11]](#ref-11).

The proposed asynchronous switch (§4.3) was not run; its false-activation rate is unknown. Verdict: standard.

### M12 Evaluation: chance limits, exclusions and confound control

**Usual approach:** Of four prior online speech-task BCIs with text (of six), 3 state a chance reference for their own accuracies [[5]](#ref-5), [[7]](#ref-7), [[4]](#ref-4) and 2 run a confound control (EOG and EEG [[7]](#ref-7), since retracted; motor channels removed and EMG cleaned [[4]](#ref-4)) (Appendix).

**State of the art:** Wu et al. (2024) [later] gave both classes identical feedback and ran static and adaptive sessions in counterbalanced order, 20 participants: 55.7% vs 52.3% (binary) [[13]](#ref-13).

With 24 trials at one-third chance, an exact binomial test gives p = 0.003 for 62.5%, p = 0.010 for 58.3% and p = 0.068 for 50.0%, marked "***", "**" and "*" (Table 1); the nine "***" participants over the last three blocks reach at least 52.8% of 72 trials, p = 0.0005 (inference). The 81.5% drops P5, P7 and P11 for cap removal (§3.1), including both chance-level participants (§4.1); the 12-participant 71.5% sits beside it. The low-pass passband edge is 0.1 Hz and stopband 0.5 Hz, yet the text says it removes Mayer waves at 0.1 Hz and respiration at ~0.3 Hz (§2.4.1), and the 15 s HbO mean passes task-locked breathing or CO2 changes, the topic of the target's ref. 26 (inference). Verdict: standard; behind needs three comparable priors with a confound control and 2 of 4 have one (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued covert yes/no and rest | Cued imagined speech | – | standard |
| M02 Training-only supervision | Class labels | Class labels | – | standard |
| M03 Training and adaptation | RLDA retrained after each block | Retrained between blocks | Static vs adaptive, counterbalanced (2024) [[13]](#ref-13) | standard |
| M04 Use-time action | Online yes, no, rest | Two-class online (confirmed 4) | Eight internal-speech words online, 79%, intracortical (2024) [[9]](#ref-9) | ahead |
| M05 Sensors | 44-ch fNIRS, 3 cm pairs only | fNIRS or EEG | – | standard |
| M06 Processing and decoding | Trial-mean HbO, RLDA | Linear classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of three labels | Class label | – | standard |
| M09 Confirmation | Label after each trial | Outcome shown, no confirmation (confirmed 4) | Confidence-scaled feedback (2025) [[11]](#ref-11) | standard |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cue-defined labels | Cue-defined labels | – | standard |
| M12 Evaluation | Chance limits, no confound control | Chance reference (confirmed 3) | Identical feedback, counterbalanced sessions (2024) [[13]](#ref-13) | standard |
| M13 Device and cost | At least 33 s per trial, no ITR | Lab system | – | not reported |

## Where the claims outrun the evidence

- §4.1 ranks its three-class accuracy above the ~70% binary priors; per second of task the information rate is level (Verdict, inference).
- Accuracy rises from 58.0% to 71.5% across online blocks and drops from 61.8% to 53.8% at the start of session 2 (Table 1); the authors credit more data and user adaptation together (§3.1) without separating them.

## What the field needs next

- M12: short-separation channels, respiration or end-tidal CO2 and EMG from the co-recorded EEG, with accuracies re-scored after regression.
- M04: identical cues for speech and rest, and word pairs that differ in articulation but not polarity, as the authors propose (§4.4).
- M03: fixed versus retrained classifier blocks in counterbalanced order [[13]](#ref-13).
- M09: the asynchronous switch run through uncued idle periods.

## Questions for the authors

- How long were feedback and the inter-trial interval, and are errors mostly between yes and no or between a task and rest?
- How were the chance limits of Table 1 computed, and who took part in the pilot sessions that chose feature and classifier (§2.4.3)?

## Appendix: literature search

Setting, the same for all three topics: closed-loop BCIs (online, real-time or closed-loop, with feedback to the user) whose control task is a speech task, any signal; imagined or covert speech is the task compared. Target first public 2018-09 (arXiv); prior = first public before 2018-03; [concurrent] 2018-03 to 2019-03; [later] after 2019-03. Candidates: the study-record term search of the published speech-task-closed-loop-bci-control table (228 folders, 171 unique studies, all years), a term search of each paper's text for imagined, covert or inner speech and "think yes/no" wording (1,249 further folders, all years), plus the target's citations. All 271 candidate folders first public up to early 2019 were decided: 8 included (3 studies), target 1, 262 excluded: of the 103 found by the study-record search or citations, offline decoders 34, reviews 17, later work 17, non-decoders 10, closed loops without a speech control task 9, perception 3, no neural decoder 3, one same-group thesis; of the 168 found only in the text, 90 without closed-loop terms, 54 offline or non-decoders, 18 reviews, 5 closed loops without a speech control task, 1 later. Cited by the target: Yoo 2004 (real-time fMRI, four classes, one covert-speech class; included, without text; ref. 22), Sereshkeh 2017 IJNS (included; text in thesis Chapter 4), Gallegos-Ayala 2014 (included, without text), Hwang 2016 (offline, excluded), Schudlo 2018 (verbal fluency, a language task without imagined-speech classes; excluded, [concurrent]), Sereshkeh 2017 TASLP (offline, excluded). Prior population: 6 studies, 5 with imagined or covert speech, 2 without text, 0 unclassified. [Concurrent] online imagined-speech decoders: 0 besides the target's own thesis chapter. Known-item recall of the study-record term search: 0.75 over 4 known priors (Chaudhary 2017 missed, added from the target's ref. 29); of the text term search, 1.0 over the same 4. Of a random sample of 30 folders found only in the text, each read as a short excerpt, 0 show an online imagined-speech decoder; the 5 from up to early 2019 are 2 perception studies, 1 offline decoder, 1 review and 1 closed loop without a speech task.

- M04 speech-task-closed-loop-bci-control (published table, appended). Inclusion rule: closed-loop speech-task BCI as above; design compared: one online decoder separating two imagined-speech classes and a third state. Slot-filled 5,595; term search 171 unique studies. Prior designs, imagined or covert subset of 5: two speech classes plus a third state 0; binary 4 (Gallegos-Ayala 2014 from the target's description); four classes with one covert-speech class 1 (Yoo 2004, from the target's description and its abstract); continuous attempted-speech control 1 outside the subset (of 6). Read: [[5]](#ref-5), [[7]](#ref-7), [[4]](#ref-4) (thesis Chapter 4, [[3]](#ref-3)), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11).
- M09 speech-task-online-decision-feedback. Inclusion rule: same population; design compared: what is shown after a decision and whether a confirmation or undo step exists. Slot-filled 82; term search 171 unique studies; known-item recall 1.0. Prior designs: outcome shown without confirmation 4 of 4 with text (of 6), unclassified 2 (without text). Read: as M04 except the intracortical later works.
- M12 online-speech-task-chance-and-confound-controls. Inclusion rule: same population; design compared: chance reference on the study's own online accuracies, and a physiological or motor confound control. Slot-filled 6,960; term search 171 unique studies; known-item recall 1.0. Prior designs: chance reference 3 of 4 with text (of 6); confound control 2 of 4 with text, one since retracted; unclassified 2 (without text). Read: as M09, and [[13]](#ref-13).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Rezazadeh Sereshkeh, A., Yousefi, R., Wong, A. T., Chau, T. “Online classification of imagined speech using functional near-infrared spectroscopy signals.” *Journal of Neural Engineering*, 2019, 16(1), 016005. doi:[10.1088/1741-2552/aae4b9](https://doi.org/10.1088/1741-2552/aae4b9). arXiv:[1809.00395](https://arxiv.org/abs/1809.00395). Target. [wiki: arxiv-1809.00395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.00395/article.md)
2. <a id="ref-2"></a>Yoo, S., Fairneny, T., Chen, N., Choo, S., Panych, L. P., Park, H., et al. “Brain–computer interface using fMRI: spatial navigation by thoughts.” *NeuroReport*, 2004, 15(10), 1591–1595. doi:[10.1097/01.wnr.0000133296.39160.fe](https://doi.org/10.1097/01.wnr.0000133296.39160.fe). Prior; real-time fMRI, four classes (covert nursery-rhyme repetition, mental calculation, two motor imagery tasks) steer a cursor; target ref. 22.
3. <a id="ref-3"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Concurrent, same group; Chapter 5 is the target study; Sec. 6.5.2 computes information transfer rates of earlier binary yes/no BCIs. [concurrent] [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
4. <a id="ref-4"></a>Sereshkeh, A. R., Trott, R., Bricout, A., Chau, T. “Online EEG Classification of Covert Speech for Brain–Computer Interfacing.” *International Journal of Neural Systems*, 2017, 27(8), 1750033. doi:[10.1142/S0129065717500332](https://doi.org/10.1142/S0129065717500332). Prior, same group; two online binary EEG BCIs (no vs rest, yes vs no), 12 participants; reproduced as Chapter 4 of the 2018 thesis.
5. <a id="ref-5"></a>Leuthardt, E. C., Gaona, C., Sharma, M., Szrama, N., Roland, J., Freudenberg, Z., et al. “Using the electrocorticographic speech network to control a brain–computer interface in humans.” *Journal of Neural Engineering*, 2011, 8(3), 036004. doi:[10.1088/1741-2560/8/3/036004](https://doi.org/10.1088/1741-2560/8/3/036004). Prior; closed-loop ECoG cursor control, imagined phoneme vs rest in two patients. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans) [wiki: doi-10.1088-1741-2560-8-3-036004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-3-036004/article.md) [wiki: pmc-3701859-ecognetwork](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3701859-ecognetwork/article.md)
6. <a id="ref-6"></a>Gallegos-Ayala, G., Furdea, A., Takano, K., Ruf, C. A., Flor, H., Birbaumer, N. “Brain communication in a completely locked-in patient using bedside near-infrared spectroscopy.” *Neurology*, 2014, 82(21), 1930–1932. doi:[10.1212/WNL.0000000000000449](https://doi.org/10.1212/WNL.0000000000000449). Prior; fNIRS yes/no thinking, one patient, online; target ref. 27.
7. <a id="ref-7"></a>Chaudhary, U., Xia, B., Silvoni, S., Cohen, L. G., Birbaumer, N. “Brain–Computer Interface–Based Communication in the Completely Locked-In State.” *PLoS Biology*, 2017, 15(1), e1002593. doi:[10.1371/journal.pbio.1002593](https://doi.org/10.1371/journal.pbio.1002593). Prior; fNIRS yes/no thinking, four ALS patients, online auditory feedback. Retracted 2019-12 (doi:10.1371/journal.pbio.3000607). [wiki: pmc-5283652-clisfnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5283652-clisfnirs/article.md)
8. <a id="ref-8"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). Prior; intracortical, attempted speech drives a continuous formant synthesizer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md)
9. <a id="ref-9"></a>Wandelt, S. K., Bjånes, D. A., Pejsa, K., Lee, B., Liu, C., Andersen, R. A. “Representation of internal speech by single neurons in human supramarginal gyrus.” *Nature Human Behaviour*, 2024, 8(6), 1136–1149. doi:[10.1038/s41562-024-01867-y](https://doi.org/10.1038/s41562-024-01867-y). Later; intracortical, online internal speech of eight words, two participants. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/representation-of-internal-speech-by-single-neurons-in-human-supramarginal-gyrus) [wiki: doi-10.1038-s41562-024-01867-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41562-024-01867-y/article.md) [wiki: pmc-11199147-internalsmg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11199147-internalsmg/article.md)
10. <a id="ref-10"></a>Kunz, E. M., Krasa, B. A., Kamdar, F., Avansino, D., Hahn, N., Yoon, S., et al. “Inner speech in motor cortex and implications for speech neuroprostheses.” *Cell*, 2025, 188(17), 4658–4673.e17. doi:[10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015). Later; intracortical, real-time inner-speech sentence decoding, three participants. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses) [wiki: doi-10.1016-j.cell.2025.06.015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.cell.2025.06.015/article.md)
11. <a id="ref-11"></a>Ko, E., Kim, S., Jo, H. “Lightweight Diffusion-based Framework for Online Imagined Speech Decoding in Aphasia.” *arXiv preprint*, 2025. arXiv:[2511.07920](https://arxiv.org/abs/2511.07920). Later; online EEG, three imagined words plus rest, one participant with aphasia. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lightweight-diffusion-based-framework-for-online-imagined-speech-decoding-in-aphasia) [wiki: arxiv-2511.07920](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.07920/article.md)
12. <a id="ref-12"></a>Schudlo, L. C., Chau, T. “Development of a Ternary Near-Infrared Spectroscopy Brain-Computer Interface: Online Classification of Verbal Fluency Task, Stroop Task and Rest.” *International Journal of Neural Systems*, 2018, 28(4), 1750052. doi:[10.1142/S0129065717500526](https://doi.org/10.1142/S0129065717500526). Concurrent, same group; online 3-class fNIRS with verbal fluency, Stroop and rest; target ref. 42. [concurrent]
13. <a id="ref-13"></a>Wu, S., Bhadra, K., Giraud, A., Marchesotti, S. “Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain–Computer Interface for Decoding Imagined Syllables.” *Brain Sciences*, 2024, 14(3), 196. doi:[10.3390/brainsci14030196](https://doi.org/10.3390/brainsci14030196). Later; online binary syllable imagery, static vs adaptive LDA sessions in counterbalanced order, identical feedback for both classes, 20 participants. [later] [wiki: doi-10.3390-brainsci14030196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci14030196/article.md)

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
- [`components/M04/speech-task-closed-loop-bci-control.csv`](../../components/M04/speech-task-closed-loop-bci-control.csv): M04 topic "speech-task-closed-loop-bci-control", every candidate paper with its decision (5595 slot-filled, 171 pattern match, usual design in 1, 4 read in full)
- [`components/M09/speech-task-online-decision-feedback.csv`](../../components/M09/speech-task-online-decision-feedback.csv): M09 topic "speech-task-online-decision-feedback", every candidate paper with its decision (82 slot-filled, 171 pattern match, usual design in 4, 5 read in full)
- [`components/M12/online-speech-task-chance-and-confound-controls.csv`](../../components/M12/online-speech-task-chance-and-confound-controls.csv): M12 topic "online-speech-task-chance-and-confound-controls", every candidate paper with its decision (6960 slot-filled, 171 pattern match, usual design in 3, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method](../a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method/) (2019). Needs-oriented prompt text (M11) is behind: designed, phoneme-balanced patient corpora with recognition results predate it. The claimed SSR gain has no test set or numbers (M12).
- [Decoding Imagined Speech using Wavelet Features and Deep Neural Networks](../decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks/) (2019). Channel-as-sample DNN with a vote (M06) is standard: no ablation, shared with the group's [concurrent] ref. [10]. Evaluation (M12) is behind: no chance, spread or separate selection data.
- [Deep Learning the EEG Manifold for Phonological Categorization from Active Thoughts](../deep-learning-the-eeg-manifold-for-phonological-categorization-from-active-thoughts/) (2019). Decoder (M06) standard: covariance input and CNN-LSTM-autoencoder hierarchy are the group's AAAI-19 design. Evaluation (M12) behind: no chance reference for the LOSO results.
- [Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices](../generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co/) (2019). Unit selection (M06) and own-voice concatenation (M08) are standard: an EMG design new to ECoG, never compared on its folds; 4-choice test (M12) on 30 best words; naturalness unmeasured.
- [Hierarchical Deep Feature Learning for Decoding Imagined Speech from EEG](../hierarchical-deep-feature-learning-for-decoding-imagined-speech-from-eeg/) (2019). M06 standard: deep CNN+LSTM hierarchy absent from 14 priors but unablated, on the baseline's covariance input. M12 behind: one validation split vs copied 10-fold baselines, no spread or chance.
- [Neural ensemble dynamics in dorsal motor cortex during speech in people with paralysis](../neural-ensemble-dynamics-in-dorsal-motor-cortex-during-speech-in-people-with-paralysis/) (2019). Dorsal hand-knob arrays (M05) are ahead: no prior speech decoder read them, two participants; the SVM (M06) and trial-level split (M12) are standard; overt-speech confounds untested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

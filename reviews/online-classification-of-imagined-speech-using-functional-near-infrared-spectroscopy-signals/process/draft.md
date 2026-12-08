# Online classification of imagined speech using functional near-infrared spectroscopy signals

Alborz Rezazadeh Sereshkeh, Rozhin Yousefi, Andrew T. Wong, Tom Chau. *Journal of Neural Engineering*, 16(1):016005, 2019. [doi:10.1088/1741-2552/aae4b9](https://doi.org/10.1088/1741-2552/aae4b9) · [arXiv:1809.00395](https://arxiv.org/abs/1809.00395)

## Verdict

The paper [[1]](#ref-1) changes the use-time task (M04): one online decoder separates covert "yes", covert "no" and rest, where all four earlier online imagined-speech BCIs were binary (Appendix), the group's own EEG study among them [[2]](#ref-2). That is ahead at its time, but it adds classes, not speed: 64.1% over the last three blocks is 0.28 bits per trial, 1.1 bits/min over the 15 s task and 0.52 bits/min over the 33 s cycle, against 0.94 to 1.08 bits/min the group's [concurrent] thesis computes for three binary yes/no BCIs [[3]](#ref-3) (inference). Feedback (M09) and evaluation (M12) are standard. The strongest confound is physiological: only 3 cm channels and the co-recorded EEG left unanalysed (§2.2), whereas the EEG prior re-scored its online accuracies without motor channels and EMG [[2]](#ref-2). The 81.5% figure for nine participants and the "***" marks at 62.5% of 24 trials claim more than an exact chance test supports.

## Against the field, component by component

### M04 Use-time task: three-class online imagined speech

**Usual approach:** Of five closed-loop speech-task BCIs before 2018-03 (term search, every candidate decided; Appendix), the four using imagined or covert speech were binary: imagined phoneme vs rest by ECoG [[4]](#ref-4), "yes" vs "no" thinking by fNIRS in locked-in patients [[5]](#ref-5), [[6]](#ref-6), and separate "no" vs rest and "yes" vs "no" EEG BCIs from the same group [[2]](#ref-2); the fifth used attempted speech [[7]](#ref-7).

**State of the art:** Ko et al. (2025) [later] decode three imagined words plus rest online from EEG in one participant with aphasia: 65% top-1 at 25% chance over 20 trials [[8]](#ref-8).

The novelty claim (Abstract, §1) holds inside imagined speech: the group's online ternary fNIRS BCI [[9]](#ref-9) [concurrent] used verbal fluency, Stroop and rest (§4.1). The authors concede yes/no separation may reflect affirmative versus negative intent rather than articulation (§4.4); yes and no trials are also cued by uppercase versus lowercase words (§2.3), and unlike the EEG prior, which classified the question period at chance [[2]](#ref-2), there is no cue-period control. Verdict: ahead (0 of 4 earlier online imagined-speech BCIs decode three classes, Appendix; the deciding priors were read; 12 participants, two sessions).

### M09 Feedback: decision shown after each trial

**Usual approach:** All four prior online speech-task BCIs with text show the decoded outcome with no confirmation or undo step (Appendix): a class label [[2]](#ref-2), a spoken "recognized as" message gated on above-chance accuracy [[6]](#ref-6), cursor movement [[4]](#ref-4) or synthesized sound [[7]](#ref-7). The paper shows the label after each trial (§2.3).

**State of the art:** Ko et al. (2025) [later] scale visual and auditory feedback by decoder confidence in a 3 s phase [[8]](#ref-8).

The proposed asynchronous switch (§4.3) was not run, so its false-activation rate is unknown (inference). Correction (M10) does not apply to cued known-answer trials (§2.3). Verdict: standard.

### M12 Evaluation: chance limits, exclusions and confound control

**Usual approach:** Of four prior online speech-task BCIs with text, 3 state a chance reference for their own accuracies [[4]](#ref-4), [[6]](#ref-6), [[2]](#ref-2) and 2 run a confound control (EOG and EEG as controls [[6]](#ref-6); motor channels removed and EMG cleaned [[2]](#ref-2)) (Appendix).

**State of the art:** Wu et al. (2024) [later] ran 20 participants through static and adaptive classifier sessions in randomized order against a stated 50% chance: 55.7% vs 52.3% [[10]](#ref-10).

With 24 trials at one-third chance, an exact binomial test gives p = 0.003 for 62.5% and p = 0.068 for 50.0%, which Table 1 marks "***" and "*"; the last-three-block claims survive, the nine "***" participants reaching at least 52.8% of 72 trials, p = 0.0005 (inference). The 81.5% drops P5, P7 and P11 for cap removal (§3.1), not performance, though P7 scored 75.0% in that block (Table 1); the 12-participant 71.5% is printed beside it. The low-pass passband edge is 0.1 Hz while the text says it removes Mayer waves at 0.1 Hz (§2.4.1), and the 15 s HbO mean passes task-locked breathing or CO2 changes, the topic of the target's ref. 26 (inference). The authors propose ultrasound against subvocalization (§4.4). Verdict: standard; behind needs three comparable priors with a confound control and 2 of 4 have one (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued covert yes/no and rest | Cued imagined speech | – | standard |
| M02 Training-only supervision | Class labels | Class labels | – | standard |
| M03 Training and adaptation | RLDA retrained after each block | Retrained between blocks | Static vs adaptive, randomized (2024) [[10]](#ref-10) | standard |
| M04 Use-time action | Online yes, no, rest | Two-class online (confirmed 4) | Three words plus rest, 1 participant, 65% (2025) [[8]](#ref-8) | ahead |
| M05 Sensors | 44-ch fNIRS, 3 cm pairs only | fNIRS or EEG | – | standard |
| M06 Processing and decoding | Trial-mean HbO, RLDA | Linear classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | One of three labels | Class label | – | standard |
| M09 Confirmation | Label after each trial | Outcome shown, no confirmation (confirmed 4) | Confidence-scaled feedback (2025) [[8]](#ref-8) | standard |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cue-defined labels | Cue-defined labels | – | standard |
| M12 Evaluation | Chance limits, no confound control | Chance reference (confirmed 3) | Stated 50% chance, randomized sessions (2024) [[10]](#ref-10) | standard |
| M13 Device and cost | At least 33 s per trial, no ITR | Lab system | – | not reported |

## Where the claims outrun the evidence

- "First" (Abstract, §1) holds only within imagined speech [[9]](#ref-9), and the third class does not raise the information rate (Verdict, inference).
- Accuracy rises from 58.0% to 71.5% across online blocks and drops from 61.8% to 53.8% at the start of session 2 (Table 1); the authors credit more data and user adaptation together (§3.1) without separating them, which randomized fixed versus adaptive sessions do [[10]](#ref-10).
- Chaudhary et al., one of the two online yes/no priors the paper measures itself against (§4.1), was retracted in 2019 [[6]](#ref-6).

## What the field needs next

- M12: short-separation channels, respiration or end-tidal CO2 and EMG from the co-recorded EEG, with accuracies re-scored after regression.
- M04: identical cues for yes and no, and word pairs that differ in articulation but not polarity, as the authors propose (§4.4).
- M03: fixed versus retrained classifier blocks in randomized order [[10]](#ref-10).
- M09: the asynchronous switch run through uncued idle periods.

## Questions for the authors

- How long were feedback and the inter-trial interval, and are errors mostly between yes and no or between a task and rest?
- How were the chance limits of Table 1 computed, and who took part in the pilot sessions that chose feature and classifier (§2.4.3)?

## Appendix: literature search

Setting, the same for all three topics: closed-loop BCIs (online, real-time or closed-loop, with feedback to the user) whose control task is a speech task, any signal; imagined or covert speech is the task compared. Target first public 2018-09 (arXiv); prior = first public before 2018-03; [concurrent] 2018-03 to 2019-03; [later] after 2019-03. Candidates: the study-record term search of the published speech-task-closed-loop-bci-control table (228 folders, 171 unique studies, all years) and a term search of each paper's text (361 folders, all years; imagined, covert or inner speech terms at least 3 times and online, real-time, closed-loop or feedback terms at least twice, reference lists removed), plus the target's citations. All 103 candidate folders first public up to 2019 were decided: 8 included (3 studies), 94 excluded (offline decoders 34, reviews 17, later work 17, non-decoders 10, closed loops without a speech control task 9, perception 3, no neural decoder 3, one same-group thesis), target 1; one undated record is from 2025. Cited by the target: Sereshkeh 2017 IJNS (included; text in thesis Chapter 4), Gallegos-Ayala 2014 (included, without text), Hwang 2016 (offline, excluded), Schudlo 2018 (verbal fluency, excluded, [concurrent]), Sereshkeh 2017 TASLP (offline, excluded). Prior population: 5 studies, 4 with imagined or covert speech, 1 without text, 0 unclassified. [Concurrent] online imagined-speech decoders: 0 besides the target's own thesis chapter. Known-item recall of the study-record term search 0.75 over 4 known priors for M04 and 0.67 over 3 for M09 and M12 (Chaudhary 2017 missed both times, added from the target's ref. 29); the text term search found 2 of the 3 online imagined-speech priors with text.

- M04 speech-task-closed-loop-bci-control. Inclusion rule: closed-loop speech-task BCI as above; design compared: number of imagined-speech classes decided online. Slot-filled 5,595; term search 171 unique studies. Prior designs, imagined or covert subset: two classes 4 of 4 (one from the target's description), three or more 0 of 4; continuous attempted-speech control 1 outside the subset. Read: [[4]](#ref-4), [[6]](#ref-6), [[2]](#ref-2) (thesis Chapter 4, [[3]](#ref-3)), [[7]](#ref-7), [[8]](#ref-8).
- M09 imagined-speech-online-decision-feedback. Inclusion rule: same population; design compared: what is shown after a decision and whether a confirmation or undo step exists. Slot-filled 82; term search 171 unique studies; known-item recall 0.67. Prior designs: outcome shown without confirmation 4 of 4 with text, unclassified 1 (without text). Read: as M04.
- M12 online-imagined-speech-chance-and-confound-controls. Inclusion rule: same population; design compared: chance reference on the study's own online accuracies, and a physiological or motor confound control. Slot-filled 6,960; term search 171 unique studies; known-item recall 0.67. Prior designs: chance reference 3 of 4 with text; confound control 2 of 4 with text; unclassified 1 (without text). Read: as M04, and [[10]](#ref-10).

## References

Numbered by first citation. BibTeX in the same order and keys: [online-classification-of-imagined-speech-using-functional-near-infrared-spectroscopy-signals.bib](online-classification-of-imagined-speech-using-functional-near-infrared-spectroscopy-signals.bib).

1. <a id="ref-1"></a>Rezazadeh Sereshkeh, A., Yousefi, R., Wong, A. T., Chau, T. “Online classification of imagined speech using functional near-infrared spectroscopy signals.” *Journal of Neural Engineering*, 2019, 16(1), 016005. doi:[10.1088/1741-2552/aae4b9](https://doi.org/10.1088/1741-2552/aae4b9). arXiv:[1809.00395](https://arxiv.org/abs/1809.00395). Target. [wiki: arxiv-1809.00395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.00395/article.md)
2. <a id="ref-2"></a>Sereshkeh, A. R., Trott, R., Bricout, A., Chau, T. “Online EEG Classification of Covert Speech for Brain–Computer Interfacing.” *International Journal of Neural Systems*, 2017, 27(8), 1750033. doi:[10.1142/S0129065717500332](https://doi.org/10.1142/S0129065717500332). Prior, same group; two online binary EEG BCIs (no vs rest, yes vs no), 12 participants; reproduced as Chapter 4 of the 2018 thesis.
3. <a id="ref-3"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Concurrent, same group; Chapter 5 is the target study; Sec. 6.5.2 computes information transfer rates of earlier binary yes/no BCIs. [concurrent] [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
4. <a id="ref-4"></a>Leuthardt, E. C., Gaona, C., Sharma, M., Szrama, N., Roland, J., Freudenberg, Z., et al. “Using the electrocorticographic speech network to control a brain–computer interface in humans.” *Journal of Neural Engineering*, 2011, 8(3), 036004. doi:[10.1088/1741-2560/8/3/036004](https://doi.org/10.1088/1741-2560/8/3/036004). Prior; closed-loop ECoG cursor control, imagined phoneme vs rest in two patients. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans) [wiki: doi-10.1088-1741-2560-8-3-036004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-3-036004/article.md) [wiki: pmc-3701859-ecognetwork](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3701859-ecognetwork/article.md)
5. <a id="ref-5"></a>Gallegos-Ayala, G., Furdea, A., Takano, K., Ruf, C. A., Flor, H., Birbaumer, N. “Brain communication in a completely locked-in patient using bedside near-infrared spectroscopy.” *Neurology*, 2014, 82(21), 1930–1932. doi:[10.1212/WNL.0000000000000449](https://doi.org/10.1212/WNL.0000000000000449). Prior; fNIRS yes/no thinking, one patient, online; target ref. 27.
6. <a id="ref-6"></a>Chaudhary, U., Xia, B., Silvoni, S., Cohen, L. G., Birbaumer, N. “Brain–Computer Interface–Based Communication in the Completely Locked-In State.” *PLoS Biology*, 2017, 15(1), e1002593. doi:[10.1371/journal.pbio.1002593](https://doi.org/10.1371/journal.pbio.1002593). Prior; fNIRS yes/no thinking, four ALS patients, online auditory feedback. Retracted 2019-12 (doi:10.1371/journal.pbio.3000607). [wiki: pmc-5283652-clisfnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5283652-clisfnirs/article.md)
7. <a id="ref-7"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). Prior; intracortical, attempted speech drives a continuous formant synthesizer. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md)
8. <a id="ref-8"></a>Ko, E., Kim, S., Jo, H. “Lightweight Diffusion-based Framework for Online Imagined Speech Decoding in Aphasia.” *arXiv preprint*, 2025. arXiv:[2511.07920](https://arxiv.org/abs/2511.07920). Later; online EEG, three imagined words plus rest, one participant with aphasia. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lightweight-diffusion-based-framework-for-online-imagined-speech-decoding-in-aphasia) [wiki: arxiv-2511.07920](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.07920/article.md)
9. <a id="ref-9"></a>Schudlo, L. C., Chau, T. “Development of a Ternary Near-Infrared Spectroscopy Brain-Computer Interface: Online Classification of Verbal Fluency Task, Stroop Task and Rest.” *International Journal of Neural Systems*, 2018, 28(4), 1750052. doi:[10.1142/S0129065717500526](https://doi.org/10.1142/S0129065717500526). Concurrent, same group; online 3-class fNIRS with verbal fluency, Stroop and rest; target ref. 42. [concurrent]
10. <a id="ref-10"></a>Wu, S., Bhadra, K., Giraud, A., Marchesotti, S. “Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain–Computer Interface for Decoding Imagined Syllables.” *Brain Sciences*, 2024, 14(3), 196. doi:[10.3390/brainsci14030196](https://doi.org/10.3390/brainsci14030196). Later; online binary syllable imagery, static vs adaptive LDA sessions in randomized order, 20 participants. [later] [wiki: doi-10.3390-brainsci14030196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci14030196/article.md)

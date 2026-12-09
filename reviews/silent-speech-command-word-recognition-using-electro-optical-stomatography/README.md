# Silent-Speech Command Word Recognition using Electro-Optical Stomatography

Simon Stone, Peter Birkholz. Interspeech 2016 (Show & Tell), 2350-2351, 2016. [isca-archive.org/interspeech_2016/stone16_interspeech](https://www.isca-archive.org/interspeech_2016/stone16_interspeech.html)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Prompted repetitions | Read prompts per speaker |  | ● Standard (Repetition count set by the user (Sec. 3.2).) |
| M02 Teacher signal | Word labels from prompts | Prompt labels |  | ● Standard (No auxiliary training target.) |
| M03 Train / calibrate | Speaker-dependent word models | Speaker-dependent training |  | ● Standard (Normalization formula and fit data not stated (Sec. 3.1).) |
| M04 Use-time act | Not stated; audio kept for reference | Speaking mode stated |  | ✕ Not reported (Silent versus audible articulation is never stated (Sec. 3; Fig. 2).) |
| M05 Sensing | EOS palate: 124 contact, 5 distance, 1 lip sensor; result from distance sensors | EMA or PMA point tracking, of 12 read prior | 11 of 12 | ● Standard (Departs from point tracking (11 of 12 read prior); shown for one speaker and one split, with no repetition across speakers, splits or sessions.) |
| M06 Decoding | Viterbi word models, Mahalanobis, nearest neighbour | HMM or template classifiers |  | ● Standard (The authors call the algorithms very basic (Sec. 4).) |
| M07 Runtime aids | Closed 30-word set, no language model | Closed vocabulary |  | ● Standard (No lexicon prior beyond the word list.) |
| M08 Output | Isolated word label | Word label |  | ● Standard (Word chains left to future work (Sec. 4).) |
| M09 Confirmation | None | None |  | – Not applicable (Demonstration recognizer.) |
| M10 Correction | None | None |  | – Not applicable (Demonstration recognizer.) |
| M11 Eval reference | 30 common German words | Closed word list |  | ● Standard (Same 30 words in training and test (Fig. 3).) |
| M12 Evaluation | One speaker, one 5/5 split, no spread or chance | Rotated folds within speakers, of 6 prior | 5 of 6 | ▼ Behind (3 earlier recognizers tested 10, 3 and 7 speakers with rotated folds (Appendix).) |
| M13 Hardware & limits | Fitted pseudopalate, laboratory | Laboratory sensors |  | ● Standard (Contact-sensor noise conceded by the authors (Sec. 4).) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the sensor (M05), recognising isolated words from an electro-optical stomatography (EOS) pseudopalate with 124 contact, 5 optical distance and one lip sensor (§2); this departs from EMA or PMA point tracking (11 of 12 read priors, Appendix) but is standard, because one speaker and one split give no repetition, and the group's 2012 vowel recognizer used the same palate [[2]](#ref-2). The single reported result, 52% on 30 German words, uses the distance sensors alone (Figure 3), so the combination that defines EOS is untested on words and "EOS is well-suited" (§4) rests on its optical half. The evaluation (M12) is behind the best comparable work: one speaker, one split of 5 against 5 repetitions per word, no spread, chance level or session information, where earlier recognizers tested 10, 3, 7 and 3 speakers, most with rotated folds [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6) (Appendix). The speaking mode (M04) is not reported, although an audio track is recorded for reference (Figure 2). "Competitive performance accuracies" (§4) is not supported: a one-speaker PMA recognizer reached 98% on 57 isolated words with 15 training repetitions per word and auditory feedback [[7]](#ref-7).

## Against the field, component by component

### M05 Sensors: contact and optical distance on one pseudopalate

**Usual approach:** before 2016-03, 11 of 12 read prior recognizers in the setting tracked articulator points with EMA coils or PMA magnets (15 of 18 with reference-list studies, Appendix), e.g. [[3]](#ref-3), [[4]](#ref-4). Palatal contact entered 4 of 18, by 1999 (Soquet et al., in [[8]](#ref-8)) and with EMA in [[9]](#ref-9); palatal optical distance 1 of 18, the group's vowel recognizer [[2]](#ref-2). The paper moves word recognition onto palatal optical distance.

**State of the art:** in 2010 one speaker reached 98% on 57 isolated words with PMA, whole-word HMMs and a four-cycle jack-knife [[7]](#ref-7); in 2020 the group's EOS system reached 97% within one speaker and 56.17% across speakers on 30 German command words [[10]](#ref-10) [later], as summarised in [[11]](#ref-11) [later]; [[11]](#ref-11) gives no sensor subset or classifier for them.

In 2012 the same palate gave 64.9% vowel recognition from contact sensors alone, 64.9% from optical sensors alone and 69.1% from both (6 vowels, one speaker, four-fold cross-validation; Table 1 of [[2]](#ref-2)), with EPG reduced to four indices after Nguyen, the method the target cites (§3.1). The authors name contact-sensor noise and the lip measure as open problems (§4). Word recognition from palatal optical distance is shown once, for one speaker, without repetition across speakers, splits or sessions (Figure 3). Verdict: standard.

### M12 Evaluation: one speaker, one split

**Usual approach:** of 6 prior word or phrase recognizers in the setting, 5 rotated test folds within speakers and 4 tested 10, 3, 7 and 3 speakers [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6); 0 of 6 tested after re-attaching the sensors (confirmed, Appendix). The paper uses one speaker and one fixed split (Figure 3).

**State of the art:** in the setting, the group's 2020 EOS system reached 56.17% across speakers on 30 words [[10]](#ref-10) [later], as summarised in [[11]](#ref-11) [later]; outside it, radar antennas on cheeks and chin gave 88.87% on 50 words for 2 speakers, speaker-dependent, leave-one-session-out over 3 sessions, in 2022 [[11]](#ref-11) [later].

"Performance Accuracy" is undefined, chance (3.3% for 30 classes, inference) is not given, no spread is reported, and the participant is only "the same speaker" (Figure 3). Whether the corpora were recorded in one sitting or after re-inserting the palate is not stated; for an intra-oral device this decides whether the 52% includes placement variability, which the PMA retainer study kept out by not merging sessions [[12]](#ref-12). Verdict: behind, against the best comparable work: 3 earlier recognizers in the setting tested more than one speaker with rotated folds, the best 93.71% speaker-dependent on 25 words, 10 speakers, one session each [[3]](#ref-3) (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Prompted repetitions | Read prompts per speaker | – | standard |
| M02 Training-only supervision | Word labels from prompts | Prompt labels | – | standard |
| M03 Training and adaptation | Speaker-dependent word models | Speaker-dependent training | – | standard |
| M04 Use-time action | Not stated; audio kept for reference | Speaking mode stated | – | not reported |
| M05 Sensors | EOS palate: 124 contact, 5 distance, 1 lip sensor; result from distance sensors | EMA or PMA point tracking, of 12 read prior (confirmed 11) | 97%, 30 words, one speaker, EOS, 2020 [[10]](#ref-10) via [[11]](#ref-11) [later] | standard |
| M06 Processing and decoding | Viterbi word models, Mahalanobis, nearest neighbour | HMM or template classifiers | – | standard |
| M07 Lexicon and LM | Closed 30-word set, no language model | Closed vocabulary | – | standard |
| M08 Output | Isolated word label | Word label | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | 30 common German words | Closed word list | – | standard |
| M12 Evaluation | One speaker, one 5/5 split, no spread or chance | Rotated folds within speakers, of 6 prior (confirmed 5) | 56.17% across speakers, 30 words, EOS, 2020 [[10]](#ref-10) via [[11]](#ref-11) [later] | behind |
| M13 Device and cost | Fitted pseudopalate, laboratory | Laboratory sensors | – | standard |

## Where the claims outrun the evidence

- "Silent-speech" is defined by input, recognition "without any acoustic data" (Abstract), and audio is "reference only" (Figure 2); whether the words were voiced is never stated (§3, Figure 3).
- "EOS is well-suited to perform silent-speech recognition" (§4) rests on the distance sensors (Figure 3); contact and lip sensors are not evaluated on words.
- "Competitive performance accuracies" (§4): no comparator is given; §1 cites EMG error rates up to 60%, another sensor, task and metric; 98% for one speaker on 57 words was prior [[7]](#ref-7).
- "Language-independent" (Abstract) is untested; one German vocabulary is shown (§3.3).
- The 52% comes from 150 trials of one split, a binomial standard error of about 4 points, with no repetition over splits (inference; Figure 3).

## What the field needs next

- M05: word recognition on one corpus with contact only, distance only, lip only and all EOS channels, to test whether the gain seen for vowels [[2]](#ref-2) holds for words.
- M12: several speakers, rotated folds and a test after re-inserting the palate on another day, with chance and spread.
- M04: the same vocabulary articulated silently and audibly, scored separately.

## Questions for the authors

- Were the training and test words articulated silently, mouthed, or aloud?
- Were the two corpora recorded in one sitting, or was the palate removed and re-inserted between them?
- How is "Performance Accuracy" computed, and what do contact and lip features score?

## Appendix: literature search

**Setting.** Recognizers that output phones, vowels, words or phrases as text from sensors that track or touch the articulators: EMA coils, PMA magnets with magnetometers, palatal contact (EPG), palatal optical distance, or both (EOS); acoustic input at test, acoustic-to-articulatory inversion, synthesis, displays, corpora, tools and reviews excluded; versions merged by title. Target first public 2016-09 (Interspeech, 8-12 September 2016): prior before 2016-03, [concurrent] 2016-03 to 2017-03, [later] after. Same-group work: the 2011 prototype (target reference 3), the 2013 optopalatography animation paper and the 2015 calibration paper (reference 5) build, drive and calibrate the palate without a recognizer and are excluded; [[2]](#ref-2) (reference 4) recognises vowels and is included as prior; [[10]](#ref-10) is [later].

**M05 / articulography-recognizer-sensing** (published table, reused; setting widened to palatal sensors). Inclusion rule: recognizers of phones, vowels, words or phrases from EMA, PMA, EPG, palatal optical distance or EOS sensors, classified by sensing principle and combination. Counts: 7,329 slot-filled; keyword matches 92 unique studies (88 in the published table), each with an include or exclude decision. Prior in the setting: 18 unique studies, 12 with a readable paper and 6 known from reference lists (Zlokarnik 1995; Soquet et al. 1999, reported in [[8]](#ref-8); Frankel and King 2001; Fagan et al. 2008; Gilbert et al. 2010; Hofe et al. 2013, journal). EMA only 7, EMA with EPG 2, PMA 6, EPG with lip and jaw tracking 1, EPG with palatal optical distance 1, unclassified 1: point tracking 15 of 18 (11 of the 12 with a readable paper), palatal contact 4 of 18, palatal optical distance 1 of 18. [concurrent] 0. [later] in the setting include EMA (Kim et al. 2017), PMA (Gonzalez et al. 2017), EPG (SilentSpeller, 2022), palatal optical distance with radar (Menezes et al. 2025) and EOS [[10]](#ref-10). Known-item recall 1.0 (7 seeds; 0.8 in the published table). Read in full: [[2]](#ref-2), [[8]](#ref-8), [[9]](#ref-9), [[3]](#ref-3), [[4]](#ref-4), [[12]](#ref-12), [[7]](#ref-7), [[11]](#ref-11).

**M12 / articulator-sensor-recognizer-test-protocol** (new topic). Inclusion rule: the word, phrase or command recognizers of the same setting, classified by speakers tested, rotated folds or one fixed split, test after sensor re-attachment, and chance level stated. Counts: 6,960 slot-filled; keyword matches 92 unique studies. Prior with a readable paper: 6 unique studies; rotated folds 5, unresolved 1 ([[6]](#ref-6), live test); two or more speakers 4, one speaker 2 ([[7]](#ref-7), [[12]](#ref-12)); both rotated folds and two or more speakers 3; speaker-independent test 1; test after re-attachment 0 of 6. Fagan et al. 2008, Gilbert et al. 2010 and Hofe et al. 2013 (journal) are unclassified. [concurrent] 0. Known-item recall 0.8 (5 seeds). Read in full: [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[12]](#ref-12), [[11]](#ref-11).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Stone, S., Birkholz, P. “Silent-Speech Command Word Recognition using Electro-Optical Stomatography.” *Proc. Interspeech 2016 (Show & Tell)*, 2016, 2350-2351. <https://www.isca-archive.org/interspeech_2016/stone16_interspeech.html> Target. [wiki: isca-stone16-eos](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stone16-eos/article.md) [wiki: isca-stone16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stone16_interspeech/article.md)
2. <a id="ref-2"></a>Birkholz, P., Dächert, P., Neuschaefer-Rube, C. “Advances in combined electro-optical palatography.” *Proc. Interspeech 2012*, 2012, 703-706. doi:[10.21437/Interspeech.2012-220](https://doi.org/10.21437/Interspeech.2012-220). [wiki: isca-birkholz12_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-birkholz12_interspeech/article.md)
3. <a id="ref-3"></a>Wang, J., Samal, A., Green, J. R., Rudzicz, F. “Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces.” *Proc. Interspeech 2012*, 2012, 1327-1330. doi:[10.21437/Interspeech.2012-318](https://doi.org/10.21437/Interspeech.2012-318). [wiki: isca-wang12e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e_interspeech/article.md) [wiki: isca-wang12e-wholeword](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang12e-wholeword/article.md)
4. <a id="ref-4"></a>Hofe, R., Bai, J., Cheah, L. A., Ell, S. R., Gilbert, J. M., Moore, R. K., et al. “Performance of the MVOCA Silent Speech Interface Across Multiple Speakers.” *Proc. Interspeech 2013*, 2013, 1140-1143. doi:[10.21437/Interspeech.2013-311](https://doi.org/10.21437/Interspeech.2013-311). [wiki: isca-hofe13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe13_interspeech/article.md)
5. <a id="ref-5"></a>Wang, J., Samal, A., Green, J. R. “Across-speaker Articulatory Normalization for Speaker-independent Silent Speech Recognition.” *Proc. Interspeech 2014*, 2014, 1179-1183. doi:[10.21437/Interspeech.2014-299](https://doi.org/10.21437/Interspeech.2014-299). [wiki: isca-wang14g_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang14g_interspeech/article.md) [wiki: isca-wang14g-crossspeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang14g-crossspeaker/article.md)
6. <a id="ref-6"></a>Wang, J., Samal, A., Green, J. R. “Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph.” *Proc. 5th Workshop on Speech and Language Processing for Assistive Technologies (SLPAT)*, 2014, 38-45. doi:[10.3115/v1/W14-1906](https://doi.org/10.3115/v1/W14-1906). [wiki: doi-10.3115-v1-w14-1906](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3115-v1-w14-1906/article.md)
7. <a id="ref-7"></a>Hofe, R., Ell, S. R., Fagan, M. J., Gilbert, J. M., Green, P. D., Moore, R. K., et al. “Evaluation of a Silent Speech Interface Based on Magnetic Sensing.” *Proc. Interspeech 2010*, 2010, 246-249. doi:[10.21437/Interspeech.2010-102](https://doi.org/10.21437/Interspeech.2010-102). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing) [wiki: isca-hofe10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10_interspeech/article.md) [wiki: isca-hofe10-magsense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10-magsense/article.md) [wiki: isca-hofe10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hofe10/article.md)
8. <a id="ref-8"></a>Wrench, A. A., Richmond, K. “Continuous Speech Recognition Using Articulatory Data.” *Proc. ICSLP 2000*, 2000, 4, 145-148. doi:[10.21437/ICSLP.2000-772](https://doi.org/10.21437/ICSLP.2000-772). [wiki: isca-wrench00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wrench00_icslp/article.md)
9. <a id="ref-9"></a>Uraga, E., Hain, T. “Automatic Speech Recognition Experiments with Articulatory Data.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-120](https://doi.org/10.21437/Interspeech.2006-120). [wiki: isca-uraga06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uraga06_interspeech/article.md)
10. <a id="ref-10"></a>Stone, S., Birkholz, P. “Cross-Speaker Silent-Speech Command Word Recognition Using Electro-Optical Stomatography.” *Proc. ICASSP 2020*, 2020, 7849-7853. doi:[10.1109/ICASSP40776.2020.9053447](https://doi.org/10.1109/ICASSP40776.2020.9053447). [later]
11. <a id="ref-11"></a>Wagner, C., Schaffer, P., Amini Digehsara, P., Bärhold, M., Plettemeier, D., Birkholz, P. “Silent speech command word recognition using stepped frequency continuous wave radar.” *Scientific Reports*, 2022, 12, 4192. doi:[10.1038/s41598-022-07842-9](https://doi.org/10.1038/s41598-022-07842-9). [later] [wiki: pmc-8913675-sfcw-radar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8913675-sfcw-radar/article.md) [wiki: doi-10.1038-s41598-022-07842-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-07842-9/article.md)
12. <a id="ref-12"></a>Cheah, L. A., Bai, J., Gonzalez, J. A., Gilbert, J. M., Ell, S. R., Green, P. D., et al. “Preliminary Evaluation of a Silent Speech Interface based on Intra-Oral Magnetic Sensing.” *Proc. 9th International Joint Conference on Biomedical Engineering Systems and Technologies (BIOSIGNALS 2016)*, 2016, 108-116. doi:[10.5220/0005824501080116](https://doi.org/10.5220/0005824501080116). [wiki: doi-10.5220-0005824501080116](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5220-0005824501080116/article.md) [wiki: doi-10.1007-978-3-319-54717-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-319-54717-6/article.md)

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
- [`components/M05/articulography-recognizer-sensing.csv`](../../components/M05/articulography-recognizer-sensing.csv): M05 topic "articulography-recognizer-sensing", every candidate paper with its decision (7329 slot-filled, 88 pattern match, usual design in 3, 6 read in full)
- [`components/M12/articulator-sensor-recognizer-test-protocol.csv`](../../components/M12/articulator-sensor-recognizer-test-protocol.csv): M12 topic "articulator-sensor-recognizer-test-protocol", every candidate paper with its decision (6960 slot-filled, 92 pattern match, usual design in 5, 8 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech](../a-communication-paradigm-using-subvocalized-speech-translating-brain-signals-into-speech/) (2016). Subvocal action (M04) and SVM decoder (M06) are standard; evaluation (M12) is behind: no chance level or per-subject result, and 80–92% is one-vs-rest accuracy (implied 5-class 0.44).
- [Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents](../decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents/) (2016). M06 standard: fMRI-prior EEG source currents, new against 11 prior speech decoders, beat raw sensors in 10 people, with no filtered baseline; own fMRI alone adds nothing over others' (M03).
- [Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS](../fully-implanted-brain-computer-interface-in-a-locked-in-patient-with-als/) (2016). Skin-closed ECoG implant used at home without investigators (M13): standard, one user, skin-closed telemetry predates it; main-text 89% spelling accuracy pools inactive steps, no chance level.
- [Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity](../neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human/) (2016). ASR decoding (M06) and phoneme LM (M07) on heard-speech ECoG: standard, with ECoG precedents of 2015. Electrodes chosen on the test set (M12); LM effect not isolated from smoothing.
- [Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces](../real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces/) (2016). Closed-loop EMA synthesis (M06) and linear speaker calibration (M03) extend the authors' uncited one-speaker 2015 pilot to four speakers; closed-loop output is scored only by forced choice (M12).
- [Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram](../vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram/) (2016). ELM decoder (M06) is standard: new to imagined-speech EEG but beats an at-chance SVM and LDA (by ~2 points); evaluation (M12) is behind: no test against chance, which 3 of 4 priors ran.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

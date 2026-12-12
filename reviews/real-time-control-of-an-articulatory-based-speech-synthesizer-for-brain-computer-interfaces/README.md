# Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces

Florent Bocquelet, Thomas Hueber, Laurent Girin, Christophe Savariaux, Blaise Yvert. PLOS Computational Biology 12(11): e1005119, 2016. [doi:10.1371/journal.pcbi.1005119](https://doi.org/10.1371/journal.pcbi.1005119)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Overt read speech, one speaker | Speaker-specific recordings |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Paired-audio regression | Paired-audio regression |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Linear map, 40 shadowed sentences | No calibration step | 13 of 16 | ● Standard (Calibration set as in the 2015 pilot [@bocquelet2015pilot], applied across speakers; no unadapted control.) |
| M04 Use-time act | Silent articulation, live feedback | Overt articulation |  | ● Standard (Taken from the 2015 pilot.) |
| M05 Sensing | EMA, 9 coils; 6 in real time | EMA coils |  | ● Standard (Unchanged.) |
| M06 Decoding | Causal DNN to mel-cepstra, MLSA | Parametric vocoder features | 14 of 16 | ● Standard (Closed loop already in [@bocquelet2015pilot] and [@berry2014virtual].) |
| M07 Runtime aids | None | None |  | ● Standard (Unchanged.) |
| M08 Output | Fixed-pitch voiced excitation | Vocoder output |  | ● Standard (Unvoiced and nasal phones excluded.) |
| M09 Confirmation | Live playback | Playback |  | ● Standard (Unchanged.) |
| M10 Correction | None | None |  | – Not applicable (No text output.) |
| M11 Eval reference | Intended item | Intended item |  | ● Standard (Unchanged.) |
| M12 Evaluation | Forced choice, 12 listeners | Listener test | 10 of 16 | ● Standard (No open transcription of closed-loop output.) |
| M13 Hardware & limits | Lab EMA, audio under 30 ms | Lab articulography |  | ● Standard (Total latency not reported.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes a causal EMA-to-mel-cepstra DNN run in a closed loop under silent articulation (M06) and a linear calibration that lets new speakers drive a one-speaker synthesizer (M03); both are standard. The same group ran this DNN-MLSA loop for one speaker across sessions in 2015 [[2]](#ref-2), uncited, and eight speakers had driven an EMA-controlled synthesizer in real time [[3]](#ref-3) (Appendix). The addition is scope: four speakers, three new, scored by 12 listeners at 86% for 7 vowels and 49% for 7 voiced consonants in closed loop, against 99% and 61% offline from a 27-parameter synthesizer and larger response sets (§Results). The claim of intelligible real-time speech outruns this: closed-loop scoring was forced choice only, and unvoiced and nasal consonants were left out (§Methods). As the authors concede (§Discussion), tolerance of 2.5 mm calibration error in EMA input does not test cortical decoding of articulators.

## Against the field, component by component

### M06 Processing: causal closed-loop articulatory synthesis

**Usual approach:** Before 2016-05, 16 studies synthesized speech from measured EMA or PMA; 14 of 16 predict mel-cepstral or other parametric vocoder features and 4 of 16 use a DNN (Appendix). The paper keeps it (25 mel-cepstra, MLSA) and runs the DNN causally on 4 past frames, audio delay under 30 ms.

**State of the art:** Mapping: 18.5% listener WER in 2022 (MNGU0, one speaker, offline) [[4]](#ref-4) [later]; real time: a 2018 PMA phone app, delay below 50 ms [[5]](#ref-5) [later], whose about 75% words correct is transcription of overt read speech, not stated to come from the app.

Prior closed loops with user feedback (Appendix): intracortical formant vowels [[6]](#ref-6), sEMG control cited by the paper, EMA control by 4 healthy and 4 dysarthric speakers for two vowels [[3]](#ref-3), and the pilot, the same DNN-MLSA chain under silent articulation for one speaker, at 56.8% identification against 78.8% offline [[2]](#ref-2); 2 of 16 in the setting. The DNN map and its noise robustness come from the group's 2014 paper [[7]](#ref-7). Over the pilot it changes the excitation (fixed pitch, not white noise), uses 4 past frames instead of 10, and adds speakers and consonants: scope, not a new protocol, so not ahead. The priority claim (§Discussion, quoted in the Appendix) holds only narrowly. Verdict: standard.

### M03 Calibration: linear speaker-to-reference mapping

**Usual approach:** In the setting, 13 of 16 prior studies have no calibration step and 3 of 16 calibrate first (Appendix): a speaker-specific calibration of a fixed transform [[3]](#ref-3), offline cross-speaker Procrustes transforms [[8]](#ref-8), and a neural-network map from 50 synchronously repeated sentences that recalibrated one speaker across sessions on modal speech [[2]](#ref-2). The paper keeps the 50 sentences, now silently articulated, trains a frame-by-frame linear map on 40, and applies it to new speakers.

**State of the art:** Lip reading in 2024: 40.9% WER for the proposed adaptation (up to 45 minutes per speaker) from 47.3% unadapted, 39.6% with full fine-tuning [[9]](#ref-9) [later]; the like-for-like yardstick is the paper's reference-versus-new-speaker test.

Calibration error was 2.5 mm ± 1.5 mm (Fig. 9C), and new speakers matched the reference speaker on consonants (P = 0.262) but not vowels (P = 0.002). A linear map suffices for voiced VCVs, but with no unadapted control and no comparison with the 2015 network it is a choice, not a finding. Verdict: standard, on these precedents rather than the usual no-calibration design.

### M12 Evaluation: closed-loop forced choice

**Usual approach:** In the setting, 10 of 16 prior studies run a listener test and 4 of 16 use forced-choice identification (Appendix). As in the group's 2014 and 2015 papers [[7]](#ref-7), [[2]](#ref-2), listeners, here 12, pick the vowel or consonant from a closed list (chance 14%).

**State of the art:** Closed-loop intracortical voice synthesis reached 43.75% median open-transcription WER in 2025 [[10]](#ref-10) [later]: a reporting standard, not a comparable number.

Open transcription was run only offline (30 sentences, 96% and 92% word accuracy) with original pitch; the authors credit closed vocabulary and syntax (§Discussion). Verdict: standard; the test covers 14 of 34 phone classes<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Overt read speech, one speaker | Speaker-specific recordings | – | standard |
| M02 Training-only supervision | Paired-audio regression | Paired-audio regression | – | standard |
| M03 Training and adaptation | Linear map, 40 shadowed sentences | No calibration step (confirmed 13) | 40.9% WER, lip reading [[9]](#ref-9) | standard |
| M04 Use-time action | Silent articulation, live feedback | Overt articulation | – | standard |
| M05 Sensors | EMA, 9 coils; 6 in real time | EMA coils | – | standard |
| M06 Processing and decoding | Causal DNN to mel-cepstra, MLSA | Parametric vocoder features (14) | 18.5% WER, offline [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | Fixed-pitch voiced excitation | Vocoder output | – | standard |
| M09 Confirmation | Live playback | Playback | – | standard |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Intended item | Intended item | – | standard |
| M12 Evaluation | Forced choice, 12 listeners | Listener test (10) | 43.75% WER, intracortical [[10]](#ref-10) | standard |
| M13 Device and cost | Lab EMA, audio under 30 ms | Lab articulography | – | standard |

## Where the claims outrun the evidence

- §Discussion sets the paper beyond EMA sentence classification but omits the 2015 closed loop [[2]](#ref-2).
- "Intelligible" closed-loop output is 49% consonant identification against 14% chance (Fig. 11A); spontaneous conversations with 2 of 4 subjects are "not reported here" (§Discussion).
- The offline-to-closed-loop drop, about 20% relative on consonants and 13% on vowels<!--calc-->, mixes silent articulation, calibration error, 14 against 27 parameters and smaller response sets, so it does not show the DNN robustness claimed in §Discussion.
- §Methods has three repetitions and §Discussion "two productions", and no per-repetition data back "no significant improvement".
- The later ECoG test of the articulatory route was offline, with the direct decoder 0.54 dB MCD worse for one participant [[11]](#ref-11) [later].

## What the field needs next

1. M12: open transcription of closed-loop words and sentences.
2. M03: an unadapted control and the 2015 nonlinear map on the same speakers.
3. M08: predicted voicing and pitch for unvoiced and nasal phones.
4. M06: cortically decoded articulators against direct acoustic decoding.

## Questions for the authors

- What is the total movement-to-sound delay?
- How did accuracy change across the three repetitions?
- What do new speakers score without calibration?
- Why is the 2015 pilot not cited?

## Appendix: literature search

Setting for all topics: decoders that synthesize speech audio from measured point-tracking articulography (EMA or PMA), versions merged by title; prior = first public before 2016-05, [concurrent] 2016-05 to 2017-05. Dated population: full-text pattern (articulography AND synthesis) over wiki papers up to 2017 with text (168 title-merged keys), filtered to 16 prior unique studies.

- **M06 / articulography-to-speech-synthesis.** Inclusion rule: published table rule (speech audio synthesized from measured EMA, PMA or magnetic tracking; inversion, talking heads and model-only synthesizers excluded). Ledger counts: 69 unique studies pattern match (all years). Usual design all years: parametric vocoder features, 40 of 69 (pattern match). At target time: parametric vocoder features 14 of 16, DNN mapping 4 of 16 (pattern match). Read in full: [[4]](#ref-4), [[12]](#ref-12), [[8]](#ref-8), [[5]](#ref-5). Known-item recall 1.0 (published table).
- **M06 / causal-closed-loop-speech-synthesis.** Inclusion rule: published table rule (online synthesis from a non-acoustic signal played back to the user). Ledger counts: 87 unique studies pattern match; 88 title-merged keys, 29 prior, which include reviews, talking heads and inversion, so 29 is not a decoder denominator. Usual design all years: ProcessingStep.step_role=generate, 24 of 84 (slot-filled). Prior closed loops with user feedback in the tables, all signals: 3 ([[6]](#ref-6), [[3]](#ref-3), [[2]](#ref-2)); in the point-tracking setting 2 of 16. The same group's earlier DNN EMA-to-mel-cepstra design with a forced-choice test, read in full: [[7]](#ref-7). Read in full: [[6]](#ref-6), [[3]](#ref-3), [[2]](#ref-2), [[5]](#ref-5). Known-item recall 1.0 (published table).
- **M03 / articulatory-speech-model-speaker-session-adaptation.** Inclusion rule: published table rule (adaptation of a non-acoustic speech model to a new speaker or session with an unadapted or retraining comparison). Ledger counts: 93 unique studies pattern match. Usual design all years: linear transforms or weight updates, 17 of 93 (pattern match). At target time in the setting: calibration before the synthesizer 3 of 16, no calibration step 13 of 16. Read in full: [[3]](#ref-3), [[8]](#ref-8), [[2]](#ref-2). Known-item recall 1.0 (published table).
- **M12 / listener-intelligibility-test.** Inclusion rule: published table rule (human listeners transcribe or identify speech synthesized from non-acoustic signals). Ledger counts: 37 unique studies pattern match, 79 in the topic population. Usual design all years: crowd workers, 15 of 79 (pattern match). At target time in the setting: listener test 10 of 16, VCV or CV items 6 of 16, forced-choice identification 4 of 16 (pattern match). Read in full: [[2]](#ref-2), [[8]](#ref-8). Known-item recall 1.0 (published table).
- Priority claim, in full (§Discussion): "To our knowledge these results are the first indication that an intelligible articulatory-based speech synthesizer can be controlled in real-time by different speakers to produce not only vowels, but also intelligible consonants and some sentences." Prior closed loops cover two vowels across 8 speakers [[3]](#ref-3), vowels in one participant [[6]](#ref-6) and one speaker [[2]](#ref-2).
- Cited by the target and named by citation: Toda, Black and Tokuda 2008, the GMM articulatory-to-acoustic mapping the paper names as the prior state of the art (reference 34 of the paper); Cler, Nieto-Castanon, Guenther and Stepp 2014, surface-EMG real-time control of a speech synthesizer, a closed loop (reference 62); Kello and Plaut 2004, a neural-network articulatory-to-acoustic forward mapping trained on recorded articulatory parameters (reference 32). Each is described through the target's citation only.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. “Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces.” *PLOS Computational Biology*, 2016, 12(11), e1005119. doi:[10.1371/journal.pcbi.1005119](https://doi.org/10.1371/journal.pcbi.1005119). Target. Version of record, published 23 Nov 2016. [wiki: doi-10.1371-journal.pcbi.1005119](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pcbi.1005119/article.md)
2. <a id="ref-2"></a>Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. “Real-time Control of a DNN-based Articulatory Synthesizer for Silent Speech Conversion: a pilot study.” *Proc. Interspeech 2015*, 2015, 2405-2409. doi:[10.21437/Interspeech.2015-520](https://doi.org/10.21437/Interspeech.2015-520). [wiki: isca-bocquelet15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet15_interspeech/article.md) [wiki: isca-bocquelet15-dnnsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet15-dnnsynth/article.md)
3. <a id="ref-3"></a>Berry, J., Kolb, A., North, C., Johnson, M. T. “Acoustic and Kinematic Characteristics of Vowel Production through a Virtual Vocal Tract in Dysarthria.” *Proc. Interspeech 2014*, 2014, 1588-1592. doi:[10.21437/Interspeech.2014-378](https://doi.org/10.21437/Interspeech.2014-378). [wiki: isca-berry14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-berry14_interspeech/article.md)
4. <a id="ref-4"></a>Wu, P., Watanabe, S., Goldstein, L., Black, A. W., Anumanchipalli, G. K. “Deep Speech Synthesis from Articulatory Representations.” *Proc. Interspeech 2022*, 2022. doi:[10.21437/Interspeech.2022-10892](https://doi.org/10.21437/Interspeech.2022-10892). arXiv:[2209.06337](https://arxiv.org/abs/2209.06337). [later] [wiki: arxiv-2209.06337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.06337/article.md)
5. <a id="ref-5"></a>Gonzalez, J. A., Green, P. D. “A Real-Time Silent Speech System for Voice Restoration after Total Laryngectomy.” *Revista de Logopedia, Foniatría y Audiología*, 2018, 38, 148-154. doi:[10.1016/j.rlfa.2018.07.004](https://doi.org/10.1016/j.rlfa.2018.07.004). [later] [wiki: doi-10.1016-j.rlfa.2018.07.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.rlfa.2018.07.004/article.md)
6. <a id="ref-6"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md)
7. <a id="ref-7"></a>Bocquelet, F., Hueber, T., Girin, L., Badin, P., Yvert, B. “Robust articulatory speech synthesis using deep neural networks for BCI applications.” *Proc. Interspeech 2014*, 2014, 2288-2292. doi:[10.21437/Interspeech.2014-449](https://doi.org/10.21437/Interspeech.2014-449). [wiki: isca-bocquelet14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet14_interspeech/article.md) [wiki: doi-10.21437-interspeech.2014-449](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2014-449/article.md)
8. <a id="ref-8"></a>Aryal, S., Gutierrez-Osuna, R. “Articulatory-based conversion of foreign accents with deep neural networks.” *Proc. Interspeech 2015*, 2015, 3385-3389. doi:[10.21437/Interspeech.2015-145](https://doi.org/10.21437/Interspeech.2015-145). [wiki: isca-aryal15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aryal15_interspeech/article.md)
9. <a id="ref-9"></a>Yeo, J. H., Kim, C. W., Kim, H., Rha, H., Han, S., Cheng, W., et al. “Personalized Lip Reading: Adapting to Your Unique Lip Movements with Vision and Language.” *arXiv preprint*, 2024. arXiv:[2409.00986](https://arxiv.org/abs/2409.00986). [later] [wiki: arxiv-2409.00986](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.00986/article.md)
10. <a id="ref-10"></a>Wairagkar, M., Card, N. S., Singer-Clark, T., Hou, X., Iacobacci, C., Miller, L. M., et al. “An instantaneous voice-synthesis neuroprosthesis.” *Nature*, 2025, 644, 145-152. doi:[10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-instantaneous-voice-synthesis-neuroprosthesis) [wiki: pmc-12369848-voice-synth-np](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voice-synth-np/article.md) [wiki: doi-10.1038-s41586-025-09127-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-025-09127-3/article.md)
11. <a id="ref-11"></a>Anumanchipalli, G. K., Chartier, J., Chang, E. F. “Speech synthesis from neural decoding of spoken sentences.” *Nature*, 2019, 568, 493-498. doi:[10.1038/s41586-019-1119-1](https://doi.org/10.1038/s41586-019-1119-1). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-neural-decoding-of-spoken-sentences) [wiki: doi-10.1038-s41586-019-1119-1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-019-1119-1/article.md)
12. <a id="ref-12"></a>Aryal, S., Gutierrez-Osuna, R. “Data driven articulatory synthesis with deep neural networks.” *Computer Speech and Language*, 2016, 36, 260-273. doi:[10.1016/j.csl.2015.02.003](https://doi.org/10.1016/j.csl.2015.02.003). Available online 5 March 2015. [wiki: doi-10.1016-j.csl.2015.02.003](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.02.003/article.md)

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
- [`components/M03/articulatory-speech-model-speaker-session-adaptation.csv`](../../components/M03/articulatory-speech-model-speaker-session-adaptation.csv): M03 topic "articulatory-speech-model-speaker-session-adaptation", every candidate paper with its decision (1526 slot-filled, 93 pattern match, usual design in 17, 5 read in full)
- [`components/M06/articulography-to-speech-synthesis.csv`](../../components/M06/articulography-to-speech-synthesis.csv): M06 topic "articulography-to-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 69 pattern match, usual design in 40, 3 read in full)
- [`components/M06/causal-closed-loop-speech-synthesis.csv`](../../components/M06/causal-closed-loop-speech-synthesis.csv): M06 topic "causal-closed-loop-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 87 pattern match, usual design in 24, 3 read in full)
- [`components/M12/listener-intelligibility-test.csv`](../../components/M12/listener-intelligibility-test.csv): M12 topic "listener-intelligibility-test", every candidate paper with its decision (6960 slot-filled, 37 pattern match, usual design in 15, 5 read in full)
- [`components/M13/causal-closed-loop-speech-synthesis.csv`](../../components/M13/causal-closed-loop-speech-synthesis.csv): M06 topic "causal-closed-loop-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 87 pattern match, usual design in 24, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Communication Paradigm Using Subvocalized Speech: Translating Brain Signals into Speech](../a-communication-paradigm-using-subvocalized-speech-translating-brain-signals-into-speech/) (2016). Subvocal action and SVM decoder are standard; evaluation is behind: no chance level or per-subject result, and 80–92% is one-vs-rest accuracy (implied 5-class 0.44).
- [Articulatory-to-Acoustic Conversion with Cascaded Prediction of Spectral and Excitation Features Using Neural Networks](../articulatory-to-acoustic-conversion-with-cascaded-prediction-of-spectral-and-excitation-features-usi/) (2016). No matched earlier result; a later bidirectional model with 12 times more data halved its F0 error. First learned recurrent EMA-to-speech mapping; equal naturalness of predicted pitch unproven.
- [Decoding of Covert Vowel Articulation Using Electroencephalography Cortical Currents](../decoding-of-covert-vowel-articulation-using-electroencephalography-cortical-currents/) (2016). Decoding standard: fMRI-prior EEG source currents, new against 11 prior speech decoders, beat raw sensors in 10 people, with no filtered baseline; own fMRI alone adds nothing over others'.
- [Fully Implanted Brain-Computer Interface in a Locked-In Patient with ALS](../fully-implanted-brain-computer-interface-in-a-locked-in-patient-with-als/) (2016). Skin-closed ECoG implant used at home without investigators: standard, one user, skin-closed telemetry predates it; main-text 89% spelling accuracy pools inactive steps, no chance level.
- [Neural speech recognition: continuous phoneme decoding using spatiotemporal representations of human cortical activity](../neural-speech-recognition-continuous-phoneme-decoding-using-spatiotemporal-representations-of-human/) (2016). ASR decoding and phoneme LM on heard-speech ECoG: standard, with ECoG precedents of 2015. Electrodes chosen on the test set; LM effect not isolated from smoothing.
- [Silent-Speech Command Word Recognition using Electro-Optical Stomatography](../silent-speech-command-word-recognition-using-electro-optical-stomatography/) (2016). EOS palate sensing is standard and its 52% on 30 words uses the optical sensors alone; one speaker, one split, unstated speaking mode (use-time action, evaluation behind).

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

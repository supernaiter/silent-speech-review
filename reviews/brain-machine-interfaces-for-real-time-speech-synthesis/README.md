# Brain-Machine Interfaces for Real-time Speech Synthesis

Frank H. Guenther, Jonathan S. Brumberg · Proc. 33rd Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC 2011), Boston, pp. 5360–5363 · 2011 · [doi:10.1109/IEMBS.2011.6091326](https://doi.org/10.1109/IEMBS.2011.6091326)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued limb imagery with vowel stimulus | Cued attempted or overt speech |  | ● Standard (Limb imagery replaces speech.) |
| M02 Teacher signal | Presented vowel formants as targets | Paired audio or stimulus targets |  | ● Standard (Stimulus formants as targets.) |
| M03 Train / calibrate | One-session Kalman fit, leave-one-out | Supervised per-user training |  | ● Standard (Offline fit not reported.) |
| M04 Use-time act | Limb imagery: left hand, right hand, feet | Attempted speech | 1 of 1 | ● Standard (Limb imagery is the usual EEG BCI strategy; the one earlier synthesis loop used attempted speech.) |
| M05 Sensing | 48-channel scalp EEG | Implanted electrodes |  | ● Standard (Sensor carried by M06.) |
| M06 Decoding | Kalman filter, mu/beta power to F1/F2, closed loop | Closed loop from an implant | 1 of 1 | ▲ Ahead (First scalp-EEG synthesis loop.) |
| M07 Runtime aids | None | No lexicon |  | ● Standard (Continuous formant control.) |
| M08 Output | F1/F2 formant synthesizer, vowels | Two-formant synthesis | 1 of 1 | ● Standard (Vowels only, as stated.) |
| M09 Confirmation | Continuous audio, cursor in 2 of 3 runs | Audio with optional cursor | 1 of 1 | ● Standard (Feedback claim untested.) |
| M10 Correction | No correction step | No correction loop |  | ● Standard (None.) |
| M11 Eval reference | 1.5 bark target circles | Cued stimulus as reference |  | ● Standard (Fixed vowel targets.) |
| M12 Evaluation | Endpoint accuracy, no chance level | Task accuracy |  | ● Standard (90 trials, one user.) |
| M13 Hardware & limits | Lab EEG system, one session | Lab prototype |  | ● Standard (One one-hour session.) |

</details>

## Verdict

At publication the paper's new study was the first speech synthesizer steered in closed loop by scalp EEG, so no earlier result shares its measure (Appendix): one user reached 0.71 accuracy over 90 online trials on three vowel targets [[1]](#ref-1), while the only earlier brain-driven loop, the same group's intracortical implant, rose from 45% in the first block to 70% in the last [[2]](#ref-2); today the one later non-invasive loop, the group's study of 16 users in three feedback groups, shares no measure with it (68.3% in its five-person audio-visual group, 500 ms dwell scoring, four alternatives) [[3]](#ref-3), and implanted loops synthesize sentences at a 43.75% median word error rate [[4]](#ref-4). The EEG loop (M06) is ahead as a first demonstration: of 101 candidate studies on real-time or causal synthesis, the one earlier loop was intracortical and no earlier study used scalp EEG (Appendix); the intracortical half of the paper re-reports [[2]](#ref-2) and adds no new data. The demonstration is thin, one participant in one one-hour session (§III), but EEG control of the synthesizer recurred across 16 people in the [later] study, under a different scoring rule [[3]](#ref-3). The speech is in the output only: left-hand, right-hand and foot imagery are relabelled as three vowels (§III), a sensorimotor-rhythm cursor made audible through a formant synthesizer, as hand gestures had driven formant synthesis before [[5]](#ref-5); the authors concede that speech imagery is future work. The accuracy has no chance level or decoder-off control, and the inference that the user "did not heavily rely on visual information" (0.75 against 0.63, no test named) was not borne out at group level by the group's [later] between-groups study, where audio-visual feedback beat audio-only, 68.3% against 50.1% [[3]](#ref-3). "Near-conversational synthetic speech" (Abstract) rests on neither study.

## Against the field, component by component

### M06 Decoding: closed-loop formant synthesis from scalp EEG

**Usual approach:** When the paper appeared, one earlier study had closed a loop from a physiological signal to a speech synthesizer: the same group's implant, a Kalman filter from unit firing rates to two formants during attempted speech [[2]](#ref-2) (1 of 1 earlier study; Appendix). The paper keeps the Kalman filter and the two-formant output and replaces the implant with mu and beta power from a 48-channel EEG system under limb motor imagery (§I, §III).

**State of the art:** The same group's [later] 2018 study is the one other non-invasive synthesis loop among the 101 candidates (Appendix): 68.3% in the five-person audio-visual group, 50.1% audio-only and 47.2% visual-only, on a four-alternative task with 25% chance and dwell scoring, over three sessions [[3]](#ref-3) It keeps the limb-imagery mapping and a Kalman decoder, so seven years later the design had gained users, not speech content<!--calc-->. Implanted loops have moved to sentences, decoded causally within 10 ms (2025) [[4]](#ref-4).

The capability shown is audible vowel targets reached in real time from scalp EEG; the closest priors, the intracortical loop [[2]](#ref-2) and hand-gesture formant control [[5]](#ref-5), use no non-invasive brain signal. The decoder weights peak over the left and right sensorimotor regions, "as expected given the limb motor imagery control paradigm" (§III), which places the information in the limb-imagery rhythms rather than in speech. Repetition is 90 online trials over three runs in one user (§III); the [later] study does not enter the verdict [[3]](#ref-3). Verdict: ahead (first demonstration).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued limb imagery with vowel stimulus | Cued attempted or overt speech | – | standard |
| M02 Training-only supervision | Presented vowel formants as targets | Paired audio or stimulus targets | – | standard |
| M03 Training and adaptation | One-session Kalman fit, leave-one-out | Supervised per-user training | – | standard |
| M04 Use-time action | Limb imagery: left hand, right hand, feet | Attempted speech (1) | – | standard |
| M05 Sensors | 48-channel scalp EEG | Implanted electrodes | – | standard |
| M06 Processing and decoding | Kalman filter, mu/beta power to F1/F2, closed loop | Closed loop from an implant (1) | [[3]](#ref-3) (2018): 68.3%, audio-visual group (n=5), four-alternative, 25% chance; different scoring | ahead |
| M07 Lexicon and LM | None | No lexicon | – | standard |
| M08 Output | F1/F2 formant synthesizer, vowels | Two-formant synthesis (1) | – | standard |
| M09 Confirmation | Continuous audio, cursor in 2 of 3 runs | Audio with optional cursor (1) | – | standard |
| M10 Correction | No correction step | No correction loop | – | standard |
| M11 Reference construction | 1.5 bark target circles | Cued stimulus as reference | – | standard |
| M12 Evaluation | Endpoint accuracy, no chance level | Task accuracy | – | standard |
| M13 Device and cost | Lab EEG system, one session | Lab prototype | – | standard |

## Where the claims outrun the evidence

- No floor for accuracy: a trial counts as correct when the formants end inside a 1.5 bark circle after an 8 s response period (§III), with no chance level, shuffled-weight or decoder-off run; the [later] study states 25% chance for its task [[3]](#ref-3), the pilot states none.
- The feedback inference rests on 45 of 60 audio-visual against 19 of 30 audio-only trials<!--calc-->, from one user, with no test named and the run order not given (§III). The group's [later] between-groups study, in other and naive users on a different task, reports a group-level advantage: multimodal feedback was beneficial "moreso than either unimodal visual or auditory feedback" [[3]](#ref-3).
- "Speech" control: the mental action is limb imagery chosen "for reliability and known EEG response" (§III); output is limited to voiced segments, as the authors state (§IV).
- "Near-instantaneous audio feedback" (Abstract) is measured only for the implant, under 50 ms (§II); no delay is given for the EEG loop, which averages power over 100 ms windows (§III).
- "Near-conversational rates ... in the very near future" (§IV) has no intelligibility, rate or listener measure behind it in either study.

## What the field needs next

- M04: speech-motor imagery against limb imagery within the same users and the same loop; the group's [later] study still named this as future work [[3]](#ref-3).
- M12: chance-calibrated endpoint scoring with shuffled-weight and decoder-off runs, and listener identification of the produced vowels.
- M09: audio-visual and audio-only runs in counterbalanced order with equal trial counts.

## Questions for the authors

- What accuracy does the decoder reach under the 1.5 bark rule with shuffled weights or with the user at rest?
- In which order were the audio-visual and audio-only runs, and which test gave "not significantly different"?
- What was the leave-one-out offline accuracy or correlation of the EEG decoder?
- What was the delay from EEG to sound?

## Appendix: literature search

Window: prior = first public before 2011-02; [concurrent] 2011-02 to 2012-02; [later] after 2012-02 (target first public 2011-08, EMBC 2011, 30 August to 3 September 2011).

- M06, causal-closed-loop-speech-synthesis (topic table, appended). Inclusion rule: studies that synthesize speech acoustics from a non-acoustic signal (neural, EMG, articulography, ultrasound, video) online, in real time, with the audio played back to the user, plus offline studies that simulate causal frame-level inference; excluded: offline acausal reconstruction, text decoding read out by text-to-speech, conversion from acoustic input; versions counted once; every decoder the target cites screened by the same rule. Slot-filled: 7,345 unique studies (M06); keyword match: 87 unique studies; 101 candidate records, each included or excluded, including those with no year in the index (year checked). Prior population: 1 unique study, the same group's intracortical closed loop [[2]](#ref-2) (4 records); scalp EEG 0 of 1. [Concurrent]: none included (offline articulography and offline intracortical classification excluded). [Later]: 12 unique studies included; closed loops from articulography [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), scalp EEG [[3]](#ref-3), stereotactic EEG [[9]](#ref-9), ECoG [[10]](#ref-10) and intracortical arrays [[4]](#ref-4); offline causal or groundwork studies including [[11]](#ref-11) and [[12]](#ref-12). Deciding prior outside the rule (no physiological signal): [[5]](#ref-5). Counterexample search for an earlier non-invasive loop: 20 study records with a scalp EEG, ear EEG, MEG or fNIRS modality and synthesis terms with real-time, closed-loop or feedback terms, of which only [[3]](#ref-3) closes a loop; 54 main-text keyword matches (EEG, speech synthesis and real-time terms) among studies dated 2012 or earlier or undated, of which 10 are dated 2012 or earlier and none closes an EEG synthesis loop besides the target, and the undated ones are later. The target's study record names only the implant, so record-level searches miss its EEG loop. Known-item recall 1.0 (1 of 1 closed-loop synthesizer the target cites). Papers read at the passages cited: [[2]](#ref-2), [[5]](#ref-5), [[3]](#ref-3), [[4]](#ref-4), [[9]](#ref-9), [[8]](#ref-8), [[7]](#ref-7), [[6]](#ref-6), [[12]](#ref-12), [[11]](#ref-11).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Guenther, F. H., Brumberg, J. S. “Brain-Machine Interfaces for Real-time Speech Synthesis.” *Proc. 33rd Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC 2011), Boston, MA*, 2011, 5360-5363. doi:[10.1109/IEMBS.2011.6091326](https://doi.org/10.1109/IEMBS.2011.6091326). Target. Conference held 30 August to 3 September 2011; NIH author manuscript PMC3637898. [wiki: pmc-3637898-guenther](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3637898-guenther/article.md)
2. <a id="ref-2"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). Prior; same group; intracortical closed-loop formant synthesis. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md)
3. <a id="ref-3"></a>Brumberg, J. S., Pitt, K. M., Burnison, J. D. “A Non-Invasive Brain-Computer Interface for Real-Time Speech Synthesis: The Importance of Multimodal Feedback.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2018, 26(4), 874-881. doi:[10.1109/TNSRE.2018.2808425](https://doi.org/10.1109/TNSRE.2018.2808425). Later; same group; scalp-EEG closed-loop formant synthesis, 16 analysed participants. [later] [wiki: pmc-5906041-kennedy](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5906041-kennedy/article.md) [wiki: doi-10.1109-tnsre.2018.2808425](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2018.2808425/article.md)
4. <a id="ref-4"></a>Wairagkar, M., Card, N. S., Singer-Clark, T., Hou, X. “An instantaneous voice-synthesis neuroprosthesis.” *Nature*, 2025, 644(8075), 145-152. doi:[10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3). Later; intracortical closed-loop voice synthesis. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-instantaneous-voice-synthesis-neuroprosthesis) [wiki: pmc-12369848-voice-synth-np](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voice-synth-np/article.md) [wiki: pmc-12369848-voicesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voicesynth/article.md) [wiki: doi-10.1038-s41586-025-09127-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-025-09127-3/article.md) [wiki: doi-10.1101-2024.08.14.607690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.14.607690/article.md) [wiki: pmc-11370360-instvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11370360-instvoice/article.md)
5. <a id="ref-5"></a>Fels, S., Pritchard, R., Vatikiotis-Bateson, E. “Building a Portable Gesture-to-Audio/Visual Speech System.” *Proc. Auditory-Visual Speech Processing (AVSP) 2008*, 2008. <https://www.isca-archive.org/avsp_2008/fels08_avsp.html> Prior; hand-gesture control of formant synthesis. [wiki: isca-fels08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-fels08_avsp/article.md)
6. <a id="ref-6"></a>Berry, J., Kolb, A., North, C., Johnson, M. T. “Acoustic and kinematic characteristics of vowel production through a virtual vocal tract in dysarthria.” *Proc. Interspeech 2014*, 2014, 1588-1592. doi:[10.21437/Interspeech.2014-378](https://doi.org/10.21437/Interspeech.2014-378). Later; articulography-driven vowel synthesizer. [later] [wiki: isca-berry14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-berry14_interspeech/article.md)
7. <a id="ref-7"></a>Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. “Real-time control of a DNN-based articulatory synthesizer for silent speech conversion: a pilot study.” *Proc. Interspeech 2015*, 2015, 2405-2409. doi:[10.21437/Interspeech.2015-520](https://doi.org/10.21437/Interspeech.2015-520). Later; articulography closed loop, one speaker. [later] [wiki: isca-bocquelet15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet15_interspeech/article.md) [wiki: isca-bocquelet15-dnnsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet15-dnnsynth/article.md)
8. <a id="ref-8"></a>Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. “Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces.” *PLOS Computational Biology*, 2016, 12(11), e1005119. doi:[10.1371/journal.pcbi.1005119](https://doi.org/10.1371/journal.pcbi.1005119). Later; articulography closed loop. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces) [wiki: doi-10.1371-journal.pcbi.1005119](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pcbi.1005119/article.md)
9. <a id="ref-9"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Later; sEEG closed-loop synthesis. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
10. <a id="ref-10"></a>Angrick, M., Luo, S., Rabbani, Q., Candrea, D. N. “Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS.” *Scientific Reports*, 2024, 14, 9617. doi:[10.1038/s41598-024-60277-2](https://doi.org/10.1038/s41598-024-60277-2). Later; ECoG closed-loop synthesis. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/online-speech-synthesis-using-a-chronically-implanted-brain-computer-interface-in-an-individual-with) [wiki: doi-10.1038-s41598-024-60277-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-60277-2/article.md) [wiki: pmc-11053081-onlinesyn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11053081-onlinesyn/article.md) [wiki: pmc-11053081-als-ecog-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11053081-als-ecog-synth/article.md)
11. <a id="ref-11"></a>Herff, C., Diener, L., Angrick, M., Mugler, E. “Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices.” *Frontiers in Neuroscience*, 2019, 13, 1267. doi:[10.3389/fnins.2019.01267](https://doi.org/10.3389/fnins.2019.01267). Later; ECoG synthesis from preceding frames, offline. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co) [wiki: doi-10.3389-fnins.2019.01267](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2019.01267/article.md) [wiki: pmc-6882773-b2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6882773-b2speech/article.md) [wiki: pmc-6882773-braintospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6882773-braintospeech/article.md)
12. <a id="ref-12"></a>Bocquelet, F., Hueber, T., Girin, L., Badin, P., Yvert, B. “Robust articulatory speech synthesis using deep neural networks for BCI applications.” *Proc. Interspeech 2014*, 2014, 2288-2292. doi:[10.21437/Interspeech.2014-449](https://doi.org/10.21437/Interspeech.2014-449). Later; offline articulatory synthesis. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-articulatory-speech-synthesis-using-deep-neural-networks-for-bci-applications) [wiki: isca-bocquelet14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet14_interspeech/article.md) [wiki: doi-10.21437-interspeech.2014-449](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2014-449/article.md)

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
- [`components/M06/causal-closed-loop-speech-synthesis.csv`](../../components/M06/causal-closed-loop-speech-synthesis.csv): M06 topic "causal-closed-loop-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 87 pattern match, usual design in 24, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Classification of intended phoneme production from chronic intracortical microelectrode recordings in speech-motor cortex](../classification-of-intended-phoneme-production-from-chronic-intracortical-microelectrode-recordings-i/) (2011). 38-phoneme intracortical classification is standard: isolated-phoneme sets preceded it in EMG, one participant, no repetition; bins, not trials, were split into folds.
- [Decoding Vowels and Consonants in Spoken and Imagined Words Using Electrocorticographic Signals in Humans](../decoding-vowels-and-consonants-in-spoken-and-imagined-words-using-electrocorticographic-signals-in-h/) (2011). Paired covert/overt vowel and consonant-class decoding on ECoG is ahead as a 2011 protocol; best-of-47–64-electrode selection and prompt-only covert labels make its gains upper bounds.
- [Session-Independent EMG-Based Speech Recognition](../session-independent-emg-based-speech-recognition/) (2011). Session pooling with MLLR, cross-modal tests and a 2102-word list are standard: the group's 2005 held-out-session design came first; the silent gain mixes size and sessions.
- [Using the electrocorticographic speech network to control a brain-computer interface in humans](../using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans/) (2011). Speech-task ECoG cursor control and 1-mm microgrid control are standard: closed-loop speech-cortex and word-task ECoG BCIs preceded it; imagined vowel pairs were never tested.
- [Reconstructing Speech from Human Auditory Cortex](../reconstructing-speech-from-human-auditory-cortex/) (2012). Decoding ahead for 2012: earliest heard-speech spectrogram reconstruction from human ECoG, above zero in all 15 patients; modulation result is a group effect; word readout uses one patient.
- [Whole-Word Recognition from Articulatory Movements for Silent Speech Interfaces](../whole-word-recognition-from-articulatory-movements-for-silent-speech-interfaces/) (2012). No shared measure in 2012: 1.93 of 25 words missed in unsegmented articulograph streams, but 8.08 false alarms per 25 words are left out of the accuracy claim; speaking mode unstated.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

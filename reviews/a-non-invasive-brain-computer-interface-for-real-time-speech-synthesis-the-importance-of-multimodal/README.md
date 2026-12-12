# A Non-Invasive Brain-Computer Interface for Real-Time Speech Synthesis: The Importance of Multimodal Feedback

Jonathan S. Brumberg, Kevin M. Pitt, Jeremy D. Burnison. IEEE Transactions on Neural Systems and Rehabilitation Engineering 26(4):874-881, 2018 (first public February 2018, early access). DOI: [10.1109/TNSRE.2018.2808425](https://doi.org/10.1109/TNSRE.2018.2808425)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued limb imagery, 30 stimuli per session in the group's modality | Cued calibration trials |  | ● Standard (Stimuli differ by group.) |
| M02 Teacher signal | Cue-locked trials | Cue-locked targets |  | ● Standard (No user audio.) |
| M03 Train / calibrate | Refit every session | Refit per session |  | ● Standard (As in the implant study.) |
| M04 Use-time act | Limb imagery: left hand, right hand, feet | Speech movements or attempted speech | 4 of 6 | ● Standard (Same limb mapping in the 2011 EEG pilot.) |
| M05 Sensing | 64-channel scalp EEG, 256 Hz | Implant, articulography or EMG; one EEG pilot | 5 of 6 | ● Standard (48-channel EEG loop in 2011.) |
| M06 Decoding | Mu and beta power, Kalman filter to formant velocity | Implant, articulography or EMG loops; one-user EEG loop (2011) | 5 of 6 | ● Standard (Repeats the 2011 EEG loop in 16 users.) |
| M07 Runtime aids | None | None |  | – Not applicable (Vowels only.) |
| M08 Output | Two-formant vowel audio and cursor | Two-formant vowels |  | ● Standard (No consonants.) |
| M09 Confirmation | Arms of 6 audio, 5 cursor, 5 both | Audio only, no comparison | 3 of 6 | ● Standard (Visual-only arm new.) |
| M10 Correction | None | None |  | – Not applicable (None.) |
| M11 Eval reference | Vowel regions from an external corpus | Target positions |  | ● Standard (Fixed regions.) |
| M12 Evaluation | Trial-level mixed models, nominal chance | Trial-level accuracy |  | ● Standard (See claims section.) |
| M13 Hardware & limits | Lab, 16 healthy adults | Lab, healthy or one implanted user |  | ● Standard (No patients.) |

</details>

## Verdict

At publication no earlier result shares this paper's measure, but it was not the first non-invasive closed loop: the audio-visual group reached 68.3% on a four-alternative vowel task with 25% chance (one group of a 16-participant study) [[1]](#ref-1), while the same group's 2011 scalp-EEG pilot with the same limb-imagery mapping reached 0.71 over 90 online trials in one user under a different scoring rule [[2]](#ref-2); today no later non-invasive closed loop exists among the studies compared (Appendix), and brain-driven synthesis is implanted, at 43.75% word error rate for open transcription [[3]](#ref-3). The decoder (M06) is standard: it repeats the uncited 2011 EEG loop in 16 users. The feedback comparison (M09) is standard: audio-only and audio-visual groups of 16 were compared in 2014 on a facial-EMG vowel synthesizer [[4]](#ref-4), audio-visual and audio-only trials in the 2011 EEG user (0.75 against 0.63) [[2]](#ref-2), and auditory, visual and combined arms in 2004 on a non-speech BCI [[5]](#ref-5); the new evidence is the visual-only arm. The claim that audio-visual feedback beats both unimodal groups is supported against visual-only feedback at the level of participants but not against audio-only (Table I means; exact two-sided Mann-Whitney p = 0.008 and p = 0.13, 5 vs 5 and 5 vs 6 participants)<!--calc-->. No arm paired the cursor with non-speech sound, so the role of speech-meaningful audio is untested.

## Against the field, component by component

### M06 Processing and decoding: scalp-EEG rhythm to formant velocity in a closed loop

**Usual approach:** Five of the six earlier closed-loop speech synthesizers ran on implanted electrodes [[6]](#ref-6), articulography [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9) or facial EMG [[4]](#ref-4); the sixth is the same group's one-user scalp-EEG loop [[2]](#ref-2) (Appendix). This paper keeps the implant study's Kalman filter (§II-C) and feeds it mu and beta band power from 64-channel scalp EEG during limb motor imagery.

**State of the art:** In 2011, 0.71 online accuracy on three vowels in one EEG user [[2]](#ref-2); in 2025, intracortical voice synthesis at a median 43.75% word error rate [[3]](#ref-3); no later non-invasive closed-loop synthesizer among 36 non-invasive synthesis studies (Appendix).

Standard. The 2011 loop already used limb imagery mapped to the same three vowels (left hand UW, right hand AA, feet IY) [[2]](#ref-2); the gain is scale, 16 users over three sessions against one user in one session, with an offline three-participant analysis between (r = 0.51) [[10]](#ref-10). The 68.3% and the 2011 0.71 are not one scale: four regions, one to avoid, scored by a 500-ms dwell (§II-D), against endpoint inside one of three targets. Equating 190 mel with 128 Hz to match the implant's 233 Hz (§IV-A) ignores that a mel distance maps to Hz differently across the vowel plane.

### M09 Confirmation and feedback: audio, visual and audio-visual arms

**Usual approach:** Three of the six earlier closed-loop synthesizers gave auditory feedback only [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9); three compared conditions, two within one participant [[6]](#ref-6), [[2]](#ref-2) and one with groups of 16 [[4]](#ref-4); none had a visual-only arm (Appendix). Here the audio-visual, audio-only and visual-only arms hold 5, 6 and 5 participants (Table I).

**State of the art:** Hands et al. (2014) remain the largest comparison: 96.8% against 50.8% targets reached in session 1 with the cursor, 64.2% against 61.8% once both groups heard audio only [[4]](#ref-4).

Standard. The audio-only against audio-visual contrast repeats Hands et al. with about a third of their group size, and there the advantage lasted only while the cursor was shown<!--calc-->. Combined feedback did worst in the 2004 three-arm study (2 of 16 reaching 70%) [[5]](#ref-5), and visual beat auditory feedback, 74.1% against 56.0%, in a binary rhythm BCI [[11]](#ref-11) (both as reported in §IV-A). The addition is the visual-only arm, 47.2% against 68.3%, which survives a participant-level test<!--calc-->; the authors credit speech-related sound for reversing the 2004 result (§IV-A), which the design does not separate from adding a second channel.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued limb imagery, 30 stimuli per session in the group's modality | Cued calibration trials | – | standard |
| M02 Training-only supervision | Cue-locked trials | Cue-locked targets | – | standard |
| M03 Training and adaptation | Refit every session | Refit per session | – | standard |
| M04 Use-time action | Limb imagery: left hand, right hand, feet | Speech movements or attempted speech (4) | – | standard |
| M05 Sensors | 64-channel scalp EEG, 256 Hz | Implant, articulography or EMG; one EEG pilot (5) | – | standard |
| M06 Processing and decoding | Mu and beta power, Kalman filter to formant velocity | Implant, articulography or EMG loops; one-user EEG loop (2011) (5) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Two-formant vowel audio and cursor | Two-formant vowels | – | standard |
| M09 Confirmation | Arms of 6 audio, 5 cursor, 5 both | Audio only, no comparison (3) | – | standard |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Vowel regions from an external corpus | Target positions | – | standard |
| M12 Evaluation | Trial-level mixed models, nominal chance | Trial-level accuracy | – | standard |
| M13 Device and cost | Lab, 16 healthy adults | Lab, healthy or one implanted user | – | standard |

## Where the claims outrun the evidence

- "The AV group performed with greater accuracy than both the VO and AO groups" (§III-B1) rests on a trial-level model; in Table I (Fig. 5) two audio-only participants (62.1%, 64.6%) beat three audio-visual ones (60.0%, 61.4%, 62.0%), and without participant 4 (85.8%) the audio-visual mean drops from 67.9% to 63.5%<!--calc-->.
- Calibration stimuli came in each group's own modality (§II-B1), so decoders differ by group.
- The beta rhythm was absent in ten participants in at least one session (§III-A), with no breakdown by arm; the authors concede small groups (§V).
- The 25% chance (§IV-A) is nominal; no no-control runs measure it under the dwell rule.
- Nine participants beat "the two-class 70% benchmark" in their best run (§IV-B): a maximum over up to 12 runs on a four-alternative task<!--calc-->.
- §V says past studies found the two modalities may compete; Hands et al. found audio-visual training better while the cursor was shown, blaming its later loss on visual over-reliance (§IV-A) [[4]](#ref-4).

## What the field needs next

- M09: a fourth arm pairing the cursor with non-speech sound, 16 per arm as in [[4]](#ref-4).
- M04: speech-motor against limb imagery in the same users, as the authors propose (§V).
- M12: empirical chance from no-control runs and participant-level tests.

## Questions for the authors

- How many online runs did each participant complete per session, by group?
- Was the 3.0% gain from using only the observed rhythm bands (§III-B1) obtained online or offline?
- What accuracy does the scoring rule give for noise output?

## Appendix: literature search

Window: prior = first public before 2017-08; [concurrent] 2017-08 to 2018-08; [later] after 2018-08 (target first public 2018-02, early access).

- M06, causal-closed-loop-speech-synthesis. Inclusion rule: studies that synthesize speech acoustics from a non-acoustic signal (neural, EMG, articulography, ultrasound, video) online, in real time, with the audio played back to the user, plus offline studies that simulate causal frame-level inference; excluded: offline acausal reconstruction, text decoding read out by text-to-speech, conversion from acoustic input; versions counted once; studies the target cites outside the collection screened by the same rule. Slot-filled: 7,345 unique studies (M06); keyword match: 87 unique studies; 101 records, each included or excluded. Prior population: 7 unique studies, 6 in the collection (Guenther et al. 2009 [[6]](#ref-6); Guenther and Brumberg 2011, scalp EEG [[2]](#ref-2); Berry et al. 2014 [[7]](#ref-7); Bocquelet et al. 2015 [[8]](#ref-8); Bocquelet et al. 2016 [[9]](#ref-9); Gilbert et al. 2017, offline simulated causal [[12]](#ref-12)) and 1 outside it (Hands et al. 2014 [[4]](#ref-4)). Closed loops with playback, design confirmed study by study: 6 (intracortical 1, scalp EEG 1, articulography 3, facial EMG 1); control action: attempted speech or articulation 4, limb motor imagery 1, facial-muscle contraction mapped to formant axes 1. Same-group priors: the implant study (co-author), the 2011 one-user EEG closed loop [[2]](#ref-2) and the 2016 offline EEG analysis, outside the collection [[10]](#ref-10). [Concurrent]: none. [Later] brain-driven closed loops: stereotactic EEG [[13]](#ref-13), ECoG [[14]](#ref-14) and intracortical [[3]](#ref-3); causal-only offline ECoG [[15]](#ref-15). Deciding prior outside the rule: GloveTalkII [[16]](#ref-16), [[17]](#ref-17); offline groundwork of the articulography loops: [[18]](#ref-18). Non-invasive search: 36 study records with a scalp EEG, ear EEG, MEG or fNIRS modality and synthesis, formant or vocoder terms with real-time, closed-loop or online terms; of these, the target alone closes a synthesis loop; the 2011 EEG loop carries only the intracortical modality in its study record and is counted above. Known-item recall 1.0 (2 of 2 closed-loop synthesizers the target cites that are in the collection). Papers read at the passages cited: [[6]](#ref-6), [[2]](#ref-2), [[10]](#ref-10), [[4]](#ref-4), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[18]](#ref-18), [[17]](#ref-17), [[13]](#ref-13), [[15]](#ref-15) and [[3]](#ref-3).
- M09, closed-loop-synthesis-feedback-modality. Inclusion rule: the closed-loop synthesizers of the M06 topic first public before 2017-08, plus those the target cites from outside the collection; designs compared: auditory feedback only, auditory plus a formant-plane cursor, a comparison of feedback conditions, a visual-only arm; non-speech continuous-control BCIs with sound feedback [[11]](#ref-11), [[5]](#ref-5) are outside the population and named as precedents. Slot-filled: 82 unique studies (M09); keyword match: 63 unique studies, plus 447 records found only by visual, audio-visual or audio-only feedback terms in the main text; 517 records, each included or excluded. Prior designs (of 6 classified, tier confirmed): auditory only 3 (usual design); feedback conditions compared 3 (within one participant 2, between groups 1); visual-only arm 0. Known-item recall 1.0 (2 of 2). Papers read at the passages cited: [[4]](#ref-4), [[6]](#ref-6), [[2]](#ref-2), [[9]](#ref-9), [[7]](#ref-7), [[8]](#ref-8).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Brumberg, J. S., Pitt, K. M., Burnison, J. D. “A Non-Invasive Brain-Computer Interface for Real-Time Speech Synthesis: The Importance of Multimodal Feedback.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2018, 26(4), 874-881. doi:[10.1109/TNSRE.2018.2808425](https://doi.org/10.1109/TNSRE.2018.2808425). Target. IEEE early access 21 February 2018; author manuscript PMC5906041. [wiki: pmc-5906041-kennedy](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5906041-kennedy/article.md) [wiki: doi-10.1109-tnsre.2018.2808425](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2018.2808425/article.md)
2. <a id="ref-2"></a>Guenther, F. H., Brumberg, J. S. “Brain-machine interfaces for real-time speech synthesis.” *Proc. 33rd Annual International Conference of the IEEE Engineering in Medicine and Biology Society (EMBC 2011)*, 2011, 5360-5363. doi:[10.1109/IEMBS.2011.6091326](https://doi.org/10.1109/IEMBS.2011.6091326). Prior; same group; Section III is a scalp-EEG closed-loop formant synthesizer driven by limb motor imagery, one user; not cited by the target. [wiki: pmc-3637898-guenther](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3637898-guenther/article.md)
3. <a id="ref-3"></a>Wairagkar, M., Card, N. S., Singer-Clark, T., Hou, X. “An instantaneous voice-synthesis neuroprosthesis.” *Nature*, 2025, 644(8075), 145-152. doi:[10.1038/s41586-025-09127-3](https://doi.org/10.1038/s41586-025-09127-3). Later; first public as bioRxiv preprint 10.1101/2024.08.14.607690; intracortical closed-loop voice synthesis. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/an-instantaneous-voice-synthesis-neuroprosthesis) [wiki: pmc-12369848-voice-synth-np](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voice-synth-np/article.md) [wiki: pmc-12369848-voicesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12369848-voicesynth/article.md) [wiki: doi-10.1038-s41586-025-09127-3](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41586-025-09127-3/article.md) [wiki: doi-10.1101-2024.08.14.607690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.08.14.607690/article.md) [wiki: pmc-11370360-instvoice](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11370360-instvoice/article.md)
4. <a id="ref-4"></a>Hands, G. L., Larson, E., Stepp, C. E. “Effects of augmentative visual training on audio-motor mapping.” *Human Movement Science*, 2014, 35, 145-155. doi:[10.1016/j.humov.2014.01.003](https://doi.org/10.1016/j.humov.2014.01.003). Prior; facial sEMG vowel synthesizer, audio-only vs audio-visual groups of 16; cited by the target.
5. <a id="ref-5"></a>Hinterberger, T., Neumann, N., Pham, M., Kübler, A., Grether, A., Hofmayer, N., et al. “A multimodal brain-based feedback and communication system.” *Experimental Brain Research*, 2004, 154(4), 521-526. doi:[10.1007/s00221-003-1690-3](https://doi.org/10.1007/s00221-003-1690-3). Prior; slow-cortical-potential BCI with auditory, visual and audio-visual arms; cited by the target.
6. <a id="ref-6"></a>Guenther, F. H., Brumberg, J. S., Wright, E. J., Nieto-Castanon, A., Tourville, J. A., Panko, M., et al. “A Wireless Brain-Machine Interface for Real-Time Speech Synthesis.” *PLoS ONE*, 2009, 4(12), e8218. doi:[10.1371/journal.pone.0008218](https://doi.org/10.1371/journal.pone.0008218). Prior; same group (Brumberg co-author); intracortical closed-loop formant synthesizer, one participant; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-wireless-brain-machine-interface-for-real-time-speech-synthesis) [wiki: doi-10.1371-journal.pone.0008218](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0008218/article.md) [wiki: pmc-2784218-wireless](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wireless/article.md) [wiki: pmc-2784218-wirelesssynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-2784218-wirelesssynth/article.md)
7. <a id="ref-7"></a>Berry, J., Kolb, A., North, C., Johnson, M. T. “Acoustic and kinematic characteristics of vowel production through a virtual vocal tract in dysarthria.” *Proc. Interspeech 2014*, 2014, 1588-1592. doi:[10.21437/Interspeech.2014-378](https://doi.org/10.21437/Interspeech.2014-378). Prior; EMA-driven vowel synthesizer with participant-controlled auditory feedback. [wiki: isca-berry14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-berry14_interspeech/article.md)
8. <a id="ref-8"></a>Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. “Real-time control of a DNN-based articulatory synthesizer for silent speech conversion: a pilot study.” *Proc. Interspeech 2015*, 2015, 2405-2409. doi:[10.21437/Interspeech.2015-520](https://doi.org/10.21437/Interspeech.2015-520). Prior; EMA closed loop, one speaker. [wiki: isca-bocquelet15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet15_interspeech/article.md) [wiki: isca-bocquelet15-dnnsynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet15-dnnsynth/article.md)
9. <a id="ref-9"></a>Bocquelet, F., Hueber, T., Girin, L., Savariaux, C., Yvert, B. “Real-Time Control of an Articulatory-Based Speech Synthesizer for Brain Computer Interfaces.” *PLOS Computational Biology*, 2016, 12(11), e1005119. doi:[10.1371/journal.pcbi.1005119](https://doi.org/10.1371/journal.pcbi.1005119). Prior; EMA closed loop during silent articulation; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-control-of-an-articulatory-based-speech-synthesizer-for-brain-computer-interfaces) [wiki: doi-10.1371-journal.pcbi.1005119](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pcbi.1005119/article.md)
10. <a id="ref-10"></a>Brumberg, J. S., Burnison, J. D., Pitt, K. M. “Using Motor Imagery to Control Brain-Computer Interfaces for Communication.” *Foundations of Augmented Cognition: Neuroergonomics and Operational Neuroscience (HCI International 2016), Lecture Notes in Computer Science 9743*, 2016, 14-25. doi:[10.1007/978-3-319-39955-3_2](https://doi.org/10.1007/978-3-319-39955-3_2). Prior; same group; offline EEG analysis of the formant decoder, three participants; not cited by the target.
11. <a id="ref-11"></a>Nijboer, F., Furdea, A., Gunst, I., Mellinger, J., McFarland, D. J., Birbaumer, N., et al. “An auditory brain-computer interface (BCI).” *Journal of Neuroscience Methods*, 2008, 167(1), 43-50. doi:[10.1016/j.jneumeth.2007.02.009](https://doi.org/10.1016/j.jneumeth.2007.02.009). Prior; sensorimotor-rhythm BCI, auditory vs visual feedback groups; cited by the target.
12. <a id="ref-12"></a>Gilbert, J. M., Gonzalez, J. A., Cheah, L. A. “Restoring speech following total removal of the larynx by a learned transformation from sensor data to acoustics.” *Journal of the Acoustical Society of America*, 2017, 141(3), EL307. doi:[10.1121/1.4978364](https://doi.org/10.1121/1.4978364). Prior; permanent-magnet articulography, offline evaluation simulating causal synthesis. [wiki: doi-10.1121-1.4978364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1121-1.4978364/article.md)
13. <a id="ref-13"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Later; sEEG closed-loop synthesis. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
14. <a id="ref-14"></a>Angrick, M., Luo, S., Rabbani, Q., Candrea, D. N. “Online speech synthesis using a chronically implanted brain-computer interface in an individual with ALS.” *Scientific Reports*, 2024, 14, 9617. doi:[10.1038/s41598-024-60277-2](https://doi.org/10.1038/s41598-024-60277-2). Later; ECoG closed-loop synthesis in a participant with ALS; first public as a medRxiv preprint. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/online-speech-synthesis-using-a-chronically-implanted-brain-computer-interface-in-an-individual-with) [wiki: doi-10.1038-s41598-024-60277-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-60277-2/article.md) [wiki: pmc-11053081-onlinesyn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11053081-onlinesyn/article.md) [wiki: pmc-11053081-als-ecog-synth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11053081-als-ecog-synth/article.md)
15. <a id="ref-15"></a>Herff, C., Diener, L., Angrick, M., Mugler, E. “Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices.” *Frontiers in Neuroscience*, 2019, 13, 1267. doi:[10.3389/fnins.2019.01267](https://doi.org/10.3389/fnins.2019.01267). Later; ECoG synthesis using only preceding frames, offline. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co) [wiki: doi-10.3389-fnins.2019.01267](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2019.01267/article.md) [wiki: pmc-6882773-b2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6882773-b2speech/article.md) [wiki: pmc-6882773-braintospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6882773-braintospeech/article.md)
16. <a id="ref-16"></a>Fels, S. S., Hinton, G. E. “Glove-TalkII: a neural-network interface which maps gestures to parallel formant speech synthesizer controls.” *IEEE Transactions on Neural Networks*, 1998, 9(1), 205-212. doi:[10.1109/72.655042](https://doi.org/10.1109/72.655042). Prior; hand-gesture control of a parallel formant synthesizer; not cited by the target.
17. <a id="ref-17"></a>Fels, S., Pritchard, R., Vatikiotis-Bateson, E. “Building a Portable Gesture-to-Audio/Visual Speech System.” *Proc. Auditory-Visual Speech Processing (AVSP) 2008*, 2008. <https://www.isca-archive.org/avsp_2008/fels08_avsp.html> Prior; GloveTalkII-based hand-gesture control of a formant synthesizer. [wiki: isca-fels08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-fels08_avsp/article.md)
18. <a id="ref-18"></a>Bocquelet, F., Hueber, T., Girin, L., Badin, P., Yvert, B. “Robust articulatory speech synthesis using deep neural networks for BCI applications.” *Proc. Interspeech 2014*, 2014, 2288-2292. doi:[10.21437/Interspeech.2014-449](https://doi.org/10.21437/Interspeech.2014-449). Prior; offline articulatory synthesis, the groundwork of the 2015 and 2016 closed loops. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-articulatory-speech-synthesis-using-deep-neural-networks-for-bci-applications) [wiki: isca-bocquelet14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bocquelet14_interspeech/article.md) [wiki: doi-10.21437-interspeech.2014-449](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2014-449/article.md)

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
- [`components/M09/closed-loop-synthesis-feedback-modality.csv`](../../components/M09/closed-loop-synthesis-feedback-modality.csv): M09 topic "closed-loop-synthesis-feedback-modality", every candidate paper with its decision (82 slot-filled, 63 pattern match, usual design in 3, 6 read in full)
- [`components/M13/causal-closed-loop-speech-synthesis.csv`](../../components/M13/causal-closed-loop-speech-synthesis.csv): M06 topic "causal-closed-loop-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 87 pattern match, usual design in 24, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Classification of Overt and Covert Speech for Near-Infrared Spectroscopy-Based Brain Computer Interface](../classification-of-overt-and-covert-speech-for-near-infrared-spectroscopy-based-brain-computer-interf/) (2018). First fNIRS attempt at six words (79-88%, chance 17%), but each word filled its own 30-s block and test windows came from the training blocks, so scores likely reflect blocks, not words.
- [Decoding Speech With Integrated Hybrid Signals Recorded From the Human Ventral Motor Cortex](../decoding-speech-with-integrated-hybrid-signals-recorded-from-the-human/) (2018). Hybrid unit/LFP/ECoG array and fused decoder are new among intracranial speech decoders but standard: whole-data selection (evaluation, behind); paired tests show no gain.
- [Decoding spoken phonemes from sensorimotor cortex with High-Density ECoG grids](../decoding-spoken-phonemes-from-sensorimotor-cortex-with-high-density-ecog-grids/) (2018). Spatiotemporal templates on HD-ECoG reuse the group's gesture decoder; the density claim is untested: standard. Voice-onset and rest anchoring confound the temporal gain.
- [Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features](../inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features/) (2018). Covariance tangent-space + RVM is new to imagined-speech EEG but beats only at-chance baselines; evaluation is behind: no test against chance, which 3 of 7 priors ran.
- [Real-time classification of auditory sentences using evoked cortical activity in humans](../real-time-classification-of-auditory-sentences-using-evoked-cortical-activity/) (2018). First online sentence classifier from brain signals, standard across signals; template and phone-scoring decoders standard; tests only re-identify ten training recordings.
- [Speech Recognition via fNIRS Based Brain Signals](../speech-recognition-via-fnirs-based-brain-signals/) (2018). Sensor, per-listener alignment and time-segment output are standard, the latter two following an earlier fMRI model; evaluation is behind: one hearing makes classes equal time.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

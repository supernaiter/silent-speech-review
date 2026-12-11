# Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity

Kinkini Bhadra, Anne-Lise Giraud, Silvia Marchesotti. bioRxiv preprint, 2023 (first public September 2023); Communications Biology 8, 271 (2025). DOI: [10.1101/2023.09.11.557181](https://doi.org/10.1101/2023.09.11.557181), [10.1038/s42003-025-07464-7](https://doi.org/10.1038/s42003-025-07464-7)

## Verdict

At publication, online binary syllable control averaged about 53% on day 1 and 59% on day 5 (Fig. 2b) [[1]](#ref-1), below the earlier online EEG yes-versus-no result of 69.3% over 12 participants, scored per 10-s trial rather than per sample [[2]](#ref-2); today the closest matched result is the same group's [concurrent] adaptive classifier on the same task and scorer, 55.7% [[3]](#ref-3). The contribution is the training protocol (M09), ahead as a first demonstration: none of the eight classifiable earlier closed-loop imagined-speech BCIs tested whether users improve across days (Appendix), and 11 of 15 participants here had positive learning slopes. The decoder (M03, M06) is standard. The strongest confound is articulation (M04): two facial EMG channels classified the offline calibration data better than 61 EEG channels (Results, p. 15). The reading of higher cross-validated accuracy on online-session data as feedback-enhanced neural discriminability is unsupported, because the visual feedback in those data is driven by the decoder output.

## Against the field, component by component

### M09 Presentation and feedback: multi-day closed-loop user training

**Usual approach:** Six of the eight classifiable earlier closed-loop imagined-speech BCIs run the loop on one or two days after offline calibration and report online accuracy [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5); two ran it on several days without a learning test, fNIRS yes/no thoughts over weeks [[6]](#ref-6) and single-neuron internal speech on three session days [[7]](#ref-7) (Appendix).

**State of the art:** On this task and scorer, an adaptive LDA classifier reached 55.7% against 52.3% static over two sessions ([concurrent], 2023) [[3]](#ref-3). Intracortically, online internal speech reached 79% over eight words in one of two participants [[7]](#ref-7).

Ahead as a first demonstration. Chaudhary et al. excluded a learning curve by design ("we cannot expect a learning curve characteristic of skill learning") [[6]](#ref-6). The closest earlier learning analysis, Nguyen et al., found user improvement with two speech-imagery classes among four, but within one 2-hour day [[5]](#ref-5); it is not cited, so the paper's statement that learning "has not been explored for imagined speech BCI-control" (Discussion, p. 16) holds only across days. Brumberg et al. trained an EEG speech-synthesis BCI over three sessions, but with limb motor imagery [[8]](#ref-8). The effect is modest: the margin above chance grows from about 3 to about 9 points (Fig. 2b)<!--calc-->, and v1 has no control group to separate learning from practice and daily recalibration; the [later] published version adds a discontinuous-feedback group of 10 [[9]](#ref-9).

### M04 Use-time action: imagined syllables under EMG monitoring

**Usual approach:** Earlier online EEG imagined-speech BCIs instruct participants not to move and at most remove EMG artifacts before scoring [[2]](#ref-2).

**State of the art:** This paper (2023) decodes the facial EMG with the same pipeline as a rival classifier (Results, p. 15).

Standard, and the check cuts against the offline evidence. Offline, EMG accuracy exceeded EEG accuracy (T14 = 2.2) and offline EEG accuracy improved across days (F1,59 = 9.35); the [later] published version reports that offline EMG accuracy improved too (F1,59 = 8.69) [[9]](#ref-9). The daily decoder is calibrated on these offline data (Methods, p. 4), and the authors concede possible subthreshold motor activity (Results, p. 15). Their defence rests on online data, where EEG beats EMG (T14 = -2.78) and only EEG improves (T59 = 4.21 against 1.6); with two channels on one side of the face (Methods, p. 4), that does not exclude articulatory contributions to the EEG features.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Instructed syllable imagery, kinesthetic focus | Instructed imagery of words or syllables | – | standard |
| M02 Training-only supervision | Cue label only | Cue label | – | standard |
| M03 Training and adaptation | Random forest re-fit daily on that day's offline trials | Per-session recalibration | [concurrent] adaptive LDA, 55.7% vs 52.3% static [[3]](#ref-3) | standard |
| M04 Use-time action | Imagined /fɔ/ and /gi/ with two facial EMG channels | Imagery by instruction, EMG artifacts removed | – | standard |
| M05 Sensors | 64-channel wet EEG, 512 Hz | Wet scalp EEG | – | standard |
| M06 Processing and decoding | Channel-by-frequency PSD, random forest | Spectral features, linear or kernel classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Binary class driving a battery gauge | Class label | – | standard |
| M09 Confirmation | Continuous battery feedback over five consecutive days | Of 8 earlier: loop on one or two days, no learning test (6) | [concurrent] 55.7%, same task and scorer [[3]](#ref-3) | ahead |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cued syllable | Cue | – | standard |
| M12 Evaluation | Per-sample match rate; cross-validation on online and offline data | Per-trial online accuracy | – | standard |
| M13 Device and cost | Lab, 15 healthy adults | Lab, healthy adults | – | standard |

## Where the claims outrun the evidence

- Feedback and discriminability: online-session accuracy exceeds offline accuracy (T14 = 8.3; Results, p. 10), read as feedback enhancing discriminability (Discussion, p. 16). The battery fills when the output matches the cue (Methods, p. 5), so a decoder biased towards one syllable makes the visual stimulus differ by class; gamma weights include posterior-occipital sites (Fig. 3c), where high-gamma power rises during control (Fig. S3). The [concurrent] follow-up shows the same gap with offline accuracy at chance, 50.4% against 53.9% [[3]](#ref-3).
- The headline changes between versions: v1 gives 55% to 70% as cross-validated accuracy on online data (Discussion, p. 16); the [later] version calls it "real-time BCI-control performance" [[9]](#ref-9), while Fig. 2b shows about 53% to 59%.
- The Abstract (p. 1) says non-invasive learning "can help predict the individual benefit from an invasive speech BCI"; the study has no intracranial data.
- The Conclusions (p. 17) recommend a pre-defined focal subset of regions, but no reduced-channel decoder is tested.

## What the field needs next

- M09: a sham or yoked-feedback group on the same five-day schedule.
- M04: bilateral multi-site facial EMG during calibration, with EMG-only decoding reported per day.
- M12: online-session accuracy recomputed without occipital channels and on feedback-balanced trials.

## Questions for the authors

- What were per-participant daily scores against a per-participant chance threshold, and how many of the 11 improvers ended above it?
- How were samples scored after the battery filled before the 5-s timeout?
- Why did the bonus criterion change from online performance (v1) to offline accuracy (published version)?

## Appendix: literature search

Window: prior = first public before 2023-03; [concurrent] 2023-03 to 2024-03 (target first public 2023-09, bioRxiv v1); [later] after 2024-03.

- M09, imagined-speech-closed-loop-multi-day-user-training. Inclusion rule: human closed-loop BCIs (online, real-time or closed-loop with feedback to the user) whose control action is imagined, covert, inner or internal speech, including thinking yes/no answers, any signal type; versions and repeated reports of one experiment counted once. Excluded: offline decoders, reviews and theses summarising others' online work, perception or evoked-potential paradigms, attempted or overt speech control (Guenther et al. 2009), and limb motor imagery driving a speech synthesizer [[8]](#ref-8), the last two as boundary cases. Design compared: closed-loop operation on three or more separate days with the user's change in online performance across days as the tested outcome. Slot-filled: 82 unique studies; keyword match: 70 unique studies (study records with imagined-speech and online terms), plus 40 records found only by the same co-occurrence in the paper itself and 1 from an earlier topic table; 123 records, each included or excluded. Prior population: 10 unique studies, 8 in the collection (Leuthardt et al. 2011; Chaudhary et al. 2017 [[6]](#ref-6); Sereshkeh et al. 2017, EEG [[2]](#ref-2); Sereshkeh et al., fNIRS; Nguyen et al. 2019 [[5]](#ref-5); Angrick et al. 2021; Moon and Chau 2022 [[4]](#ref-4); Wandelt et al. 2022 [[7]](#ref-7)) and 2 outside it, unclassified (Yoo et al. 2004; Gallegos-Ayala et al. 2014). Prior designs (of 8 classified, screened study by study): closed loop on one or two days, no across-day learning test, 6; three or more days without a learning test, 2; three or more days with an across-day learning test, 0. [Concurrent]: Wu et al. [[3]](#ref-3). State of the art on the same task and scorer: [[3]](#ref-3), 55.7%. Same-group priors: 0. Recall sample: 30 records checked at the matching passage, none with the compared design. Known-item recall 0.88 (7 of 8). Papers read: [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[4]](#ref-4), [[8]](#ref-8) and [[3]](#ref-3) at the passages cited.

## References

Numbered by first citation. BibTeX in the same order and keys: [learning-to-operate-an-imagined-speech-brain-computer-interface-involves-the-spatial-and-frequency-tu.bib](learning-to-operate-an-imagined-speech-brain-computer-interface-involves-the-spatial-and-frequency-tu.bib).

1. <a id="ref-1"></a>Bhadra, K., Giraud, A., Marchesotti, S. “Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity.” *bioRxiv*, 2023. doi:[10.1101/2023.09.11.557181](https://doi.org/10.1101/2023.09.11.557181). Target. bioRxiv v1, posted 13 September 2023. [wiki: biorxiv-2023.09.11.557181](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2023.09.11.557181/article.md)
2. <a id="ref-2"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; Chapter 4 is the online EEG yes/no study (Sereshkeh et al., Int. J. Neural Syst. 27(8), 2017, doi 10.1142/S0129065717500332), cited by the target. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
3. <a id="ref-3"></a>Wu, S., Bhadra, K., Giraud, A., Marchesotti, S. “Adaptive LDA classifier enhances real-time control of an EEG Brain-computer interface for imagined-speech decoding.” *bioRxiv*, 2023. doi:[10.1101/2023.12.12.571206](https://doi.org/10.1101/2023.12.12.571206). Concurrent; same group and syllable task; published in Brain Sciences 14(3):196, 2024 (10.3390/brainsci14030196). [concurrent] [wiki: doi-10.1101-2023.12.12.571206](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.12.12.571206/article.md) [wiki: doi-10.3390-brainsci14030196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci14030196/article.md) [wiki: pmc-10968180-adaptlda](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10968180-adaptlda/article.md)
4. <a id="ref-4"></a>Moon, J., Chau, T. “Online decoding of covert speech based on the passive perception of speech.” *bioRxiv*, 2022. doi:[10.1101/2022.11.13.516334](https://doi.org/10.1101/2022.11.13.516334). Prior; online ternary covert-speech EEG BCI, one online session; not cited by the target. [wiki: doi-10.1101-2022.11.13.516334](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.11.13.516334/article.md) [wiki: oa-W7132988407](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W7132988407/article.md)
5. <a id="ref-5"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI.” *PLoS ONE*, 2019, 14(3), e0212620. doi:[10.1371/journal.pone.0212620](https://doi.org/10.1371/journal.pone.0212620). Prior; online-feedback EEG BCI with two speech-imagery and two motor-imagery classes, user improvement within one day; not cited by the target (the group's 2017 offline study is). [wiki: doi-10.1371-journal.pone.0212620](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0212620/article.md)
6. <a id="ref-6"></a>Chaudhary, U., Xia, B., Silvoni, S., Cohen, L. G., Birbaumer, N. “Brain-Computer Interface-Based Communication in the Completely Locked-In State.” *PLoS Biology*, 2017, 15(1), e1002593. doi:[10.1371/journal.pbio.1002593](https://doi.org/10.1371/journal.pbio.1002593). Prior; yes/no thought fNIRS BCI with feedback over weeks; not cited by the target. [wiki: pmc-5283652-clisfnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5283652-clisfnirs/article.md)
7. <a id="ref-7"></a>Wandelt, S. K., Bjånes, D. A., Pejsa, K., Lee, B., Liu, C., Andersen, R. A. “Representation of internal speech by single neurons in human supramarginal gyrus.” *Nature Human Behaviour*, 2024, 8, 1136-1149. doi:[10.1038/s41562-024-01867-y](https://doi.org/10.1038/s41562-024-01867-y). Prior; first public as a medRxiv preprint (10.1101/2022.11.02.22281775), cited by the target in that form. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/representation-of-internal-speech-by-single-neurons-in-human-supramarginal-gyrus) [wiki: doi-10.1038-s41562-024-01867-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41562-024-01867-y/article.md) [wiki: pmc-11199147-internalsmg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11199147-internalsmg/article.md)
8. <a id="ref-8"></a>Brumberg, J. S., Pitt, K. M., Burnison, J. D. “A Non-Invasive Brain-Computer Interface for Real-Time Speech Synthesis: The Importance of Multimodal Feedback.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2018, 26(5), 874-881. doi:[10.1109/TNSRE.2018.2808425](https://doi.org/10.1109/TNSRE.2018.2808425). Prior; three-session EEG training of a speech synthesizer driven by limb motor imagery; boundary case, not cited by the target. [wiki: doi-10.1109-tnsre.2018.2808425](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2018.2808425/article.md)
9. <a id="ref-9"></a>Bhadra, K., Giraud, A., Marchesotti, S. “Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity.” *Communications Biology*, 2025, 8, 271. doi:[10.1038/s42003-025-07464-7](https://doi.org/10.1038/s42003-025-07464-7). Published version of the target; adds a discontinuous-feedback group of 10 participants. [later] [wiki: doi-10.1038-s42003-025-07464-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-025-07464-7/article.md) [wiki: pmc-11842755-bcilearn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11842755-bcilearn/article.md) [wiki: pmc-11842755-bcilearning](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11842755-bcilearning/article.md) [wiki: pmc-pmc11842755](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11842755/article.md)

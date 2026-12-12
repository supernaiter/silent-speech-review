# Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity

Kinkini Bhadra, Anne-Lise Giraud, Silvia Marchesotti. bioRxiv preprint, 2023 (first public September 2023); Communications Biology 8, 271 (2025). DOI: [10.1101/2023.09.11.557181](https://doi.org/10.1101/2023.09.11.557181), [10.1038/s42003-025-07464-7](https://doi.org/10.1038/s42003-025-07464-7)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Instructed syllable imagery, kinesthetic focus | Instructed imagery of words or syllables |  | ● Standard (Calibration trials recorded each day.) |
| M02 Teacher signal | Cue label only | Cue label |  | ● Standard (No audio or articulatory targets.) |
| M03 Train / calibrate | Random forest re-fit daily on that day's offline trials | Per-session recalibration |  | ● Standard (Adaptive decoding left to later work.) |
| M04 Use-time act | Imagined /fɔ/ and /gi/ with two facial EMG channels | Imagery by instruction, EMG artifacts removed |  | ● Standard (Offline, EMG decodes better than EEG.) |
| M05 Sensing | 64-channel wet EEG, 512 Hz | Wet scalp EEG |  | ● Standard (Shielded room.) |
| M06 Decoding | Channel-by-frequency PSD, random forest | Spectral features, linear or kernel classifier |  | ● Standard (Binary.) |
| M07 Runtime aids | None | None |  | – Not applicable (Binary task.) |
| M08 Output | Binary class driving a battery gauge | Class label |  | ● Standard (No text or speech output.) |
| M09 Confirmation | Continuous battery feedback over five consecutive days | Of 8 earlier: loop on one or two days, no learning test | 6 of 8,995 | ▲ Ahead (Across-day learning test; none of 8 earlier (Appendix).) |
| M10 Correction | None | None |  | – Not applicable (No correction step.) |
| M11 Eval reference | Cued syllable | Cue |  | ● Standard (Compliance checked only by EMG.) |
| M12 Evaluation | Per-sample match rate; cross-validation on online and offline data | Per-trial online accuracy |  | ● Standard (Online-session cross-validation confounded by feedback.) |
| M13 Hardware & limits | Lab, 15 healthy adults | Lab, healthy adults |  | ● Standard (No patients.) |

</details>

## Verdict

At publication, online binary syllable control averaged about 53% on day 1 and 59% on day 5, scored per sample (Fig. 2b) [[1]](#ref-1), below the 2017 online EEG yes-versus-no result of 69.3% over 12 participants, scored per 10-s trial [[2]](#ref-2), [[3]](#ref-3); today no later result on this task and scorer exceeds it, and the closest, the same group's [concurrent] adaptive classifier, averaged 55.7% over two sessions [[4]](#ref-4). The contribution is the training protocol (M09), ahead by design: none of eight classified earlier closed-loop imagined-speech BCIs, of ten (two unclassified), tested whether users improve across days (Appendix), and 11 of 15 participants here had positive learning slopes. The decoder (M03, M06) is standard. The strongest confound is articulation (M04): two facial EMG channels classified the offline calibration data better than 61 EEG channels (Results, p. 15). Higher accuracy on online-session data does not show feedback-enhanced discriminability, since decoder-driven feedback is in those data.

## Against the field, component by component

### M09 Presentation and feedback: multi-day closed-loop user training

**Usual approach:** Six of the eight classified earlier closed-loop imagined-speech BCIs run the loop on one or two days [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6); two ran it on several days without a learning test, fNIRS yes/no thoughts over weeks [[7]](#ref-7) and single-neuron internal speech on three session days [[8]](#ref-8) (Appendix).

**State of the art:** On this task and scorer, an adaptive LDA classifier reached 55.7% against 52.3% static over two sessions ([concurrent], 2023) [[4]](#ref-4). The strongest closed-loop imagined-speech decoding now is intracortical: real-time inner-speech sentences at 24%, 14% and 33% word error rate on a 50-word vocabulary in three participants ([later], 2025) [[9]](#ref-9).

Ahead by design. Chaudhary et al. excluded a learning curve ("we cannot expect a learning curve characteristic of skill learning") [[7]](#ref-7). The closest earlier learning analysis, Nguyen et al., found user improvement with two speech-imagery classes among four, but within one 2-hour day [[6]](#ref-6); it is not cited, so the paper's statement that learning "has not been explored for imagined speech BCI-control" (Discussion, p. 16) holds only across days. Brumberg et al. trained an EEG speech-synthesis BCI over three sessions, but with limb motor imagery [[10]](#ref-10). Moon and Chau's 75.3% is ternary with a rest class [[5]](#ref-5). The effect is modest: the margin above chance grows from about 3 to about 9 points (Fig. 2b)<!--calc-->, and v1 has no control group to separate learning from practice and daily recalibration; the [later] published version adds a discontinuous-feedback group of 10 [[11]](#ref-11).

### M04 Use-time action: imagined syllables under EMG monitoring

**Usual approach:** Earlier online EEG imagined-speech BCIs instruct participants not to move and at most remove EMG artifacts before scoring [[3]](#ref-3).

**State of the art:** A preregistered surface-EMG study "failed to discriminate inner speech phonetic content" at group level (2020) [[12]](#ref-12); here two channels decode the imagery above chance and beat EEG offline, pointing to articulation.

Standard, and the check cuts against the paper. Offline, EMG accuracy exceeded EEG accuracy (T14 = 2.2) and offline EEG accuracy improved across days (F1,59 = 9.35); the [later] version reports that offline EMG accuracy improved too (F1,59 = 8.69) [[11]](#ref-11). The daily decoder is calibrated on these offline data (Methods, p. 4); the authors concede possible subthreshold motor activity (Results, p. 15). Their defence rests on online data, where EEG beats EMG (T14 = -2.78) and only EEG improves (T59 = 4.21 against 1.6); two channels on one side of the face (Methods, p. 4) do not exclude articulatory contributions to the EEG features.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Instructed syllable imagery, kinesthetic focus | Instructed imagery of words or syllables | – | standard |
| M02 Training-only supervision | Cue label only | Cue label | – | standard |
| M03 Training and adaptation | Random forest re-fit daily on that day's offline trials | Per-session recalibration | [concurrent] adaptive LDA, 55.7% vs 52.3% static [[4]](#ref-4) | standard |
| M04 Use-time action | Imagined /fɔ/ and /gi/ with two facial EMG channels | Imagery by instruction, EMG artifacts removed | Group-level surface-EMG decoding of inner speech failed (2020) [[12]](#ref-12) | standard |
| M05 Sensors | 64-channel wet EEG, 512 Hz | Wet scalp EEG | – | standard |
| M06 Processing and decoding | Channel-by-frequency PSD, random forest | Spectral features, linear or kernel classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Binary class driving a battery gauge | Class label | – | standard |
| M09 Confirmation | Continuous battery feedback over five consecutive days | Of 8 earlier: loop on one or two days, no learning test (6) | [concurrent] 55.7%, same task and scorer [[4]](#ref-4); [later] intracortical inner-speech sentences [[9]](#ref-9) | ahead |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cued syllable | Cue | – | standard |
| M12 Evaluation | Per-sample match rate; cross-validation on online and offline data | Per-trial online accuracy | – | standard |
| M13 Device and cost | Lab, 15 healthy adults | Lab, healthy adults | – | standard |

## Where the claims outrun the evidence

- Feedback: online-session accuracy exceeds offline accuracy (T14 = 8.3; Results, p. 10), read as feedback enhancing discriminability (Discussion, p. 16). The battery fills when the output matches the cue (Methods, p. 5), so a decoder biased towards one syllable makes the visual stimulus differ by class; gamma weights include posterior-occipital sites (Fig. 3c), where high-gamma power rises during control (Fig. S3).
- The headline changes between versions: v1 gives 55% to 70% as cross-validated accuracy on online data (Discussion, p. 16); the [later] version calls it "real-time BCI-control performance" [[11]](#ref-11), while Fig. 2b shows about 53% to 59%.
- The Discussion (p. 16) says day-1 performance was below chance in most participants, but Fig. 2a shows a minority below 50% and Fig. 2b a day-1 mean near 53%.
- The Abstract (p. 1) says non-invasive learning "can help predict the individual benefit from an invasive speech BCI"; the study has no intracranial data.

## What the field needs next

- M09: a sham-feedback group on the same five-day schedule.
- M04: bilateral facial EMG during calibration, decoded per day.
- M12: online-session accuracy without occipital channels.

## Questions for the authors

- What were per-participant daily scores against a per-participant chance threshold, and how many of the 11 improvers ended above it?
- v1 bases the bonus on daily performance without naming the measure (Methods, p. 5); the published version names offline accuracy. Which measure decided bonuses as run?

## Appendix: literature search

Window: prior = first public before 2023-03; [concurrent] 2023-03 to 2024-03 (target first public 2023-09, bioRxiv v1); [later] after 2024-03.

- M09, imagined-speech-closed-loop-multi-day-user-training. Inclusion rule: human closed-loop BCIs (online, real-time or closed-loop with feedback to the user) whose control action is imagined, covert, inner or internal speech, including thinking yes/no answers, any signal type; versions and repeated reports of one experiment counted once. Excluded: offline decoders, reviews and theses summarising others' online work, perception or evoked-potential paradigms, attempted or overt speech control (Guenther et al. 2009), and limb motor imagery driving a speech synthesizer [[10]](#ref-10), the last two as boundary cases. Design compared: closed-loop operation on three or more separate days with the user's change in online performance across days as the tested outcome. Slot-filled: 82 unique studies; keyword match: 70 unique studies (study records with imagined-speech and online terms), plus 40 records found only by the same co-occurrence in the paper itself and 1 from an earlier topic table; 123 records, each included or excluded. Prior population: 10 unique studies, 8 in the collection (Leuthardt et al. 2011; Chaudhary et al. 2017 [[7]](#ref-7); Sereshkeh et al. 2017, EEG [[3]](#ref-3); Sereshkeh et al., fNIRS; Nguyen et al. 2019 [[6]](#ref-6); Angrick et al. 2021; Moon and Chau 2022 [[5]](#ref-5); Wandelt et al. 2022 [[8]](#ref-8)) and 2 outside it, unclassified (Yoo et al. 2004; Gallegos-Ayala et al. 2014). Prior designs (of 8 classified, screened study by study): closed loop on one or two days, no across-day learning test, 6; three or more days without a learning test, 2; three or more days with an across-day learning test, 0. [Concurrent]: Wu et al. [[4]](#ref-4). [Later] and named: Kunz et al., online inner-speech sentence decoding, intracortical [[9]](#ref-9). State of the art on the same task and scorer: [[4]](#ref-4), 55.7%. Same-group priors: 0. Recall sample: 30 records checked at the matching passage, none with the compared design. Known-item recall 0.88 (7 of 8). Papers read: [[3]](#ref-3), [[12]](#ref-12), [[9]](#ref-9), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5), [[10]](#ref-10) and [[4]](#ref-4) at the passages cited.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Bhadra, K., Giraud, A., Marchesotti, S. “Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity.” *bioRxiv*, 2023. doi:[10.1101/2023.09.11.557181](https://doi.org/10.1101/2023.09.11.557181). Target. bioRxiv v1, posted 13 September 2023. [wiki: biorxiv-2023.09.11.557181](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2023.09.11.557181/article.md)
2. <a id="ref-2"></a>Sereshkeh, A. R., Trott, R., Bricout, A., Chau, T. “Online EEG Classification of Covert Speech for Brain-Computer Interfacing.” *International Journal of Neural Systems*, 2017, 27(8), 1750033. doi:[10.1142/S0129065717500332](https://doi.org/10.1142/S0129065717500332). Prior; online EEG yes vs no 69.3%, 12 participants; cited by the target. Passages quoted from the thesis version [sereshkeh2018hybrid].
3. <a id="ref-3"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; thesis whose Chapter 4 reproduces the online EEG yes/no study [sereshkeh2017online]; used for the cited passages. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
4. <a id="ref-4"></a>Wu, S., Bhadra, K., Giraud, A., Marchesotti, S. “Adaptive LDA classifier enhances real-time control of an EEG Brain-computer interface for imagined-speech decoding.” *bioRxiv*, 2023. doi:[10.1101/2023.12.12.571206](https://doi.org/10.1101/2023.12.12.571206). Concurrent; same group and syllable task; published in Brain Sciences 14(3):196, 2024 (10.3390/brainsci14030196). [concurrent] [wiki: doi-10.1101-2023.12.12.571206](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.12.12.571206/article.md) [wiki: doi-10.3390-brainsci14030196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci14030196/article.md) [wiki: pmc-10968180-adaptlda](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10968180-adaptlda/article.md)
5. <a id="ref-5"></a>Moon, J., Chau, T. “Online decoding of covert speech based on the passive perception of speech.” *bioRxiv*, 2022. doi:[10.1101/2022.11.13.516334](https://doi.org/10.1101/2022.11.13.516334). Prior; online ternary covert-speech EEG BCI, one online session; not cited by the target. [wiki: doi-10.1101-2022.11.13.516334](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.11.13.516334/article.md) [wiki: oa-W7132988407](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W7132988407/article.md)
6. <a id="ref-6"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI.” *PLoS ONE*, 2019, 14(3), e0212620. doi:[10.1371/journal.pone.0212620](https://doi.org/10.1371/journal.pone.0212620). Prior; online-feedback EEG BCI with two speech-imagery and two motor-imagery classes, user improvement within one day; not cited by the target (the group's 2017 offline study is). [wiki: doi-10.1371-journal.pone.0212620](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0212620/article.md)
7. <a id="ref-7"></a>Chaudhary, U., Xia, B., Silvoni, S., Cohen, L. G., Birbaumer, N. “Brain-Computer Interface-Based Communication in the Completely Locked-In State.” *PLoS Biology*, 2017, 15(1), e1002593. doi:[10.1371/journal.pbio.1002593](https://doi.org/10.1371/journal.pbio.1002593). Prior; yes/no thought fNIRS BCI with feedback over weeks; not cited by the target. [wiki: pmc-5283652-clisfnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5283652-clisfnirs/article.md)
8. <a id="ref-8"></a>Wandelt, S. K., Bjånes, D. A., Pejsa, K., Lee, B., Liu, C., Andersen, R. A. “Representation of internal speech by single neurons in human supramarginal gyrus.” *Nature Human Behaviour*, 2024, 8, 1136-1149. doi:[10.1038/s41562-024-01867-y](https://doi.org/10.1038/s41562-024-01867-y). Prior; first public as a medRxiv preprint (10.1101/2022.11.02.22281775), cited by the target in that form. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/representation-of-internal-speech-by-single-neurons-in-human-supramarginal-gyrus) [wiki: doi-10.1038-s41562-024-01867-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41562-024-01867-y/article.md) [wiki: pmc-11199147-internalsmg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11199147-internalsmg/article.md)
9. <a id="ref-9"></a>Kunz, E. M., Abramovich Krasa, B., Kamdar, F., Avansino, D., et al. “Inner speech in motor cortex and implications for speech neuroprostheses.” *Cell*, 2025. doi:[10.1016/j.cell.2025.06.015](https://doi.org/10.1016/j.cell.2025.06.015). Later; bioRxiv preprint 10.1101/2024.10.04.616375 (Representation of verbal thought in motor cortex and implications for speech neuroprostheses). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/inner-speech-in-motor-cortex-and-implications-for-speech-neuroprostheses) [wiki: doi-10.1016-j.cell.2025.06.015](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.cell.2025.06.015/article.md) [wiki: doi-10.1101-2024.10.04.616375](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2024.10.04.616375/article.md) [wiki: cell-40816265-innersp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cell-40816265-innersp/article.md) [wiki: pmc-12360486-inner-motor](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-inner-motor/article.md) [wiki: pmc-12360486-innercell](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innercell/article.md) [wiki: pmc-12360486-innermtrcx](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12360486-innermtrcx/article.md)
10. <a id="ref-10"></a>Brumberg, J. S., Pitt, K. M., Burnison, J. D. “A Noninvasive Brain-Computer Interface for Real-Time Speech Synthesis: The Importance of Multimodal Feedback.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2018, 26(5), 874-881. doi:[10.1109/TNSRE.2018.2808425](https://doi.org/10.1109/TNSRE.2018.2808425). Prior; three-session EEG training of a speech synthesizer driven by limb motor imagery; boundary case, not cited by the target. [wiki: doi-10.1109-tnsre.2018.2808425](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2018.2808425/article.md)
11. <a id="ref-11"></a>Bhadra, K., Giraud, A., Marchesotti, S. “Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity.” *Communications Biology*, 2025, 8, 271. doi:[10.1038/s42003-025-07464-7](https://doi.org/10.1038/s42003-025-07464-7). Published version of the target; adds a discontinuous-feedback group of 10 participants. [later] [wiki: doi-10.1038-s42003-025-07464-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-025-07464-7/article.md) [wiki: pmc-11842755-bcilearn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11842755-bcilearn/article.md) [wiki: pmc-11842755-bcilearning](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11842755-bcilearning/article.md) [wiki: pmc-pmc11842755](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-pmc11842755/article.md)
12. <a id="ref-12"></a>Nalborczyk, L., Grandchamp, R., Koster, E. H. W., Perrone-Bertolotti, M., Lœvenbruck, H. “Can we decode phonetic features in inner speech using surface electromyography?.” *PLoS ONE*, 2020, 15(5), e0233282. doi:[10.1371/journal.pone.0233282](https://doi.org/10.1371/journal.pone.0233282). Prior; preregistered surface-EMG classification of inner-speech phonetic content; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/can-we-decode-phonetic-features-in-inner-speech-using-surface-electromyography) [wiki: doi-10.1371-journal.pone.0233282](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0233282/article.md)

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
- [`components/M09/imagined-speech-closed-loop-multi-day-user-training.csv`](../../components/M09/imagined-speech-closed-loop-multi-day-user-training.csv): M09 topic "imagined-speech-closed-loop-multi-day-user-training", every candidate paper with its decision (82 slot-filled, 70 pattern match, usual design in 6, 7 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A high-performance neuroprosthesis for speech decoding and avatar control](../a-high-performance-neuroprosthesis-for-speech-decoding-and-avatar-control/) (2023). Text, voice and avatar from ECoG in one participant hold as a demonstration; sensor and decoder are standard, and an LM trained on the test pool inflates the text result.
- [A high-performance speech neuroprosthesis](../a-high-performance-speech-neuroprosthesis/) (2023). First online large-vocabulary decoder of attempted speech: 23.8% WER on 125,000 words, one participant; the same design now reaches 2.5%. Its credit to spiking resolution is untested.
- [BrainTalker: Low-Resource Brain-to-Speech Synthesis with Transfer Learning using Wav2Vec 2.0](../braintalker-low-resource-brain-to-speech-synthesis-with-transfer-learning-using-wav2vec-2-0/) (2023). No shared benchmark: 0.90 correlation on 13 mel bins from one patient, not comparable to earlier 0.69; first frozen speech-pretrained front end on raw ECoG, but its benefit is within error bars.
- [Cross-Modal Mutual Learning for Cued Speech Recognition](../cross-modal-mutual-learning-for-cued-speech-recognition/) (2023). First recogniser for Mandarin cued speech (9.7% character error, one cuer); on French (24.9% vs 20.37% earlier) and British English it trails earlier results the paper leaves out.
- [Cuing Without Sharing: A Federated Cued Speech Recognition Framework via Mutual Knowledge Distillation](../cuing-without-sharing-a-federated-cued-speech-recognition-framework-via-mutual-knowledge-distillatio/) (2023). Lowest error on the Mandarin four-cuer cued speech set when published (14.8% vs 24.5%), since superseded; first federated cued speech recogniser, but plain federated averaging already reached 17.8%.
- [Decoding and synthesizing tonal language speech from brain activity](../decoding-and-synthesizing-tonal-language-speech-from-brain-activity/) (2023). Separate tone and syllable streams are standard: tone sub-networks and recognize-then-synthesize exist in earlier interfaces. Synthesis evaluation is behind: no decoder-level null.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

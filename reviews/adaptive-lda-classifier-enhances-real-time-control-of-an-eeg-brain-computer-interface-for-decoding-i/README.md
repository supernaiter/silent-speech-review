# Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables

Shizhe Wu, Kinkini Bhadra, Anne-Lise Giraud, Silvia Marchesotti. Brain Sciences 14(3):196, 2024 (first public December 2023 as a bioRxiv preprint). DOI: [10.3390/brainsci14030196](https://doi.org/10.3390/brainsci14030196), [10.1101/2023.12.12.571206](https://doi.org/10.1101/2023.12.12.571206)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Instructed syllable imagery, kinesthetic focus; 90 calibration trials per session | Instructed imagery of words or syllables |  | ● Standard (Same calibration in both sessions.) |
| M02 Teacher signal | Cue label only | Cue label |  | ● Standard (No audio or articulatory targets.) |
| M03 Train / calibrate | LDA means and inverse covariance updated after every new trial pair, fixed coefficients from replay of earlier data | Retrained or updated between blocks, runs or sessions | 5 of 8 | ● Standard (Recursive update taken from motor-imagery work; update needs the cue. Earlier 69.3% yes/no is per 10-s trial, a different measure.) |
| M04 Use-time act | Imagined /fɔ/ and /gi/, no movement by instruction | Imagery by instruction |  | ● Standard (No articulatory monitoring reported.) |
| M05 Sensing | 64-channel wet EEG, 512 Hz, 61 channels used | Wet scalp EEG |  | ● Standard (Lab system.) |
| M06 Decoding | Channel-by-frequency PSD (1-70 Hz), binary LDA | Spectral features, linear classifier |  | ● Standard (No feature selection.) |
| M07 Runtime aids | None | None |  | – Not applicable (Binary task.) |
| M08 Output | Binary class probability driving a battery gauge | Class label |  | ● Standard (Two classes.) |
| M09 Confirmation | Continuous battery feedback, one session per decoder | Feedback after each trial or continuous |  | ● Standard (Feedback depends on cue match.) |
| M10 Correction | None | None |  | – Not applicable (No correction step.) |
| M11 Eval reference | Cued syllable | Cue |  | ● Standard (Cue as ground truth.) |
| M12 Evaluation | Counterbalanced online comparison of adaptive and static decoders, 20 participants, sessions 3 weeks apart | One decoder configuration reported online | 8 of 8 | ▲ Ahead (Design routine in motor-imagery BCIs; individual-coefficient result is in-sample.) |
| M13 Hardware & limits | Lab, shielded room, healthy adults; data not public | Lab, healthy adults |  | ● Standard (No patients.) |

</details>

## Verdict

At publication no earlier online binary imagined-speech EEG study shared this paper's measure: 55.7% adaptive against 52.3% static is the share of 500-ms windows matching the cue on trials of up to 5 s (Fig. 4a) [[1]](#ref-1), while the 2017 yes-versus-no system reached 69.3% scored once per 10-s trial [[2]](#ref-2), [[3]](#ref-3); today no later online binary result in the comparison set changes this. The decoder change (M03) is standard: five of eight classified earlier closed-loop imagined-speech BCIs already retrained or updated their decoder between blocks, runs or sessions, four of them from labelled online-phase data (Appendix) [[4]](#ref-4). The evaluation (M12) is ahead by design: none of those eight compared an adaptive and a fixed decoder online in the same users (Appendix). Both sessions' calibration data cross-validated at chance (static 50.4%, adaptive 49.7%; Results, Sec. 3.2.2), and the gain was never set against retraining between blocks [[3]](#ref-3). The claim that individually tuned coefficients help every participant (Discussion) rests on selection and scoring on the same data (Methods, Sec. 2.6.3).

## Against the field, component by component

### M03 Training and adaptation: recursive LDA update after every trial

**Usual approach:** Five of the eight classified earlier closed-loop imagined-speech BCIs retrained or updated the decoder between blocks, runs or sessions, four from labelled online-phase data [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4) and one from new open-loop training sessions [[7]](#ref-7); three kept it fixed [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10) (Appendix). Here the LDA means and inverse covariance are updated after every new trial pair (Methods, Sec. 2.3.2).

**State of the art:** The only earlier online binary imagined-speech EEG figure, 69.3% (2017) [[3]](#ref-3), scores one decision per 10-s answer, not a per-window rate; the same group's [concurrent] five-day static study reached about 59% per window by day 5 (2023, Fig. 2b) [[11]](#ref-11).

Standard. No earlier study in the Appendix updates after every trial, but the recursive rule is the motor-imagery method the paper cites (Methods, Eq. 4 and 5), and Nguyen et al. already ran an adaptive decoder over two speech-imagery and two motor-imagery classes, updated every run [[4]](#ref-4). The paper states that it "shows for the first time the effectiveness of using an adaptive classification approach to improve BCI control based on imagined speech from surface EEG" (Conclusions); that holds for the demonstrated effect (M12), not for adaptation. It cites Nguyen et al.'s 2018 offline study but not their 2019 online one, nor Moon and Chau [[10]](#ref-10). Read from Fig. 2b of [[11]](#ref-11), five days of user training with a static decoder added roughly 6 points per window in another cohort, a gain of the same order as the 3.4 points from adaptation here<!--calc-->.

### M12 Evaluation: adaptive versus fixed decoder online

**Usual approach:** All eight classified earlier closed-loop imagined-speech BCIs report one decoder configuration online, with no fixed-decoder control in the same users (Appendix) [[4]](#ref-4), [[10]](#ref-10).

**State of the art:** No online adaptive-versus-fixed test for imagined speech precedes this one (2023; Appendix): 55.7% against 52.3%, T19 = 2.99, d = 0.67, a gain in 15 of 20 participants, no change from first to second session (53.3% against 54.7%, p = 0.3), and the gain held in both order groups (Results, Sec. 3.2.1).

Ahead by design for imagined speech; the counterbalanced comparison is routine in the motor-imagery BCIs the paper cites (Introduction, Sec. 1.2). Sessions are at least 3 weeks apart and the coefficients came from other participants, so the main test is out of sample. Two secondary results are not. The Study 1 gain, 60.1% against 55.1% (Fig. 3d), uses a pair chosen on the same 75 datasets (Methods, Sec. 2.5). The conclusion that "individualizing the UC parameters improved PA in all participants" (Discussion) is undone by construction: each participant's pair is the best of the 15 by 15 grid on that participant's own two sessions (Methods, Sec. 2.6.3), and the group pair is in that grid, so the chosen value cannot fall below it<!--calc-->. The 62.2% (Fig. 6d) is an in-sample upper bound; the authors grant that it "remains to be established in real-time control settings" (Discussion).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Instructed syllable imagery, kinesthetic focus; 90 calibration trials per session | Instructed imagery of words or syllables | – | standard |
| M02 Training-only supervision | Cue label only | Cue label | – | standard |
| M03 Training and adaptation | LDA means and inverse covariance updated after every new trial pair, fixed coefficients from replay of earlier data | Retrained or updated between blocks, runs or sessions (5) | – | standard |
| M04 Use-time action | Imagined /fɔ/ and /gi/, no movement by instruction | Imagery by instruction | – | standard |
| M05 Sensors | 64-channel wet EEG, 512 Hz, 61 channels used | Wet scalp EEG | – | standard |
| M06 Processing and decoding | Channel-by-frequency PSD (1-70 Hz), binary LDA | Spectral features, linear classifier | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Binary class probability driving a battery gauge | Class label | – | standard |
| M09 Confirmation | Continuous battery feedback, one session per decoder | Feedback after each trial or continuous | – | standard |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cued syllable | Cue | – | standard |
| M12 Evaluation | Counterbalanced online comparison of adaptive and static decoders, 20 participants, sessions 3 weeks apart | One decoder configuration reported online (8) | – (no earlier online comparison for imagined speech; Appendix) | ahead |
| M13 Device and cost | Lab, shielded room, healthy adults; data not public | Lab, healthy adults | – | standard |

## Where the claims outrun the evidence

- "An adaptive classifier shortens the training time and favors the development of multi-class BCIs" (Conclusions): both sessions used the same 90 calibration trials (Methods, Sec. 2.3.2) and the task was binary.
- The update needs the cue label (Methods, Sec. 2.3.2), which free communication does not supply; the authors point to unsupervised classifiers (Discussion).
- The battery fills only when the output matches the cue (Methods, Sec. 2.3.2), so a biased decoder makes the visual stimulus differ by class, which a decoder refit on online windows can learn.

## What the field needs next

- M03: per-trial updating against block-wise retraining on the same online data [[3]](#ref-3).
- M12: individual coefficients chosen on one session and tested online in a later one.

## Questions for the authors

- How many online trials, and so how many decoder updates, did each session contain?
- What was online per-trial accuracy in each session?
- How were the grid limits chosen, and does the online gain hold at neighbouring pairs?

## Appendix: literature search

Window: prior = first public before 2023-06; [concurrent] 2023-06 to 2024-06 (target first public 2023-12, bioRxiv v1); [later] after 2024-06.

- M03, imagined-speech-closed-loop-decoder-adaptation. Inclusion rule: human closed-loop BCIs (online, real-time or closed-loop with feedback to the user) whose control action is imagined, covert, inner or internal speech, any signal type; excluded: offline decoders, reviews, perception or evoked-potential paradigms, attempted or overt speech control, and limb motor imagery driving a speech synthesizer; versions and repeated reports of one experiment counted once. Designs compared: decoder fixed during closed-loop use; retrained or updated between blocks, runs or sessions, from labelled online-phase data or new training sessions; parameters updated recursively within the session after every trial. Slot-filled: 1,526 unique studies (all topics); keyword match: 70 unique studies (study records with imagined-speech and online terms), plus 40 records found only by the same co-occurrence in the main text and 1 known item from an earlier topic table; 123 records, each included or excluded. No candidate was first public between 2023-03 and 2023-06. Prior population: 11 unique studies, 8 in the collection (Leuthardt et al. 2011 [[8]](#ref-8); Chaudhary et al. 2017 [[7]](#ref-7); Sereshkeh et al. 2017, EEG [[2]](#ref-2), [[3]](#ref-3); Sereshkeh et al. 2018, fNIRS [[5]](#ref-5); Nguyen et al. 2019 [[4]](#ref-4); Angrick et al. 2021 [[9]](#ref-9); Moon and Chau 2022 [[10]](#ref-10); Wandelt et al. 2022 [[6]](#ref-6)) and 3 outside it, unclassified (Yoo et al. 2004; Gallegos-Ayala et al. 2014; Kaongoen et al. 2022, cited by the target). Prior designs (of 8 classified, screened study by study, tier confirmed): fixed 3; updated between blocks, runs or sessions 5 (usual design; 4 from labelled online-phase data); recursive update after every trial 0. [Concurrent]: Bhadra et al., same group, the target's Study 1 data [[11]](#ref-11). Same-group priors: 0. Earlier online binary imagined-speech EEG result: 69.3%, one decision per 10-s trial [[3]](#ref-3), not the per-window measure of the target. Recall sample: 30 records checked at the matching passage, none a further prior closed-loop imagined-speech BCI. Known-item recall 0.88 (7 of 8). Papers read at the passages cited: [[3]](#ref-3), [[5]](#ref-5), [[4]](#ref-4), [[6]](#ref-6), [[9]](#ref-9), [[8]](#ref-8), [[10]](#ref-10), [[7]](#ref-7) and [[11]](#ref-11).
- M12, imagined-speech-online-adaptive-vs-fixed-decoder-comparison. Inclusion rule and population as for M03. Design compared: an online comparison of an adaptive and a fixed decoder in the same users, in counterbalanced sessions. Slot-filled: 1,526 unique studies (M03 records); keyword match: 70 unique studies; 123 records decided. Prior designs (of 8 classified, tier confirmed): one decoder configuration online 8 (usual design); adaptive-versus-fixed online comparison 0. Deciding priors read: [[4]](#ref-4) (adaptive decoder, no fixed arm), [[3]](#ref-3) (block-wise retraining, no comparison), [[10]](#ref-10) and [[6]](#ref-6). Known-item recall 0.88 (7 of 8).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wu, S., Bhadra, K., Giraud, A., Marchesotti, S. “Adaptive LDA Classifier Enhances Real-Time Control of an EEG Brain-Computer Interface for Decoding Imagined Syllables.” *Brain Sciences*, 2024, 14(3), 196. doi:[10.3390/brainsci14030196](https://doi.org/10.3390/brainsci14030196). Target. First public as bioRxiv preprint 10.1101/2023.12.12.571206, posted 13 December 2023. [wiki: doi-10.3390-brainsci14030196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-brainsci14030196/article.md) [wiki: doi-10.1101-2023.12.12.571206](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.12.12.571206/article.md) [wiki: pmc-10968180-adaptlda](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10968180-adaptlda/article.md)
2. <a id="ref-2"></a>Sereshkeh, A. R., Trott, R., Bricout, A., Chau, T. “Online EEG Classification of Covert Speech for Brain-Computer Interfacing.” *International Journal of Neural Systems*, 2017, 27(8), 1750033. doi:[10.1142/S0129065717500332](https://doi.org/10.1142/S0129065717500332). Prior; online EEG yes vs no 69.3%, 12 participants; cited by the target. Passages quoted from the thesis version [sereshkeh2018hybrid].
3. <a id="ref-3"></a>Rezazadeh Sereshkeh, A. “Development of a Hybrid Brain-Computer Interface Based on Imagined Speech Using Electroencephalography and Near-Infrared Spectroscopy.” *PhD thesis, University of Toronto*, 2018. <http://hdl.handle.net/1807/97898> Prior; thesis whose Chapter 4 reproduces the online EEG yes/no study [sereshkeh2017online]; used for the cited passages. [wiki: oa-W3088488915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3088488915/article.md)
4. <a id="ref-4"></a>Nguyen, C. H., Karavas, G. K., Artemiadis, P. “Adaptive multi-degree of freedom Brain Computer Interface using online feedback: Towards novel methods and metrics of mutual adaptation between humans and machines for BCI.” *PLoS ONE*, 2019, 14(3), e0212620. doi:[10.1371/journal.pone.0212620](https://doi.org/10.1371/journal.pone.0212620). Prior; adaptive online EEG BCI with two speech-imagery and two motor-imagery classes, decoder updated every run; not cited by the target. [wiki: doi-10.1371-journal.pone.0212620](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1371-journal.pone.0212620/article.md)
5. <a id="ref-5"></a>Rezazadeh Sereshkeh, A., Yousefi, R., Wong, A. T., Chau, T. “Online classification of imagined speech using functional near-infrared spectroscopy signals.” *Journal of Neural Engineering*, 2019, 16(1), 016005. doi:[10.1088/1741-2552/aae4b9](https://doi.org/10.1088/1741-2552/aae4b9). arXiv:[1809.00395](https://arxiv.org/abs/1809.00395). Prior; online ternary fNIRS imagined-speech BCI, classifier retrained after each block; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/online-classification-of-imagined-speech-using-functional-near-infrared-spectroscopy-signals) [wiki: arxiv-1809.00395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.00395/article.md)
6. <a id="ref-6"></a>Wandelt, S. K., Bjånes, D. A., Pejsa, K., Lee, B., Liu, C., Andersen, R. A. “Representation of internal speech by single neurons in human supramarginal gyrus.” *Nature Human Behaviour*, 2024, 8, 1136-1149. doi:[10.1038/s41562-024-01867-y](https://doi.org/10.1038/s41562-024-01867-y). Prior; first public as a medRxiv preprint (10.1101/2022.11.02.22281775); classifier retrained after each online run. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/representation-of-internal-speech-by-single-neurons-in-human-supramarginal-gyrus) [wiki: doi-10.1038-s41562-024-01867-y](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41562-024-01867-y/article.md) [wiki: pmc-11199147-internalsmg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11199147-internalsmg/article.md)
7. <a id="ref-7"></a>Chaudhary, U., Xia, B., Silvoni, S., Cohen, L. G., Birbaumer, N. “Brain-Computer Interface-Based Communication in the Completely Locked-In State.” *PLoS Biology*, 2017, 15(1), e1002593. doi:[10.1371/journal.pbio.1002593](https://doi.org/10.1371/journal.pbio.1002593). Prior; yes/no thought fNIRS BCI, classifier trained per session; not cited by the target. [wiki: pmc-5283652-clisfnirs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5283652-clisfnirs/article.md)
8. <a id="ref-8"></a>Leuthardt, E. C., Gaona, C., Sharma, M., Szrama, N., Roland, J., Freudenberg, Z., et al. “Using the electrocorticographic speech network to control a brain-computer interface in humans.” *Journal of Neural Engineering*, 2011, 8(3), 036004. doi:[10.1088/1741-2560/8/3/036004](https://doi.org/10.1088/1741-2560/8/3/036004). Prior; ECoG cursor control by imagined phonemes, decoder fixed after a one-minute training period. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/using-the-electrocorticographic-speech-network-to-control-a-brain-computer-interface-in-humans) [wiki: doi-10.1088-1741-2560-8-3-036004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2560-8-3-036004/article.md) [wiki: pmc-3701859-ecognetwork](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3701859-ecognetwork/article.md)
9. <a id="ref-9"></a>Angrick, M., Ottenhoff, M. C., Diener, L., Ivucic, D., Ivucic, G., Goulis, S., et al. “Real-time synthesis of imagined speech processes from minimally invasive recordings of neural activity.” *Communications Biology*, 2021, 4, 1055. doi:[10.1038/s42003-021-02578-0](https://doi.org/10.1038/s42003-021-02578-0). Prior; closed-loop sEEG synthesis, decoder trained on the first open-loop run and fixed. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/real-time-synthesis-of-imagined-speech-processes-from-minimally-invasive-recordings-of-neural-activi) [wiki: doi-10.1038-s42003-021-02578-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42003-021-02578-0/article.md) [wiki: pmc-8460739-realtimesynth](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8460739-realtimesynth/article.md)
10. <a id="ref-10"></a>Moon, J., Chau, T. “Online decoding of covert speech based on the passive perception of speech.” *bioRxiv*, 2022. doi:[10.1101/2022.11.13.516334](https://doi.org/10.1101/2022.11.13.516334). Prior; online ternary covert-speech EEG BCI, decoder fixed during the online blocks; not cited by the target. [wiki: doi-10.1101-2022.11.13.516334](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.11.13.516334/article.md) [wiki: oa-W7132988407](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W7132988407/article.md)
11. <a id="ref-11"></a>Bhadra, K., Giraud, A., Marchesotti, S. “Learning to operate an imagined speech Brain-Computer Interface involves the spatial and frequency tuning of neural activity.” *bioRxiv*, 2023. doi:[10.1101/2023.09.11.557181](https://doi.org/10.1101/2023.09.11.557181). Concurrent; same group, the target Study 1 data (five days, static decoder); published in Communications Biology 8:271, 2025. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-to-operate-an-imagined-speech-brain-computer-interface-involves-the-spatial-and-frequency-tu) [wiki: biorxiv-2023.09.11.557181](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/biorxiv-2023.09.11.557181/article.md)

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
- [`components/M03/imagined-speech-closed-loop-decoder-adaptation.csv`](../../components/M03/imagined-speech-closed-loop-decoder-adaptation.csv): M03 topic "imagined-speech-closed-loop-decoder-adaptation", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/imagined-speech-online-adaptive-vs-fixed-decoder-comparison.csv`](../../components/M12/imagined-speech-online-adaptive-vs-fixed-decoder-comparison.csv): M12 topic "imagined-speech-online-adaptive-vs-fixed-decoder-comparison", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A bilingual speech neuroprosthesis driven by cortical articulatory representations shared between languages](../a-bilingual-speech-neuroprosthesis-driven-by-cortical-articulatory-representations-shared-between-languages/) (2024). Language chosen by competing language-model scores and cross-language pretraining are standard: one participant, test phrases inside the LM corpus, hand-picked transfer set.
- [A brain-to-text framework of decoding natural tonal sentences](../a-brain-to-text-framework-of-decoding-natural-tonal-sentences/) (2024). With a concurrent sEEG preprint, first character-level decoding of Mandarin sentences from brain implants (14-25% word error), but the language model includes the test sentences.
- [A neural speech decoding framework leveraging deep learning and speech synthesis](../a-neural-speech-decoding-framework-leveraging-deep-learning-and-speech-synthesis/) (2024). Differentiable-synthesizer decoding and autoencoder guidance are standard: the group posted both in 2021. New: 48 participants, mostly low-density grids; no listener test.
- [ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals](../adt-network-a-novel-nonlinear-method-for-decoding-speech-envelopes-from-eeg-signals/) (2024). Below the best earlier envelope decoder: r 0.168 beats HappyQuokka only after its subject conditioner is removed (0.159; 0.185 as designed); the anticausal mask helps but the code does not enforce it.
- [An Accurate and Rapidly Calibrating Speech Neuroprosthesis](../an-accurate-and-rapidly-calibrating-speech-neuroprosthesis/) (2024). Lowest online large-vocabulary error of any speech neuroprosthesis, then and now: 2.5% WER, with 248 h of home use, in one participant. Rapid calibration is a cross-study claim.
- [Brain-to-Text Decoding with Context-Aware Neural Representations and Large Language Models](../brain-to-text-decoding-with-context-aware-neural-representations-and-large-language-models/) (2024). Best Brain-to-Text '24 result when posted (5.77% word error vs 8.93%), now passed (5.01%). Diphone outputs help; most of the lead comes from an LLM merging ten decoders, an earlier idea.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

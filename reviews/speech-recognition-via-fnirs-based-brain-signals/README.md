# Speech Recognition via fNIRS Based Brain Signals

Liu, Y., Ayaz, H. · Frontiers in Neuroscience · 2018 · [doi:10.3389/fnins.2018.00695](https://doi.org/10.3389/fnins.2018.00695)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive listening | No training-time action |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Slice-position labels | Class labels |  | ● Standard (No auxiliary supervision.) |
| M03 Train / calibrate | GCCA or SRM filters | Own-listener training | 8 of 15 | ● Standard (Per-listener alignment as in an earlier fMRI shared response model; filters need the test listener's own data.) |
| M04 Use-time act | Listening, stories heard once | Listening |  | ● Standard (Unchanged.) |
| M05 Sensing | fNIRS, 37 prefrontal and parietal locations | Scalp EEG | 9 of 15 | ● Standard (fNIRS heard-speech classification predates it.) |
| M06 Decoding | PCA and logistic regression | Closed-set classifier |  | ● Standard (Unchanged.) |
| M07 Runtime aids | None (closed class set) | – |  | – Not applicable (No lexicon in a slice classifier.) |
| M08 Output | Which 50 s half or 25 s quarter | Content class | 8 of 15 | ● Standard (Time segment of one heard presentation, as in an earlier fMRI study.) |
| M09 Confirmation | None | – |  | – Not applicable (Offline analysis.) |
| M10 Correction | None | – |  | – Not applicable (Offline analysis.) |
| M11 Eval reference | Playback timing | Stimulus timing |  | ● Standard (Unchanged.) |
| M12 Evaluation | One hearing; slices as classes | Repeated content trials | 9 of 15 | ▼ Behind (Class equals time; no short-separation channels or non-speech condition.) |
| M13 Hardware & limits | Two laboratory fNIRS systems, offline | Laboratory recording |  | ● Standard (25 to 50 s windows, as the authors concede.) |

</details>

## Verdict

Liu and Ayaz [[1]](#ref-1) decode heard speech: 19 listeners heard two English stories once under prefrontal and parietal fNIRS, and a classifier trained on other listeners names which 50 s half or 25 s quarter of a 100 s segment was playing; audio is only the stimulus. Against 15 earlier non-invasive heard-speech decoders (Appendix), the sensor (M05), per-listener alignment (M03) and time-segment output (M08) are standard, the latter two taken from an earlier fMRI shared response model [[2]](#ref-2); the evaluation (M12) is behind. GCCA lifts binary accuracy from 63.2% to 74.7%, but the four-class gain (38.0% to 43.6%) is not significant and SRM matches it (43.8%). "First evidence" holds only for which story part was heard: heard English and non-English speech categories were classified from fNIRS in 2016 [[3]](#ref-3). The strongest confound: each story was heard once and classes are consecutive slices, so any listener-shared slow signal, scalp blood flow or arousal included, scores as content.

## Against the field, component by component

### M05 Sensors: fNIRS for heard speech

**Usual approach:** Of 15 earlier heard-speech decoders from non-invasive recordings (pattern match, each study classified, Appendix), 9 use scalp EEG, 4 fMRI, 1 MEG and 1 fNIRS. The paper reuses the authors' listening data: 37 of 40 prefrontal and parietal locations, no temporal cortex.

**State of the art:** [later] (2025) high-density diffuse optical tomography: 26.7 ± 4.5% (mean ± SEM) among 32 slices of 15 s (chance 3.13%), three participants, templates and test from separate viewings of audiovisual clips [[4]](#ref-4). The paper's 43.6% over four 25 s classes is 1.7 times chance against 8.5 (inference), but single hearing against repetition is no like-for-like gap.

Hong and Santosa classified English speech, non-English speech and two non-speech sounds from fNIRS in 18 listeners, 46.17% over four classes (chance 25%) as the group restated it in [later] 2021 [[5]](#ref-5). Verdict: standard: a departure from the scalp-EEG norm, but fNIRS classification of heard speech categories predates it.

### M03 Calibration: cross-listener spatial filters

**Usual approach:** 8 of the 15 train on each listener's own data; 4 use other listeners: disjoint subject groups with trial averaging [[6]](#ref-6), pooled participants [[7]](#ref-7), leave-one-subject-out [[8]](#ref-8), and a shared response model that aligns each listener, a held-out one included, before matching 18 s segments [[2]](#ref-2); 3 are unresolved (Appendix).

**State of the art:** [later] (2023) one MEG and EEG model across participants with a per-participant layer reaches 41.3% top-1 [[9]](#ref-9).

The binary gain of 11.5 points, 18% relative (inference), is significant; the four-class gain is not, and no GCCA-SRM difference is significant (§Results). For a "new subject not in the pool" (§Abstract) the filters are fit on that listener's own data for the other eight segments of the same stories (Fig. 2), as in the earlier model. Verdict: standard.

### M08 Output: time segment of a known story

**Usual approach:** 8 of the 15 output a content class, 5 the attended talker or location, 1 a sound category, and 1 a time segment of one heard presentation, an audio-only film among its data [[2]](#ref-2) (Appendix).

**State of the art:** [later] (2023) identification of the heard 3 s segment among more than 1,000 candidates from MEG, 41.3% top-1 against a random model below 1% top-10 [[9]](#ref-9).

The title promises recognition, yet a slice label names only parts of stories the training listeners heard; seven heard words [[10]](#ref-10) were content classes. Verdict: standard.

### M12 Evaluation: class definition and test partition

**Usual approach:** 9 of the 15 present content-defined classes as repeated trials, 7 scored on single trials, as with 70 trials per syllable class [[7]](#ref-7); the two Suppes studies score trial averages [[6]](#ref-6); one defines classes by time position (Appendix).

**State of the art:** [later] (2025) optical decoding with test trials from a separate viewing of the same clips [[4]](#ref-4).

With one hearing, class equals time; the authors name single hearing as a limit (§Discussion). Physiological interference such as the Mayer wave meets a 0.01 to 0.1 Hz band-pass alone, with no short-separation channels and no non-speech condition (§Methods). K = 74, all components, was the default (§Results). Verdict: behind the best comparable work: at least three earlier decoders score repeated content-defined trials, best Brandmeyer et al. on single trials [[7]](#ref-7).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening | No training-time action | – | standard |
| M02 Training-only supervision | Slice-position labels | Class labels | – | standard |
| M03 Training and adaptation | GCCA or SRM filters | Own-listener training (pattern match 8) | [[9]](#ref-9) (2023): one model across participants, 41.3% top-1 | standard |
| M04 Use-time action | Listening, stories heard once | Listening | – | standard |
| M05 Sensors | fNIRS, 37 prefrontal and parietal locations | Scalp EEG (pattern match 9) | [[4]](#ref-4) (2025): 26.7%, 32 slices of 15 s (chance 3.13%) | standard |
| M06 Processing and decoding | PCA and logistic regression | Closed-set classifier | – | standard |
| M07 Lexicon and LM | None (closed class set) | – | – | not applicable |
| M08 Output | Which 50 s half or 25 s quarter | Content class (pattern match 8) | [[9]](#ref-9) (2023): 41.3% top-1 among >1,000 segments of 3 s | standard |
| M09 Confirmation | None | – | – | not applicable |
| M10 Correction | None | – | – | not applicable |
| M11 Reference construction | Playback timing | Stimulus timing | – | standard |
| M12 Evaluation | One hearing; slices as classes | Repeated content trials (pattern match 9) | [[4]](#ref-4) (2025): separate test viewing | behind |
| M13 Device and cost | Two laboratory fNIRS systems, offline | Laboratory recording | – | standard |

## Where the claims outrun the evidence

- "The first evidence that perceived speech can be identified" from fNIRS (§Abstract): see M05 [[3]](#ref-3).
- "A new subject not in the pool" (§Abstract) needs that listener's data on the same stories (Fig. 2).
- GCCA is "better than" no filtering (§Discussion) on both tasks; see M03 and §Results.
- Channels are 34 × 2 = 74 (§Methods) and 37 × 2 = 74 (§Results).
- The authors note 900 s from one day and that 25 to 50 s windows do not suit most prostheses (§Discussion).

## What the field needs next

- M12: repeated hearings tested on a held-out repetition and an unheard story, with a reversed-speech control and short-separation channels.
- M05: high-density optodes over temporal cortex with simultaneous EEG on the same slices.
- M03: alignment fit on a separate calibration stimulus, with spread over fold splits.

## Questions for the authors

- Which data gave the normalization mean and standard deviation?
- How many random 10-fold partitions were run, with what spread?
- Was K chosen outside the test folds?

## Appendix: literature search

One population serves all four topics. Window: prior before 2018-04; [concurrent] 2018-04 to 2019-04 (target first public 2018-10); [later] after. Same-group decoder priors: 0; the data come from the authors' 2017 speaker-listener coupling study [[11]](#ref-11) (§Methods), which has no decoder.

- M05, perceived-speech-noninvasive-decoding-sensor (new). Inclusion rule: decoders that classify or identify heard speech (words, syllables, sentences, stories, speech categories, time segments of a heard narrative, or the attended talker or stream) from scalp EEG, MEG, fMRI or fNIRS, scored on single trials, segments or trial averages; production, imagery, reading and lip-reading tasks, analyses without a decoder, envelope tracking used only to predict intelligibility, non-speech sounds only and reviews excluded; versions count once. Counts: 7,329 unique studies slot-filled for M05; 581 unique studies pattern match; every study first public up to 2019-04 classified, five added by citation tracking and title search: 15 prior unique studies, 3 [concurrent]. Sensors: scalp EEG 9 (among them [[12]](#ref-12)), fMRI 4, MEG 1, fNIRS 1 [[3]](#ref-3); [concurrent] fNIRS 1 [[13]](#ref-13). Read: [[5]](#ref-5), [[2]](#ref-2), [[4]](#ref-4).
- M03, perceived-speech-noninvasive-cross-listener-training (new). Inclusion rule: as for M05. Counts: 1,526 slot-filled; 581 pattern match; 15 prior. Own-listener training 8; other listeners 4; learned per-listener alignment 1; unresolved 3. The published cross-subject pooled-training table is not reused: it spans all signals and production tasks without dated decisions, and its pre-2018 heard-speech members are in this population. Read: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2), [[9]](#ref-9).
- M08, perceived-speech-noninvasive-decoder-output (new). Inclusion rule: as for M05. Counts: 3,268 slot-filled; 581 pattern match; 15 prior. Content class 8; attended talker, stream or location 5; sound category 1; time segment of one presentation 1. Read: [[10]](#ref-10), [[2]](#ref-2), [[9]](#ref-9).
- M12, perceived-speech-noninvasive-class-definition-and-test-partition (new). Inclusion rule: as for M05. Counts: 6,960 slot-filled; 581 pattern match; 15 prior. Repeated content-defined trials 9 (7 single-trial); attended-stream labels 5; time-segment classes 1. Read: [[7]](#ref-7), [[6]](#ref-6), [[10]](#ref-10), [[2]](#ref-2), [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, Y., Ayaz, H. “Speech Recognition via fNIRS Based Brain Signals.” *Frontiers in Neuroscience*, 2018, 12, 695. doi:[10.3389/fnins.2018.00695](https://doi.org/10.3389/fnins.2018.00695). Target. [wiki: pmc-6189799-fnirsspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6189799-fnirsspeech/article.md) [wiki: pmc-6189799-fnirs-speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6189799-fnirs-speech/article.md) [wiki: doi-10.3389-fnins.2018.00695](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnins.2018.00695/article.md)
2. <a id="ref-2"></a>Chen, P., Chen, J., Yeshurun, Y., Hasson, U., Haxby, J. V., Ramadge, P. J. “A Reduced-Dimension fMRI Shared Response Model.” *Advances in Neural Information Processing Systems 28*, 2015. <https://papers.nips.cc/paper/2015/hash/b3967a0e938dc2a6340e258630febd5a-Abstract.html> Prior; shared response model, 18 s time segments of held-out subjects, audio-only movie among the datasets (M03, M08, M12).
3. <a id="ref-3"></a>Hong, K., Santosa, H. “Decoding four different sound-categories in the auditory cortex using functional near-infrared spectroscopy.” *Hearing Research*, 2016, 333, 157-166. doi:[10.1016/j.heares.2016.01.009](https://doi.org/10.1016/j.heares.2016.01.009). Prior; fNIRS classification of heard sound categories including English and non-English speech (M05); result as restated in [[5]](#ref-5).
4. <a id="ref-4"></a>Tripathy, K., Markow, Z. E., Fogarty, M., Schroeder, M. L., Svoboda, A. M., Eggebrecht, A. T., et al. “Multisensory naturalistic decoding with high-density diffuse optical tomography.” *Neurophotonics*, 2025, 12(1), 015002. doi:[10.1117/1.NPh.12.1.015002](https://doi.org/10.1117/1.NPh.12.1.015002). Later; state of the art for hemodynamic segment identification (M05, M08, M12). [later] [wiki: pmc-11755382-hddot](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11755382-hddot/article.md)
5. <a id="ref-5"></a>Yoo, S., Santosa, H., Kim, C., Hong, K. “Decoding Multiple Sound-Categories in the Auditory Cortex by Neural Networks: An fNIRS Study.” *Frontiers in Human Neuroscience*, 2021, 15, 636191. doi:[10.3389/fnhum.2021.636191](https://doi.org/10.3389/fnhum.2021.636191). Later; same group, restates the 2016 four-class fNIRS sound-category result (M05). [later] [wiki: pmc-8113416-fnirssoundcat](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8113416-fnirssoundcat/article.md)
6. <a id="ref-6"></a>Suppes, P., Han, B., Epelboim, J., Lu, Z. “Invariance between subjects of brain wave representations of language.” *Proceedings of the National Academy of Sciences*, 1999, 96(22), 12953-12958. doi:[10.1073/pnas.96.22.12953](https://doi.org/10.1073/pnas.96.22.12953). Prior; deciding prior for M03, M08 and M12. [wiki: pmc-23179-invariance](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-23179-invariance/article.md)
7. <a id="ref-7"></a>Brandmeyer, A., Farquhar, J. D. R., McQueen, J. M., Desain, P. W. M. “Decoding Speech Perception by Native and Non-Native Speakers Using Single-Trial Electrophysiological Data.” *PLoS ONE*, 2013, 8(7), e68261. doi:[10.1371/journal.pone.0068261](https://doi.org/10.1371/journal.pone.0068261). Prior; heard-syllable classes with repeated trials (M12). [wiki: pmc-3708957-native](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-3708957-native/article.md)
8. <a id="ref-8"></a>Haghighi, M., Moghadamfalahi, M., Akcakaya, M., Shinn-Cunningham, B. G., Erdogmus, D. “A Graphical Model for Online Auditory Scene Modulation Using EEG Evidence for Attention.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2017, 25(11), 1970-1977. doi:[10.1109/TNSRE.2017.2712419](https://doi.org/10.1109/TNSRE.2017.2712419). Prior; leave-one-subject-out attended-talker classifier (M03). [wiki: pmc-5681401-attnmodel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5681401-attnmodel/article.md)
9. <a id="ref-9"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Later; state of the art for heard-speech segment identification across participants (M03, M08). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
10. <a id="ref-10"></a>Suppes, P., Lu, Z., Han, B. “Brain wave recognition of words.” *Proceedings of the National Academy of Sciences*, 1997, 94(26), 14965-14969. doi:[10.1073/pnas.94.26.14965](https://doi.org/10.1073/pnas.94.26.14965). Prior; heard-word classes with repeated trials (M08, M12). [wiki: pmc-25146-brainwave](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-25146-brainwave/article.md)
11. <a id="ref-11"></a>Liu, Y., Piazza, E. A., Simony, E., Shewokis, P. A., Onaral, B., Hasson, U., et al. “Measuring speaker–listener neural coupling with functional near infrared spectroscopy.” *Scientific Reports*, 2017, 7, 43293. doi:[10.1038/srep43293](https://doi.org/10.1038/srep43293). Same group; source of the listening data; inter-subject coupling analysis without a decoder.
12. <a id="ref-12"></a>O'Sullivan, J. A., Power, A. J., Mesgarani, N., Rajaram, S., Foxe, J. J., Shinn-Cunningham, B. G., et al. “Attentional Selection in a Cocktail Party Environment Can Be Decoded from Single-Trial EEG.” *Cerebral Cortex*, 2015, 25(7), 1697-1706. doi:[10.1093/cercor/bht355](https://doi.org/10.1093/cercor/bht355). Prior; cited by the target for 89% attended-story identification (M05).
13. <a id="ref-13"></a>Dai, B., Chen, C., Long, Y., Zheng, L., Zhao, H., Bai, X., et al. “Neural mechanisms for selectively tuning in to the target speaker in a naturalistic noisy situation.” *Nature Communications*, 2018, 9, 2405. doi:[10.1038/s41467-018-04819-z](https://doi.org/10.1038/s41467-018-04819-z). Concurrent; fNIRS attended-speaker prediction (M05). [concurrent] [wiki: doi-10.1038-s41467-018-04819-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-018-04819-z/article.md)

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
- [`components/M03/perceived-speech-noninvasive-cross-listener-training.csv`](../../components/M03/perceived-speech-noninvasive-cross-listener-training.csv): M03 topic "perceived-speech-noninvasive-cross-listener-training", every candidate paper with its decision (1526 slot-filled, 581 pattern match, usual design in 8, 5 read in full)
- [`components/M05/perceived-speech-noninvasive-decoding-sensor.csv`](../../components/M05/perceived-speech-noninvasive-decoding-sensor.csv): M05 topic "perceived-speech-noninvasive-decoding-sensor", every candidate paper with its decision (7329 slot-filled, 581 pattern match, usual design in 9, 3 read in full)
- [`components/M08/perceived-speech-noninvasive-decoder-output.csv`](../../components/M08/perceived-speech-noninvasive-decoder-output.csv): M08 topic "perceived-speech-noninvasive-decoder-output", every candidate paper with its decision (3268 slot-filled, 581 pattern match, usual design in 8, 3 read in full)
- [`components/M12/perceived-speech-noninvasive-class-definition-and-test-partition.csv`](../../components/M12/perceived-speech-noninvasive-class-definition-and-test-partition.csv): M12 topic "perceived-speech-noninvasive-class-definition-and-test-partition", every candidate paper with its decision (6960 slot-filled, 581 pattern match, usual design in 9, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Decoding spoken phonemes from sensorimotor cortex with High-Density ECoG grids](../decoding-spoken-phonemes-from-sensorimotor-cortex-with-high-density-ecog-grids/) (2018). Spatiotemporal templates on HD-ECoG (M06, M05) reuse the group's gesture decoder; the density claim is untested: standard. Voice-onset and rest anchoring confound the temporal gain.
- [Inferring imagined speech using EEG signals: a new approach using Riemannian manifold features](../inferring-imagined-speech-using-eeg-signals-a-new-approach-using-riemannian-manifold-features/) (2018). Covariance tangent-space + RVM (M06) is new to imagined-speech EEG but beats only at-chance baselines; evaluation is behind: no test against chance, which 3 of 7 priors ran.
- [Real-time classification of auditory sentences using evoked cortical activity in humans](../real-time-classification-of-auditory-sentences-using-evoked-cortical-activity/) (2018). First online sentence classifier from brain signals (M13), standard across signals; template and phone-scoring decoders (M06) standard; tests only re-identify ten training recordings.
- [A Novel Task-Oriented Text Corpus in Silent Speech Recognition and its Natural Language Generation Construction Method](../a-novel-task-oriented-text-corpus-in-silent-speech-recognition-and-its-natural-language-generation-construction-method/) (2019). Needs-oriented prompt text (M11) is behind: designed, phoneme-balanced patient corpora with recognition results predate it. The claimed SSR gain has no test set or numbers (M12).
- [Decoding Imagined Speech using Wavelet Features and Deep Neural Networks](../decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks/) (2019). Channel-as-sample DNN with a vote (M06) is standard: no ablation, shared with the group's [concurrent] ref. [10]. Evaluation (M12) is behind: no chance, spread or separate selection data.
- [Generating Natural, Intelligible Speech From Brain Activity in Motor, Premotor, and Inferior Frontal Cortices](../generating-natural-intelligible-speech-from-brain-activity-in-motor-premotor-and-inferior-frontal-co/) (2019). Unit selection (M06) and own-voice concatenation (M08) are standard: an EMG design new to ECoG, never compared on its folds; 4-choice test (M12) on 30 best words; naturalness unmeasured.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

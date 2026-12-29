# Inner Speech Recognition Using EEG Signals with Reservoir Computing

Arie Rachmad Syulistyo, Yuichiro Tanaka, Hakaru Tamukoh. International Journal of Activity and Behavior Computing 2025(2), 1-19, 2025. DOI: [10.60401/ijabc.117](https://doi.org/10.60401/ijabc.117)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued silent repetition of six command words | Silent repetition of a cued word or command |  | ● Standard |
| M02 Teacher signal | Command labels only | Class labels only |  | ● Standard |
| M03 Train / calibrate | Random 90/10 trial split, five repeats | Per-participant or held-out-participant training |  | ✕ Not reported (Pooling not stated.) |
| M04 Use-time act | Offline, six commands, ten participants | Offline closed command set |  | ● Standard |
| M05 Sensing | Scalp EEG; headset and channels not given | Scalp EEG headset with stated channels |  | ✕ Not reported (Thesis: 32 channels [@syulistyo2025lowcost].) |
| M06 Decoding | Bidirectional reservoir, PCA, ridge readouts | Of 7 earlier inner-speech EEG decoders cited: gradient-trained networks 4, no reservoir | 4 of 4 | ● Standard (Pipeline from Bianchi et al. [@bianchi2021reservoir].) |
| M07 Runtime aids | None | None (closed set) |  | – Not applicable |
| M08 Output | Six-class command label | Class label |  | ● Standard |
| M09 Confirmation | None, offline | None, offline |  | – Not applicable |
| M10 Correction | None, offline | None, offline |  | – Not applicable |
| M11 Eval reference | Trials as distributed by the organisers | Cue-locked trials |  | ● Standard |
| M12 Evaluation | Random split; selection data and chance not given | Challenge test: held-out session and unseen subjects |  | ✕ Not reported (Tuned by test accuracy (Sec. 6.1).) |
| M13 Hardware & limits | Offline; training and test times; no code | Offline evaluation |  | ● Standard (Training 30.80 s (Table 3).) |

</details>

## Verdict

Level with the best, and with chance: no earlier result exists on these challenge recordings, and on the organizers' unseen test, scored alike for every [concurrent] entry, the bidirectional reservoir reaches 16.53% across subjects and 16.51% within subjects, against 16.95% and 16.68% for the winning LSTM and 16.67% six-class chance [[1]](#ref-1); the article reports only its random-split 18.94% [[2]](#ref-2). The one changed component, a bidirectional reservoir with a model-space readout, is standard: Bianchi et al. had built that pipeline for multivariate time series [[3]](#ref-3), applied here unchanged; it is the first reservoir on inner-speech EEG among the studies screened (Appendix), but a first application at chance on held-out data demonstrates no capability. On the authors' own split the five-repeat mean is about 2.5 binomial standard errors above chance<!--calc-->, before any correction for choosing the configuration on the same test splits, which Sec. 6.1 does. The claim that the reservoir beats LSTM and GRU rests on a 1.33-point lead inside the GRU's spread (Table 3), and the abstract's win "across all reservoir sizes" is contradicted by Table 1. What stands is cost: 30.80 s of training against 23 min 28 s for BiLSTM.

## Against the field, component by component

### M06 Decoder: bidirectional reservoir with ridge readouts

**Usual approach:** Of the seven earlier inner- or imagined-speech EEG decoders the target cites, four are gradient-trained networks and none is a reservoir (Appendix); the five [concurrent] decoders on the same recordings are networks or tree and kernel classifiers [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8). The paper instead runs a fixed random reservoir in both time directions and classifies a ridge model of its state dynamics (Sec. 4).

**State of the art:** On the organizers' unseen test (2025) the LSTM leads at 16.95% across subjects, the reservoir second at 16.53%, the CNN-GRU and BERT entries at 0 [[1]](#ref-1), all at chance. Self-reported figures reach 49.97% on a held-out session [[6]](#ref-6) (48.97% in the organizers' Table 2), not on a shared test.

The closest earlier fixed-random-weight decoder is the extreme learning machine of Min et al., a non-recurrent random hidden layer with an analytically solved readout on imagined vowels [[9]](#ref-9), prior. A reservoir had decoded heard vowels from EEG, a perception task outside this setting [[10]](#ref-10). Bianchi et al. already combine a bidirectional reservoir, the reservoir model space and dimensionality reduction [[3]](#ref-3), so the target's design is a transfer. Bidirectional minus unidirectional accuracy is +3.27, -0.83 and +1.72 points at 200, 400 and 600 units (Table 1)<!--calc-->, and the authors concede the advantage "was not consistent across all reservoir sizes" (Sec. 6.2). Against GRU, 18.94±1.02 vs 17.61±2.78 (Table 3) is a lead inside the GRU's own spread.

### M12 Evaluation: split, selection data and chance

**Usual approach:** The challenge itself scores held-out data: a fourth session of eight subjects and two unseen subjects [[1]](#ref-1); the two entries that name their own test follow it [[6]](#ref-6), [[4]](#ref-4); no decoder on these recordings precedes the target (Appendix). The target instead uses a random 90/10 trial split repeated five times (Sec. 5.1), without saying whether participants or sessions are pooled.

**State of the art:** As for M06 (2025): 16.95% across subjects for the organizer-scored LSTM [[1]](#ref-1), [concurrent].

Sec. 6.1 picks leak rate, spectral radius and ridge strength by the accuracy each reaches (17.72%, 17.72%, 18.58%), and Sec. 5.1 names only a training and a test set, so these settings are tuned on the scored splits, while Sec. 6.3 does not describe how the recurrent baselines were tuned. This undoes the "optimal" parameter values of Sec. 6.1 and the size of the margin over the baselines; the organizer-scored 16.53% shows how much of the 18.94% survives on held-out data. The authors do state that performance "remains relatively low" (Sec. 6.4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued silent repetition of six command words | Silent repetition of a cued word or command | – | standard |
| M02 Training-only supervision | Command labels only | Class labels only | – | standard |
| M03 Training and adaptation | Random 90/10 trial split, five repeats | Per-participant or held-out-participant training | – | not reported |
| M04 Use-time action | Offline, six commands, ten participants | Offline closed command set | – | standard |
| M05 Sensors | Scalp EEG; headset and channels not given | Scalp EEG headset with stated channels | – | not reported |
| M06 Processing and decoding | Bidirectional reservoir, PCA, ridge readouts | Of 7 earlier inner-speech EEG decoders cited: gradient-trained networks 4, no reservoir (4) | 16.95% across subjects, organizer-scored LSTM [[1]](#ref-1) | standard |
| M07 Lexicon and LM | None | None (closed set) | – | not applicable |
| M08 Output | Six-class command label | Class label | – | standard |
| M09 Confirmation | None, offline | None, offline | – | not applicable |
| M10 Correction | None, offline | None, offline | – | not applicable |
| M11 Reference construction | Trials as distributed by the organisers | Cue-locked trials | – | standard |
| M12 Evaluation | Random split; selection data and chance not given | Challenge test: held-out session and unseen subjects | 16.95% across subjects, organizer-scored LSTM [[1]](#ref-1) | not reported |
| M13 Device and cost | Offline; training and test times; no code | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- The abstract names reservoir sizes of 400, 500 and 600 units; Table 1 reports 200, 400 and 600, with the unidirectional reservoir ahead at 400 (17.44% vs 16.61%), as Sec. 6.2 says, and bidirectional 200 units tying 600 units at 18.94%, although the abstract says 600 units "surpasses all other configurations".
- The recordings are cited to a work that describes a Spanish cohort uttering four words [[11]](#ref-11), [concurrent] (Sec. 5.1); the article gives no channel count, which the [concurrent] thesis chapter does [[12]](#ref-12).

## What the field needs next

- M12: report every decoder under the challenge's held-out-session and held-out-participant tests, tuned on a validation split, with a permutation test against chance.
- M06: compare reservoir and GRU at equal tuning effort where at least one decoder is clearly above chance, varying reservoir seeds separately from data splits.

## Questions for the authors

- Does the random split pool participants and sessions? Do the overt sessions enter?
- On which data were leak rate, spectral radius and regularisation strength selected, and how were the recurrent baselines tuned?
- Why are the repeat standard deviations (about 1 point) half the binomial spread expected for one test split of the size implied by Fig. 6<!--calc-->?

## Appendix: literature search

**M06, speech-neural-decoder-reservoir-computing (reservoir decoders of speech from neural signals).** Inclusion rule: decoders of imagined, inner, overt or heard speech from neural signals whose classifier or encoder is a reservoir (echo state network, liquid state machine, or other fixed random recurrent network with a trained readout); for the usual design, every decoder evaluated on the same challenge recordings. Reservoirs named only in related work or reference lists, reservoirs on audio or video, non-speech EEG tasks and reviews are excluded; versions count once. Window: prior before 2024-12, [concurrent] 2024-12 to 2025-12, [later] after 2025-12. Counts: 7,345 unique studies with the decoder slot filled; 4 unique studies match reservoir terms in their index entries and 26 further records in the main text; 31 candidates in all, each given a decision: 3 records are the target and its thesis chapter, 28 are excluded (reservoir in background or references, reservoir on audio or video, non-speech tasks, reviews). Prior reservoir decoders of speech from neural signals: 1, a perception study (heard vowels, EEG, 2018, outside the collection, read) [[10]](#ref-10); prior reservoir decoders of imagined or inner speech: 0. Prior imagined- or inner-speech EEG decoders cited by the target: 7 (Brigham 2010, Min 2016, Nguyen 2017, Cooney 2019, van den Berg 2021, Gasparini 2022, Abdulghani 2023); design per the target's Sec. 2 and titles: gradient-trained network 4, Riemannian features 1, extreme learning machine 1 [[9]](#ref-9), unclassified 1, reservoir 0. Closest prior fixed-random-weight decoder: [[9]](#ref-9), read at the matching passage. Method source: [[3]](#ref-3), read at Sec. 1 and Sec. 3.2. Usual design on the same recordings: 5 of 5 [concurrent] entries are gradient-trained networks (3, read at the abstract) or tree and kernel classifiers (2, design per title); 0 use a reservoir. Read: [[10]](#ref-10), [[1]](#ref-1), [[3]](#ref-3), [[9]](#ref-9), [[6]](#ref-6), [[4]](#ref-4), [[5]](#ref-5), [[11]](#ref-11). Same-group prior: one reservoir study on nursing activities, not speech.

**M12, arabic-ssdc-inner-speech-eeg-evaluation (evaluation on the challenge recordings).** Inclusion rule: decoders evaluated on the ABC 2025 Silent Speech Decoding Challenge recordings (six commands, ten participants); design compared: the test split, whether selection data are separate from test data, and whether chance or a significance test is reported. Reviews and other Arabic EEG datasets are excluded; the challenge overview is used as the source of the organizer-scored results, not as a decoder. Counts: 6,960 unique studies with the evaluation slot filled; 4 unique studies match the dataset terms in their index entries and 3 further records in the main text; all excluded except the target and its thesis chapter (other dataset 1, visual speech 1, reviews 3). Prior decoders on these recordings: 0. [Concurrent] entries: 5; of the 3 read at the abstract, 2 report a held-out session or held-out participant test and 1 a per-subject test with the split not named; 2 are unclassified. State of the art on the shared organizer test: 16.95% across subjects (LSTM), reservoir 16.53%, CNN-GRU and BERT 0 [[1]](#ref-1), [concurrent]; self-reported 49.97% inter-session [[6]](#ref-6) (48.97% in the organizers' Table 2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Chowdhury, M. E. H., Sarmun, R., Bushnaq, D., Chabbouh, M., Aljindi, R., Pedersen, S., et al. “Summary of the Silent Speech Decoding Challenge Using EEG Data for Arabic Inner Speech Recognition.” *International Journal of Activity and Behavior Computing*, 2025, 1-21. doi:[10.60401/ijabc.104](https://doi.org/10.60401/ijabc.104).
2. <a id="ref-2"></a>Syulistyo, A. R., Tanaka, Y., Tamukoh, H. “Inner Speech Recognition Using EEG Signals with Reservoir Computing.” *International Journal of Activity and Behavior Computing*, 2025, 1-19. doi:[10.60401/ijabc.117](https://doi.org/10.60401/ijabc.117). Target. Version of record, J-STAGE, 5 June 2025. [concurrent] [wiki: kyutech-neuro157-innerspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/kyutech-neuro157-innerspeech/article.md) [wiki: oa-W7172561507](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W7172561507/article.md)
3. <a id="ref-3"></a>Bianchi, F. M., Scardapane, S., Løkse, S., Jenssen, R. “Reservoir Computing Approaches for Representation and Classification of Multivariate Time Series.” *IEEE Transactions on Neural Networks and Learning Systems*, 2021, 32(5), 2169-2179. doi:[10.1109/TNNLS.2020.3001377](https://doi.org/10.1109/TNNLS.2020.3001377). arXiv:[1803.07870](https://arxiv.org/abs/1803.07870).
4. <a id="ref-4"></a>Lotey, T., Yadav, S., Roy, P. P. “Native Arabic EEG-based Silent Speech Decoding Using Deep Learning Techniques.” *International Journal of Activity and Behavior Computing*, 2025. doi:[10.60401/ijabc.115](https://doi.org/10.60401/ijabc.115). [concurrent]
5. <a id="ref-5"></a>Shuzo, M., Hiramoto, R., Ishigaki, R., Ando, S., Sakai, M. “Development of an EEG-Based Silent Speech Recognition Model on the Native Arabic Silent Speech Dataset Using Light BERT Architecture.” *International Journal of Activity and Behavior Computing*, 2025. doi:[10.60401/ijabc.116](https://doi.org/10.60401/ijabc.116). [concurrent]
6. <a id="ref-6"></a>Suri, A., Jabin, S. “A Novel Hybrid AI model for Silent Speech Decoding Challenge with EEG Data.” *International Journal of Activity and Behavior Computing*, 2025. doi:[10.60401/ijabc.118](https://doi.org/10.60401/ijabc.118). [concurrent]
7. <a id="ref-7"></a>Shah, R., Riaz, A., Quershi, S., Zia, A., Iqbal, U. “Enhancing Silent Speech Decoding Using EEG and Gradient Boosting Classifiers: A Comparative Analysis of XGBoost and LightGBM on a Native Arabic Silent Speech Dataset.” *2025 International Conference on Activity and Behavior Computing (ABC)*, 2025, 1-11. doi:[10.1109/ABC64332.2025.11118350](https://doi.org/10.1109/ABC64332.2025.11118350). [concurrent]
8. <a id="ref-8"></a>Fathurrahman, M., Sayuti, M., Siregar, K. M., Arta, F. S., Jazuli, M. S., Fortilla, Z. A., et al. “EEG-based Arabic Silent Speech Classification Using Native Arabic Silent Speech Dataset: A Hybrid Model Combining Random Forest and SVM.” *2025 International Conference on Activity and Behavior Computing (ABC)*, 2025, 1-6. doi:[10.1109/ABC64332.2025.11118578](https://doi.org/10.1109/ABC64332.2025.11118578). [concurrent]
9. <a id="ref-9"></a>Min, B., Kim, J., Park, H., Lee, B. “Vowel Imagery Decoding toward Silent Speech BCI Using Extreme Learning Machine with Electroencephalogram.” *BioMed Research International*, 2016, 2016, 2618265. doi:[10.1155/2016/2618265](https://doi.org/10.1155/2016/2618265). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vowel-imagery-decoding-toward-silent-speech-bci-using-extreme-learning-machine-with-electroencephalogram) [wiki: doi-10.1155-2016-2618265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2016-2618265/article.md) [wiki: pmc-5206788-vowelelm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-5206788-vowelelm/article.md)
10. <a id="ref-10"></a>Moinnereau, M., Brienne, T., Brodeur, S., Rouat, J., Whittingstall, K., Plourde, E. “Classification of auditory stimuli from EEG signals with a regulated recurrent neural network reservoir.” *arXiv preprint*, 2018. arXiv:[1804.10322](https://arxiv.org/abs/1804.10322).
11. <a id="ref-11"></a>Tasin, S. M., Chowdhury, M. E. H., Pedersen, S., Chabbouh, M., Bushnaq, D., Aljindi, R., et al. “Ensemble Machine Learning Model for Inner Speech Recognition: A Subject-Specific Investigation.” *arXiv preprint*, 2024. arXiv:[2412.17824](https://arxiv.org/abs/2412.17824). [concurrent] [wiki: arxiv-2412.17824](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17824/article.md)
12. <a id="ref-12"></a>Syulistyo, A. R. “Low-Cost Human Activity Recognition Using Enhanced Reservoir Computing Architecture.” *Doctoral thesis, Kyushu Institute of Technology*, 2025. doi:[10.18997/0002002144](https://doi.org/10.18997/0002002144). [concurrent] [wiki: doi-10.18997-0002002144](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18997-0002002144/article.md)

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
- [`components/M06/speech-neural-decoder-reservoir-computing.csv`](../../components/M06/speech-neural-decoder-reservoir-computing.csv): M06 topic "speech-neural-decoder-reservoir-computing", every candidate paper with its decision (7345 slot-filled, 4 pattern match, usual design in 5, 5 read in full)
- [`components/M12/arabic-ssdc-inner-speech-eeg-evaluation.csv`](../../components/M12/arabic-ssdc-inner-speech-eeg-evaluation.csv): M12 topic "arabic-ssdc-inner-speech-eeg-evaluation", every candidate paper with its decision (6960 slot-filled, 4 pattern match, usual design in 2, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Semantic-Aware Decoding of Covert Inner Speech: A Multimodal EEG–EMG–Audio Framework

Hossein Ahmadi, Eduardo Santamaría-Vázquez, Luca Mesin, Roberto Hornero. Research Square preprint, 2026. [doi:10.21203/rs.3.rs-9365678/v1](https://doi.org/10.21203/rs.3.rs-9365678/v1)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued perception, overt, covert, rest per trial | Cued production |  | ● Standard (Covert phase follows overt phase of the same command.) |
| M02 Teacher signal | Overt EMG and audio co-inputs; sentence-embedding prototypes | Cue labels |  | ● Standard (Neither addition shown to help: EEG-only 0.52 vs 0.42; prototypes add 0.03.) |
| M03 Train / calibrate | Four-stage overt-to-covert transfer, paired NT-Xent, CORAL | Imagined-only, of 46 | 26 of 8,995 | ● Standard (Overt data in imagined training has 10 priors.) |
| M04 Use-time act | Four Spanish commands, closed set | Small closed set |  | ● Standard (Text and image cues pooled.) |
| M05 Sensing | 63 EEG + 2 surface EMG channels | Scalp EEG |  | ● Standard (Covert EMG enters the decoder input.) |
| M06 Decoding | EEGNet-style CNN, audio CNN, ArcFace head | Compact EEG CNN |  | ● Standard (Backbone not retuned per ablation.) |
| M07 Runtime aids | None | None |  | ● Standard (No language model.) |
| M08 Output | Command class | Class label |  | ● Standard (Four classes.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No user interaction.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Cue as label | Cue as label |  | ● Standard (No behavioural check of covert trials.) |
| M12 Evaluation | Held-out-subject covert test with the subject's overt trials in training | Held-out subjects or within-subject CV |  | ● Standard (Means only; test-set size per subject not stated.) |
| M13 Hardware & limits | Offline, 10 healthy adults | Offline, healthy adults |  | ● Standard (Authors note small cohort and offline use.) |

</details>

## Verdict

There is no shared measure for this result: on the authors' own four-command Spanish recordings, covert-test accuracy is 0.416 against 0.25 chance with the held-out subject's overt trials in training, 0.38 without them (Table II, Table III) [[1]](#ref-1). On the nearest public data, four Spanish inner-speech words from 10 people scored on unseen subjects, the best prior result is 32% on a subject-disjoint split [[2]](#ref-2), and a [concurrent] model reaches 27.50% to 30.37% per subject under leave-one-subject-out [[3]](#ref-3); that corpus also has pronounced trials, so a shared measure was available [[4]](#ref-4). The components named in the title do not carry the result: dropping EMG and audio from overt training raises covert accuracy from 0.42 to 0.52, the largest effect in Table III, and dropping the sentence-embedding prototypes only moves it to 0.39. The overt-to-covert transfer is standard: 10 of 46 earlier imagined-speech decoders with an overt condition add overt data to imagined training, paired phases included [[5]](#ref-5) (Appendix). The "semantic" decoding is four-way classification against four fixed sentence vectors with no unseen sentence or class, so it shows class separation, not meaning. All ablations are means without spread; the alignment gaps of 0.01 to 0.05 are half or less of that effect, so their ranking is unsupported<!--calc-->.

## Against the field, component by component

### M02 Training signal: overt EMG and audio, sentence-embedding prototypes

**Usual approach:** Imagined-speech EEG decoders train on cue labels; the paper adds overt-phase EMG and audio as training co-inputs and pulls a semantic head toward frozen sentence-embedding prototypes of the four commands (§II-C to §II-E).

**State of the art:** No matched number exists; the nearest prior language-model supervision of imagined speech is generative, fNIRS through prompt tuning of Llama2 (2024) [[6]](#ref-6) and Spanish EEG embeddings fed to BERT (2025) [[7]](#ref-7), and the authors' own 2025 semantic EEG features precede this work [[8]](#ref-8).

Both additions fail on the paper's own evidence. EEG-only overt training (S3-C) gives 0.52; EEG+audio 0.45 and EEG+EMG 0.43 (Table III). The authors call EEG-only supervision "the most robust" there, yet credit multimodal supervision in §V. EMG helps only within subjects (0.55, S2-L). Without prototypes (P1) accuracy is 0.39 against 0.42 (§III-E). The retrieval score (top-1 0.458, Table II) ranks four fixed vectors, one per class, on overt-validation trials; covert-test alignment appears only as heatmaps (Fig. 9). Verdict: standard, because neither addition is shown to help, not because the design is common.

### M03 Training procedure: overt-to-covert transfer with paired-trial and covariance alignment

**Usual approach:** Of 46 earlier imagined-speech decoders with an overt condition, 26 train on imagined trials only, 9 apply an overt-trained model and 10 add overt data to imagined training (Appendix); the paper takes the third route, with a trial-paired NT-Xent stage and CORAL covariance matching (§II-G).

**State of the art:** Among reported gains from overt data on a closed imagined set, DAL reaches 48.41% on four words within subjects (2021) [[9]](#ref-9); speaker-independently, articulated-speech EEG did not improve imagined vowels [[10]](#ref-10). Here removing the paired stage costs 0.05 and removing CORAL 0.02 (Table III).

Sharon and Murthy already used inter-phase information in training "to strengthen single phase unit discrimination" [[5]](#ref-5), the same group extended the multi-phase design in 2025 [[11]](#ref-11), and overt EEG entered imagined training again that year [[12]](#ref-12), [[13]](#ref-13). The paper cites none of these; its claim of an untried combination (§I) holds only for the conjunction with EMG, audio and the held-out-subject test, given 10 earlier designs (Appendix). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued perception, overt, covert, rest per trial | Cued production | – | standard |
| M02 Training-only supervision | Overt EMG and audio co-inputs; sentence-embedding prototypes | Cue labels | – | standard |
| M03 Training and adaptation | Four-stage overt-to-covert transfer, paired NT-Xent, CORAL | Imagined-only, of 46 (26) | – | standard |
| M04 Use-time action | Four Spanish commands, closed set | Small closed set | – | standard |
| M05 Sensors | 63 EEG + 2 surface EMG channels | Scalp EEG | – | standard |
| M06 Processing and decoding | EEGNet-style CNN, audio CNN, ArcFace head | Compact EEG CNN | – | standard |
| M07 Lexicon and LM | None | None | – | standard |
| M08 Output | Command class | Class label | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Cue as label | Cue as label | – | standard |
| M12 Evaluation | Held-out-subject covert test with the subject's overt trials in training | Held-out subjects or within-subject CV | – | standard |
| M13 Device and cost | Offline, 10 healthy adults | Offline, healthy adults | – | standard |

## Where the claims outrun the evidence

- Table III gives one mean per variant without spread (§III-E), with the backbone not retuned per variant (§IV); the R2 note "small but systematic loss" rests on 0.40 against 0.42.
- Every modality-removal variant in the held-out setting beats the baseline (§III-E): S1-C 0.45, S2-C 0.43, C1 0.46, S3-C 0.52, against the claim that multimodal supervision makes representations "robust" (§V).
- Overt trials are split at trial level across subjects (§II-F), so overt validation shares runs with training, and the temperature fitted there is applied to the covert test (§II-H).
- Covert EMG enters the decoder input (§II-C), whereas the public four-word inner-speech corpus records EMG only to check mouth movement [[4]](#ref-4); no EMG-only covert result bounds what residual articulation contributes.
- Eight of ten per-subject covert accuracies are multiples of 1/96 (Table II, §III-B), while Table I lists 480 trials per subject<!--calc-->; the test-set size is not stated.

## What the field needs next

- M02: sentences or classes held out of training, so that prototype alignment can show meaning beyond class labels.
- M03: alignment ablations over seeds, against a tuned EEG-only baseline.
- M05: an EMG-only covert decoder beside EEG with EMG regressed out.
- M12: the same protocol on the pronounced and inner-speech trials of the public four-word corpus [[4]](#ref-4), with per-subject trial counts and strict leave-one-subject-out as the headline.

## Questions for the authors

1. How many covert test trials per held-out subject enter Table II?
2. Why is the full multimodal model, not the EEG-only variant at 0.52, the baseline?
3. What is the run-to-run spread of the Table III variants?
4. What does an EMG-only decoder reach on covert trials, and what does the protocol give on the public four-word corpus?

## Appendix: literature search

M03 overt-to-imagined-neural-transfer. Inclusion rule: decoders (classification or reconstruction) of imagined, covert or inner speech from neural recordings (scalp EEG, MEG, ECoG, sEEG, intracortical) in studies that also record an overt or mouthed condition; design compared: how overt data enter the imagined decoder (none; an overt-trained model applied to imagined trials; overt data used in imagined training, including joint training, paired-trial alignment, fine-tuning and domain adaptation). Reviews, perception studies, data descriptors without a decoder, speech-mode classification, speaker identification, attempted speech by paralysed users and studies without an overt condition are excluded; versions counted once; prior = first public before 2025-10-10, [concurrent] 2025-10-10 to 2026-10-10.

- Counts: 1,526 slot-filled studies for the training slot; 328 unique studies with keyword matches for the topic (main text). The topic table's 2025-02 population of 40 unique studies was extended by a screen of 26 candidates dated 2022-01 to 2026-04, including the date-unresolved records (6 included; 20 excluded, among them the target, one [concurrent] work and seven studies without an overt condition).
- Prior population: 46 unique studies (43 with records plus three works counted by citation).
- Designs (keyword matches, unique studies): imagined trials only 26; overt-trained model applied to imagined trials 9 (one by citation); overt data in imagined training 10 (two by citation); other cross-condition decoding 1. Cross-phase common-representation designs within the third design: 2, [[5]](#ref-5) and [[11]](#ref-11) (counted by citation).
- Same-group priors: five earlier or [concurrent] works by the authors (semantic EEG features, visual imagery, ERP and motor-imagery decoders); excluded (no imagined-speech decoder with an overt condition).
- Usual design: imagined trials only, 26 of 46 (keyword matches).
- Read at the matching passage: [[5]](#ref-5) (Abstract, Sec. 1), [[10]](#ref-10) (Abstract), [[9]](#ref-9) (Abstract), [[12]](#ref-12) (Methods), [[13]](#ref-13) (Abstract), [[3]](#ref-3) [concurrent] (Table 8), [[2]](#ref-2) (Abstract, Methods), [[4]](#ref-4) (Technical validation); for the training-signal comparison, [[6]](#ref-6) (Abstract) and [[7]](#ref-7) (Abstract).
- Known-item recall: 1.0 (6 of 6 works the target cites on overt and imagined speech decoding that have records).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ahmadi, H., Santamaría-Vázquez, E., Mesin, L., Hornero, R. “Semantic-Aware Decoding of Covert Inner Speech: A Multimodal EEG–EMG–Audio Framework.” *Research Square*, 2026. doi:[10.21203/rs.3.rs-9365678/v1](https://doi.org/10.21203/rs.3.rs-9365678/v1). Target. Preprint posted 10 April 2026. [wiki: doi-10.21203-rs.3.rs-9365678-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-9365678-v1/article.md)
2. <a id="ref-2"></a>Radwan, Y. A., Ahmed Mohamed, E., Metwalli, D., Barakat, M., Ahmed, A., Kiroles, A. E., et al. “Stochasticity as a solution for overfitting—A new model and comparative study on non-invasive EEG prospects.” *Frontiers in Human Neuroscience*, 2025, 19, 1484470. doi:[10.3389/fnhum.2025.1484470](https://doi.org/10.3389/fnhum.2025.1484470). Prior. [wiki: pmc-11802819-stochovf](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11802819-stochovf/article.md) [wiki: doi-10.3389-fnhum.2025.1484470](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2025.1484470/article.md) [wiki: pmc-11802819-bruteextratree](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11802819-bruteextratree/article.md)
3. <a id="ref-3"></a>Dong, L., Shao, H., Zhang, L., Li, L. “STCCA: Spatial–Temporal Coupled Cross-Attention Through Hierarchical Network for EEG-Based Speech Recognition.” *Sensors*, 2025, 25(21), 6541. doi:[10.3390/s25216541](https://doi.org/10.3390/s25216541). Concurrent (published 23 October 2025). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stcca-spatial-temporal-coupled-cross-attention-through-hierarchical-network-for-eeg-based-speech-recognition) [wiki: pmc-12610093-stcca](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12610093-stcca/article.md) [wiki: doi-10.3390-s25216541](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25216541/article.md)
4. <a id="ref-4"></a>Nieto, N., Peterson, V., Rufiner, H. L., Kamienkowski, J. E., Spies, R. “Thinking out loud, an open-access EEG-based BCI dataset for inner speech recognition.” *Scientific Data*, 2022, 9, 52. doi:[10.1038/s41597-022-01147-2](https://doi.org/10.1038/s41597-022-01147-2). Prior; data descriptor. [wiki: doi-10.1038-s41597-022-01147-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-022-01147-2/article.md)
5. <a id="ref-5"></a>Sharon, R. A., Murthy, H. A. “Correlation based Multi-phasal models for improved imagined speech EEG recognition.” *Workshop on Speech, Music and Mind (SMM 2020)*, 2020, 21-25. doi:[10.21437/SMM.2020-5](https://doi.org/10.21437/SMM.2020-5). arXiv:[2011.02195](https://arxiv.org/abs/2011.02195). Prior. [wiki: arxiv-2011.02195](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.02195/article.md)
6. <a id="ref-6"></a>Zhang, S., Alam, E., Baber, J., Bianco, F., Turner, E., Chamanzar, M., et al. “MindSpeech: Continuous Imagined Speech Decoding using High-Density fNIRS and Prompt Tuning for Advanced Human-AI Interaction.” *arXiv*, 2024. arXiv:[2408.05362](https://arxiv.org/abs/2408.05362). Prior. [wiki: arxiv-2408.05362](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.05362/article.md)
7. <a id="ref-7"></a>Rastogi, S., Dadwal, H., Modi, K., Bedi, J., Singh, J. “Towards Sentence Level Imagined Speech Generation from EEG signals.” *Interspeech 2025*, 2025, 5558-5562. doi:[10.21437/Interspeech.2025-2752](https://doi.org/10.21437/Interspeech.2025-2752). Prior. [wiki: isca-rastogi25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rastogi25_interspeech/article.md)
8. <a id="ref-8"></a>Ahmadi, H., Mesin, L. “Universal semantic feature extraction from EEG signals: a task-independent framework.” *Journal of Neural Engineering*, 2025, 22(3). doi:[10.1088/1741-2552/add08f](https://doi.org/10.1088/1741-2552/add08f). Prior; same group; the target's ref. [15].
9. <a id="ref-9"></a>Lee, D., Kim, S., Lee, S. “DAL: Feature Learning from Overt Speech to Decode Imagined Speech-based EEG Signals with Convolutional Autoencoder.” *arXiv*, 2021. arXiv:[2107.07064](https://arxiv.org/abs/2107.07064). Prior. [wiki: arxiv-2107-07064-dal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107-07064-dal/article.md) [wiki: arxiv-2107.07064](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.07064/article.md)
10. <a id="ref-10"></a>Bras, C., Patel, T., Scharenborg, O. “Using articulated speech EEG signals for imagined speech decoding.” *Interspeech 2024*, 2024, 407-411. doi:[10.21437/Interspeech.2024-1289](https://doi.org/10.21437/Interspeech.2024-1289). Prior. [wiki: isca-bras24-articeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-bras24-articeeg/article.md)
11. <a id="ref-11"></a>Sharon, R. A., Sur, M., Murthy, H. A. “Harnessing the Multi-Phasal Nature of Speech-EEG for Enhancing Imagined Speech Recognition.” *IEEE Open Journal of Signal Processing*, 2025, 6, 78-88. doi:[10.1109/OJSP.2025.3528368](https://doi.org/10.1109/OJSP.2025.3528368). Prior.
12. <a id="ref-12"></a>Alonso-Vázquez, D., Mendoza-Montoya, O., Caraza, R., Martinez, H. R., Antelis, J. M. “From pronounced to imagined: improving speech decoding with multi-condition EEG data.” *Frontiers in Neuroinformatics*, 2025, 19, 1583428. doi:[10.3389/fninf.2025.1583428](https://doi.org/10.3389/fninf.2025.1583428). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/from-pronounced-to-imagined-improving-speech-decoding-with-multi-condition-eeg-data) [wiki: doi-10.3389-fninf.2025.1583428](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fninf.2025.1583428/article.md) [wiki: pmc-12245923-imaginedeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12245923-imaginedeeg/article.md) [wiki: pmc-12245923-multicond](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12245923-multicond/article.md) [wiki: pmc-12245923-pron2img-eeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12245923-pron2img-eeg/article.md)
13. <a id="ref-13"></a>Li, P., Chen, F., Wu, X. “EEG-based Speech Decoding Based on Multi-mode Joint Modeling.” *Interspeech 2025*, 2025, 5598-5602. doi:[10.21437/Interspeech.2025-769](https://doi.org/10.21437/Interspeech.2025-769). Prior. Interspeech 2025, 17-21 August 2025. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg-based-speech-decoding-based-on-multi-mode-joint-modeling) [wiki: isca-li25j-multimode](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li25j-multimode/article.md) [wiki: isca-li25j_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li25j_interspeech/article.md)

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
- [`components/M03/overt-to-imagined-neural-transfer.csv`](../../components/M03/overt-to-imagined-neural-transfer.csv): M03 topic "overt-to-imagined-neural-transfer", every candidate paper with its decision (1526 slot-filled, 328 pattern match, usual design in 13, 4 read in full)


## More reviews in Surface EMG

- [A 1000-hour EEG-EMG-audio dataset of Japanese speech production](../a-1000-hour-eeg-emg-audio-dataset-of-japanese-speech-production/) (2026). A 1020-hour EEG-EMG-audio dataset of Japanese overt speech from three participants, with signal-quality and physiological validation but no decoding benchmarks.
- [Adaptive Phone-Wise Weighted Loss for Silent Speech Restoration in Continuous Spanish](../adaptive-phone-wise-weighted-loss-for-silent-speech-restoration-in-continuous-spanish/) (2026). First Whisper CER for silent Spanish speech synthesis on ReSSInt (27.1% lip, 61.0% sEMG); the phone-weighted loss is new, but its 1.7-3.6 point gains sit within unpaired error bars from one run.
- [AESSI: An Around-Ear Silent Speech Interface for Cross-Day Online Reuse without Test-Day Calibration](../aessi-an-around-ear-silent-speech-interface-for-cross-day-online-reuse-without-test-day-calibrat/) (2026). Cross-day reuse and a live 21-day test depart from the usual design but have priors, so standard. The live test scores a different model and cannot validate the 92.24% holdout.
- [Affect Decoding in Phonated and Silent Speech Production from Surface EMG](../affect-decoding-in-phonated-and-silent-speech-production-from-surface-emg/) (2026). Affect decoded from silent-articulation EMG, a design absent from 99 studies (output, ahead); it works within subject, nears chance across speakers, and is not separated from facial expression.
- [BrainStack: Neuro-MoE with Functionally Guided Expert Routing for EEG-Based Language Decoding](../brainstack-neuro-moe-with-functionally-guided-expert-routing-for-eeg-based-language-decoding/) (2026). Best result on its own new 24-word silent-speech EEG set (42%, 10 subjects), but its ablation shows the brain-region experts help only with distillation; the dataset is unreleased.
- [Comparison of sEMG Encoding Accuracy Across Speech Modes Using Articulatory and Phoneme Features](../comparison-of-semg-encoding-accuracy-across-speech-modes-using-articulatory-and-phoneme-features/) (2026). Applies an ECoG articulatory-versus-phoneme encoding comparison (Chartier 2018) to sEMG in three speech modes; the gain is small, mode contrasts are confounded, and no decoder is tested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

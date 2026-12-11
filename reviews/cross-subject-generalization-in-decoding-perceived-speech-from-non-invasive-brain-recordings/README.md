# Cross-Subject Generalization in Decoding Perceived Speech from Non-Invasive Brain Recordings

Zhang A, Wang B, Wu X, Cheng H, Chen J. arXiv preprint, 2026. [arXiv:2608.22420](https://arxiv.org/abs/2608.22420)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Story listening | Story listening |  | ● Standard (Three datasets.) |
| M02 Teacher signal | wav2vec 2.0 XLSR-53 features | wav2vec 2.0 features |  | ● Standard (As Défossez et al.) |
| M03 Train / calibrate | Pretrain on others, fine-tune on new listener | Held-out listeners without their data | 9 of 18 | ● Standard (VLAAI fine-tuned 26 held-out listeners in 2022.) |
| M04 Use-time act | Listening | Listening |  | ● Standard (Perception only.) |
| M05 Sensing | MEG 275 ch; EEG 64 and 128 ch | Public EEG/MEG sets |  | ● Standard (Two modalities.) |
| M06 Decoding | Positional-encoding spatial attention | Fixed sensor vector | 12 of 18 | ● Standard (Re-parameterises Défossez et al.; no head-to-head.) |
| M07 Runtime aids | None (segment retrieval) | Retrieval |  | – Not applicable (No language model.) |
| M08 Output | Heard 3 s segment, 128 or 1024 candidates | Segment retrieval |  | ● Standard (Smaller sets than Défossez et al.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline.) |
| M10 Correction | None | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Stimulus timing | Stimulus timing |  | ● Standard (Listening paradigm.) |
| M12 Evaluation | Leave-one-subject-out; no repeated runs | Subject-wise test |  | ● Standard (t-test unit unstated.) |
| M13 Hardware & limits | Offline, one GPU | Offline |  | – Not applicable (No latency claim.) |

</details>

## Verdict

No earlier result shares CPSD's measure: it reaches 39.9% Top-10 among 128 candidate segments on Broderick 2018 EEG [[1]](#ref-1), while the only earlier result on that dataset, 17.7% among 1,842 segments, came from one model trained on all listeners [[2]](#ref-2); under the paper's protocol CPSD is level with that pooled model re-run (39.2%) on Broderick and 8.6 points above it on Armeni MEG<!--calc-->, and on the dataset of the same group's [concurrent] SICMD, CPSD (71.9%) sits below the group's earlier fMMF (72.6%, MEG plus fMRI) and above its ConvConcatNet (68.9%) [[3]](#ref-3). Both changed components are standard. The training scheme (M03), pretraining on other listeners and fine-tuning on the new listener's labelled data, was already run on 26 held-out listeners in heard-speech EEG by VLAAI [[4]](#ref-4), and the paper's own baselines run the same two stages. The input layer (M06) re-parameterises the sensor-position spatial attention of Défossez et al. [[2]](#ref-2), whose encoder and 270 virtual channels the paper takes without naming or testing that layer. The claim that cross-subject perceived speech decoding is unaddressed is wrong: 9 of 18 earlier decoders test listeners held out of training (Appendix), one on Broderick EEG [[5]](#ref-5).

## Against the field, component by component

### M03 Training: adapting to a new listener

**Usual approach:** Of 18 earlier EEG and MEG heard-speech decoders, 9 apply a model to held-out listeners without their data; 5 pool all listeners with the test listener in training, two behind a per-listener layer [[2]](#ref-2), [[6]](#ref-6); 3 train on one listener; 1 is unresolved (Appendix). One, VLAAI, also fine-tunes its pretrained model on each of 26 held-out listeners, gaining from 5 minutes of their data [[4]](#ref-4); CPSD follows that scheme.

**State of the art:** No earlier work reports this protocol (Appendix); the [concurrent] SICMD (2026) reaches 82.7% Top-10 with it on another dataset [[3]](#ref-3). Against the pooled Défossez et al. (2023) model re-run on the paper's splits, CPSD leads by 8.6, 3.9 and 0.7 Top-10 points on Armeni, PKUEEG and Broderick<!--calc-->, and CPSD's own pooled version beats CPSD by 1.7, 2.5 and 6.1 points (§IV-F7).

The scheme predates CPSD in heard speech [[4]](#ref-4) and imagined-speech EEG [[7]](#ref-7); CPSD adds a correlated-component initialisation of the subject layer, which no ablation isolates (Table III), and applies the scheme to segment retrieval. It does not beat pooled training; its gain is cost, 7.5% and 15.6% of the pooled training steps (§IV-F4). Adaptation is not light: the 70% training split gives about 7 h of each Armeni listener's labelled data, 1.9 h on PKUEEG and 42 min on Broderick, assuming equal durations per listener (Table I, §IV-D)<!--calc-->. Verdict: standard.

### M06 Input mapping: positional-encoding spatial attention

**Usual approach:** 12 of the 18 earlier decoders feed a fixed sensor vector; 4 map sensors onto virtual channels by position with the spatial attention of Défossez et al. [[2]](#ref-2), also used by d'Ascoli et al. [[6]](#ref-6) (Appendix). PESA keeps its MNE layout positions and softmax onto 270 virtual channels (§III-B1), swapping learned Fourier functions for an MLP scored against sinusoidal vectors.

**State of the art:** In Défossez et al. (2023), removing spatial attention cost 2.3 Top-10 points on Broderick (17.7 to 15.4%) [[2]](#ref-2)<!--calc-->; no work compares the two parameterisations.

PESA adds 11.0, 13.8 and 4.6 points on top of the two-stage scheme (Table III)<!--calc-->, but the paper does not say whether its target-only "Base" (§IV-F2) keeps the original spatial attention. If not, the gain is that of any position-based spatial layer; with target-only training PESA moves Broderick by 0.4 points (18.1 vs 17.7%)<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Story listening | Story listening | – | standard |
| M02 Training-only supervision | wav2vec 2.0 XLSR-53 features | wav2vec 2.0 features | – | standard |
| M03 Training and adaptation | Pretrain on others, fine-tune on new listener | Held-out listeners without their data (9) | – | standard |
| M04 Use-time action | Listening | Listening | – | standard |
| M05 Sensors | MEG 275 ch; EEG 64 and 128 ch | Public EEG/MEG sets | – | standard |
| M06 Processing and decoding | Positional-encoding spatial attention | Fixed sensor vector (12) | – | standard |
| M07 Lexicon and LM | None (segment retrieval) | Retrieval | – | not applicable |
| M08 Output | Heard 3 s segment, 128 or 1024 candidates | Segment retrieval | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus timing | Stimulus timing | – | standard |
| M12 Evaluation | Leave-one-subject-out; no repeated runs | Subject-wise test | – | standard |
| M13 Device and cost | Offline, one GPU | Offline | – | not applicable |

## Where the claims outrun the evidence

- "This is the first cross-subject decoding framework specifically designed for perceived speech decoding" (§I) and "has not been addressed in previous work" (§IV-C) conflict with nine earlier held-out-listener decoders (Appendix), including match-mismatch on Broderick [[5]](#ref-5) and VLAAI's held-out fine-tuning [[4]](#ref-4).
- The abstract's margins of 6.8, 15.4 and 15.8 points are against CL-CS, an emotion-recognition method (Table II, §IV-F1). Against the pooled model the encoder comes from, the Broderick margin is 0.7 points with across-subject SDs of 12.4 to 15.3 (Tables II, V)<!--calc-->.
- The encoder choice rests on Brainmagic beating the other encoders (§IV-F1), but the group's own ConvConcatNet, absent from Table II, scores 9.1 Top-10 points above Brainmagic on MEG [[3]](#ref-3).
- The t-test gives p < 0.001 on every dataset, including Armeni with three subjects, without naming its unit (§IV-F1); no repeated training runs are reported (§IV-D).

## What the field needs next

- M06: PESA against the original spatial attention and no spatial layer, in the same two-stage training.
- M03: the subject-layer initialisation against random and mean initialisation, and accuracy against the new listener's labelled minutes, down to zero, as VLAAI did for envelope reconstruction [[4]](#ref-4).
- M12: Broderick scored over all 1,842 test segments, as in Défossez et al. [[2]](#ref-2).

## Questions for the authors

- Do Base and Brainmagic keep the Fourier spatial attention of the original model?
- What is the unit of the paired t-test, and how is p < 0.001 reached with three Armeni subjects?
- PESA's hyperparameters were chosen by highest Top-10 accuracy (§IV-F6): on validation or test data?
- Is the Broderick Brainmagic value (17.7%) your re-run under target-only training on 128 candidates, or the pooled value of Défossez et al.?

## Appendix: literature search

M03 perceived-speech-noninvasive-new-listener-adaptation. Inclusion rule: EEG or MEG decoders of heard natural speech (stories, audiobooks or sentences; segment identification, match-mismatch, or reconstruction of envelope, spectrogram, speech features or words) whose records match cross-listener terms, plus every such decoder the target cites, first public before 2026-02-23 (target 2026-08-23); auditory attention decoding, isolated syllable, vowel or cue classification, imagery, reading, fMRI and fNIRS, analyses without a decoder, datasets, competitions and reviews excluded; versions merged. Counts: 1526 unique studies slot filled for M03; 85 unique studies (102 records) by keyword match on the study records, plus 9 records found by title search, 3 cited same-group decoders without source text and 2 records from the main-text search below; every candidate has an include, exclude or [concurrent] decision. A main-text keyword search for pretraining on other listeners with fine-tuning on a new listener, widened to holdout and subject-specific wording, added 2 records (one excluded visual-imagery study, one version of Bollens et al.); VLAAI's held-out fine-tuning was found at its method passage. Prior population: 18 unique studies, two of them same-group decoders without source text (Zhang et al. 2025, fMMF; Xu et al. 2024, ConvConcatNet); unclassified 1 (ConvConcatNet). Design counts: held-out listeners without their data 9 of 18; pooled over listeners, test listener in training 5 of 18; own listener only 3 of 18 (fMMF from its description in SICMD); pretraining on other listeners plus fine-tuning on held-out listeners 1 of 18 (VLAAI, also counted as held-out without data; designs are not exclusive). The same group's Wang et al. 2026 (TNSRE) has an unresolved first-public date and is not counted. Closest designs outside the population: Panachakel and Ganesan 2021 (imagined-speech EEG), Zheng et al. 2023 (heard-word cues in sleep). Read in full or at the deciding passage: [[2]](#ref-2), [[4]](#ref-4), [[8]](#ref-8), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[9]](#ref-9), [[3]](#ref-3). Known-item recall (decoders cited by the target and in the collection): 1.0 (2 of 2).

M06 perceived-speech-noninvasive-sensor-position-input-mapping. Inclusion rule: the same 18-study population; 7345 unique studies slot filled for M06, 85 unique studies by keyword match. Design counts: fixed sensor vector 12 of 18; position-conditioned spatial attention onto virtual channels 4 of 18 (Défossez et al. 2022, d'Ascoli et al. 2024, Jayalath et al. 2025, LibriBrain 2025), each confirmed at the method passage; unresolved 2 of 18 (no source text). Read: [[2]](#ref-2), [[6]](#ref-6). Known-item recall: 1.0 (1 of 1).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, A., Wang, B., Wu, X., Cheng, H., Chen, J. “Cross-Subject Generalization in Decoding Perceived Speech from Non-Invasive Brain Recordings.” *arXiv preprint*, 2026. arXiv:[2608.22420](https://arxiv.org/abs/2608.22420). Target. arXiv 2608.22420v1 (2026-08-23), IEEE/ACM TASLP manuscript format. [wiki: arxiv-2608.22420](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.22420/article.md)
2. <a id="ref-2"></a>Défossez, A., Caucheteux, C., Rapin, J., Kabeli, O., King, J. “Decoding speech perception from non-invasive brain recordings.” *Nature Machine Intelligence*, 2023, 5(10), 1097–1107. doi:[10.1038/s42256-023-00714-5](https://doi.org/10.1038/s42256-023-00714-5). arXiv:[2208.12266](https://arxiv.org/abs/2208.12266). Prior; cited by the target as Brainmagic; the target copies its encoder. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-speech-perception-from-non-invasive-brain-recordings) [wiki: arxiv-2208.12266-natmi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.12266-natmi/article.md)
3. <a id="ref-3"></a>Zhang, A., Chen, J. “Subject-Invariant Cross-Modal Decoding of Perceived Speech from Brain Recordings.” *arXiv preprint*, 2026. arXiv:[2609.30832](https://arxiv.org/abs/2609.30832). Concurrent; same group; adopts the target's protocol. [concurrent] [wiki: arxiv-2609.30832](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.30832/article.md) [wiki: arxiv-2609-30832-xmodal](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609-30832-xmodal/article.md)
4. <a id="ref-4"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13(1), 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Prior; cited by the target as a baseline; first public as bioRxiv 10.1101/2022.09.28.509945. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md)
5. <a id="ref-5"></a>Soman, A., Sinha, V., Ganapathy, S. “Enhancing the EEG Speech Match Mismatch Tasks With Word Boundaries.” *Proc. Interspeech 2023*, 2023, 5177–5181. doi:[10.21437/Interspeech.2023-2378](https://doi.org/10.21437/Interspeech.2023-2378). Prior; Broderick EEG, subject-independent evaluation; not cited by the target. [wiki: isca-soman23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-soman23_interspeech/article.md) [wiki: isca-soman23-matchmismatch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-soman23-matchmismatch/article.md)
6. <a id="ref-6"></a>d'Ascoli, S., Bel, C., Rapin, J., Banville, H., Benchetrit, Y., Pallier, C., et al. “Towards decoding individual words from non-invasive brain recordings.” *Nature Communications*, 2025, 16, 10521. doi:[10.1038/s41467-025-65499-0](https://doi.org/10.1038/s41467-025-65499-0). arXiv:[2412.17829](https://arxiv.org/abs/2412.17829). Prior; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-decoding-individual-words-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41467-025-65499-0](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41467-025-65499-0/article.md) [wiki: pmc-12658044-word-meg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-word-meg/article.md) [wiki: pmc-12658044-worddec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12658044-worddec/article.md)
7. <a id="ref-7"></a>Panachakel, J. T., Ganesan, R. A. “Decoding Imagined Speech From EEG Using Transfer Learning.” *IEEE Access*, 2021, 9, 135371–135383. doi:[10.1109/ACCESS.2021.3116196](https://doi.org/10.1109/ACCESS.2021.3116196). Prior; imagined-speech EEG; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-imagined-speech-from-eeg-using-transfer-learning) [wiki: doi-10.1109-access.2021.3116196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2021.3116196/article.md)
8. <a id="ref-8"></a>Bollens, L., Accou, B., Van hamme, H., Francart, T. “Contrastive representation learning with transformers for robust auditory EEG decoding.” *Scientific Reports*, 2025, 15, 28744. doi:[10.1038/s41598-025-13646-4](https://doi.org/10.1038/s41598-025-13646-4). Prior; preprint Research Square 10.21203/rs.3.rs-5013011/v1 (2024-10); not cited by the target. [wiki: scirep-13646-eegcontrast](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/scirep-13646-eegcontrast/article.md) [wiki: pmc-12329020-contrastaad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12329020-contrastaad/article.md)
9. <a id="ref-9"></a>Zheng, H., Chen, Z., Wang, H., Zhou, J., Zheng, L., Lin, P., et al. “SI-SD: Sleep Interpreter through awake-guided cross-subject Semantic Decoding.” *arXiv preprint*, 2023. arXiv:[2309.16457](https://arxiv.org/abs/2309.16457). Prior; heard-word cues during sleep; not cited by the target. [wiki: arxiv-2309.16457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2309.16457/article.md)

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
- [`components/M03/perceived-speech-noninvasive-new-listener-adaptation.csv`](../../components/M03/perceived-speech-noninvasive-new-listener-adaptation.csv): M03 topic "perceived-speech-noninvasive-new-listener-adaptation", every candidate paper with its decision (1526 slot-filled, 85 pattern match, usual design in 9, 8 read in full)
- [`components/M06/perceived-speech-noninvasive-sensor-position-input-mapping.csv`](../../components/M06/perceived-speech-noninvasive-sensor-position-input-mapping.csv): M06 topic "perceived-speech-noninvasive-sensor-position-input-mapping", every candidate paper with its decision (7345 slot-filled, 85 pattern match, usual design in 12, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

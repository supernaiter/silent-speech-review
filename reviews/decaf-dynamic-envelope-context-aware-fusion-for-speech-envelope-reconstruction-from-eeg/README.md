# DECAF: Dynamic Envelope Context-Aware Fusion for Speech-Envelope Reconstruction from EEG

Thakkar K, Elhilali M. ICASSP 2026, pp. 1-5 (arXiv preprint 2026). [doi:10.1109/ICASSP55912.2026.11461383](https://doi.org/10.1109/ICASSP55912.2026.11461383) · [arXiv:2602.19395](https://arxiv.org/abs/2602.19395)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to narrated stories | Listening |  | ● Standard (Challenge corpus.) |
| M02 Teacher signal | Stimulus envelope; true past envelope fed in training | Speech envelope |  | ● Standard (Teacher forcing throughout (code).) |
| M03 Train / calibrate | One model over subjects, no subject conditioner | Subject-independent model |  | ● Standard (Subject conditioner off for DECAF and baseline.) |
| M04 Use-time act | Listening only | Listening |  | ● Standard (Perception.) |
| M05 Sensing | 64-channel scalp EEG, 85 subjects | 64-channel scalp EEG |  | ● Standard (Public corpus.) |
| M06 Decoding | EEG transformer plus GRU envelope forecaster, gated fusion | Direct mapping (of 16) | 14 of 16 | ● Standard (Within-segment feedback in VLAAI.) |
| M07 Runtime aids | None | None |  | – Not applicable (Envelope prior, no lexicon.) |
| M08 Output | Speech envelope | Envelope |  | ● Standard (Continuous output.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Stimulus envelope | Stimulus envelope |  | ● Standard (Pearson r per subject.) |
| M12 Evaluation | Training subjects only; no repeated runs reported | Unseen-subject test (of 7) | 6 of 7 | ▼ Behind (Benchmark defines held-out subjects.) |
| M13 Hardware & limits | Offline, GPU | Laboratory |  | – Not applicable (Online use claimed, not tested.) |

</details>

## Verdict

At first public (February 2026) DECAF's mean Pearson r of 0.170 on held-out speech of SparrKULee training subjects [[1]](#ref-1) was level with, not above, the 0.168 of the earlier ADT network on the same corpus [[2]](#ref-2), and it is still the latest value under that condition (Appendix); on the official challenge split a 2025 model scores 0.1992 for seen subjects [[3]](#ref-3). The one changed component, the decoder (M06), is standard: refining the current output with earlier outputs is not new, since VLAAI's output context layer did it within each segment [[4]](#ref-4); carrying an envelope prior across windows through a separate forecaster and gate is new, but its gain is not isolated. The 0.008 lead over the retrained HappyQuokka<!--calc--> comes with 3.5 s of extra earlier EEG for DECAF in the released code. Evaluation (M12) is behind: 6 of 7 earlier regressors on this benchmark test listeners unseen in training (Appendix), while the paper tests training subjects only and claims the state of the art on a challenge task that scores both. The online-ready framing is unsupported: each sample waits for up to one 3 s window of later EEG (code).

## Against the field, component by component

### M06 Decoding: temporal prior fused with the EEG estimate

**Usual approach:** Of 16 earlier networks that regress the speech envelope, mel spectrogram or waveform from listening EEG, 14 map an EEG window directly to the output, ADT [[2]](#ref-2) and the contrastive transformer [[3]](#ref-3) among them; VLAAI feeds "predictions for previous timesteps" into the output within each segment, a 10% gain in median score [[4]](#ref-4); de Taillez et al. used earlier predictions only in training (per [[4]](#ref-4)); none carries a prior across windows through a separate forecaster and gate (Appendix). DECAF does.

**State of the art:** ADT's 0.168 (2024; subject-independent, mean of per-subject r) [[2]](#ref-2) is the best earlier value under the paper's condition; DECAF's 0.170 ties it, and no later work reports this condition (Appendix).

The authors credit Kalman filters in motor BCIs for the principle (§2); VLAAI's context restarts at each segment [[4]](#ref-4), so the cross-window arrangement is new, but what it adds is not measured.

The lead is 0.170 against 0.162, a 4.9% relative gain<!--calc-->, d = 0.38 across subjects (Table 1, §4). The forecaster alone scores 0.016 (§4). Its EEG branch scores 0.117 (§4), below the same architecture alone (0.162, Table 1). Each DECAF test example carries 3.5 s of earlier EEG beside the present window (code), while baselines see 3 s windows (§3.1). Verdict: standard.

### M12 Evaluation: training subjects only

**Usual approach:** 6 of 7 earlier regressors scored on this corpus or its challenge data test unseen subjects (Appendix), e.g. VLAAI [[4]](#ref-4), ADT [[2]](#ref-2) and the contrastive transformer [[3]](#ref-3). DECAF evaluates "exclusively on the unseen-stimulus test set" of training subjects (§3.1).

**State of the art:** On held-out subjects of the ICASSP 2023 regression test set the best earlier value is 0.1301 (2025), against 0.1992 for seen subjects [[3]](#ref-3).

The challenge test set "consists of two parts: held-out stories and held-out subjects" [[3]](#ref-3); the Task 2 claim (§1) rests on the first, scored on the public split (code). The best comparable work reports both. The "previous state of the art" beaten is not the challenge system: both the baseline and DECAF's branch drop HappyQuokka's subject conditioner (code), which gave the original a 13% gain on the within-subject set [[3]](#ref-3); if that gain carried over, the baseline would reach about 0.183, above DECAF's 0.170<!--calc-->. Table 1 reports no repeated training runs and no spread across runs (§3.1, Table 1), while earlier work on this benchmark averages 16 trained models because initialisation moves results [[3]](#ref-3). These gaps undo the conclusion that DECAF beats the previous state of the art. Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to narrated stories | Listening | – | standard |
| M02 Training-only supervision | Stimulus envelope; true past envelope fed in training | Speech envelope | – | standard |
| M03 Training and adaptation | One model over subjects, no subject conditioner | Subject-independent model | – | standard |
| M04 Use-time action | Listening only | Listening | – | standard |
| M05 Sensors | 64-channel scalp EEG, 85 subjects | 64-channel scalp EEG | – | standard |
| M06 Processing and decoding | EEG transformer plus GRU envelope forecaster, gated fusion | Direct mapping (of 16) (14) | 0.168 r SparrKULee, 2024 [[2]](#ref-2) | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Speech envelope | Envelope | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus envelope | Stimulus envelope | – | standard |
| M12 Evaluation | Training subjects only; no repeated runs reported | Unseen-subject test (of 7) (6) | 0.1301 r held-out subjects, 2025 [[3]](#ref-3) | behind |
| M13 Device and cost | Offline, GPU | Laboratory | – | not applicable |

## Where the claims outrun the evidence

- "A fully causal architecture" (§1): within each 3 s window the attention is unmasked (code), so each sample waits for up to 3 s of later EEG: block-causal with up to one window of latency, not sample-causal as online use needs.
- The forecaster takes "the model's own previous output" (§3.2), but the code feeds the EEG branch's estimate on the previous window, and training and validation always supply the true past envelope. DECAF-Oracle (0.200, Table 1) matches that condition, so its 0.030 margin measures the train-test context mismatch as much as headroom<!--calc-->.
- Inconsistencies: a 3 s window against a 3.5 s forecast (§3.2); Eq. 5 weights L1 by 1 and Pearson r by 0.2, the repository notes the reverse; the Oracle is a mean in Table 1, a "median" in §4.
- Fig. 3 credits the forecaster with high-frequency power, yet alone it scores r = 0.016 (§4); the authors note the advantage vanishes at -10 dB EEG noise (§4).
- All models get 10 epochs (§3.1); the retrained VLAAI's 0.153 (Table 1) sits below VLAAI's own median of 0.19 on other data [[4]](#ref-4), a caution only.

## What the field needs next

- M06: equal EEG span for all models, and DECAF with the forecaster replaced by the past-window EEG estimate, to isolate the prior.
- M12: the official test sets, held-out subjects included, three or more seeds, and HappyQuokka with its conditioner.

## Questions for the authors

- How many training runs lie behind each Table 1 value?
- Were all models scored on the same segments: 3 s windows (§3.1), 3.5 s halves of 7 s windows, or the 5 s windows of the baseline configuration in the code?
- At test time, is the context the fused previous output or the EEG estimate on the previous window?
- How do DECAF and the baselines score on held-out subjects?

## Appendix: literature search

- M06 eeg-speech-regression-network-output-feedback. Inclusion rule: neural networks that regress a continuous speech representation (envelope, mel spectrogram or waveform) from scalp EEG recorded during listening; linear backward decoders, match/mismatch and attention classifiers, encoding models, imagined or produced speech, MEG, fMRI, intracranial recordings, reviews and neurophysiology studies excluded; versions merged. Prior = before 2025-08; [concurrent] 2025-08 to 2026-08; [later] after (target first public 2026-02). Pattern match: 31 unique studies, plus 102 matches of an output-feedback keyword scan over the main text; every candidate decided (11 prior, 2 [concurrent], 1 [later] studies in the collection; the rest excluded). Prior studies in the collection: Ciccarelli 2019, Zhang 2020, an infant CNN study 2021, VLAAI 2022, FESDE 2024, a cross-attention WaveNet 2024, ADT 2024, the contrastive transformer 2024, SDN-Net 2025, SSM2Mel 2025, DMF2Mel 2025. Prior studies without source text, designs from the 2023 review by Puffay et al. (Tables 2-3), VLAAI and the target: de Taillez et al. (FCNN), Thornton et al. 2022, Xu et al. 2022a (transformer), Xu/Zhang et al. 2022b (LSTM), Piao et al. 2023 (HappyQuokka). Excluded from that review's list: seven attention classifiers (Shree 2016, Tian and Ma 2020, Su 2021, Zakeri 2021, Lu 2021, Kuruvila 2021, Vandecappelle 2021) and a speech denoiser (Hosseini 2021); also excluded: Thakkar et al. 2024 (representation study, no envelope regressor). Designs of the 16 prior studies: direct mapping 14; earlier predictions fed into the output within a segment 1 (VLAAI); earlier predictions used in training only 1 (de Taillez); prior carried across windows by a forecaster and gate 0. Recall sample: 30 of the 102 output-feedback matches inspected, none an EEG speech regressor. Read in full: [[4]](#ref-4), [[2]](#ref-2), [[3]](#ref-3). Known-item recall 1.0 (6 of 6).
- M12 eeg-speech-regression-network-test-subjects. Inclusion rule: the M06 networks evaluated on SparrKULee or the ICASSP auditory EEG challenge data, the benchmark the target names, which defines a held-out-subjects test set. Prior studies: 7 (VLAAI, ADT, the contrastive transformer, the WaveNet study, SSM2Mel, DMF2Mel; HappyQuokka without source text, its held-out-subject score per [[3]](#ref-3)). Unseen-subject test 6 of 7; none reported 1 of 7 (SSM2Mel). Read in full: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2). Known-item recall 1.0.
- Code consulted for conditions the text omits: github.com/carankt/DECAF, commit f4c5dbe (2026-05-16), which the paper's repository link (github.com/JHU-LCAP/DECAF) points to.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Thakkar, K., Elhilali, M. “DECAF: Dynamic Envelope Context-Aware Fusion for Speech-Envelope Reconstruction from EEG.” *ICASSP 2026 - 2026 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026, 1-5. doi:[10.1109/ICASSP55912.2026.11461383](https://doi.org/10.1109/ICASSP55912.2026.11461383). arXiv:[2602.19395](https://arxiv.org/abs/2602.19395). Target. First public as arXiv 2602.19395v1 (2026-02-23); ICASSP 2026 proceedings. [wiki: arxiv-2602.19395](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19395/article.md)
2. <a id="ref-2"></a>Liu, R., Liu, C., Cui, D., Zhang, H., Xu, X., Duan, Y., et al. “ADT Network: A Novel Nonlinear Method for Decoding Speech Envelopes From EEG Signals.” *Trends in Hearing*, 2024, 28, 23312165241282872. doi:[10.1177/23312165241282872](https://doi.org/10.1177/23312165241282872). Prior; not cited by the target; retrains HappyQuokka, VLAAI and other baselines on SparrKULee. [wiki: doi-10.1177-23312165241282872](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1177-23312165241282872/article.md) [wiki: pmc-11489951-adt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11489951-adt/article.md) [wiki: pmc-11489951-adt-envelope](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11489951-adt-envelope/article.md)
3. <a id="ref-3"></a>Bollens, L., Accou, B., Van hamme, H., Francart, T. “Contrastive representation learning with transformers for robust auditory EEG decoding.” *Scientific Reports*, 2025, 15, 28744. doi:[10.1038/s41598-025-13646-4](https://doi.org/10.1038/s41598-025-13646-4). Prior; not cited by the target; preprint Research Square 10.21203/rs.3.rs-5013011/v1 (2024-10); scores the official ICASSP 2023 test sets. [wiki: scirep-13646-eegcontrast](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/scirep-13646-eegcontrast/article.md)
4. <a id="ref-4"></a>Accou, B., Vanthornhout, J., Van hamme, H., Francart, T. “Decoding of the speech envelope from EEG using the VLAAI deep neural network.” *Scientific Reports*, 2023, 13(1), 812. doi:[10.1038/s41598-022-27332-2](https://doi.org/10.1038/s41598-022-27332-2). Prior; cited by the target and used as its baseline; first public as bioRxiv preprint 10.1101/2022.09.28.509945 (2022-09-30). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/decoding-of-the-speech-envelope-from-eeg-using-the-vlaai-deep-neural-network) [wiki: pmc-9842721-vlaai](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9842721-vlaai/article.md) [wiki: doi-10.1038-s41598-022-27332-2](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-022-27332-2/article.md)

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
- [`components/M06/eeg-speech-regression-network-output-feedback.csv`](../../components/M06/eeg-speech-regression-network-output-feedback.csv): M06 topic "eeg-speech-regression-network-output-feedback", every candidate paper with its decision (7345 slot-filled, 31 pattern match, usual design in 10, 3 read in full)
- [`components/M12/eeg-speech-regression-network-test-subjects.csv`](../../components/M12/eeg-speech-regression-network-test-subjects.csv): M12 topic "eeg-speech-regression-network-test-subjects", every candidate paper with its decision (7345 slot-filled, 31 pattern match, usual design in 10, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

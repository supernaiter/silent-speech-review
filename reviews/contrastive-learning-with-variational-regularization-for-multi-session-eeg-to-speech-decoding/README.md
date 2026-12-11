# Contrastive Learning with Variational Regularization for Multi-Session EEG-to-Speech Decoding

Tomoaki Mizuno, Toru Nakashika. APSIPA ASC 2026. [arXiv:2608.16360](https://arxiv.org/abs/2608.16360)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Passive listening, each utterance on three days | Passive listening |  | ● Standard (SpREAD corpus.) |
| M02 Teacher signal | Cross-session same-utterance InfoNCE; KL on side branch | Regression loss only, of 11 prior | 6 of 11 | ● Standard (New positives; one listener; no reruns reported.) |
| M03 Train / calibrate | Per-listener model, VTN settings; HiFi-GAN on corpus speech | Per-subject training |  | ● Standard (Seed and checkpoint rule not stated.) |
| M04 Use-time act | Passive listening | Passive listening |  | ● Standard (Production and imagery untested.) |
| M05 Sensing | 64-channel scalp EEG, 1-40 Hz | Scalp EEG |  | ● Standard (Re-referencing not stated.) |
| M06 Decoding | VTN Transformer mel decoder | Neural regression to mel |  | ● Standard (Authors’ 2024 baseline.) |
| M07 Runtime aids | None | None |  | – Not applicable (No language model at use time.) |
| M08 Output | 80-band log-mel, HiFi-GAN waveform | Mel and neural vocoder |  | ● Standard (Output unintelligible (CER about 0.95).) |
| M09 Confirmation | None (offline) | Confirmation step |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Correction loop |  | – Not applicable (Offline study.) |
| M11 Eval reference | Stimulus speech; split by text | Stimulus audio as reference |  | ● Standard (Shared-sentence placement not stated.) |
| M12 Evaluation | CER, SECS, PCC, probes on one listener; no shuffled-EEG CER, no repeated training runs | Correlation with target spectrogram |  | ✕ Not reported (No floor CER, no repeated training runs.) |
| M13 Hardware & limits | Offline laboratory recordings | Laboratory |  | ● Standard (No latency or live test.) |

</details>

## Verdict

On the single-listener SpREAD corpus the decoder [[1]](#ref-1) lowers the character error rate (CER) of speech reconstructed from listening EEG from 0.968 to 0.948 against its own Transformer baseline (Table I); an earlier SpREAD result exists only in the authors' dataset report, unquantified here (§II), so there is no shared measure at release or today; both values lie within 0.06 of the 1.0 an empty transcript would score<!--calc-->. The change is training-only supervision (M02): positives from repeated EEG responses to one utterance in different sessions, plus a KL term on a side branch that bypasses the decoder (Fig. 1). None of 11 classified earlier EEG heard-speech regression decoders forms positives from repeated responses, though two use EEG-speech contrastive losses [[2]](#ref-2) [[3]](#ref-3) (Appendix); with one listener and no repeated training runs reported the component is standard, not ahead. The session-invariance claim holds at the encoder (session probe 2.08% against 2.2% chance, Table III); the claim that this yields speech content does not, because the 0.020 CER gain sits at the floor with no floor control. The speaker-identity "trend" is not supported: speaker similarity falls below the baseline (0.176 against 0.190, Table I).

## Against the field, component by component

### M02 Training-only supervision: cross-session positives and a side-branch KL term

**Usual approach:** Of 11 earlier EEG heard-speech regression decoders classified by training loss, 6 train with the regression or reconstruction loss alone, including the authors' own Transformer baseline [[4]](#ref-4) and SSM2Mel [[5]](#ref-5) (Appendix). This paper adds same-utterance cross-session InfoNCE and a KL term toward a standard Gaussian (Fig. 1).

**State of the art:** – (no comparable SpREAD result up to 2026; Appendix).

DMF2Mel adds a symmetric EEG-to-audio InfoNCE term (§4) [[2]](#ref-2), and Bollens et al. pair each EEG segment with its time-matched stimulus [[3]](#ref-3); both align EEG to speech. SDN-Net removes subject identity, not session [[6]](#ref-6). None of the 11 classified earlier decoders uses repeated EEG responses as positives (Appendix). The nearest design lies outside decoding: CL-SSTER pairs different listeners' EEG for identical stimuli [[7]](#ref-7), which the authors distinguish (§III-B). The KL half has precedent: Lee et al. map EEG and speech latents onto each other with a KL term [[8]](#ref-8) [[9]](#ref-9); new is only that the regularised variable bypasses the decoder, and feeding it brings no gain (Table II).

Verdict standard: the design is new (Appendix), but one listener, no reported reruns and a 2.1% relative CER change<!--calc--> give no repetition for ahead. The ablation shows contrastive training alone cutting session-probe accuracy from 25.2% to 2.78% while mel correlation drops from 0.282 to 0.262; the KL term returns it to 0.274 (Tables I and III).

### M12 Evaluation: a gain at the floor without a floor reference

**Usual approach:** Earlier EEG mel decoders report correlation with the target spectrogram [[2]](#ref-2); this paper adds ASR error rate, speaker similarity and probes, within one listener (§IV-C).

**State of the art:** – (no study up to 2026 reports CER on SpREAD besides this paper, §II).

This undoes the conclusion that the method "helps extract EEG representations relevant to listened speech" (§VI). Every configuration sits between 0.948 and 0.974 CER (Table I), and no CER is given for shuffled EEG, the reference that would show whether 0.948 beats chance. The paper reports the CER gain as significant in paired Wilcoxon tests over 432 evaluation samples (§IV-C, §V), but these are three recordings of each of 144 texts (§IV-A)<!--calc-->, so the units are not independent. Speaker probing at 7.18% stands 1.3 standard errors above the 5.56% chance level<!--calc-->, and the authors report its gain over contrastive training alone as not significant (p = 0.087, §V).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Passive listening, each utterance on three days | Passive listening | – | standard |
| M02 Training-only supervision | Cross-session same-utterance InfoNCE; KL on side branch | Regression loss only, of 11 prior (6) | – | standard |
| M03 Training and adaptation | Per-listener model, VTN settings; HiFi-GAN on corpus speech | Per-subject training | – | standard |
| M04 Use-time action | Passive listening | Passive listening | – | standard |
| M05 Sensors | 64-channel scalp EEG, 1-40 Hz | Scalp EEG | – | standard |
| M06 Processing and decoding | VTN Transformer mel decoder | Neural regression to mel | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | 80-band log-mel, HiFi-GAN waveform | Mel and neural vocoder | – | standard |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Stimulus speech; split by text | Stimulus audio as reference | – | standard |
| M12 Evaluation | CER, SECS, PCC, probes on one listener; no shuffled-EEG CER, no repeated training runs | Correlation with target spectrogram | – | not reported |
| M13 Device and cost | Offline laboratory recordings | Laboratory | – | standard |

## Where the claims outrun the evidence

- "Positive trend in speaker identity" (§V) rests on the probe alone; speaker similarity of the proposed model (0.176) is below the baseline (0.190) and the KL-only model (0.193, Table I).
- Session invariance is measured on what the contrastive loss optimises: the probe reads the utterance-averaged encoder states from which the contrastive latent is computed (§IV-C). It shows the loss worked, not that sessions limited decoding: the KL-only model keeps 24.8% session accuracy with the baseline's CER (Tables I and III).
- The authors argue that trial averaging fails on continuous speech because latency jitter accumulates (§I), but they do not test this on SpREAD, although each utterance has three recordings.
- The authors concede that one participant limits generalisability (§IV-A); the abstract's CER claim omits it.

## What the field needs next

- M02: cross-session positives on a multi-listener corpus with repeated stimuli, against DMF2Mel's EEG-speech contrastive loss on the same data.
- M12: CER on shuffled EEG, three or more seeds per configuration, and listener transcription.
- M02/M12: a three-trial averaged-input baseline, the alternative the method replaces.

## Questions for the authors

- Are the 50 sentences shared by all 18 stimulus speakers confined to one partition, or can a test sentence appear in training spoken by another speaker (§IV-A)?
- Which seed and checkpoint rule produced each row?
- Was the HiFi-GAN vocoder trained on evaluation-set speech?
- Does Table I's speaker probe use the development or the evaluation partition?

## Appendix: literature search

**M02, eeg-heard-speech-decoder-cross-trial-contrastive-objective.** Inclusion rule: neural-network decoders that regress a continuous acoustic feature of heard speech (envelope, mel spectrogram, MFCC or waveform) from scalp EEG recorded during listening, classified by the training-only representation objective added to the regression loss; linear decoders, match-mismatch and attention classifiers, intracranial, MEG and fMRI, imagery and production tasks, text output, datasets and reviews excluded; versions merged by title; works the target cites screened by the same rule. Prior means first public before 2026-02; [concurrent] 2026-02 to 2027-02 (target arXiv v1, 2026-08-17). Counts: 31 slot-filled unique studies; 121 pattern match (unique studies) and 1 further keyword match, all decided together with the screened population of the EEG acoustic-regression topic tables, re-dated to this target and extended with the target's references (its 2024 baseline [[4]](#ref-4) included; the authors' SpREAD dataset report, cited as their reference 19 with no figure quoted, is the only earlier SpREAD result; CL-SSTER [[7]](#ref-7), Défossez et al. 2023, and the intracranial, method and tool references excluded). Prior: 19 unique studies; 11 classified at the passage stating the training loss, 8 without source text unclassified. Design among the 11 (confirmed, one label per study): regression loss only 6 (usual design); cross-modal KL term 2 [[8]](#ref-8) [[9]](#ref-9); EEG-speech contrastive loss 2 [[2]](#ref-2) [[3]](#ref-3); subject-identity removal 1 [[6]](#ref-6); positives from repeated responses to the same stimulus 0. [Concurrent]: 5 studies (DECAF, MindVoice, HFFN-ID, SENSE, NeuroToken); one 2026 thesis is date unresolved. Keyword check over the whole collection for positive pairs built from the same stimulus, sessions or repetitions: 3 records, the target and two versions of Bollens et al., whose positives are time-matched EEG and stimulus. Read at the passage stating the training loss: [[2]](#ref-2), [[3]](#ref-3), [[8]](#ref-8), [[9]](#ref-9) (prior); [[6]](#ref-6) and CL-SSTER at their abstracts. Known-item recall of the keyword pattern: 0.6 (3 of 5 known items).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Mizuno, T., Nakashika, T. “Contrastive Learning with Variational Regularization for Multi-Session EEG-to-Speech Decoding.” *2026 Asia Pacific Signal and Information Processing Association Annual Summit and Conference (APSIPA ASC)*, 2026. doi:[10.48550/arXiv.2608.16360](https://doi.org/10.48550/arXiv.2608.16360). arXiv:[2608.16360](https://arxiv.org/abs/2608.16360). Target. arXiv v1 (17 Aug 2026). [wiki: arxiv-2608.16360](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.16360/article.md)
2. <a id="ref-2"></a>Fan, C., Zhang, S., Zhang, J., Liu, E., Li, X., Zhao, G., et al. “DMF2Mel: A Dynamic Multiscale Fusion Network for EEG-Driven Mel Spectrogram Reconstruction.” *Proceedings of the 33rd ACM International Conference on Multimedia (MM)*, 2025, 6977-6985. doi:[10.1145/3746027.3755501](https://doi.org/10.1145/3746027.3755501). arXiv:[2507.07526](https://arxiv.org/abs/2507.07526). Prior; cited by the target [7]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dmf2mel-a-dynamic-multiscale-fusion-network-for-eeg-driven-mel-spectrogram-reconstruction) [wiki: arxiv-2507.07526](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.07526/article.md) [wiki: arxiv-2507-07526-dmf2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507-07526-dmf2mel/article.md)
3. <a id="ref-3"></a>Bollens, L., Accou, B., Van hamme, H., Francart, T. “Contrastive representation learning with transformers for robust auditory EEG decoding.” *Scientific Reports*, 2025, 15, 28744. doi:[10.1038/s41598-025-13646-4](https://doi.org/10.1038/s41598-025-13646-4). Prior; preprint Research Square 2024-10; not cited by the target. [wiki: scirep-13646-eegcontrast](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/scirep-13646-eegcontrast/article.md) [wiki: pmc-12329020-contrastaad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12329020-contrastaad/article.md)
4. <a id="ref-4"></a>Mizuno, T., Kishida, T., Yoshimura, N., Nakashika, T. “An Investigation on the Speech Recovery from EEG Signals Using Transformer.” *2024 Asia Pacific Signal and Information Processing Association Annual Summit and Conference (APSIPA ASC)*, 2024, 1-6. doi:[10.1109/APSIPAASC63619.2025.10848702](https://doi.org/10.1109/APSIPAASC63619.2025.10848702). Prior; same group; baseline of the target (Sec. II). Earlier version: IEICE Technical Report SP2023-90, 2024.
5. <a id="ref-5"></a>Fan, C., Zhang, S., Zhang, J., Pan, Z., Lv, Z. “SSM2Mel: State Space Model to Reconstruct Mel Spectrogram from the EEG.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10888785](https://doi.org/10.1109/ICASSP49660.2025.10888785). arXiv:[2501.10402](https://arxiv.org/abs/2501.10402). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ssm2mel-state-space-model-to-reconstruct-mel-spectrogram-from-the-eeg) [wiki: arxiv-2501.10402](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.10402/article.md) [wiki: arxiv-2501-10402-ssm2mel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501-10402-ssm2mel/article.md)
6. <a id="ref-6"></a>Zhang, L., Liu, J., Xie, L. “Subject Disentanglement Neural Network for Speech Envelope Reconstruction from EEG.” *2024 IEEE International Conference on Bioinformatics and Biomedicine (BIBM)*, 2024, 4002-4005. doi:[10.1109/BIBM62325.2024.10821973](https://doi.org/10.1109/BIBM62325.2024.10821973). arXiv:[2501.08693](https://arxiv.org/abs/2501.08693). Prior; arXiv v1 2025-01; not cited by the target. [wiki: arxiv-2501.08693-sdnnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.08693-sdnnet/article.md)
7. <a id="ref-7"></a>Shen, X., Tao, L., Chen, X., Song, S., Liu, Q., Zhang, D. “Contrastive learning of shared spatiotemporal EEG representations across individuals for naturalistic neuroscience.” *NeuroImage*, 2024, 301, 120890. doi:[10.1016/j.neuroimage.2024.120890](https://doi.org/10.1016/j.neuroimage.2024.120890). arXiv:[2402.14213](https://arxiv.org/abs/2402.14213). Prior; cited by the target [14]; not a speech decoder.
8. <a id="ref-8"></a>Lee, J., Kommineni, A., Feng, T., Avramidis, K., Shi, X., Kadiri, S. R., et al. “Toward Fully-End-to-End Listened Speech Decoding from EEG Signals.” *Proc. Interspeech 2024*, 2024, 1500-1504. doi:[10.21437/Interspeech.2024-223](https://doi.org/10.21437/Interspeech.2024-223). arXiv:[2406.08644](https://arxiv.org/abs/2406.08644). Prior; not cited by the target. [wiki: arxiv-2406.08644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.08644/article.md) [wiki: isca-lee24c-e2eeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c-e2eeeg/article.md) [wiki: isca-lee24c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c_interspeech/article.md)
9. <a id="ref-9"></a>Lee, J., Feng, T., Kommineni, A., Kadiri, S. R., Narayanan, S. “Enhancing Listened Speech Decoding from EEG via Parallel Phoneme Sequence Prediction.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10887915](https://doi.org/10.1109/ICASSP49660.2025.10887915). arXiv:[2501.04844](https://arxiv.org/abs/2501.04844). Prior; cited by the target [4]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/enhancing-listened-speech-decoding-from-eeg-via-parallel-phoneme-sequence-prediction) [wiki: arxiv-2501.04844](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04844/article.md)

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
- [`components/M02/eeg-heard-speech-decoder-cross-trial-contrastive-objective.csv`](../../components/M02/eeg-heard-speech-decoder-cross-trial-contrastive-objective.csv): M02 topic "eeg-heard-speech-decoder-cross-trial-contrastive-objective", every candidate paper with its decision (31 slot-filled, 121 pattern match, usual design in 6, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

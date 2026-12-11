# SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding

Jisoo Park, Seonghak Lee, Hyojin Park, Junseok Kwon. arXiv preprint, 2026 (first public September 2026). arXiv: [2609.37601](https://arxiv.org/abs/2609.37601)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening to synthesized N400 sentences | Listening to speech stimuli |  | ● Standard (N400 set, as in FESDE.) |
| M02 Teacher signal | CLIP text alignment on congruent trials, plus phoneme CTC | Acoustic or envelope targets only; of 19 prior | 19 of 19 | ▲ Ahead (Gain repeated on three encoders from reruns; semantic effect small and inconsistent.) |
| M03 Train / calibrate | Pooled 18 subjects, 200k iterations | Supervised training from scratch |  | ● Standard (Baselines 100k iterations.) |
| M04 Use-time act | Listening | Listening |  | ● Standard (Offline perception task.) |
| M05 Sensing | 128-channel scalp EEG | Research-grade scalp EEG |  | ● Standard (FESDE preprocessing.) |
| M06 Decoding | Electrode-geometry graph encoder | Encoder without an electrode graph; of 19 prior | 19 of 19 | ● Standard (Removing graph and skip costs 0.18 dB (Table 2).) |
| M07 Runtime aids | None | None for acoustic output |  | ● Standard (No language model.) |
| M08 Output | Speech waveform | Speech waveform or mel spectrogram |  | ● Standard (Phoneme head discarded at inference.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Stimulus audio and transcripts | Stimulus audio |  | ● Standard (Semantic metrics on congruent trials only.) |
| M12 Evaluation | Fixed step 200k; plateau split unnamed; released code validates on test lists | Unseen-subject result alongside held-out stimuli |  | ✕ Not reported (Released config selects checkpoints on the test lists.) |
| M13 Hardware & limits | Offline, public data | Offline |  | ● Standard (No real-time or clinical test.) |

</details>

## Verdict

On held-out sentences of the N400 EEG set, SENSE reaches 10.44 dB MCD and 28.50 Mel-Corr (Table 1) [[1]](#ref-1) against 10.18 dB and 27.10 published for FE-Phoneme [[2]](#ref-2), below the best prior result on MCD on all three splits (by 0.26, 0.35 and 0.15 dB) and level on Mel-Corr<!--calc-->; today the [concurrent] Kapoor thesis reports 9.87 dB and 51.89 on the same split with outside EEG pretraining [[3]](#ref-3). The claimed lead over "prior methods" holds only against SENSE's own reruns, and its rerun of FE-Phoneme (10.73, 10.65, 10.52 dB) scores below FE-Phoneme's published values (10.18, 9.58, 10.29)<!--calc-->. The semantic loss (M02) is ahead: none of 19 earlier EEG decoders of heard-speech acoustics aligns with a text embedding (Appendix), and it improves three encoders by 0.41 to 0.80 dB (Tables 1-3)<!--calc-->, though every gain starts from a rerun. The graph encoder (M06) is new to this setting (0 of 19, Appendix) yet standard, costing 0.18 dB when removed (Table 2)<!--calc-->. With word error rates near 1 and BERTScore near 0.1 for every system, no recovered meaning is shown.

## Against the field, component by component

### M02 Training-only supervision: alignment with a pretrained text embedding

**Usual approach:** All 19 earlier neural-network decoders that regress heard-speech acoustics from scalp EEG train on acoustic or envelope targets only (Appendix); FESDE and FE-Phoneme use mel, KL and adversarial losses plus, in FE-Phoneme, a phoneme CTC head [[4]](#ref-4), [[2]](#ref-2).

**State of the art:** The [concurrent] Kapoor thesis (2026) leads with 9.87 dB and 51.89 on held-out sentences, without a semantic loss but with outside EEG pretraining [[3]](#ref-3); SENSE is 0.57 dB behind<!--calc-->.

The nearest earlier design, an ECoG decoder, contrasts the neural latent with acoustic features, not text [[5]](#ref-5). Inside SENSE: removing the loss costs 0.41 dB and 2.64 Mel-Corr on held-out subjects, shuffled targets give 10.38 dB against 10.34 without it (Table 2), and it improves FESDE and FE-Phoneme by 0.80 and 0.61 dB (Table 3)<!--calc-->. Ahead by design, repeated on three encoders, one held-out pair. Every gain starts from the authors' reruns: FE-Phoneme with the loss (10.04 dB) stays 0.46 dB short of FE-Phoneme's published 9.58 dB without it [[2]](#ref-2)<!--calc-->, so no benefit is shown for a baseline trained to its published level. The semantic effect is small and inconsistent across the paper's tables: +0.033 BERTScore in Table 2, +0.006 in Table A.8, +0.004 under null conditioning in Table A.7<!--calc-->. The authors concede this (App. A.9.3).

### M06 Processing: graph encoder over electrode geometry

**Usual approach:** None of the 19 earlier decoders in this population builds a graph over electrodes; they use convolutional, state-space, recurrent or transformer encoders (Appendix). The nearest graph use in neural speech decoding, an sEEG sentence decoder, puts its GNN over articulation attributes, not electrodes [[6]](#ref-6).

**State of the art:** The Kapoor thesis (2026) [concurrent], 9.87 dB on held-out sentences, uses a pretrained EEG transformer, no graph [[3]](#ref-3).

Scalp geometry beats a random graph, 10.40 against 10.67 dB (Table 4), and removing the graph and its skip path costs 0.18 dB at equal training (10.11 against 9.93, Table 2)<!--calc-->. Against FE-Phoneme, both with the semantic loss, the margin is 0.11 dB (Table 3), a third of the 0.31 dB SENSE gains from 100k to 200k iterations (Table A.2)<!--calc-->. Standard: new to the setting, shown once, small gain.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening to synthesized N400 sentences | Listening to speech stimuli | – | standard |
| M02 Training-only supervision | CLIP text alignment on congruent trials, plus phoneme CTC | Acoustic or envelope targets only; of 19 prior (19) | Kapoor 2026 [concurrent], 9.87 dB, held-out sentences, outside EEG pretraining [[3]](#ref-3) | ahead |
| M03 Training and adaptation | Pooled 18 subjects, 200k iterations | Supervised training from scratch | – | standard |
| M04 Use-time action | Listening | Listening | – | standard |
| M05 Sensors | 128-channel scalp EEG | Research-grade scalp EEG | – | standard |
| M06 Processing and decoding | Electrode-geometry graph encoder | Encoder without an electrode graph; of 19 prior (19) | Kapoor 2026 [concurrent], 9.87 dB, held-out sentences, outside EEG pretraining [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None | None for acoustic output | – | standard |
| M08 Output | Speech waveform | Speech waveform or mel spectrogram | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Stimulus audio and transcripts | Stimulus audio | – | standard |
| M12 Evaluation | Fixed step 200k; plateau split unnamed; released code validates on test lists | Unseen-subject result alongside held-out stimuli | – | not reported |
| M13 Device and cost | Offline, public data | Offline | – | standard |

## Where the claims outrun the evidence

- "Consistently outperforms prior methods" (Abstract, Sec. 5) is measured against reruns "retrained using their official implementations" (Sec. 4); FE-Phoneme's own Table II is not discussed [[2]](#ref-2), and on held-out sentences SENSE's CLIP-Sim equals FESDE's, 0.7601 (Table 1).
- The two papers' scorers are not shown to agree: SENSE's rerun of FESDE scores 19.14, 18.70 and 19.87 Mel-Corr against 13.97, 13.65 and 13.05 in FE-Phoneme's Table II, while its FE-Phoneme rerun scores below the published values (Table 1) [[2]](#ref-2).
- "All models are trained with five random seeds" (Appendix A.5), but the released README reports five inference seeds of one checkpoint; if Table 1 follows it, its ± values are sampling noise.
- Appendix A.5 evaluates the step-200,000 checkpoint "where validation performance plateaus" with no validation split named; the released config validates on the test lists (configs/sense.json).
- SENSE's WER is 0.9948 to 1.0375 (Table 1), "an open challenge" in the authors' words (Sec. 4.1); retrieval, 2.8% top-1 against 0.23% chance (Table A.5), is modest by their account.

## What the field needs next

- M12: published baseline numbers beside reruns, selection on a split disjoint from the test lists, five trained models per system [[2]](#ref-2).
- M02: the semantic loss added to baselines trained to their published level, and against a fixed random embedding per sentence.
- M06: graph and FE-Phoneme encoders at equal iterations, both with the semantic loss, over three held-out pairs.

## Questions for the authors

- Which FE-Phoneme configuration does Table 1 reproduce, why is it 0.55 dB worse than its published 10.18 dB, and what does your scorer give for FE-Phoneme's released checkpoint<!--calc-->?
- Were the baselines' checkpoints also selected on the test lists, and how long did the Table 3 baselines train?
- Which split do Tables A.6-A.8 use, and why does Table A.8's full-model BERTScore (0.096) differ from Table 2's (0.1088)?

## Appendix: literature search

Window: prior = first public before 2026-03; [concurrent] 2026-03 to 2027-03; [later] after 2027-03 (target first public 2026-09, arXiv v1). One population for both topics: the include decisions of the M06 topic table below, versions merged by title. Prior studies (19): de Taillez 2017, Ciccarelli 2019, Krishna 2019, Zhang 2020, the infant decoding study 2022, Thornton 2022, VLAAI 2022, HappyQuokka 2023, Sea-Wave 2023, ConvConcatNet 2024, the cross-attention WaveNet 2024, FESDE 2024 [[4]](#ref-4), ADT 2024, FE-Phoneme 2025 [[2]](#ref-2), the subject-disentanglement network 2025, SSM2Mel 2025, DMF2Mel 2025, the contrastive transformer 2025 and DECAF 2026 (five with no source text in the collection carry the backbone recorded in the table). [Concurrent] 4: MindVoice, the Kapoor thesis [[3]](#ref-3), HFFN-ID, NEUROTOKEN. [Later] 0. Unclassified 0.

- M06, eeg-acoustic-feature-regression-backbone (topic table, appended). Inclusion rule: neural-network decoders that regress a continuous acoustic feature of heard speech (envelope, mel spectrogram, MFCC or waveform) from scalp EEG during listening; linear decoders, classification-only networks, intracranial, MEG-only, imagery and production tasks, text output, datasets and reviews excluded. Counts: slot-filled 7345 unique studies; keyword matches 116 unique studies; screened records 323. Electrode-graph encoder 0 of 19 prior (confirmed); usual design, encoder without an electrode graph, 19 of 19. Collection check: 245 papers carry a graph-network term and a neural-recording term in the main text; those with speech-synthesis terms were read at the matching passage, and none before 2026-03 synthesizes speech through an electrode graph ([[6]](#ref-6) uses a GNN over articulation attributes; a [concurrent] thought-to-speech cascade of July 2026 uses graph attention before text-to-speech). Known-item recall 1.0. Read in full: [[2]](#ref-2); at the matching passage: [[6]](#ref-6).
- M02, semantic-embedding-alignment-in-neural-speech-synthesis (new topic). Inclusion rule: the population above; design compared: training alignment of the EEG latent with a pretrained text or semantic embedding (CLIP, SBERT, CLAP text, word or sentence embeddings); alignment with the speech audio or envelope is a different design. Counts: slot-filled 31 unique studies; keyword matches 116 unique studies. Text or semantic alignment 0 of 19 prior (confirmed); usual design, acoustic or envelope targets only, 19 of 19 (the 2025 contrastive transformer aligns EEG with the speech stimulus). Collection check for CLIP, SBERT, CLAP and text or semantic embedding terms with a neural-recording and a speech-synthesis term: an ECoG thesis (2025) and [[5]](#ref-5) contrast ECoG with acoustic features; an EEG study (2024) contrasts EEG with speech segments without synthesis; none aligns a speech synthesizer with a text embedding before 2026-03. Known-item recall 1.0. Read: [[2]](#ref-2), [[5]](#ref-5); state of the art [[3]](#ref-3), Table 7.2.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Park, J., Lee, S., Park, H., Kwon, J. “SENSE: Semantic Neural Speech Synthesis from Brain Dynamics via Spatial Graph Encoding.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.37601](https://doi.org/10.48550/arXiv.2609.37601). arXiv:[2609.37601](https://arxiv.org/abs/2609.37601). Version read: arXiv v1. [wiki: arxiv-2609.37601-sense](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.37601-sense/article.md)
2. <a id="ref-2"></a>Lee, J., Feng, T., Kommineni, A., Kadiri, S. R., Narayanan, S. “Enhancing Listened Speech Decoding from EEG via Parallel Phoneme Sequence Prediction.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10887915](https://doi.org/10.1109/ICASSP49660.2025.10887915). arXiv:[2501.04844](https://arxiv.org/abs/2501.04844). Prior; FE-Phoneme; first public as arXiv:2501.04844v1 (8 Jan 2025). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/enhancing-listened-speech-decoding-from-eeg-via-parallel-phoneme-sequence-prediction) [wiki: arxiv-2501.04844](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2501.04844/article.md)
3. <a id="ref-3"></a>Kapoor, A. “Decoding Listened Speech From Raw EEG Signals Using Subject-Independent Embeddings and Pre-Trained Foundation Models.” *Master's thesis, University of Eastern Finland*, 2026. <https://urn.fi/urn:nbn:fi:uef-20261375> Same N400 splits; baseline row copied from FE-Phoneme. [concurrent] [wiki: uef-20261375-listenss](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/uef-20261375-listenss/article.md) [wiki: uef-kapoor26_thesis](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/uef-kapoor26_thesis/article.md)
4. <a id="ref-4"></a>Lee, J., Kommineni, A., Feng, T., Avramidis, K., Shi, X., Kadiri, S. R., et al. “Toward Fully-End-to-End Listened Speech Decoding from EEG Signals.” *Interspeech*, 2024, 1500-1504. doi:[10.21437/Interspeech.2024-223](https://doi.org/10.21437/Interspeech.2024-223). arXiv:[2406.08644](https://arxiv.org/abs/2406.08644). Prior; FESDE. [wiki: arxiv-2406.08644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.08644/article.md) [wiki: isca-lee24c-e2eeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c-e2eeeg/article.md) [wiki: isca-lee24c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee24c_interspeech/article.md)
5. <a id="ref-5"></a>Ben Ticha, M. B., Ran, X., Saldanha, G., Le Godais, G., Roussel, P., Aubert, M., et al. “Neural Decoding of Overt Speech from ECoG Using Vision Transformers and Contrastive Representation Learning.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2512.04618](https://doi.org/10.48550/arXiv.2512.04618). arXiv:[2512.04618](https://arxiv.org/abs/2512.04618). Prior; ECoG, contrastive loss against acoustic features. [wiki: arxiv-2512.04618](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2512.04618/article.md)
6. <a id="ref-6"></a>Feng, C., Cao, L., Wu, D., Zhang, E., Wang, T., Jiang, X., et al. “Acoustic Inspired Brain-to-Sentence Decoder for Logosyllabic Language.” *Cyborg and Bionic Systems*, 2025, 6, 0257. doi:[10.34133/cbsystems.0257](https://doi.org/10.34133/cbsystems.0257). Prior; first public as bioRxiv 10.1101/2023.11.05.562313 (5 Nov 2023); sEEG. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language) [wiki: doi-10.1101-2023.11.05.562313](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2023.11.05.562313/article.md) [wiki: doi-10.34133-cbsystems.0257](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.34133-cbsystems.0257/article.md) [wiki: pmc-12038182-seeg-mandarin](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12038182-seeg-mandarin/article.md) [wiki: pmc-12038182-logo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12038182-logo/article.md)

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
- [`components/M02/semantic-embedding-alignment-in-neural-speech-synthesis.csv`](../../components/M02/semantic-embedding-alignment-in-neural-speech-synthesis.csv): M02 topic "semantic-embedding-alignment-in-neural-speech-synthesis", every candidate paper with its decision (31 slot-filled, 116 pattern match, usual design in 19, 4 read in full)
- [`components/M06/eeg-acoustic-feature-regression-backbone.csv`](../../components/M06/eeg-acoustic-feature-regression-backbone.csv): M06 topic "eeg-acoustic-feature-regression-backbone", every candidate paper with its decision (7345 slot-filled, 116 pattern match, usual design in 6, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

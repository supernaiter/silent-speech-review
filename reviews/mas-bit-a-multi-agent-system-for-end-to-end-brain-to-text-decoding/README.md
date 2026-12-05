# MAS-BIT: A Multi-Agent System for End-to-End BraIn-to-Text Decoding

Zhang, He, Zhang, Ma, Mesgarani. arXiv preprint, 2026. [arXiv:2611.29457](https://arxiv.org/abs/2611.29457)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Cued attempted sentences | Cued attempted speech |  | ● Standard (Benchmark recordings.) |
| M02 Teacher signal | Phoneme CTC; sentence loss | Phoneme CTC labels |  | ● Standard (BIT lineage.) |
| M03 Train / calibrate | Joint T12+T15 model | Per-participant model |  | ● Standard (1.04 pt over separate models.) |
| M04 Use-time act | Attempted speech | Attempted speech |  | ● Standard (Benchmark task.) |
| M05 Sensing | Utah arrays | Intracortical arrays |  | ● Standard (Benchmark recordings.) |
| M06 Decoding | Two experts + signal-reading arbiter | n-gram/WFST cascade, 17 prior | 15 of 17 | ● Standard (Best end-to-end; message gain within seed spread.) |
| M07 Runtime aids | No external LM | External n-gram/WFST, 17 prior | 15 of 17 | ● Standard (Best single E2E model.) |
| M08 Output | Sentence text | Text output |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Confirmation step |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Correction loop |  | – Not applicable (Offline study.) |
| M11 Eval reference | Benchmark labels | Cued sentence text |  | ● Standard (Hidden holdout labels.) |
| M12 Evaluation | One seed, hidden holdouts | Seed spread reported, 17 prior | 8 of 17 | ▼ Behind (No spread reported.) |
| M13 Hardware & limits | Offline; one GPU | Laboratory |  | ● Standard (Memory and time reported.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes the decoder (M06), with neural and phonetic specialists and an arbiter exchanging probability-weighted token embeddings on one frozen language model, and drops the external language model (M07). M06 is standard: it is the best end-to-end decoder on both benchmarks, but its repeated gains come from parts with precedents, a signal-reading arbiter (1.33 to 1.60 points, Sec. 5.4) and multi-pass decoding, while the new element, joint training through latent messages, rests on one seed and 0.06 to 0.58 points. M07 is standard: end-to-end single models predate it [[2]](#ref-2), [[3]](#ref-3), and the best LLM-merged cascades stay 1.5 to 1.9 points lower on every split [[4]](#ref-4), [[3]](#ref-3) (inference). M12 is behind: one training seed (App. A.4) where 8 of 17 prior benchmark studies report seed spread. About two thirds of the gain over BIT's end-to-end decoder appears already in a single-agent control (Table 16) (inference).

## Against the field, component by component

### M06 Decoding: specialists and a signal-reading arbiter

**Usual approach:** a phoneme CTC encoder with n-gram or WFST decoding, named in 15 of the 17 prior Brain-to-Text studies, followed by external LLM rescoring or merging in 10 (pattern match) [[5]](#ref-5).
**State of the art:** 5.01% on T12 and 2.36% on T15 private, a 10-seed mean with LLM merging of seed hypotheses (2026) [[4]](#ref-4), and 1.76% on T15 public from one merged submission of 29 models (2025) [[3]](#ref-3). MAS-BIT (6.929%, 3.892%, 3.606%) is 1.9, 1.5 and 1.8 points higher (inference), with lower WER than every other end-to-end decoder, including BIT's end-to-end ensemble (10.22% / 7.76%, Table 1).

The parts have precedents. The top Brain-to-Text '24 entries merged separately trained decoders with a fine-tuned LLM [[5]](#ref-5), [[6]](#ref-6), the winner also feeding it phonemes [[5]](#ref-5); an LLM that corrects ASR hypotheses while reading the acoustic signal predates it [[7]](#ref-7); the authors cite deliberation with signal access and embedding messages between agents (Sec. 2). Joint training through differentiable messages on neural input appears in 0 of 26 benchmark studies (Appendix), but its effect is small and single-seed: hard text costs 0.23 / 0.58 / 0.52 points, detached messages 0.42 / 0.06 / 0.42. The repeated effects are the signal-reading arbiter (message-only control: 1.52 / 1.33 / 1.60) and multi-pass decoding: against sequential dual-view refinement with matched adapters and passes, view-specific experts add 0.23 / 0.33 / 0.85 points (Table 16). Verdict: standard, with the best end-to-end result.

### M07 Language model: no external model at use time

**Usual approach:** an external n-gram or WFST model with a lexicon in 15 of 17 prior benchmark studies, LLM rescoring or merging in 10 (pattern match) [[8]](#ref-8). MAS-BIT uses none (Sec. 4.2).
**State of the art:** the per-split best above (2026) [[4]](#ref-4), [[3]](#ref-3); among single models the BIT cascade, 6.35% (T12) and 4.06% (T15 public) [[3]](#ref-3), is 0.58 points better on T12 and 0.454 points worse on T15 public (Sec. 5.2).

End-to-end decoders without an external model precede this paper [[2]](#ref-2), [[3]](#ref-3), [[9]](#ref-9), so the design is standard; the gain is accuracy and cost: the reproduced cascade needs 10.8 to 25.4 times the host RAM (Table 2), and a cascade on MAS-BIT's own encoder trails it by 0.37, 1.09 and 0.74 points (Sec. 5.2). Verdict: standard.

### M12 Evaluation: one seed on hidden holdouts

**Usual approach:** at most 8 of the 17 prior benchmark studies report spread over training seeds (pattern match): 10 seeds with paired tests [[8]](#ref-8), [[4]](#ref-4), 5 [[10]](#ref-10), 3 per ablation [[5]](#ref-5); BIT's single-model entries use one seed (App. H of [[3]](#ref-3)). MAS-BIT trains every system with seed 42 (App. A.4), one value per cell (Table 16).
**State of the art:** mean ± SEM over 10 seeds with paired t-tests on both holdouts (2026) [[4]](#ref-4).

On the same holdouts a causal Transformer shows SEMs of 0.12 to 0.26 points over 10 seeds [[4]](#ref-4), a seed SD near 0.4 to 0.8 points (inference), and [concurrent] MoDAl reports 18.8 ± 0.5 (95% CI, five seeds; Table 1). The message and expert gaps of Sec. 5.4 are at or below one seed SD. MAS-BIT starts from BIT encoders whose label-free pretraining can include holdout recordings, though BIT's exclusion test leaves its end-to-end WER unchanged [[3]](#ref-3). Verdict: behind the best comparable work [[4]](#ref-4); four earlier studies read report seed spread (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Cued attempted sentences | Cued attempted speech | – | standard |
| M02 Training-only supervision | Phoneme CTC; sentence loss | Phoneme CTC labels | – | standard |
| M03 Training and adaptation | Joint T12+T15 model | Per-participant model | – | standard |
| M04 Use-time action | Attempted speech | Attempted speech | – | standard |
| M05 Sensors | Utah arrays | Intracortical arrays | – | standard |
| M06 Processing and decoding | Two experts + signal-reading arbiter | n-gram/WFST cascade, 17 prior (pattern match 15) | 5.01% T12 [[4]](#ref-4); 1.76% T15 public [[3]](#ref-3) | standard |
| M07 Lexicon and LM | No external LM | External n-gram/WFST, 17 prior (pattern match 15) | 5.01% T12 [[4]](#ref-4); 1.76% T15 public [[3]](#ref-3) | standard |
| M08 Output | Sentence text | Text output | – | standard |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Benchmark labels | Cued sentence text | – | standard |
| M12 Evaluation | One seed, hidden holdouts | Seed spread reported, 17 prior (pattern match 8) | 10-seed mean ± SEM [[4]](#ref-4) | behind |
| M13 Device and cost | Offline; one GPU | Laboratory | – | standard |

## Where the claims outrun the evidence

- The paper scopes "state of the art" to end-to-end decoders (Sec. 4.2), but its cascade references stop at single models: Table 14 omits BIT's merged cascade (5.10%, 1.76%) [[3]](#ref-3), and LightBeam appears without its LLM correction (Table 15) though it reports 5.01% / 2.36% / 2.08% with it [[4]](#ref-4).
- The single-agent control already cuts T12 WER from 15.67% to 9.988%, 65% of the 8.74-point drop from BIT's end-to-end model, 66% on T15 public (Table 16) (inference); BIT also sampled where MAS-BIT decodes greedily (Appendix D).
- The authors concede the hard-text control changes both token content and gradient path (App. A.6); the gradient-only control moves T15 public by 0.06 points (Sec. 5.4).

## What the field needs next

1. M12: MAS-BIT and its message controls over five or more seeds with paired tests [[4]](#ref-4).
2. M07: seed-ensemble LLM merging of MAS-BIT outputs, to separate the language model from ensembling [[3]](#ref-3).
3. M06: a causal encoder with streaming arbitration (Sec. 6), run online against a single-model cascade.

## Questions for the authors

- How were holdout scores obtained, and how many holdout evaluations preceded the reported configuration?
- Did the released BIT checkpoints see the T12 or T15 holdout recordings in pretraining?

## Appendix: literature search

Ledger at wiki commit 730b0b4: 7,388 unique studies. One population serves all three topics: text decoders from the Brain-to-Text benchmark recordings (T12, '24 data; T15, '25 data). Prior means first public before 2026-05; [concurrent] means 2026-05 to 2027-05. Same-group prior: [[3]](#ref-3) (read).

**M06, brain-to-text-benchmark-decoder.** Inclusion rule: sentence-output decoders from intracortical attempted-speech recordings of participants T12 or T15, any decoder design, online or offline; voice synthesis and cursor control from the same recordings and reviews are excluded; versions of one study count once. Ledger counts: 7,345 slot-filled unique studies; 19 pattern match (unique studies), 2 excluded (voice synthesis, cursor control), 9 known items added; 26 included, 17 prior, 7 [concurrent], 2 date unresolved. Named by the target but absent from the ledger: BEST (no external LM, 12.61% on T12, [concurrent]) and a BART word decoder (date unresolved) (Table 1; Sec. 2). Usual design among the 17 prior: n-gram or WFST decoding 15, external LLM rescoring or merging 10, end-to-end text decoder named 5 (pattern match). Jointly trained specialists with an arbiter: 0 of 26. Full-text pattern for multi-agent, arbiter or latent-message decoding, any signal: 25 further matches, none in the population; two are speech recognizers with several agents, one combining hand and lip agents without training [[11]](#ref-11), one selecting noise-specific adapters [[12]](#ref-12). Read in full: [[4]](#ref-4) (state of the art); [[5]](#ref-5), [[3]](#ref-3), [[6]](#ref-6), [[7]](#ref-7), [[11]](#ref-11), [[12]](#ref-12) (prior). Known-item recall of the ledger pattern: 0.88 (7 of 8 seeds); 0.65 over the 26 included (17 found by the pattern).

**M07, brain-to-text-benchmark-use-time-language-model.** Inclusion rule: the same population; design compared: language information applied at use time outside the neural decoder (n-gram or WFST graph with a lexicon, external LLM rescoring or merging, or none); a study counts under every design its text names. Ledger counts: 119 slot-filled unique studies (sparse slot); 19 pattern match (unique studies); 26 included, 17 prior. Usual design among the 17 prior: external n-gram or WFST 15, external LLM rescoring or merging 10 (pattern match). Read in full: [[4]](#ref-4) (state of the art); [[5]](#ref-5), [[3]](#ref-3) (prior). Known-item recall: 0.88.

**M12, brain-to-text-benchmark-seed-spread.** Inclusion rule: the same population; design compared: WER reported with a spread over training seeds (SD, SEM or confidence interval) or one value per condition; seeds used only to build an ensemble do not count. Ledger counts: 6,960 slot-filled unique studies; 19 pattern match (unique studies); 26 included, 17 prior. Usual design: seed spread in at most 8 of the 17 prior (pattern match, BIT removed: its seeds serve only its ensembles); read and confirmed in 4: [[4]](#ref-4) (10 seeds; state of the art), [[8]](#ref-8) (10 seeds), [[10]](#ref-10) (5 seeds), [[5]](#ref-5) (3 seeds per ablation); [[3]](#ref-3) read (prior).

**Unchanged slots.** M01 to M05, M08 to M11 and M13 carry no audit; their table rows give no count.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, X., He, L., Zhang, Y., Ma, Y., Mesgarani, N. “MAS-BIT: A multi-agent system for end-to-end brain-to-text decoding.” *arXiv preprint*, 2026. arXiv:[2611.29457](https://arxiv.org/abs/2611.29457). arXiv v1
2. <a id="ref-2"></a>Feng, S., Liu, H., Wang, Y., Wang, Y. “Towards an end-to-end framework for invasive brain signal decoding with large language models.” *Interspeech 2024*, 2024, 1495-1499. doi:[10.21437/Interspeech.2024-382](https://doi.org/10.21437/Interspeech.2024-382). arXiv:[2406.11568](https://arxiv.org/abs/2406.11568). [wiki: arxiv-2406.11568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.11568/article.md) [wiki: isca-feng24-invasive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-invasive/article.md) [wiki: isca-feng24-ibrainllm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feng24-ibrainllm/article.md)
3. <a id="ref-3"></a>Zhang, Y., He, L., Fan, C., Liu, T., Yu, H., Le, T., et al. “A cross-species neural foundation model for end-to-end speech decoding.” *International Conference on Learning Representations (ICLR 2026)*, 2026. arXiv:[2511.21740](https://arxiv.org/abs/2511.21740). arXiv v5 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding) [wiki: arxiv-2511.21740](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21740/article.md)
4. <a id="ref-4"></a>Feghhi, E., Hu, J., Hadidi, N., Kao, J. C. “LightBeam: An accurate and memory-efficient CTC decoder for speech neuroprostheses.” *Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-2947](https://doi.org/10.21437/Interspeech.2026-2947). arXiv:[2603.14002](https://arxiv.org/abs/2603.14002). [wiki: arxiv-2603.14002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002/article.md) [wiki: arxiv-2603.14002-lightbeam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.14002-lightbeam/article.md) [wiki: isca-feghhi26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-feghhi26_interspeech/article.md)
5. <a id="ref-5"></a>Willett, F. R., Li, J., Le, T., Fan, C., Chen, M., Shlizerman, E., et al. “Brain-to-Text Benchmark '24: Lessons learned.” *arXiv preprint*, 2024. arXiv:[2412.17227](https://arxiv.org/abs/2412.17227). [wiki: arxiv-2412.17227](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17227/article.md)
6. <a id="ref-6"></a>Benster, T., Wilson, G., Elisha, R., Willett, F. R., Druckmann, S. “A cross-modal approach to silent speech with LLM-enhanced recognition.” *arXiv preprint*, 2024. arXiv:[2403.05583](https://arxiv.org/abs/2403.05583). [wiki: arxiv-2403.05583](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.05583/article.md)
7. <a id="ref-7"></a>Chen, C., Li, R., Hu, Y., Siniscalchi, S. M., Chen, P., Chng, E. S., et al. “It's never too late: Fusing acoustic information into large language models for automatic speech recognition.” *International Conference on Learning Representations (ICLR 2024)*, 2024. arXiv:[2402.05457](https://arxiv.org/abs/2402.05457). [wiki: arxiv-2402.05457](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2402.05457/article.md)
8. <a id="ref-8"></a>Feghhi, E., Kaasyap, S., Hadidi, N., Kao, J. C. “Time-masked transformers with lightweight test-time adaptation for neural speech decoding.” *Advances in Neural Information Processing Systems (NeurIPS 2025)*, 2025, 38. arXiv:[2507.02800](https://arxiv.org/abs/2507.02800). [wiki: arxiv-2507.02800](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2507.02800/article.md)
9. <a id="ref-9"></a>Boccato, T., Olak, M., Ferrante, M. “BrainWhisperer: Leveraging large-scale ASR models for neural speech decoding.” *arXiv*, 2026. arXiv:[2603.13321](https://arxiv.org/abs/2603.13321). [wiki: arxiv-2603.13321](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.13321/article.md)
10. <a id="ref-10"></a>Zhang, Z., Li, S., Sabatini, B. L., Aoi, M., Mishne, G. “ALIGN: Adversarial learning for generalizable speech neuroprosthesis.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2603.18299](https://doi.org/10.48550/arXiv.2603.18299). arXiv:[2603.18299](https://arxiv.org/abs/2603.18299). [wiki: arxiv-2603.18299](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.18299/article.md) [wiki: arxiv-2603-18299-align](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603-18299-align/article.md)
11. <a id="ref-11"></a>Huang, G., Tsang, D. H. K., Yang, S., Lei, G., Liu, L. “Cued-Agent: A collaborative multi-agent system for automatic cued speech recognition.” *arXiv preprint*, 2025. arXiv:[2508.00391](https://arxiv.org/abs/2508.00391). [wiki: arxiv-2508.00391](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.00391/article.md)
12. <a id="ref-12"></a>Simic, C., Riedhammer, K., Bocklet, T. “Adapter-based multi-agent AVSR extension for pre-trained ASR models.” *arXiv preprint*, 2025. arXiv:[2502.01709](https://arxiv.org/abs/2502.01709). [wiki: arxiv-2502.01709](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.01709/article.md)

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
- [`components/M06/brain-to-text-benchmark-decoder.csv`](../../components/M06/brain-to-text-benchmark-decoder.csv): M06 topic "brain-to-text-benchmark-decoder", every candidate paper with its decision (7345 slot-filled, 19 pattern match, usual design in 15, 7 read in full)
- [`components/M07/brain-to-text-benchmark-use-time-language-model.csv`](../../components/M07/brain-to-text-benchmark-use-time-language-model.csv): M07 topic "brain-to-text-benchmark-use-time-language-model", every candidate paper with its decision (119 slot-filled, 19 pattern match, usual design in 15, 3 read in full)
- [`components/M12/brain-to-text-benchmark-seed-spread.csv`](../../components/M12/brain-to-text-benchmark-seed-spread.csv): M12 topic "brain-to-text-benchmark-seed-spread", every candidate paper with its decision (6960 slot-filled, 19 pattern match, usual design in 8, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Cascaded decoding with the pretrained encoder is a strong standard result; the end-to-end audio-LLM path beats the prior end-to-end entry but trails RNN cascades, and the cross-species gain is small.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features (M06) and phase vocoder (M08) standard, unablated; no listener test (M12, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.
- [Do EEG Foundation Models Transfer to Speech? A Benchmark on Overt and Imagined Speech Decoding](../do-eeg-foundation-models-transfer-to-speech-a-benchmark-on-overt-and-imagined-speech-decoding/) (2026). Benchmark (M03) confirms earlier reports that LaBraM gains nothing on speech EEG; decoders (M06) sit far below same-corpus results; test-subject early stopping (M12).
- [EEG-Based Imagined Speech Decoding Using a Hybrid CNN-SNN Architecture](../eeg-based-imagined-speech-decoding-using-a-hybrid-cnn-snn-architecture/) (2026). CNN-to-LIF decoder (M06) is standard: a 2024 SNN-CNN inner-speech decoder precedes it; 80.13% on the validation subset is not comparable with the 82.6% competition test score (M12); no SNN ablation.
- [iPhoneme: Brain-to-Text Communication for ALS Using ConformerXL Decoding](../iphoneme-brain-to-text-communication-for-als-using-conformerxl-decoding/) (2026). Behind: 26.61% WER is four times the 6.67% holdout baseline on the same recordings; the T15 best-result claim fails, the scoring split is unnamed and the gaze interface is untested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

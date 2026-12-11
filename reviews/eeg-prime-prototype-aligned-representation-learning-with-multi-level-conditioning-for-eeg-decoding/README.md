# EEG-PRIME: Prototype-Aligned Representation Learning with Multi-Level Conditioning for EEG Decoding

Zhang S, Jiang M, Zhang W, Chen J, Guo Z, Li Y, Ding Y, Guan C. arXiv, 2026. [arXiv:2608.13072](https://arxiv.org/abs/2608.13072)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Benchmarks; pretraining incl. two speech-EEG sets | Recorded protocol |  | ● Standard (From the benchmarks.) |
| M02 Teacher signal | Label-name embeddings, subject IDs | Task labels |  | ● Standard (As in LEAF.) |
| M03 Train / calibrate | Frozen encoder, 16-dataset tuning, subject adversary | Single-dataset fine-tuning | 8 of 9 | ● Standard (Adversary not ablated.) |
| M04 Use-time act | Offline covert-speech trials | Overt or silent production |  | ● Standard (From the benchmark.) |
| M05 Sensing | Scalp EEG, 65-channel template | Scalp EEG |  | ● Standard (As in LEAF.) |
| M06 Decoding | Modulated Q-Former, text-label prototypes | Per-task head | 7 of 9 | ● Standard (LEAF had the design.) |
| M07 Runtime aids | Frozen label-name embeddings | None |  | ● Standard (Closed set, no language model.) |
| M08 Output | Class labels | Class labels |  | ● Standard (Five phrases.) |
| M09 Confirmation | Offline | None |  | – Not applicable (Offline.) |
| M10 Correction | Offline | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Corpus labels and splits | Corpus labels |  | ● Standard (From the benchmark.) |
| M12 Evaluation | Pooled cross-trial split, 3 seeds | Held-out trials, same participants |  | ● Standard (Speech loss hidden by pooling.) |
| M13 Hardware & limits | 20.79 M trainable parameters | Not reported |  | ● Standard (Offline study.) |

</details>

## Verdict

On its one speech task, five-class covert speech (BCIC-Speech, test trials 301–350), EEG-PRIME [[1]](#ref-1) reaches 0.4769 balanced accuracy, below the 0.5453 that the same group's LEAF [[2]](#ref-2) reported in 2025-09 on the same test trials, still the best there today. Its Table II(d) ranks it third, behind TSception (0.5314) and LaBraM (0.4819). The decoder change (M06), layer-wise modulation of an instruction-conditioned Q-Former scored against text embeddings of class names, is standard: LEAF had the conditioned Q-Former and text prototypes first [[2]](#ref-2), and EEG-PRIME does not cite it. The training change (M03), a frozen encoder tuned across 16 datasets with a dataset embedding and a subject adversary, is standard, and Table IV never removes the adversary. For covert speech the abstract's "consistent improvements" over state-of-the-art baselines do not hold.

## Against the field, component by component

### M06 Processing and decoding: instruction-conditioned Q-Former with text-label prototypes

**Usual approach:** Of 9 earlier speech or language decoders built on a pretrained neural checkpoint (Appendix), 7 put a per-task head on it [[3]](#ref-3), [[4]](#ref-4), one feeds neural tokens to a pretrained language model, and one, LEAF [[2]](#ref-2), matches an instruction-conditioned Q-Former output to text embeddings of class names. EEG-PRIME keeps LEAF's design, adds a learned dataset embedding and applies the conditioning as scale and shift pairs after every Q-Former sublayer (Sec. III-C1).

**State of the art:** LEAF (2025) holds the best covert-speech result for this design, 0.5453 balanced accuracy and 0.4317 kappa on the same test trials, three seeds, unchanged since its first version [[2]](#ref-2); EEG-PRIME, at 0.4769 and 0.3461, is 6.84 points lower (12.5% relative)<!--calc-->.

The papers share seven authors<!--calc-->, template, baselines and split, yet the 47-entry reference list names NeuroLM, not LEAF, as precedent (Sec. II). The modulation is tested only as a 16-task average under direct inference (Sec. VI-C; Fig. 9(h)), not on fine-tuned covert speech. Verdict: standard; the design has one earlier instance, and on speech the newer version scores lower.

### M03 Training: frozen encoder, multi-dataset instruction tuning, subject adversary

**Usual approach:** 8 of the 9 earlier checkpoint-based speech decoders (Appendix) fine-tune on one target dataset; LEAF [[2]](#ref-2) first instruction-tunes across datasets (end to end) before per-dataset fine-tuning. EEG-PRIME freezes the encoder while tuning 20.79 M parameters, including a dataset embedding and a gradient-reversal subject adversary (Sec. IV-C(a)); its nine pretraining corpora include two imagined- or inner-speech EEG sets, Chisco and ThinkOutLoud (Sec. IV-A).

**State of the art:** On this split, multi-dataset instruction tuning peaks at LEAF's 0.5453 (2025) [[2]](#ref-2); the frozen-encoder route ends 0.0684 lower<!--calc-->.

Ablations remove only the task instruction or the dataset embedding (fine-tuned average 0.6465 to 0.6142 and 0.6165; Table IV), so the subject-invariance claim (Abstract) rests on design alone. Speech EEG in pretraining did not lift covert speech above end-to-end LaBraM (0.4769 against 0.4819; Table II(d)). Verdict: standard.

### M12 Evaluation: the covert-speech split and the pooled significance test

**Usual approach:** Track 3 studies (18 name the data; Appendix) test on held-out trials of the same participants, either the competition's released test trials [[5]](#ref-5) or per-participant splits. EEG-PRIME pools participants and tests trials 301–350 after training on 1–250 (Table I); LEAF trained on trials 1–300 in its first version and on 1–250, with 251–300 as validation, in its March 2026 version [[2]](#ref-2); EEG-PRIME leaves trials 251–300 unexplained.

**State of the art:** On these test trials, LEAF's 0.5453 (2025) [[2]](#ref-2); with per-participant competition splits, NeuroTTT's 0.5898 balanced accuracy (2025) [[3]](#ref-3); the competition's best entry reported 82.6% [[5]](#ref-5). The paper reports neither protocol.

This undoes the abstract's "consistent improvements" across sixteen datasets that include covert speech: on BCIC-Speech EEG-PRIME is 5.45 points below its own TSception row<!--calc-->, and Table III, treating datasets as independent observations, folds that loss into a 15-to-1 count. Five classes put chance at 0.20 balanced accuracy<!--calc-->, unstated in the paper. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Benchmarks; pretraining incl. two speech-EEG sets | Recorded protocol | – | standard |
| M02 Training-only supervision | Label-name embeddings, subject IDs | Task labels | – | standard |
| M03 Training and adaptation | Frozen encoder, 16-dataset tuning, subject adversary | Single-dataset fine-tuning (8) | [[2]](#ref-2) (2025): 0.5453 BAcc | standard |
| M04 Use-time action | Offline covert-speech trials | Overt or silent production | – | standard |
| M05 Sensors | Scalp EEG, 65-channel template | Scalp EEG | – | standard |
| M06 Processing and decoding | Modulated Q-Former, text-label prototypes | Per-task head (7) | [[2]](#ref-2) (2025): 0.5453 BAcc | standard |
| M07 Lexicon and LM | Frozen label-name embeddings | None | – | standard |
| M08 Output | Class labels | Class labels | – | standard |
| M09 Confirmation | Offline | None | – | not applicable |
| M10 Correction | Offline | None | – | not applicable |
| M11 Reference construction | Corpus labels and splits | Corpus labels | – | standard |
| M12 Evaluation | Pooled cross-trial split, 3 seeds | Held-out trials, same participants | [[2]](#ref-2) (2025): 0.5453 BAcc | standard |
| M13 Device and cost | 20.79 M trainable parameters | Not reported | – | standard |

## Where the claims outrun the evidence

- §V-A(c) concedes third place on BCIC-Speech, then concludes "strong robustness" for that task group.
- All baseline means on the 15 datasets shared with LEAF, 240 of 256 values in Table II, equal LEAF's March 2026 tables to four decimals, while 3 of 256 spreads agree<!--calc--> [[2]](#ref-2); TSception on BCIC-Speech is 0.5314 in both, ±0.0139 against ±0.0024. §IV-B(b) says the baselines were re-trained or fine-tuned.
- §IV-A puts every dataset on a cross-subject split with 20% of training subjects for validation, while Table I marks BCIC-Speech cross-trial; §IV-C says all parameters update jointly in each stage, then that the encoder is frozen.

## What the field needs next

- M06: LEAF and EEG-PRIME on the same seeds and split, with and without layer-wise modulation, covert speech reported separately.
- M03: the subject adversary ablated on held-out participants for covert speech.
- M12: BCIC-Speech scored on the competition's released test trials, beside the competition's 82.6% best entry [[5]](#ref-5).

## Questions for the authors

- Were the Table II baselines rerun or carried over from LEAF, and why do their spreads differ?
- Which BCIC-Speech trials serve as validation, and are trials 301–350 the competition's validation release?

## Appendix: literature search

- M06, language-conditioned-neural-foundation-decoder (new topic). Inclusion rule: speech or language decoders from EEG, MEG or intracranial recordings that start from a checkpoint pretrained on large neural corpora, classified by how the output is produced (per-task head; pretrained language model generating text; instruction-conditioned query transformer matching text embeddings of class names); audio or video foundation models, reviews, surveys, data platforms and decoders trained from scratch excluded; versions once; first public from 2026-02 on counts as concurrent or later. Counts: 7,345 unique studies slot-filled for M06; 62 unique studies keyword matches (foundation-model terms plus instruction tuning, Q-Former and language-aligned terms). Every candidate received an include or exclude decision. Prior unique decoders with a design label: 9 (one further prior has no source text and is unclassified); 11 concurrent or later unique studies are not counted. Per-task head 7, pretrained language model 1, instruction-conditioned query transformer with text-label prototypes 1 [[2]](#ref-2) (confirmed). Main-text keyword matches: instruction conditioning 10, text-label prototype 2. Read in full: [[2]](#ref-2), [[3]](#ref-3). Known-item recall 1.0.
- M03, neural-foundation-model-speech-transfer (topic table, appended). Inclusion rule: as in the topic table (speech or language decoders from EEG, MEG or intracranial recordings that fine-tune a neural foundation model). Counts: 1,526 unique studies slot-filled for M03; 40 unique studies keyword matches; the table's usual design, a general neural checkpoint fine-tuned for the speech task, 28. For this review, the same 9 prior unique decoders are labelled: single-dataset fine-tuning 8, multi-dataset instruction tuning before per-dataset fine-tuning 1 [[2]](#ref-2) (confirmed). Known-item recall 1.0.
- M12, bci2020-imagined-speech-benchmark (topic table, appended). Inclusion rule: as in the topic table (classification results on the 2020 International BCI Competition Track 3 imagined-speech data, classified by the test data scored), with the names BCIC-Speech and BCIC2020-3 added. Counts: 6,960 unique studies slot-filled for M12; 16 unique studies keyword matches with the table's terms, 18 with the added names. The pooled cross-trial split with test trials 301–350 occurs in [[2]](#ref-2) and the target. Read in full: [[2]](#ref-2) (versions 1 and 2), [[5]](#ref-5), [[3]](#ref-3). Known-item recall 0.5 with the table's terms (missed: LEAF and the target); earlier table value 0.33.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, S., Jiang, M., Zhang, W., Chen, J., Guo, Z., Li, Y., et al. “EEG-PRIME: Prototype-Aligned Representation Learning with Multi-Level Conditioning for EEG Decoding.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2608.13072](https://doi.org/10.48550/arXiv.2608.13072). arXiv:[2608.13072](https://arxiv.org/abs/2608.13072). Target. Read as arXiv v1. [wiki: arxiv-2608.13072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2608.13072/article.md)
2. <a id="ref-2"></a>Jiang, M., Zhang, S., Yang, Z., Wu, M., Jiang, W., Guo, Z., et al. “LEAF: Language-EEG Aligned Foundation Model for Brain-Computer Interfaces.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2509.24302](https://doi.org/10.48550/arXiv.2509.24302). arXiv:[2509.24302](https://arxiv.org/abs/2509.24302). Prior, same group; instruction-conditioned Q-Former with textual prototypes. BCIC-Speech 0.5453 balanced accuracy from v1 (2025-09, then titled ELASTIQ), unchanged in v2 (2026-03) and v3; same test trials 301–350. State of the art for M03, M06 and M12. [wiki: arxiv-2509.24302](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.24302/article.md)
3. <a id="ref-3"></a>Wang, S., Deng, Y., Bao, Z., Zhan, X., Duan, Y. “NeuroTTT: Bridging Pretraining-Downstream Task Misalignment in EEG Foundation Models via Test-Time Training.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2509.26301](https://doi.org/10.48550/arXiv.2509.26301). arXiv:[2509.26301](https://arxiv.org/abs/2509.26301). Prior; per-task head on an EEG foundation model; 0.5898 balanced accuracy on BCIC2020-III with per-participant competition splits (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/neurottt-bridging-pretraining-downstream-task-misalignment-in-eeg-foundation-models-via-test-tim) [wiki: arxiv-2509-26301-neurottt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509-26301-neurottt/article.md) [wiki: arxiv-2509.26301](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.26301/article.md)
4. <a id="ref-4"></a>Zhou, J., Cao, Z., Duan, Y., Barkley, C., Leong, D., Jiang, X., et al. “Pretraining Large Brain Language Model for Active BCI: Silent Speech.” *Proceedings of the 33rd ACM International Conference on Multimedia*, 2025, 5883-5892. doi:[10.1145/3746027.3754810](https://doi.org/10.1145/3746027.3754810). arXiv:[2504.21214](https://arxiv.org/abs/2504.21214). Prior; per-task head on a pretrained EEG model for silent-speech words. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pretraining-large-brain-language-model-for-active-bci-silent-speech) [wiki: arxiv-2504.21214](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2504.21214/article.md)
5. <a id="ref-5"></a>Jeong, J., Cho, J., Lee, Y., Lee, S., Shin, G., Kweon, Y., et al. “2020 International brain-computer interface competition: A review.” *Frontiers in Human Neuroscience*, 2022, 16, 898300. doi:[10.3389/fnhum.2022.898300](https://doi.org/10.3389/fnhum.2022.898300). Prior; best Track 3 accuracy on the released test trials (M12). [wiki: pmc-9354666-bcicomp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bcicomp/article.md) [wiki: pmc-9354666-bci2020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9354666-bci2020/article.md) [wiki: doi-10.3389-fnhum.2022.898300](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-fnhum.2022.898300/article.md)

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
- [`components/M03/neural-foundation-model-speech-transfer.csv`](../../components/M03/neural-foundation-model-speech-transfer.csv): M03 topic "neural-foundation-model-speech-transfer", every candidate paper with its decision (1526 slot-filled, 40 pattern match, usual design in 28, 2 read in full)
- [`components/M06/language-conditioned-neural-foundation-decoder.csv`](../../components/M06/language-conditioned-neural-foundation-decoder.csv): M06 topic "language-conditioned-neural-foundation-decoder", every candidate paper with its decision (7345 slot-filled, 62 pattern match, usual design in 7, 3 read in full)
- [`components/M12/bci2020-imagined-speech-benchmark.csv`](../../components/M12/bci2020-imagined-speech-benchmark.csv): M12 topic "bci2020-imagined-speech-benchmark", every candidate paper with its decision (6960 slot-filled, 16 pattern match, usual design in 10, 2 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

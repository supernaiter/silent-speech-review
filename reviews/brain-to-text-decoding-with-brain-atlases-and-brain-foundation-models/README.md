# Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models

Haruka Akama, Ryo Yoshida, Max Müller-Eberstein, Yohei Oseki. CMCL @ LREC 2026, 2026. [doi:10.63317/2g3i568sqo6p](https://doi.org/10.63317/2g3i568sqo6p)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Listening, 5 Narratives stories, 27 subjects | Perceived speech |  | ● Standard (Subset of the BrainLLM data.) |
| M02 Teacher signal | Next-segment stimulus text | Stimulus text |  | ● Standard (As in BrainLLM.) |
| M03 Train / calibrate | Frozen pre-trained fMRI encoder in one arm | No label-free pre-training |  | ● Standard (Frozen non-linguistic encoder: no gain (0.1282 vs 0.1276).) |
| M04 Use-time act | Passive listening | Passive listening |  | ● Standard (Unchanged.) |
| M05 Sensing | 3T fMRI, TR 1.5 s | fMRI |  | ● Standard (Public recordings.) |
| M06 Decoding | 424 atlas ROI means | Voxel selection or subset |  | ● Standard (Atlas means used earlier by Hmamouche et al. 2024; gain over PCA not significant with warm-up.) |
| M07 Runtime aids | Frozen GPT-2 small | Pretrained language model |  | ● Standard (Smallest backbone BrainLLM tested.) |
| M08 Output | Generated continuation | Text output |  | ● Standard (Decoding rule not stated.) |
| M09 Confirmation | None (offline) | Confirmation step |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Correction loop |  | – Not applicable (Offline study.) |
| M11 Eval reference | Stimulus transcript | Stimulus transcript |  | ● Standard (Unchanged.) |
| M12 Evaluation | Brain-free and random-input controls; one run per arm | Brain-free or permuted reference |  | ● Standard (PCA arms score at or below both controls.) |
| M13 Hardware & limits | Offline; 13M frozen encoder plus GPT-2 small | Offline |  | ● Standard (Not a cost study.) |

</details>

## Verdict

At publication (2026-05) the paper's best Narratives score, 0.1282 BLEU-1 with a frozen GPT-2 small decoder (0.1276 for atlas region means alone) [[1]](#ref-1), stood below the 0.1375 that BrainLLM reported with Llama-2 7B [[2]](#ref-2), and it still does today; that ranking is not like-for-like, because BrainLLM splits neighbouring TRs at random while the paper splits by time, and the brain-free floors differ (0.0953 vs 0.1154). The changed input stage (M06), 424 atlas region means instead of PCA, is standard: an earlier fMRI-to-text decoder already fed atlas region means to a frozen LLM [[3]](#ref-3), and the paper's gain over PCA is not significant once PCA training gets BrainLLM's warm-up (Table 3). What it adds is a matched comparison of atlas means and PCA in the BrainLLM pipeline, showing that region means let the smallest decoder use the brain signal without warm-up. The frozen foundation encoder (M03) is standard and adds no significant gain (0.1282 vs 0.1276, Table 1); the claim that expert-driven compression is "a more effective design choice" is not supported.

## Against the field, component by component

### M06 Signal processing: how voxels become the decoder input

**Usual approach:** 8 of 13 earlier fMRI decoders of perceived or read language feed voxel-level input, a selected subset in 6 (most often the 10,000 best-predicted cortical voxels [[4]](#ref-4), [[5]](#ref-5)) and whole-brain voxels in 2; only 1 of 13 uses PCA (BrainLLM [[2]](#ref-2)), so "prior work has primarily relied on" PCA (Sec. 1) describes the baseline, not the field (Appendix). The paper feeds the means of 424 AAL atlas regions.

**State of the art:** for this input stage, no matched result beyond the paper's own; the best Narratives system under the same prompt protocol is BrainLLM (2023; journal 2025), 0.1375 BLEU-1 with Llama-2 7B on a random split [[2]](#ref-2).

None of the 13 decoders in the Appendix uses region means as its input, but the design is older than the paper. Hmamouche et al. (2024) turn fMRI into Schaefer 200-region time series and connect an encoder over them to a frozen Llama-2 7B to decode produced conversational text [[3]](#ref-3). Brain2Word gives each of 333 atlas regions a learned layer [[6]](#ref-6). The verdict is standard.

The gain is smaller than the headline. Without warm-up, PCA-1000 (0.1092) and PCA-424 (0.1148) do not beat the language-model-only control (0.1154) or random input (0.1148) (Table 1; Sec. 6.1), so the +16.9% is a gain over an input with no measurable brain information. The fair margins are atlas over the brain-free control, 0.0122 BLEU-1 (10.6% relative), and over random input, 0.0128; the latter is about BrainLLM's 0.0106 over permuted brain input with Llama-2 7B, while BrainLLM's GPT-2 small run gained only 0.0012 [[2]](#ref-2)<!--calc-->. With warm-up, PCA-1000 reaches 0.1243 and the atlas 0.1265, not significantly different (Table 3); the authors concede that alignment "can partially substitute for encoder quality" (App. A.2).

### M03 Training: frozen brain foundation encoder

**Usual approach:** 2 of 13 earlier fMRI language decoders pre-train the brain encoder without labels, by signal reconstruction: Brain2Word, which gained 0.8464 to 0.8637 pairwise accuracy from it, and UniCoRN as rerun by Yin et al. [[6]](#ref-6), [[7]](#ref-7); EEG2Text did the same for EEG [[8]](#ref-8). The paper instead adds a frozen encoder pre-trained on about 6,700 hours of other people's non-linguistic fMRI [[9]](#ref-9).

**State of the art:** this paper (2026) is the one matched fMRI comparison of a frozen pre-trained encoder (Appendix): 0.1282 against 0.1276.

Brain2Word measured a gain from pre-training on its own language data; the paper's frozen encoder, pre-trained on non-linguistic data, gains nothing (Table 1), although its 200-timepoint chunks include later story content, which the authors flag as leakage (Sec. 8). With warm-up it falls below the region means (0.1255 vs 0.1265, Table 3). Standard: the design has precedent and does not change the result.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Listening, 5 Narratives stories, 27 subjects | Perceived speech | – | standard |
| M02 Training-only supervision | Next-segment stimulus text | Stimulus text | – | standard |
| M03 Training and adaptation | Frozen pre-trained fMRI encoder in one arm | Label-free pre-training in 2 of 13 prior fMRI decoders | – | standard |
| M04 Use-time action | Passive listening | Passive listening | – | standard |
| M05 Sensors | 3T fMRI, TR 1.5 s | fMRI | – | standard |
| M06 Processing and decoding | 424 atlas ROI means | Voxel-level input, 8 of 13 prior fMRI decoders (selected subset 6, whole brain 2); PCA 1 of 13 | – | standard |
| M07 Lexicon and LM | Frozen GPT-2 small | Pretrained language model | – | standard |
| M08 Output | Generated continuation | Text output | – | standard |
| M09 Confirmation | None (offline) | Confirmation step | – | not applicable |
| M10 Correction | None (offline) | Correction loop | – | not applicable |
| M11 Reference construction | Stimulus transcript | Stimulus transcript | – | standard |
| M12 Evaluation | Brain-free and random-input controls; one run per arm | Brain-free or permuted reference | – | standard |
| M13 Device and cost | Offline; 13M frozen encoder plus GPT-2 small | Offline | – | standard |

## Where the claims outrun the evidence

- "Our results establish expert-driven compression as a more effective design choice for brain-to-text decoding" (Sec. 1) rests on runs without warm-up, where neither PCA arm beats the brain-free controls (Table 1); with warm-up no difference is significant (Table 3, App. A.2).
- "Has not yet been investigated in prior work" (Sec. 3) is contradicted by Brain2Word's atlas ablation [[6]](#ref-6) and BrainLLM's PCA sizes from 500 to 4000 and single-region inputs [[2]](#ref-2).
- "Closely reproduce" (Sec. 8) compares a run without warm-up (0.1092) with BrainLLM's warm-up run (0.1111) on another split; the authors' own warm-up run (0.1243) exceeds it by 0.0132<!--calc-->.
- One training run per arm and no subject-level variance (Sec. 8, conceded) leave the 0.0006 BLEU-1 between foundation encoder and atlas uninterpretable<!--calc-->.

## What the field needs next

- M06: compare atlas means with the 10,000 best-predicted voxels (the most common input, Appendix) and PCA, warm-up on and off, over several seeds, scored as the margin over the brain-free control.
- M03: pre-train or fine-tune the foundation encoder on listening fMRI with causal windows.
- M07: repeat with Llama-2 7B, where BrainLLM gains most from brain input [[2]](#ref-2).

## Questions for the authors

- Which decoding rule and output length per TR produced Tables 1 and 3?
- Were models trained per subject or pooled across the 27 subjects?
- BrainLLM reports "a learning rate of 1 × 10−4 and a batch size of 8" [[2]](#ref-2); where do batch size 1 and learning rate 10−3 come from?

## Appendix: literature search

M06, topic fmri-text-decoder-voxel-feature-reduction. Inclusion rule: fMRI decoders of language stimuli whose output is multi-word language (generated word sequences, language-model candidates selected by a brain model, or sentence retrieval), versions merged. Design compared: how voxels become the decoder's input feature vector. Boundary: captioning of image- or video-evoked activity, EEG, MEG and intracranial decoders excluded; region subsets used only for analysis do not count; fMRI decoders of produced language and fMRI models outside language decoding are outside the population, and the one with atlas region means as input, Hmamouche et al. 2024 (2024-09) [[3]](#ref-3), is named in the text. Prior means first public before 2025-11; [concurrent] 2025-11 to 2026-11. Counts: 7345 slot-filled unique studies at this slot; 47 unique studies by keyword match on the fMRI language-decoding pattern, plus 39 by keyword match in the main text. After screening there are 13 prior decoders, each labelled at the passage stating its input (tier: confirmed): voxel-level input 8 (selected subset 6, whole-brain voxels 2), learned encoder over the full volume 2, PCA 1, atlas-grouped voxels with learned per-region layers 1, not stated 1, atlas region means 0. One further 2025 decoder with unresolved month uses voxel-wise encoding models. Pereira et al. 2018, cited by the target, and UniCoRN (2023), the full-volume encoder rerun in one included study, are not in the collection and are not counted. Read at the deciding passage: [[2]](#ref-2), [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4), [[3]](#ref-3). Known-item recall 1.0 (4 of 4).

M03, topic brain-encoder-self-supervised-pretraining-for-text-decoding. Inclusion rule: brain-signal language decoders; design compared: a brain encoder pre-trained without labels before supervised text decoding. For this review the population is the same 13 prior fMRI decoders, each labelled at its method passage: 2 of 13 have the design (Brain2Word, the UniCoRN rerun of Yin et al.). The topic table's all-signal counts: 1526 slot-filled unique studies, 688 by keyword match. Read at the passage: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8) (2024-05). Known-item recall 1.0 (6 of 6).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Akama, H., Yoshida, R., Müller-Eberstein, M., Oseki, Y. “Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models.” *Proceedings of the 15th Workshop on Cognitive Modeling and Computational Linguistics (CMCL) @ LREC 2026*, 2026, 124–144. doi:[10.63317/2g3i568sqo6p](https://doi.org/10.63317/2g3i568sqo6p). [wiki: cmcl-2026-akama-brain2text](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cmcl-2026-akama-brain2text/article.md)
2. <a id="ref-2"></a>Ye, Z., Ai, Q., Liu, Y., de Rijke, M., Zhang, M., Lioma, C., et al. “Generative language reconstruction from brain recordings.” *Communications Biology*, 2025, 8(1), 346. doi:[10.1038/s42003-025-07731-7](https://doi.org/10.1038/s42003-025-07731-7). arXiv:[2311.09889](https://arxiv.org/abs/2311.09889). arXiv 2311.09889 (BrainLLM: Generative Language Decoding from Brain Recordings) [wiki: arxiv-2311.09889](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2311.09889/article.md)
3. <a id="ref-3"></a>Hmamouche, Y., Chihab, I., Kdouri, L., El Fallah Seghrouchni, A. “A multimodal LLM for the non-invasive decoding of spoken text from brain recordings.” *arXiv preprint*, 2024. arXiv:[2409.19710](https://arxiv.org/abs/2409.19710).
4. <a id="ref-4"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858–866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). bioRxiv 10.1101/2022.09.29.509744 [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md)
5. <a id="ref-5"></a>Tang, J., Huth, A. G. “Semantic language decoding across participants and stimulus modalities.” *Current Biology*, 2025, 35, 1023–1032. doi:[10.1016/j.cub.2025.01.024](https://doi.org/10.1016/j.cub.2025.01.024). [wiki: pmc-11903136-crosssemdec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11903136-crosssemdec/article.md)
6. <a id="ref-6"></a>Affolter, N., Egressy, B., Pascual, D., Wattenhofer, R. “Brain2Word: Decoding Brain Activity for Language Generation.” *arXiv preprint*, 2020. arXiv:[2009.04765](https://arxiv.org/abs/2009.04765). [wiki: arxiv-2009.04765](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.04765/article.md)
7. <a id="ref-7"></a>Yin, C., Yu, Q., Fang, Z., Peng, C., Li, P. “Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding.” *arXiv preprint*, 2023. arXiv:[2312.10987](https://arxiv.org/abs/2312.10987). [wiki: arxiv-2312.10987](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.10987/article.md)
8. <a id="ref-8"></a>Liu, H., Hajialigol, D., Antony, B., Han, A., Wang, X. “EEG2Text: Open Vocabulary EEG-to-Text Translation with Multi-View Transformer.” *2024 IEEE International Conference on Big Data (BigData)*, 2024, 1824–1833. doi:[10.1109/BigData62323.2024.10825980](https://doi.org/10.1109/BigData62323.2024.10825980). arXiv:[2405.02165](https://arxiv.org/abs/2405.02165). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg2text-open-vocabulary-eeg-to-text-decoding-with-eeg-pre-training-and-multi-view-transformer) [wiki: arxiv-2405.02165](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.02165/article.md)
9. <a id="ref-9"></a>Caro, J. O., de Oliveira Fonseca, A. H., Rizvi, S. A., Rosati, M., Averill, C., Cross, J. L., et al. “BrainLM: A foundation model for brain activity recordings.” *The Twelfth International Conference on Learning Representations (ICLR)*, 2024. doi:[10.1101/2023.09.12.557460](https://doi.org/10.1101/2023.09.12.557460). bioRxiv 10.1101/2023.09.12.557460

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
- [`components/M03/brain-encoder-self-supervised-pretraining-for-text-decoding.csv`](../../components/M03/brain-encoder-self-supervised-pretraining-for-text-decoding.csv): M03 topic "brain-encoder-self-supervised-pretraining-for-text-decoding", every candidate paper with its decision (1526 slot-filled, 688 pattern match, usual design in 32, 3 read in full)
- [`components/M06/fmri-text-decoder-voxel-feature-reduction.csv`](../../components/M06/fmri-text-decoder-voxel-feature-reduction.csv): M06 topic "fmri-text-decoder-voxel-feature-reduction", every candidate paper with its decision (7345 slot-filled, 47 pattern match, usual design in 8, 4 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

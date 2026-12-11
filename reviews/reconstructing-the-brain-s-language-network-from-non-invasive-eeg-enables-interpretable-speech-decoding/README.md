# Reconstructing the brain's language network from non-invasive EEG enables interpretable speech decoding

Shuzhi Zhao, Yunchao Min, Jianwu Dang, Changsong Zhou, Lan Wang, Nan Yan. Research Square preprint, 2026 (posted 2026-08-18). doi: [10.21203/rs.3.rs-10426644/v1](https://doi.org/10.21203/rs.3.rs-10426644/v1)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Silent reading | Reading or listening |  | ● Standard (Public corpora.) |
| M02 Teacher signal | Displayed text and embeddings | Stimulus text labels |  | ● Standard (Read text.) |
| M03 Train / calibrate | Masked pretraining; 100-sentence calibration per reader | Pooled supervised training |  | ● Standard (Baselines without pretraining; calibration unstated.) |
| M04 Use-time act | Silent reading | Reading or listening |  | ● Standard (Healthy readers.) |
| M05 Sensing | 128-channel EEG | Research EEG or MEG |  | ● Standard (Common 128-channel space.) |
| M06 Decoding | Source-space cortical field into a meta-learned diffusion decoder | Sensor-space input | 19 of 19 | ▲ Ahead (First source-space text decoder; no CER ablation of the encoder.) |
| M07 Runtime aids | Prior tokens of unstated origin | Pretrained language-model prior |  | ✕ Not reported (Reference or decoded not stated.) |
| M08 Output | Characters; words | Sub-word or word tokens |  | ● Standard (Two granularities.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | Offline error-informed retraining | None |  | – Not applicable (Not use-time correction.) |
| M11 Eval reference | Book text; same-EEG localization reference | Stimulus text |  | ● Standard (Reference not independent.) |
| M12 Evaluation | Test sentences read by training readers; no noise control | Test text absent from training (6 of 8 classified) | 6 of 8 | ▼ Behind (Best comparable work: Jo et al. 2024.) |
| M13 Hardware & limits | Offline; 4.6 s per window | Offline |  | ● Standard (Real time is future work.) |

</details>

## Verdict

On ChineseEEG sentence decoding for held-out readers calibrated on 100 of their own sentences, the paper's 29.1% character error rate (CER) on The Little Prince is the best result at publication and still today, 2.6 points (8% relative) below the best earlier system as rerun by the authors on the same split, BIOT-6D at 31.7% [[1]](#ref-1), [[2]](#ref-2)<!--calc-->; on Garnett Dream the lead over the best rerun, CCSUMSP [[3]](#ref-3), is 1.1 points (29.0% against 30.1%), and EEG2TEXT-CN's 6.38% BLEU-1 on one reader shares no measure [[4]](#ref-4). The changed component, the encoder (M06), is ahead as the first source-space input to an open-vocabulary EEG or MEG text decoder, against 0 of 19 earlier text generators (Appendix), while its diffusion decoder follows DELTA [[5]](#ref-5). No text-accuracy ablation shows that this encoder carries the gain (Fig. 2 scores localization only), and without the context variant the Garnett Dream lead over CCSUMSP is 0.4 points, under either deviation (0.9, 0.7; Table 2)<!--calc-->. The strongest confound is the split: every ChineseEEG reader reads the same two books [[6]](#ref-6), so the test sentences were read by the training readers (Methods)<!--calc-->, and no noise-input control is reported, the setting where earlier EEG-to-text models scored as well on noise as on EEG [[7]](#ref-7), [[8]](#ref-8). The tables carrying the standing are themselves suspect: BLEU equals one minus CER/100 in 38 of 39 cells of Table 1<!--calc-->. Localization is scored against a minimum-norm estimate of the same EEG by an encoder that weights language regions by design (Methods), so a Dice of 0.88 shows agreement with that prior.

## Against the field, component by component

### M06 Processing and decoding: source-space neural-field encoder with a meta-learned diffusion decoder

**Usual approach:** All 19 earlier scalp-EEG or MEG decoders of open-vocabulary text read sensor-space signals or features computed from them (Appendix), as in Wang and Ji [[9]](#ref-9) and EEG2TEXT-CN on the same recordings [[4]](#ref-4). The paper decodes from a cortical field on template anatomy (Methods).

**State of the art:** On this split the paper's 29.1% CER is the only result (Table 2). On ZuCo the strongest controlled result is SemKey (2026) [concurrent], 2.71% of content words recovered from EEG against 0.04% from noise, free-running on held-out sentences [[10]](#ref-10).

The closest earlier designs stop short of a source-space text decoder: Gideoni et al. decode from source-reconstructed MEG but output no text [[11]](#ref-11), Kim et al. compute sLORETA maps only to describe activation [[12]](#ref-12), and DELTA reads channel tokens [[5]](#ref-5). It holds on two datasets over three seeds: ahead as a first demonstration for text (Appendix).

The Discussion attributes the gains to "a distinctive intermediate representation strategy", but the NPI-only ablation is reported only as Dice (0.63 against 0.88, Fig. 2). The context variant alone gives 1.7 points on The Little Prince (30.8% to 29.1%, Table 2), more than the plain model's 0.9 over BIOT-6D<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Silent reading | Reading or listening | – | standard |
| M02 Training-only supervision | Displayed text and embeddings | Stimulus text labels | – | standard |
| M03 Training and adaptation | Masked pretraining; 100-sentence calibration per reader | Pooled supervised training | – | standard |
| M04 Use-time action | Silent reading | Reading or listening | – | standard |
| M05 Sensors | 128-channel EEG | Research EEG or MEG | – | standard |
| M06 Processing and decoding | Source-space cortical field into a meta-learned diffusion decoder | Sensor-space input (19) | – | ahead |
| M07 Lexicon and LM | Prior tokens of unstated origin | Pretrained language-model prior | – | not reported |
| M08 Output | Characters; words | Sub-word or word tokens | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | Offline error-informed retraining | None | – | not applicable |
| M11 Reference construction | Book text; same-EEG localization reference | Stimulus text | – | standard |
| M12 Evaluation | Test sentences read by training readers; no noise control | Test text absent from training (6 of 8 classified) (6) | – | behind |
| M13 Device and cost | Offline; 4.6 s per window | Offline | – | standard |

## Where the claims outrun the evidence

- Test text (M12, behind). Each held-out reader is tested on "the remaining sentences" of books the training readers also read [[6]](#ref-6), and leakage is guarded only "on independent test subjects" (Methods); at least 6 earlier generators test on text absent from training (Appendix), and Jo et al. add a random-input control [[8]](#ref-8). With test text in training, "The decoder will predict next token regardless of encoded brain signals" [[7]](#ref-7). The Wang and Ji rerun reaches 0.433 BLEU on ZuCo (Table 2), near its first-reported 40.1% BLEU-1 [[9]](#ref-9) and far from its free-running 11.6% [[8]](#ref-8)<!--calc-->.
- Table integrity. BLEU equals one minus CER/100 in every specialised and CAGNNF row of Table 2 too (CCSUMSP 32.7% and 0.673), although the deviations differ tenfold (0.3 against 0.031), and those rows equal Table 1 shifted by exactly 1.0 CER point and 0.010 BLEU with identical deviations<!--calc-->.
- Label matching (M03). The specialised baselines were "trained from scratch on the same data" (Results, Table 2) while CAGNNF adds resting-EEG and masked pretraining on ChineseEEG (Methods); their calibration data are not stated.
- Context (M07). Context-CAGNNF uses prior tokens of unstated origin (Supplementary Fig. 1).
- Localization (M11). Reference regions come from "the MNE method" on the same EEG (Results); the cross-modal overlap (Fig. 3) passes through the same weighting (Methods).
- Inconsistencies. Fine-tuning is "on a speech perception dataset" in one Methods paragraph and "on ChineseEEG" in another; the error-informed correction starts from 30.1% and 30.0%, Table 1's character-level values, although the error analysis is sentence-level; speech-synthesis measures (MOS, MCD) score a text decoder (Fig. 4b).
- The authors note template anatomy, offline testing in healthy readers and calibration needs [[1]](#ref-1).

## What the field needs next

- M06: a CER ablation swapping the source-space field for a matched sensor-space encoder, same calibration, no context.
- M12: a chapter-disjoint ChineseEEG split with held-out readers excluded from masked pretraining, scored on real, shuffled and noise EEG as in [[8]](#ref-8) and [[10]](#ref-10).
- M11: localization against an independent reference (individual anatomy, functional localizer) without the language-region weighting.

## Questions for the authors

- Are Context-CAGNNF's prior tokens reference or decoded tokens, and do baselines receive them?
- Did the Table 2 baselines receive each held-out reader's 100 calibration sentences?
- What CER does the NPI-only encoder reach?
- How is BLEU computed, which order is reported, is generation free-running, and are Table 2's entries runs separate from Table 1's?

## Appendix: literature search

Window: prior = first public before 2026-02; [concurrent] 2026-02 to 2027-02 (target first public 2026-08-18, Research Square v1); [later] after 2027-02.

- M06, eeg-text-generator-source-space-representation. Inclusion rule: scalp-EEG or MEG decoders whose output is open-vocabulary multi-word text (sentence, word, character or phoneme sequence) from language that is read, heard, typed, spoken or imagined, versions merged by title; excluded: other recording modalities, isolated-unit, closed-set or retrieval output, acoustic output only, datasets without a decoder of their own, reviews. Design compared: sensor-space input versus an anatomical source-space representation read by the text decoder. Slot-filled: 7,345 unique studies; keyword match 688 unique studies (863 records), plus 91 records matched only by source-localization terms in the main text (microphone-array or audio-visual speech studies, neurophysiology, datasets, reviews; all excluded). Decisions over 954 records: included 24, [concurrent] 30, date unresolved 4, target 1, excluded 895. Prior population: 19 unique studies, all classified: Wang and Ji 2021 [[9]](#ref-9), an MEG semantic reconstruction decoder 2023, Yin et al. 2023 [[7]](#ref-7), NeuSpeech 2024, Jo et al. 2024 [[8]](#ref-8), EEG2TEXT 2024, MAD 2024, NeuGPT 2024, On Creating a Brain-to-Text Decoder 2025, AugVAE-EEG 2025, Bridging Brain Signals and Language 2025, Brain2Qwerty 2025, Unlocking Non-Invasive Brain-to-Text 2025, Decoding the Multimodal Mind 2025, EEG2TEXT-CN 2025 [[4]](#ref-4), a sentence-level imagined-speech generator 2025, Kim et al. 2025 [[12]](#ref-12), DELTA 2025 [[5]](#ref-5), an EEG semantic-intent decoder 2026. Design counts: sensor-space input 19 of 19; source-space representation as decoder input 0 of 19 (source-localization terms searched in each study's main text; the two matches read at the passage: Kim et al. map activation after decoding, and the Unlocking study names source-space pooling only as others' work). Cited by the target without source text and unclassified: DeWave 2023 and CCSUMSP 2025 [[3]](#ref-3). The target's other references are EEG foundation encoders without a text decoder, retrieval, single-word, fMRI, invasive or closed-set decoders, datasets and methods. Same-group priors: none among text generators; the perturbation module comes from Luo et al. 2025, co-authored by the fourth author, a connectivity method with no text output [[13]](#ref-13). Outside the population, Gideoni et al. 2024 decode from source-reconstructed MEG with no text output [[11]](#ref-11). M12 design, same population: of the 8 priors first public before 2024-12 classified for it in the shared test-controls table, 6 test on text absent from training (Wang and Ji, an MEG semantic reconstruction decoder, Yin et al., Jo et al., MAD, NeuGPT); the 11 later priors are unclassified for it; best comparable work [[8]](#ref-8). Read besides the target: [[12]](#ref-12), [[5]](#ref-5), [[4]](#ref-4), [[10]](#ref-10), and the passages of [[9]](#ref-9), [[7]](#ref-7), [[8]](#ref-8) and [[6]](#ref-6) that decide split, control and result. State of the art [[10]](#ref-10) (ZuCo, noise-input test). Known-item recall 1.0 (4 of 4 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhao, S., Min, Y., Dang, J., Zhou, C., Wang, L., Yan, N. “Reconstructing the brain's language network from non-invasive EEG enables interpretable speech decoding.” *Research Square preprint*, 2026. doi:[10.21203/rs.3.rs-10426644/v1](https://doi.org/10.21203/rs.3.rs-10426644/v1). Target. [wiki: doi-10.21203-rs.3.rs-10426644-v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-10426644-v1/article.md)
2. <a id="ref-2"></a>Yang, C., Westover, M. B., Sun, J. “BIOT: Biosignal Transformer for Cross-data Learning in the Wild.” *Advances in Neural Information Processing Systems*, 2023, 36, 78240-78260. arXiv:[2305.10351](https://arxiv.org/abs/2305.10351). Prior; the EEG foundation model whose rerun (BIOT-6D) is the target's best Little Prince baseline.
3. <a id="ref-3"></a>Huang, S., Wang, Y., Luo, H. “CCSUMSP: A cross-subject Chinese speech decoding framework with unified topology and multi-modal semantic pre-training.” *Information Fusion*, 2025, 119, 103022. doi:[10.1016/j.inffus.2025.103022](https://doi.org/10.1016/j.inffus.2025.103022). Prior; the strongest earlier system in the target's reruns on ChineseEEG.
4. <a id="ref-4"></a>Lu, J. T., Chiang, J., Chen, C., Tung, A. N., Hu, H. W., Cheng, Y. C. “EEG2TEXT-CN: An Exploratory Study of Open-Vocabulary Chinese Text-EEG Alignment via Large Language Model and Contrastive Learning on ChineseEEG.” *arXiv preprint*, 2025. arXiv:[2506.00854](https://arxiv.org/abs/2506.00854). Prior; sentence generation from ChineseEEG reading EEG, one held-out reader. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eeg2text-cn-an-exploratory-study-of-open-vocabulary-chinese-text-eeg-alignment-via-large-language-mo) [wiki: arxiv-2506.00854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.00854/article.md)
5. <a id="ref-5"></a>Jeon, M., Kim, H. “DELTA: Language Diffusion-based EEG-to-Text Architecture.” *NeurIPS 2025 Workshop: Foundation Models for the Brain and Body*, 2025. arXiv:[2511.21746](https://arxiv.org/abs/2511.21746). Prior; diffusion language model as EEG-to-text decoder. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/delta-language-diffusion-based-eeg-to-text-architecture) [wiki: arxiv-2511.21746](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2511.21746/article.md)
6. <a id="ref-6"></a>Mou, X., He, C., Tan, L., Yu, J., Liang, H., Zhang, J. “ChineseEEG: A Chinese Linguistic Corpora EEG Dataset for Semantic Alignment and Neural Decoding.” *Scientific Data*, 2024, 11, 550. doi:[10.1038/s41597-024-03398-7](https://doi.org/10.1038/s41597-024-03398-7). Prior; the dataset, in which every reader reads the same two novels. [wiki: pmc-11137001-chineseeeg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11137001-chineseeeg/article.md) [wiki: doi-10.1038-s41597-024-03398-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41597-024-03398-7/article.md)
7. <a id="ref-7"></a>Yin, C., Yu, Q., Fang, Z., Peng, C., Li, P. “Rethinking Cross-Subject Data Splitting for Brain-to-Text Decoding.” *arXiv preprint*, 2023. arXiv:[2312.10987](https://arxiv.org/abs/2312.10987). Prior; text-stimulus leakage across subjects. [wiki: arxiv-2312.10987](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.10987/article.md)
8. <a id="ref-8"></a>Jo, H., Yang, Y., Han, J., Duan, Y., Xiong, H., Lee, W. H. “Evaluating EEG-to-text models through noise-based performance analysis.” *Scientific Reports*, 2026, 16, 350. doi:[10.1038/s41598-025-29587-x](https://doi.org/10.1038/s41598-025-29587-x). arXiv:[2405.06459](https://arxiv.org/abs/2405.06459). Prior; first public as arXiv "Are EEG-to-Text Models Working?" (2024-05); free-running and random-input reruns of the Wang and Ji model. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/evaluating-eeg-to-text-models-through-noise-based-performance-analysis) [wiki: doi-10.1038-s41598-025-29587-x](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-025-29587-x/article.md) [wiki: pmc-12770527-eegtotext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegtotext/article.md) [wiki: pmc-12770527-eegnoise](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12770527-eegnoise/article.md)
9. <a id="ref-9"></a>Wang, Z., Ji, H. “Open Vocabulary Electroencephalography-To-Text Decoding and Zero-shot Sentiment Classification.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2022, 36(5), 5350-5358. doi:[10.1609/aaai.v36i5.20472](https://doi.org/10.1609/aaai.v36i5.20472). arXiv:[2112.02690](https://arxiv.org/abs/2112.02690). Prior; the EEG-to-Text baseline of the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/open-vocabulary-electroencephalography-to-text-decoding-and-zero-shot-sentiment-classification) [wiki: arxiv-2112.02690](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.02690/article.md)
10. <a id="ref-10"></a>Wang, Y., Wang, H., Guo, Y., Yang, H., Li, X. “Escaping the BLEU Trap: A Signal-Grounded Framework with Decoupled Semantic Guidance for EEG-to-Text Decoding.” *arXiv preprint*, 2026. arXiv:[2603.03312](https://arxiv.org/abs/2603.03312). Concurrent; noise-input test without teacher forcing on a sentence-disjoint ZuCo split. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/escaping-the-bleu-trap-a-signal-grounded-framework-with-decoupled-semantic-guidance-for-eeg-to-text-decoding) [wiki: arxiv-2603.03312](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2603.03312/article.md)
11. <a id="ref-11"></a>Gideoni, Y., Timms, R. C., Parker Jones, O. “Non-invasive Neural Decoding in Source Reconstructed Brain Space.” *arXiv preprint*, 2024. arXiv:[2410.19838](https://arxiv.org/abs/2410.19838). Prior; decoding from source-reconstructed MEG, no text output.
12. <a id="ref-12"></a>Kim, D., Lee, S., Yin, K., Lee, S. “Reconstructing Unseen Sentences from Speech-related Biosignals for Open-vocabulary Neural Communication.” *arXiv preprint*, 2025. arXiv:[2510.27247](https://arxiv.org/abs/2510.27247). Prior; sLORETA source maps used for analysis, not as decoder input. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/reconstructing-unseen-sentences-from-speech-related-biosignals-for-open-vocabulary-neural-commun) [wiki: arxiv-2510.27247](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2510.27247/article.md)
13. <a id="ref-13"></a>Luo, Z., Peng, K., Liang, Z., Cai, S., Xu, C., Li, D., et al. “Mapping effective connectivity by virtually perturbing a surrogate brain.” *Nature Methods*, 2025, 22, 1376-1385. doi:[10.1038/s41592-025-02654-x](https://doi.org/10.1038/s41592-025-02654-x). Prior; the perturbation-inference method of the target's encoder, same-group co-author.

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
- [`components/M06/eeg-text-generator-source-space-representation.csv`](../../components/M06/eeg-text-generator-source-space-representation.csv): M06 topic "eeg-text-generator-source-space-representation", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain-to-Text Decoding with Brain Atlases and Brain Foundation Models](../brain-to-text-decoding-with-brain-atlases-and-brain-foundation-models/) (2026). Below BrainLLM's Narratives score (0.128 vs 0.138 BLEU-1, larger LLM, random split). Atlas region means beat PCA only when PCA lacks warm-up, and an earlier decoder already used them.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

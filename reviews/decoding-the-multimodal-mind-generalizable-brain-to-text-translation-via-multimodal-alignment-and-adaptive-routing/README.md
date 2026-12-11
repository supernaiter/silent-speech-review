# Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing

Ye, C., Zhang, Y., Sun, J., Li, C., Zhao, Y., Wang, S. · Findings of ACL 2026 (arXiv preprint 2025) · [arXiv:2505.10356](https://arxiv.org/abs/2505.10356)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Public viewing, reading, listening data | Passive perception |  | ● Standard (No new recording.) |
| M02 Teacher signal | Training-only caption, image, generated-image, audio targets | Training-only stimulus features |  | ● Standard (Predated [@huang2021dual; @huang2025brainchat].) |
| M03 Train / calibrate | Per dataset; NSD one subject; Pereira pooled | Per-subject training |  | ● Standard (Two phases.) |
| M04 Use-time act | Perception: viewing, reading, listening | Perception tasks |  | ● Standard (No production task.) |
| M05 Sensing | fMRI, MEG, scalp EEG | fMRI for captioning |  | ● Standard (Public recordings.) |
| M06 Decoding | Per-sample router over modality projectors, Qwen2.5-Omni 7B | One feature space, then a captioner | 9 of 14 | ● Standard (Routing predated by OneLLM [@han2024onellm]; no fixed-average control.) |
| M07 Runtime aids | Text context to the LLM (Pereira, Huth) | Context-conditioned LLM |  | ● Standard (Follows BrainLLM-style context.) |
| M08 Output | Free-text captions and sentences | Free text |  | ● Standard (Greedy decoding.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | COCO captions; stimulus text | Stimulus descriptions |  | ● Standard (Dataset references.) |
| M12 Evaluation | Mean of 10 seeds, no spread; mismatched floor | Per-subject results, brain-free floor |  | ✕ Not reported (Spread and baseline origin missing.) |
| M13 Hardware & limits | 7B LLM, four V100s, offline | Offline laboratory decoding |  | ● Standard (Lab stage, per authors.) |

</details>

## Verdict

At first release (v1, 2025-05) the paper [[1]](#ref-1) was below the best on NSD subject 1: BLEU-4 15.87 and CIDEr 50.28 against 16.76 and 51.93 for single-subject UMBRAE and 19.03 and 61.06 for its cross-subject model [[2]](#ref-2), ahead only on METEOR (19.48 against 18.41). The August 2025 revision introduced the routed system at 21.92 BLEU-4 and 63.88 CIDEr, still the best single-subject values and level with cross-subject systems at 21.24 [[3]](#ref-3) and 22.45 [[4]](#ref-4) BLEU-4. The changed component (M06), a per-sample router over brain projectors each aligned to a different stimulus modality, is standard: OneLLM already routed NSD fMRI through projection experts with a per-sample soft router [[5]](#ref-5); new is only the one-target-per-expert alignment. What that adds is not shown: half of the BLEU-1 gain over single-subject UMBRAE is present with one visual projector (Table 4)<!--calc-->, router weights stay between 41.9% and 58.1% (Fig. 4), and no fixed-average control is run. Table 7 shifts two of the three routers by one constant per subject on all nine metrics, which undoes the robustness-across-subjects claim (App. D), and the MEG and EEG runs have no auxiliary image or audio (Table 5), so they do not test routing.

## Against the field, component by component

### M06 Decoder: modality router over brain projectors

**Usual approach:** Of 14 earlier fMRI decoders that caption viewed images or videos (Appendix), 9 map brain activity to one pretrained feature space and caption from it, as UMBRAE does with image features [[2]](#ref-2); 3 train one encoder against image and text targets with fixed weights, as BrainChat does [[6]](#ref-6); one, OneLLM, mixes shared projection experts per sample [[5]](#ref-5).

**State of the art:** BrainJanus (2026, [later]), trained on 8 subjects and tested on subjects 1, 2, 5 and 7, reports BLEU-4 22.45 and CIDEr 62.37 against COCO captions [[4]](#ref-4). The paper's subject-1 values are about 0.53 BLEU-4 below and 1.51 CIDEr above, across differing test conditions<!--calc-->; v1 was 6.58 BLEU-4 below<!--calc-->.

OneLLM's universal projection module mixes image-text pretrained experts with a soft router computed per input, trains on NSD fMRI-caption pairs, and ablates constant, sparse and soft routers (Sec. 3.1, Table 6d) [[5]](#ref-5). The target's difference is that its experts are aligned to different targets (image, caption, audio). DC-LDM blends a brain channel and a training-only image channel with one scheduled factor for all samples [[7]](#ref-7); MindFormer maps voxels to one adapter embedding [[8]](#ref-8). Verdict: standard.

The gain is not tied to routing. Against single-subject UMBRAE's BLEU-1 of 57.63, the visual-only variant reaches 59.57 and the fused model 61.53 (Table 1, Table 4), so 1.94 of the 3.90 points arrive before any fusion<!--calc-->. The three routers end within 0.84 BLEU-1 of each other (Table 1)<!--calc-->, and the authors say the load-balancing loss keeps the weights close (§5.2); the constant-router control OneLLM ran is missing here. The decoder also grew from Qwen2-VL 2B (v1) to Qwen2.5-Omni 7B (App. B.2), and no version separates that change from the router in the 6.05 BLEU-4 rise<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Public viewing, reading, listening data | Passive perception | – | standard |
| M02 Training-only supervision | Training-only caption, image, generated-image, audio targets | Training-only stimulus features | – | standard |
| M03 Training and adaptation | Per dataset; NSD one subject; Pereira pooled | Per-subject training | – | standard |
| M04 Use-time action | Perception: viewing, reading, listening | Perception tasks | – | standard |
| M05 Sensors | fMRI, MEG, scalp EEG | fMRI for captioning | – | standard |
| M06 Processing and decoding | Per-sample router over modality projectors, Qwen2.5-Omni 7B | One feature space, then a captioner (9) | BrainJanus 2026: BLEU-4 22.45, 8-subject training [[4]](#ref-4) | standard |
| M07 Lexicon and LM | Text context to the LLM (Pereira, Huth) | Context-conditioned LLM | – | standard |
| M08 Output | Free-text captions and sentences | Free text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | COCO captions; stimulus text | Stimulus descriptions | – | standard |
| M12 Evaluation | Mean of 10 seeds, no spread; mismatched floor | Per-subject results, brain-free floor | – | not reported |
| M13 Device and cost | 7B LLM, four V100s, offline | Offline laboratory decoding | – | standard |

## Where the claims outrun the evidence

- **Per-subject results.** In Table 7 every soft-merge and hard-select value for subject 5 is the subject-1 value plus 0.99, and for subject 7 minus 1.99, on all nine metrics; similarity merge moves by 1.04 to 1.07 and by 2.03 to 2.07<!--calc-->. UMBRAE's separately trained subject 5 is 1.97 BLEU-4, 5.16 CIDEr and 0.63 METEOR above subject 1 [[2]](#ref-2)<!--calc-->. Table 7 cannot support the claim that the routers keep their order across subjects (App. D); App. D's "clear margin" in BLEU for soft merge over hard select also contradicts Table 7, where hard select leads on BLEU-4 (21.33 against 21.04 on subject 1).
- **Run spread and significance.** Ten seeds and t-tests with p < 0.05 are stated (App. B.3), but no spread is shown, and baselines matching their source papers (UMBRAE, Table 1) supply no runs to test. The MindLLM row (16.14 BLEU-4) is presumably a single-subject retraining of a model reported at 21.24 cross-subject [[3]](#ref-3), with no procedure given (§4.2). The 8.48% headline gain (§1) names no metric or baseline.
- **Generalisation to MEG and EEG.** With no auxiliary image or audio for the MEG and EEG sets (Table 5), the gains there (BLEU-1 20.96 and 20.03 against mismatched floors of 15.24 and 16.92, Table 3) can only come from the text-aligned projector, so they do not test multimodal routing.
- **Language baselines.** On Huth, the Tang et al. decoder is listed as competitive (§4.2) yet scores 14.95 BLEU-1 against a mismatched floor of 14.89 (Table 2), so that reproduction [[9]](#ref-9) is no comparison.

The authors concede UMBRAE's lead on CLIP scores (§5.1).

## What the field needs next

- M06: constant-router and equal-weight controls on the same seeds, to separate routing from ensembling.
- M12: per-subject models trained and reported independently, with the spread over the ten stated seeds, for all four NSD subjects.
- M02: MEG and EEG runs with image and audio targets, to test the multimodal claim outside fMRI.

## Questions for the authors

- How were the subject 2, 5 and 7 values in Table 7 obtained, and why does each differ from subject 1 by the same amount on every metric?
- Were the MindLLM and BrainChat rows retrained on subject 1 alone, and how?
- Over which metrics and against which baseline is the 8.48% average improvement computed?
- How was the Tang et al. decoder reproduced on Huth?
- Do the MEG and EEG models contain more than one projector?

## Appendix: literature search

**M06, fMRI caption decoders of viewed images or videos (fmri-viewed-image-caption-decoder-modality-fusion).** Inclusion rule: fMRI decoders whose output is free text describing viewed natural images or videos, scored against reference descriptions; prior = first public before 2024-11, [concurrent] 2024-11 to 2025-11, [later] after 2025-11; decoders of read or heard language, retrieval-only decoders, EEG, MEG and intracranial decoders excluded; versions merged; works the target cites screened by the same rule. Counts: 7,345 unique studies slot-filled for the decoder component; 15 unique studies by pattern match on study records; 53 further records by keyword match (main text) on router or mixture-of-experts terms near brain-signal terms. Decisions: 14 prior included (10 from the collection and the target's citations, 4 further NSD captioners outside the collection: MindEye2, MindGPT, MindSemantix, Neuro-Vision to Language), 2 [concurrent] (MindLLM, Brain2Text), 4 [later], 2 merged versions, 57 excluded. Designs among the 14 prior studies (confirmed, unique studies): one pretrained feature space then a caption generator 9; image and text targets on one encoder with fixed weights 3; iterative text optimisation 1; per-sample router over shared projection experts 1 (OneLLM); router over projectors each aligned to a different target modality 0. Read at the passage that states the design or value: [[2]](#ref-2), [[6]](#ref-6), [[8]](#ref-8), [[7]](#ref-7), [[5]](#ref-5); state of the art: [[4]](#ref-4), [[3]](#ref-3). Recall sample: 30 of the router-term matches, none with the same design. Known-item recall 1.0 (2 of 2 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ye, C., Zhang, Y., Sun, J., Li, C., Zhao, Y., Wang, S. “Decoding the Multimodal Mind: Generalizable Brain-to-Text Translation via Multimodal Alignment and Adaptive Routing.” *Findings of the Association for Computational Linguistics: ACL 2026*, 2026. doi:[10.48550/arXiv.2505.10356](https://doi.org/10.48550/arXiv.2505.10356). arXiv:[2505.10356](https://arxiv.org/abs/2505.10356). Target. arXiv v1 2025-05-15 (titled "Coherent Language Reconstruction from Brain Recordings with Flexible Multi-Modal Input Stimuli"), v2 2025-08-10 (router system and current NSD results), v3 2026-07-07. [wiki: arxiv-2505.10356](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.10356/article.md)
2. <a id="ref-2"></a>Xia, W., de Charette, R., Oztireli, C., Xue, J. “UMBRAE: Unified Multimodal Brain Decoding.” *Computer Vision - ECCV 2024*, 2024. doi:[10.1007/978-3-031-72667-5_14](https://doi.org/10.1007/978-3-031-72667-5_14). arXiv:[2404.07202](https://arxiv.org/abs/2404.07202).
3. <a id="ref-3"></a>Qiu, W., Huang, Z., Hu, H., Feng, A., Yan, Y., Ying, R. “MindLLM: A Subject-Agnostic and Versatile Model for fMRI-to-Text Decoding.” *Proceedings of the 42nd International Conference on Machine Learning (ICML 2025)*, 2025. arXiv:[2502.15786](https://arxiv.org/abs/2502.15786). [concurrent]
4. <a id="ref-4"></a>Wu, H., Zhang, Q., Yao, Z., Sun, S., Zheng, Q., Liu, M., et al. “BrainJanus: A Unified Model for Understanding and Generation across Brain, Vision, and Language.” *arXiv preprint*, 2026. arXiv:[2606.30319](https://arxiv.org/abs/2606.30319). [later] [wiki: arxiv-2606.30319](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2606.30319/article.md)
5. <a id="ref-5"></a>Han, J., Gong, K., Zhang, Y., Wang, J., Zhang, K., Lin, D., et al. “OneLLM: One Framework to Align All Modalities with Language.” *2024 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2024. doi:[10.1109/CVPR52733.2024.02510](https://doi.org/10.1109/CVPR52733.2024.02510). arXiv:[2312.03700](https://arxiv.org/abs/2312.03700).
6. <a id="ref-6"></a>Huang, W., Ma, K., Xie, T., Wang, H. “BrainChat: Decoding Semantic Information from fMRI using Vision-language Pretrained Models.” *ICASSP 2025 - 2025 IEEE International Conference on Acoustics, Speech and Signal Processing*, 2025. doi:[10.1109/ICASSP49660.2025.10889434](https://doi.org/10.1109/ICASSP49660.2025.10889434). arXiv:[2406.07584](https://arxiv.org/abs/2406.07584). Published at ICASSP 2025 as "BrainChat: Interactive Semantic Information Decoding from fMRI Using Large-Scale Vision-Language Pretrained Models". [wiki: arxiv-2406.07584](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.07584/article.md)
7. <a id="ref-7"></a>Huang, W., Yan, H., Cheng, K., Wang, Y., Wang, C., Li, J., et al. “A dual-channel language decoding from brain activity with progressive transfer training.” *Human Brain Mapping*, 2021, 42(15), 5089-5100. doi:[10.1002/hbm.25603](https://doi.org/10.1002/hbm.25603). [wiki: doi-10.1002-hbm.25603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1002-hbm.25603/article.md)
8. <a id="ref-8"></a>Han, I., Lee, C., Lee, J., Ye, J. C. “MindFormer: Semantic Alignment of Multi-Subject fMRI for Brain Decoding.” *arXiv preprint*, 2024. arXiv:[2405.17720](https://arxiv.org/abs/2405.17720). [wiki: arxiv-2405.17720](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2405.17720/article.md)
9. <a id="ref-9"></a>Tang, J., LeBel, A., Jain, S., Huth, A. G. “Semantic reconstruction of continuous language from non-invasive brain recordings.” *Nature Neuroscience*, 2023, 26(5), 858-866. doi:[10.1038/s41593-023-01304-9](https://doi.org/10.1038/s41593-023-01304-9). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/semantic-reconstruction-of-continuous-language-from-non-invasive-brain-recordings) [wiki: doi-10.1038-s41593-023-01304-9](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41593-023-01304-9/article.md) [wiki: pmc-11304553-fmri-semrec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-11304553-fmri-semrec/article.md) [wiki: doi-10.1101-2022.09.29.509744](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-2022.09.29.509744/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M06/fmri-viewed-image-caption-decoder-modality-fusion.csv`](../../components/M06/fmri-viewed-image-caption-decoder-modality-fusion.csv): M06 topic "fmri-viewed-image-caption-decoder-modality-fusion", every candidate paper with its decision (7345 slot-filled, 15 pattern match, usual design in 6, 6 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Common Measure of Communication for Speech Brain-Computer Interfaces](../a-common-measure-of-communication-for-speech-brain-computer-interfaces/) (2026). First speech-BCI score to weight decoded information by vocabulary coverage; its vocabulary-selection gain (up to 16.3%) uses a decoder that same-group work shows leans on word timing.
- [A cross-species neural foundation model for end-to-end speech decoding](../a-cross-species-neural-foundation-model-for-end-to-end-speech-decoding/) (2026). Lowest published single-model brain-to-text WER at release (6.35% vs 8.00%, Brain-to-Text '24), but a later rerun from released encoders gives 7.877%; the gain is mostly encoder pretraining.
- [Accurate Decoding of Natural Sentences from Non-Invasive Brain Recordings](../accurate-decoding-of-natural-sentences-from-non-invasive-brain-recordings/) (2026). First word-level decoding of typed sentences from MEG (0.39 WER), from 10 h per typist; CER 0.31 is not better than v1 (29%); LLM gain not domain-matched, no no-brain control.
- [ALIGN: Adversarial Learning for Generalizable Speech Neuroprosthesis](../align-adversarial-learning-for-generalizable-speech-neuroprosthesis/) (2026). New best on its own cross-day split of the T12 data (46.50% vs 60.01% WER on the first unseen day); tuned on labelled target-day data, and the splits matching earlier work are shown only in figures.
- [Brain-to-Speech: Prosody Feature Engineering and Transformer-Based Reconstruction](../brain-to-speech-prosody-feature-engineering-and-transformer-based-reconstruction/) (2026). Same three parts and same Table 1 values as MiSTR (2025, same first two authors), not cited. Features and phase vocoder standard, unablated; no listener test (evaluation, behind).
- [Brain2Speech-Net: Fast and Intelligible Brain-to-Speech Synthesis Without Text Decoding](../brain2speech-net-intelligible-real-time-brain-to-speech-synthesis-without-text-decoding/) (2026). Text-free synthesis is shown, but its real time is throughput, not causal synthesis, unseen-sentence WER is 2.3 times the cascade, and intelligibility rests on ratings and ASR.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

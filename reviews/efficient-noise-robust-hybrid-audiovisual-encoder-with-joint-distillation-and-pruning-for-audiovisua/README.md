# Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition

Zhengyang Li, Pascal Reichert, Thomas Graave, Patrick Blumenberg, Tim Fingscheidt. Interspeech 2025, pp. 1833-1837. [doi:10.21437/Interspeech.2025-1464](https://doi.org/10.21437/Interspeech.2025-1464)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS3, 433 h labelled | AV-HuBERT on LRS3 |  | ● Standard (Taken from the AV-HuBERT recipe.) |
| M02 Teacher signal | Layer-wise cosine + L1 distillation from frozen AV-HuBERT base | DPHuBERT-style layer-wise distillation [@peng2023dphubert] |  | ● Standard (Loss and targets differ from the 2023 student.) |
| M03 Train / calibrate | Student copied from teacher; prune, distil, fine-tune | Student initialised from teacher, as in DPHuBERT [@peng2023dphubert] |  | ● Standard (The 2023 student was trained from scratch.) |
| M04 Use-time act | Overt speech of TED speakers | Overt speech |  | ● Standard (Taken from the AV-HuBERT recipe.) |
| M05 Sensing | Mouth crop 96x96, 25 Hz; filterbanks, 100 Hz | AV-HuBERT preprocessing |  | ● Standard (Taken from the AV-HuBERT recipe.) |
| M06 Decoding | Joint distillation + structured pruning (channels, heads, FFN) | No compression stage, of 266 prior | 262 of 266 | ▲ Ahead (3.1% vs 4.6%, matched labels; no seeds.) |
| M07 Runtime aids | Subword decoder; beam and LM not stated | Beam search, often LM |  | ✕ Not reported (Missing.) |
| M08 Output | Text transcript | Text |  | ● Standard (Taken from the AV-HuBERT recipe.) |
| M09 Confirmation | None (offline) | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 splits; MUSAN babble by speaker | LRS3 splits |  | ● Standard (Taken from the AV-HuBERT recipe.) |
| M12 Evaluation | WER, clean + 3 noises at 3 SNRs; one run | WER with noise |  | ● Standard (2 of 9 noisy cells comparable.) |
| M13 Hardware & limits | Encoder parameters, MFLOPs/frame | Parameters, FLOPs |  | ● Standard (Decoder excluded; no timing.) |

</details>

## Verdict

Among audio-visual encoders of about 31M parameters compressed from AV-HuBERT base and fine-tuned on LRS3's 433 h with the same decoder, a class whose only earlier member is the same group's distillation-only student, the paper's 3.1% clean test WER [[1]](#ref-1) was the best at publication against 4.6% [[2]](#ref-2) and still stands (Appendix); counted as whole systems of 53M to 88M parameters, it is behind compact recognisers trained on more labels (1.68%) [[3]](#ref-3)<!--calc-->. The one changed component, the encoder compression stage (M06), is ahead: none of the 266 earlier sentence-level lip-reading and audio-visual recognisers combines distillation with structured pruning (Appendix), and the 1.5-point lead exceeds the 0.4-point test-set bootstrap interval reported for a 2.1% LRS3 model [[4]](#ref-4), though neither paper reports run-to-run spread<!--calc-->. Credit is split: transformer-only pruning already reaches 3.8%, and the student's initialisation, architecture and teacher also change without a distillation-only control (Table 2, Sec. 2). The noise-robustness claim overreaches: the earlier student's noisy values come from another paper under another noise protocol, and at 0 dB babble the new student loses 11.3 points from clean where its teacher loses 4.6 (Table 2)<!--calc-->. The efficiency claim counts the encoder alone; with the decoder the system has about 88M parameters, where compact recognisers designed from scratch already reached 1.6% to 2.1% at 53M to 62M [[3]](#ref-3), [[5]](#ref-5), [[4]](#ref-4), on 818 h with LRW pre-training and, for the lowest values, a language model<!--calc-->.

## Against the field, component by component

### M06 Processing: compressing the hybrid audio-visual encoder

**Usual approach:** 262 of the 266 earlier sentence-level lip-reading, VSR and AVSR recognisers have no compression stage; small models are usually designed, not compressed [[5]](#ref-5), [[4]](#ref-4). The four that compress use either distillation into a smaller student [[2]](#ref-2), [[6]](#ref-6) or unstructured weight sparsity [[7]](#ref-7), [[8]](#ref-8) (Appendix). The paper carries the audio-only joint distillation and pruning of DPHuBERT [[9]](#ref-9) over to an audio-visual encoder and extends it to ResNet channels.

**State of the art:** Before this paper the best matched result was a 32M-parameter distilled encoder at 4.6% clean and 20.2% at 0 dB babble (2023) [[2]](#ref-2); the paper lowers these to 3.1% and 14.4%, and none of the 47 [concurrent] or 42 [later] studies compresses an audio-visual encoder (Appendix).

Design: structured pruning of the visual frontend has no prior in the population (Appendix). The two earlier sparsity studies prune weights "independently of their location" [[7]](#ref-7) or report frontend sparsity (Fig. 3) [[8]](#ref-8), but irregular sparsity leaves dense FLOPs unchanged, whereas removing ResNet channels cuts the encoder from 682.0 to 459.6 MFLOPs per frame against the transformer-only student (Table 2, IDs 3-4)<!--calc-->. The target cites neither and says transformers are typically the pruned part (Section 1), which these priors already go beyond with unstructured sparsity.

Result: all three pruned students beat 4.6% (3.8%, 3.1%, 4.2%; Table 2), repeated across sparsity targets though not seeds, with the same labels and decoder on both sides (Sec. 3.1). Verdict: ahead, by design and by matched result.

Distillation and initialisation follow DPHuBERT [[9]](#ref-9), not the 2023 student.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS3, 433 h labelled | AV-HuBERT on LRS3 | – | standard |
| M02 Training-only supervision | Layer-wise cosine + L1 distillation from frozen AV-HuBERT base | DPHuBERT-style layer-wise distillation [[9]](#ref-9) | – | standard |
| M03 Training and adaptation | Student copied from teacher; prune, distil, fine-tune | Student initialised from teacher, as in DPHuBERT [[9]](#ref-9) | – | standard |
| M04 Use-time action | Overt speech of TED speakers | Overt speech | – | standard |
| M05 Sensors | Mouth crop 96x96, 25 Hz; filterbanks, 100 Hz | AV-HuBERT preprocessing | – | standard |
| M06 Processing and decoding | Joint distillation + structured pruning (channels, heads, FFN) | No compression stage, of 266 prior (262) | Before it: [[2]](#ref-2) (2023) 4.6%, 32M encoder | ahead |
| M07 Lexicon and LM | Subword decoder; beam and LM not stated | Beam search, often LM | – | not reported |
| M08 Output | Text transcript | Text | – | standard |
| M09 Confirmation | None (offline) | Offline | – | not applicable |
| M10 Correction | None (offline) | Offline | – | not applicable |
| M11 Reference construction | LRS3 splits; MUSAN babble by speaker | LRS3 splits | – | standard |
| M12 Evaluation | WER, clean + 3 noises at 3 SNRs; one run | WER with noise | – | standard |
| M13 Device and cost | Encoder parameters, MFLOPs/frame | Parameters, FLOPs | – | standard |

## Where the claims outrun the evidence

- Attribution (Table 2, Sec. 2): of the 1.5-point lead over [[2]](#ref-2), 0.8 points come with transformer-only pruning and 0.7 when the ResNet is pruned too<!--calc-->. The first part coincides with other changes: [[2]](#ref-2) trained a 6-block conformer from scratch against a fine-tuned teacher with two targets for 100k updates, while the target copies the 12-block teacher and distils four targets (Sec. 2, Sec. 3.1). With no distillation-only student under the new settings, pruning and recipe are not separated.
- Noise robustness (Sec. 4, Table 2): "superior performance across all noisy conditions" tabulates two cells, 0 dB babble (14.4% against 20.2%) and 0 dB second speaker (12.0% against 17.5%); the other values of [[2]](#ref-2) exist only as figure curves averaged over ten noise draws (its Figs. 3-4; above 40% at -5 dB babble against 32.4% here), the target's protocol is unstated, and music has no earlier value. Relative to its clean error the student degrades more than its teacher (about 4.6 against 3.6 times at 0 dB babble)<!--calc-->.
- Size regime (Sec. 4): the claimed state of the art for 20 to 35M-parameter encoders ignores the 57M decoder (Sec. 3.1), and no latency is measured.
- Inconsistency: the best student has 31.0M parameters in Table 2 and 31.9M in Sec. 3.2.
- Comparator and cost (Table 2): the earlier student's row is copied from [[2]](#ref-2), not retrained, and the 31.8% FLOP reduction mixes counting conventions: the same teacher is 875M FLOPs per frame there and 818.8 in Table 1.

## What the field needs next

- M06: a distillation-only student with the same teacher, initialisation and size.
- M13: whole-system cost and device latency against compact recognisers of equal size [[3]](#ref-3).
- M12: all nine noisy conditions for a retrained earlier student under one protocol.
- M06: structured pruning against learned sparse masks [[8]](#ref-8) at matched sparsity and data.

## Questions for the authors

- Was the Distil-AV-HuBERT row retrained with the noise-augmented teacher, or copied from the 2023 paper?
- Which beam size and language model produced Table 2?
- Is the best student 31.0M or 31.9M parameters, and what are the total parameters and FLOPs with the decoder?

## Appendix: literature search

**M06, avsr-encoder-compression.** Inclusion rule: studies of one shared population of sentence-level lip-reading, VSR and AVSR recognisers (403 unique studies after merging versions by title; target excluded), labelled by the compression stage applied to the recogniser: distillation into a smaller student, pruning or sparsity (structured or unstructured), joint distillation and structured pruning, or none. Every keyword hit (distil, student, prune, sparsity, model compression; main text, reference lists cut) of prior, [concurrent] and date-unresolved studies was read at the matching passage. Related-work or future-work mentions, beam or lattice pruning in decoding, data sparsity, mixture-of-experts gating, self-distillation for representation learning and distillation without a smaller student are not compression designs; networks designed small from the start [[5]](#ref-5), [[4]](#ref-4) are architecture choices, not compression stages.

- Dating: first public 2025-08 (Interspeech 2025); prior before 2025-02 (266 studies), [concurrent] 2025-02 to 2026-02 (47), [later] (42), date unresolved (48).
- Counts: processing component slot-filled in 7,345 unique studies; keyword matches for distillation, pruning or compression in 83 unique studies across all signal types, each given an include or exclude decision (46 included as recognisers of the population).
- Design labels, prior: no compression stage 262 of 266 (tier: pattern match, unique studies); distillation into a smaller student 2 [[2]](#ref-2), [[6]](#ref-6); unstructured pruning or sparse masks 2 [[7]](#ref-7), [[8]](#ref-8); structured pruning 0; joint distillation and pruning 0. [concurrent]: 0 of 47 compress; [later]: 0 of 42; date unresolved: 0 of 48.
- Absence check: a keyword search of all 8,995 source texts for structured pruning, channel pruning, joint distillation and pruning, hard-concrete masks or L0 regularisation returned 13 studies; each was read at the matching passage and only the target applies the design. Known-item recall of the keyword candidate set 1.0 (8 of 8 seeds named before that search: the four compression studies above, two word-level systems cited by the target, and two audio-to-video distillation studies).
- Outside the population, cited by the target: audio-only joint distillation and pruning [[9]](#ref-9); isolated-word distilled lip readers and an audio-visual wake-word spotter with iterative pruning are excluded as not sentence-level.
- Read in full at the passages that hold the values: [[2]](#ref-2) (state of the art before the target and deciding prior), [[7]](#ref-7), [[8]](#ref-8), [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Li, Z., Reichert, P., Graave, T., Blumenberg, P., Fingscheidt, T. “Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition.” *Interspeech 2025*, 2025, 1833-1837. doi:[10.21437/Interspeech.2025-1464](https://doi.org/10.21437/Interspeech.2025-1464). Target. [wiki: isca-li25q-hybridav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li25q-hybridav/article.md) [wiki: isca-li25q_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li25q_interspeech/article.md)
2. <a id="ref-2"></a>Li, Z., Liang, C., Lohrenz, T., Sach, M., Möller, B., Fingscheidt, T. “An Efficient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition.” *Interspeech 2023*, 2023, 1583-1587. doi:[10.21437/Interspeech.2023-793](https://doi.org/10.21437/Interspeech.2023-793). Same group; distillation-only compression of the AV-HuBERT encoder (Distil-AV-HuBERT). [wiki: isca-li23k_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li23k_interspeech/article.md) [wiki: isca-li23k-avencoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li23k-avencoder/article.md)
3. <a id="ref-3"></a>Wang, X., Jiang, H., Huang, H., Fang, Y., Xu, M., Wang, Q. “DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10890272](https://doi.org/10.1109/ICASSP49660.2025.10890272). arXiv:[2409.00481](https://arxiv.org/abs/2409.00481). Compact AVSR model designed from scratch. [wiki: arxiv-2409.00481](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.00481/article.md)
4. <a id="ref-4"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. D. “Tailored Design of Audio-Visual Speech Recognition Models using Branchformers.” *Computer Speech & Language*, 2025, 94, 101811. doi:[10.1016/j.csl.2025.101811](https://doi.org/10.1016/j.csl.2025.101811). arXiv:[2407.06606](https://arxiv.org/abs/2407.06606). Parameter-efficient AVSR designed from scratch; reports bootstrap confidence intervals. [wiki: arxiv-2407.06606](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.06606/article.md)
5. <a id="ref-5"></a>Burchi, M., Timofte, R. “Audio-Visual Efficient Conformer for Robust Speech Recognition.” *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*, 2023, 2257-2266. doi:[10.1109/WACV56688.2023.00229](https://doi.org/10.1109/WACV56688.2023.00229). arXiv:[2301.01456](https://arxiv.org/abs/2301.01456). Compact AVSR model designed from scratch. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-efficient-conformer-for-robust-speech-recognition) [wiki: arxiv-2301.01456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.01456/article.md) [wiki: cvf-burchi23-avec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-burchi23-avec/article.md)
6. <a id="ref-6"></a>Laux, H., Mededovic, E., Hallawa, A., Martin, L., Peine, A., Schmeink, A. “LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10391-10395. doi:[10.1109/ICASSP48485.2024.10448428](https://doi.org/10.1109/ICASSP48485.2024.10448428). arXiv:[2312.09727](https://arxiv.org/abs/2312.09727). ASR-to-VSR distillation into a resource-efficient model. [wiki: arxiv-2312.09727](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.09727/article.md)
7. <a id="ref-7"></a>Fernandez-Lopez, A., Chen, H., Ma, P., Haliassos, A., Petridis, S., Pantic, M. “SparseVSR: Lightweight and Noise Robust Visual Speech Recognition.” *Interspeech 2023*, 2023, 1603-1607. doi:[10.21437/Interspeech.2023-462](https://doi.org/10.21437/Interspeech.2023-462). arXiv:[2307.04552](https://arxiv.org/abs/2307.04552). Unstructured magnitude pruning of a VSR model. [wiki: arxiv-2307.04552](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.04552/article.md) [wiki: isca-fernandezlopez23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-fernandezlopez23_interspeech/article.md) [wiki: isca-fernandezlopez23-sparsevsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-fernandezlopez23-sparsevsr/article.md)
8. <a id="ref-8"></a>Fernandez-Lopez, A., Chen, H., Ma, P., Yin, L., Xiao, Q., Petridis, S., et al. “MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization.” *Interspeech 2024*, 2024, 2820-2824. doi:[10.21437/Interspeech.2024-1153](https://doi.org/10.21437/Interspeech.2024-1153). arXiv:[2406.17614](https://arxiv.org/abs/2406.17614). Learned sparse masks for VSR and AVSR models. [wiki: arxiv-2406.17614](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.17614/article.md) [wiki: isca-fernandezlopez24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-fernandezlopez24_interspeech/article.md)
9. <a id="ref-9"></a>Peng, Y., Sudo, Y., Muhammad, S., Watanabe, S. “DPHuBERT: Joint Distillation and Pruning of Self-Supervised Speech Models.” *Interspeech 2023*, 2023, 62-66. doi:[10.21437/Interspeech.2023-1213](https://doi.org/10.21437/Interspeech.2023-1213). arXiv:[2305.17651](https://arxiv.org/abs/2305.17651). Audio-only joint distillation and structured pruning; method source cited by the target.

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
- [`components/M06/avsr-encoder-compression.csv`](../../components/M06/avsr-encoder-compression.csv): M06 topic "avsr-encoder-compression", every candidate paper with its decision (7345 slot-filled, 83 pattern match, usual design in 262, 7 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Analysis of Lip Reading of Assamese Digits using Deep Learning](../analysis-of-lip-reading-of-assamese-digits-using-deep-learning/) (2025). Its 83% on self-recorded Assamese digits shares no measure with earlier work (closest: 88.2% on English digits); augmentation before the data split leaves generalization untested.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

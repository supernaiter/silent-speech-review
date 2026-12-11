# Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition

Zhengyang Li, Pascal Reichert, Thomas Graave, Patrick Blumenberg, Tim Fingscheidt. Interspeech 2025, pp. 1833-1837. [doi:10.21437/Interspeech.2025-1464](https://doi.org/10.21437/Interspeech.2025-1464)

## Verdict

Among audio-visual encoders of about 31M parameters compressed from AV-HuBERT base and fine-tuned on LRS3's 433 h with the same decoder, the paper's 3.1% clean test WER [[1]](#ref-1) was the best at publication against 4.6% for the same group's distillation-only student [[2]](#ref-2), and none of the later studies in the population reports a matched result (Appendix), so it still stands. The one changed component, the encoder compression stage (M06), is ahead: none of the 266 earlier lip-reading and audio-visual recognisers combines distillation with structured pruning (Appendix), and the 1.5-point lead is well outside the 0.4-point bootstrap interval reported on LRS3 near this error level [[3]](#ref-3)<!--calc-->. Credit is split: transformer-only pruning already reaches 3.8%, and the student's initialisation and teacher also change without a distillation-only control (Table 2, Sec. 2). The noise-robustness claim overreaches: the earlier student is reported in 2 of the 9 noisy test cells, and at 0 dB babble the new student loses 11.3 points from clean where its teacher loses 4.6 (Table 2)<!--calc-->. The efficiency claim counts the encoder alone; with the decoder the system has about 88M parameters, where compact recognisers designed from scratch already reached 1.99% to 2.1% [[4]](#ref-4), [[3]](#ref-3), though on 818 h of labelled data rather than 433 h<!--calc-->.

## Against the field, component by component

### M06 Processing: compressing the hybrid audio-visual encoder

**Usual approach:** 262 of the 266 earlier sentence-level lip-reading, VSR and AVSR recognisers have no compression stage; when size matters the field designs a smaller network and trains it directly [[4]](#ref-4), [[3]](#ref-3). The four that compress use either distillation into a smaller student [[2]](#ref-2), [[5]](#ref-5) or unstructured weight sparsity [[6]](#ref-6), [[7]](#ref-7) (Appendix). The paper carries the audio-only joint distillation and pruning of DPHuBERT [[8]](#ref-8) over to an audio-visual encoder and extends it to ResNet channels.

**State of the art:** Before this paper the best matched result was a 32M-parameter distilled encoder at 4.6% clean and 20.2% at 0 dB babble (2023) [[2]](#ref-2); the paper lowers these to 3.1% and 14.4%, and none of the 47 [concurrent] or 42 [later] studies compresses an audio-visual encoder (Appendix). In any condition, the best pruned audio-visual model is 162M parameters at 1.0% clean WER on about 3,068 h (2024) [[7]](#ref-7), another size class.

Design: structured pruning of the visual frontend has no prior in the population (Appendix). The two earlier sparsity studies prune weights "independently of their location" [[6]](#ref-6) or report frontend sparsity (Fig. 3) [[7]](#ref-7), but irregular sparsity leaves dense FLOPs unchanged, whereas removing channels cuts the encoder to 459.6 from 674.0 MFLOPs per frame (Table 2)<!--calc-->. The target cites neither and says transformers are typically the pruned part (Sec. 1), which these two visual-speech priors contradict.

Result: all three pruned students beat 4.6% (3.8%, 3.1%, 4.2% at 35.9M, 31.0M, 20.9M; Table 2), a lead repeated across sparsity targets though not seeds, with the same 433 h of labels and decoder recipe on both sides (Sec. 3.1). Verdict: ahead, by design and by matched result.

Other components follow AV-HuBERT and the 2023 recipe [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS3, 433 h labelled | AV-HuBERT on LRS3 | – | standard |
| M02 Training-only supervision | Layer-wise cosine + L1 distillation from frozen AV-HuBERT base | 2023 distillation recipe | – | standard |
| M03 Training and adaptation | Student copied from teacher; prune, distil, fine-tune | 2023 fine-tuning recipe | – | standard |
| M04 Use-time action | Overt speech of TED speakers | Overt speech | – | standard |
| M05 Sensors | Mouth crop 96x96, 25 Hz; filterbanks, 100 Hz | AV-HuBERT preprocessing | – | standard |
| M06 Processing and decoding | Joint distillation + structured pruning (channels, heads, FFN) | No compression stage (262) | Before it: [[2]](#ref-2) (2023) 4.6%, 32M encoder | ahead |
| M07 Lexicon and LM | Subword decoder; beam and LM not stated | Beam search, often LM | – | not reported |
| M08 Output | Text transcript | Text | – | standard |
| M09 Confirmation | None (offline) | Offline | – | not applicable |
| M10 Correction | None (offline) | Offline | – | not applicable |
| M11 Reference construction | LRS3 splits; MUSAN babble by speaker | LRS3 splits | – | standard |
| M12 Evaluation | WER, clean + 3 noises at 3 SNRs; one run | WER with noise | – | standard |
| M13 Device and cost | Encoder parameters, MFLOPs/frame | Parameters, FLOPs | – | standard |

## Where the claims outrun the evidence

- Attribution (Table 2, Sec. 2): of the 1.5-point lead over [[2]](#ref-2), 0.8 points come with transformer-only pruning and 0.7 when the ResNet is pruned too<!--calc-->. The first part coincides with a student copied from the 12-block teacher, four distillation layers and a noise-augmented teacher (Sec. 3.1); with no distillation-only student under those settings, pruning and a stronger distillation recipe are not separated.
- Noise robustness (Sec. 4, Table 2): "superior performance across all noisy conditions" rests on two cells, 0 dB babble (14.4% against 20.2%) and 0 dB second speaker (12.0% against 17.5%); the other seven are dashes. Relative to its clean error the student degrades more than its teacher (about 4.6 against 3.6 times at 0 dB babble)<!--calc-->.
- Size regime (Sec. 4, Tables 1-2): "a new state of the art in the regime ≈20 ... 35 M parameter AV encoders" counts encoder parameters; the 57M decoder (Sec. 3.1) is larger than any compressed encoder, and no latency is measured.
- Internal inconsistency (Table 2, Sec. 3.2): the best student has 31.0M parameters in Table 2 and 31.9M in the text.
- Comparator (Table 2 caption): the earlier student's row is copied from [[2]](#ref-2), not retrained.

## What the field needs next

- M06: a distillation-only student with the same teacher, initialisation and budget, at the pruned student's size.
- M13: whole-system cost and edge-device latency against compact recognisers of equal total size [[4]](#ref-4), [[3]](#ref-3).
- M12: all nine noisy conditions for a retrained earlier student, with repeated runs.
- M06: structured frontend pruning against learned sparse masks [[7]](#ref-7) at a matched sparsity and data budget.

## Questions for the authors

- Was the Distil-AV-HuBERT row retrained with the noise-augmented teacher, or copied from the 2023 paper?
- Which decoding settings (beam size, external language model) produced Table 2?
- How many runs stand behind each row, and how large is the spread between them?
- Is the best student 31.0M or 31.9M parameters, and what are the total parameters and FLOPs with the decoder?

## Appendix: literature search

**M06, avsr-encoder-compression.** Inclusion rule: studies of one shared population of sentence-level lip-reading, VSR and AVSR recognisers (403 unique studies after merging versions by title; target excluded), labelled by the compression stage applied to the recogniser: distillation into a smaller student, pruning or sparsity (structured or unstructured), joint distillation and structured pruning, or none. Every keyword hit (distil, student, prune, sparsity, model compression; main text, reference lists cut) of prior, [concurrent] and date-unresolved studies was read at the matching passage. Related-work or future-work mentions, beam or lattice pruning in decoding, data sparsity, mixture-of-experts gating, self-distillation for representation learning and distillation without a smaller student are not compression designs; networks designed small from the start [[4]](#ref-4), [[3]](#ref-3) are architecture choices, not compression stages.

- Dating: first public 2025-08 (Interspeech 2025); prior before 2025-02 (266 studies), [concurrent] 2025-02 to 2026-02 (47), [later] (42), date unresolved (48).
- Counts: processing component slot-filled in 7,345 unique studies; keyword matches for distillation, pruning or compression in 83 unique studies across all signal types, each given an include or exclude decision (46 included as recognisers of the population).
- Design labels, prior: no compression stage 262 of 266 (tier: pattern match, unique studies); distillation into a smaller student 2 [[2]](#ref-2), [[5]](#ref-5); unstructured pruning or sparse masks 2 [[6]](#ref-6), [[7]](#ref-7); structured pruning 0; joint distillation and pruning 0. [concurrent]: 0 of 47 compress; [later]: 0 of 42; date unresolved: 0 of 48.
- Absence check: a keyword search of all 8,995 source texts for structured pruning, channel pruning, joint distillation and pruning, hard-concrete masks or L0 regularisation returned 13 studies; each was read at the matching passage and only the target applies the design. Known-item recall 1.0 (4 of 4 seeds: the four compression studies above).
- Outside the population, cited by the target: audio-only joint distillation and pruning [[8]](#ref-8); isolated-word distilled lip readers and an audio-visual wake-word spotter with iterative pruning are excluded as not sentence-level.
- Read in full at the passages that hold the values: [[2]](#ref-2) (state of the art before the target and deciding prior), [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5), [[4]](#ref-4), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [efficient-noise-robust-hybrid-audiovisual-encoder-with-joint-distillation-and-pruning-for-audiovisua.bib](efficient-noise-robust-hybrid-audiovisual-encoder-with-joint-distillation-and-pruning-for-audiovisua.bib).

1. <a id="ref-1"></a>Li, Z., Reichert, P., Graave, T., Blumenberg, P., Fingscheidt, T. “Efficient Noise-Robust Hybrid Audiovisual Encoder with Joint Distillation and Pruning for Audiovisual Speech Recognition.” *Interspeech 2025*, 2025, 1833-1837. doi:[10.21437/Interspeech.2025-1464](https://doi.org/10.21437/Interspeech.2025-1464). Target. [wiki: isca-li25q-hybridav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li25q-hybridav/article.md) [wiki: isca-li25q_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li25q_interspeech/article.md)
2. <a id="ref-2"></a>Li, Z., Liang, C., Lohrenz, T., Sach, M., Möller, B., Fingscheidt, T. “An Efficient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition.” *Interspeech 2023*, 2023, 1583-1587. doi:[10.21437/Interspeech.2023-793](https://doi.org/10.21437/Interspeech.2023-793). Same group; distillation-only compression of the AV-HuBERT encoder (Distil-AV-HuBERT). [wiki: isca-li23k_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li23k_interspeech/article.md) [wiki: isca-li23k-avencoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li23k-avencoder/article.md)
3. <a id="ref-3"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. D. “Tailored Design of Audio-Visual Speech Recognition Models using Branchformers.” *Computer Speech & Language*, 2025, 94, 101811. doi:[10.1016/j.csl.2025.101811](https://doi.org/10.1016/j.csl.2025.101811). arXiv:[2407.06606](https://arxiv.org/abs/2407.06606). Parameter-efficient AVSR designed from scratch; reports bootstrap confidence intervals. [wiki: arxiv-2407.06606](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.06606/article.md)
4. <a id="ref-4"></a>Burchi, M., Timofte, R. “Audio-Visual Efficient Conformer for Robust Speech Recognition.” *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*, 2023, 2257-2266. doi:[10.1109/WACV56688.2023.00229](https://doi.org/10.1109/WACV56688.2023.00229). arXiv:[2301.01456](https://arxiv.org/abs/2301.01456). Compact AVSR model designed from scratch. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-efficient-conformer-for-robust-speech-recognition) [wiki: arxiv-2301.01456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.01456/article.md) [wiki: cvf-burchi23-avec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-burchi23-avec/article.md)
5. <a id="ref-5"></a>Laux, H., Mededovic, E., Hallawa, A., Martin, L., Peine, A., Schmeink, A. “LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10391-10395. doi:[10.1109/ICASSP48485.2024.10448428](https://doi.org/10.1109/ICASSP48485.2024.10448428). arXiv:[2312.09727](https://arxiv.org/abs/2312.09727). ASR-to-VSR distillation into a resource-efficient model. [wiki: arxiv-2312.09727](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.09727/article.md)
6. <a id="ref-6"></a>Fernandez-Lopez, A., Chen, H., Ma, P., Haliassos, A., Petridis, S., Pantic, M. “SparseVSR: Lightweight and Noise Robust Visual Speech Recognition.” *Interspeech 2023*, 2023, 1603-1607. doi:[10.21437/Interspeech.2023-462](https://doi.org/10.21437/Interspeech.2023-462). arXiv:[2307.04552](https://arxiv.org/abs/2307.04552). Unstructured magnitude pruning of a VSR model. [wiki: arxiv-2307.04552](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.04552/article.md) [wiki: isca-fernandezlopez23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-fernandezlopez23_interspeech/article.md) [wiki: isca-fernandezlopez23-sparsevsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-fernandezlopez23-sparsevsr/article.md)
7. <a id="ref-7"></a>Fernandez-Lopez, A., Chen, H., Ma, P., Yin, L., Xiao, Q., Petridis, S., et al. “MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization.” *Interspeech 2024*, 2024, 2820-2824. doi:[10.21437/Interspeech.2024-1153](https://doi.org/10.21437/Interspeech.2024-1153). arXiv:[2406.17614](https://arxiv.org/abs/2406.17614). Learned sparse masks for VSR and AVSR models. [wiki: arxiv-2406.17614](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.17614/article.md) [wiki: isca-fernandezlopez24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-fernandezlopez24_interspeech/article.md)
8. <a id="ref-8"></a>Peng, Y., Sudo, Y., Muhammad, S., Watanabe, S. “DPHuBERT: Joint Distillation and Pruning of Self-Supervised Speech Models.” *Interspeech 2023*, 2023, 62-66. doi:[10.21437/Interspeech.2023-1213](https://doi.org/10.21437/Interspeech.2023-1213). arXiv:[2305.17651](https://arxiv.org/abs/2305.17651). Audio-only joint distillation and structured pruning; method source cited by the target.

# SparseVSR: Lightweight and Noise Robust Visual Speech Recognition

Adriana Fernandez-Lopez, Honglie Chen, Pingchuan Ma, Alexandros Haliassos, Stavros Petridis, Maja Pantic. Interspeech 2023. [doi:10.21437/Interspeech.2023-462](https://doi.org/10.21437/Interspeech.2023-462) · [arXiv:2307.04552](https://arxiv.org/abs/2307.04552)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS3 + VoxCeleb2 + AVSpeech, 3,068 h | LRS3 433 h, often with extra public video |  | ● Standard (Data recipe of [@ma2023autoavsr].) |
| M02 Teacher signal | ASR transcripts for the extra video | Human transcripts or ASR pseudo-labels |  | ● Standard (Automatic labels as in [@ma2023autoavsr].) |
| M03 Train / calibrate | CTC + attention; visual-corruption augmentation; pruning rounds of 50 epochs | Hybrid CTC/attention training |  | ● Standard (Sparse models get 50-250 extra epochs; no matched dense control.) |
| M04 Use-time act | Overt speech of TED and YouTube speakers | Overt speech |  | ● Standard (Corpus speech.) |
| M05 Sensing | Grayscale 96x96 mouth crop | Mouth crop video |  | ● Standard (Usual preprocessing.) |
| M06 Decoding | Iterative unstructured magnitude pruning with learning-rate rewinding of a Conformer lip reader | No compression stage, 366 of 369 prior | 366 of 369 | ▲ Ahead (First pruned sentence-level lip reader; label-matched gains in two configurations.) |
| M07 Runtime aids | 5,000 subwords, no LM | Beam search, often with an LM |  | ● Standard (LM excluded for comparison.) |
| M08 Output | Text transcript | Text |  | ● Standard (Text output.) |
| M09 Confirmation | None (offline) | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS3 test transcripts, 1,321 utterances | LRS3 test set |  | ● Standard (Corpus references.) |
| M12 Evaluation | LRS3 test WER, clean and 7 visual corruptions at 10 levels; one model each | LRS3 test WER, one run |  | ● Standard (Sub-point margins without repeated runs.) |
| M13 Hardware & limits | Nonzero parameter counts only | Parameter counts, sometimes latency |  | ✕ Not reported (No runtime, memory or storage measured.) |

</details>

## Verdict

At publication, 19.5% WER on LRS3 visual-only without a language model beat the best prior public-data result, 24.4% [[1]](#ref-1), [[2]](#ref-2), but the [concurrent] SynthVSR from overlapping authors already reported 18.2% without a language model on the same 3,068 h plus synthetic video [[3]](#ref-3); non-public 90k-hour training had reached 17.0% [[4]](#ref-4), and today [later] USR 2.0 reaches 17.6% on public data without a language model [[5]](#ref-5). Most of the lead over prior work precedes pruning: the dense model already scores 20.3% (Table 2). The one changed component, the compression stage, is ahead: it is the first pruned sentence-level lip reader (Appendix), and pruning beats its label-matched dense model in two configurations (small model on LRS3, large model on 3,068 h). The claim that sparse models resist visual noise better is unsupported, because every sparse model also received extra 50-epoch training rounds with a reset learning rate that no dense control received (Sec. 3.3). The "lightweight" claim rests on parameter counts alone (Table 2), with no hardware measurement.

## Against the field, component by component

### M06 Processing: compression of a trained lip reader

**Usual approach:** no compression stage in 366 of 369 earlier lip-video recognisers; one prunes weights (a wake-word spotter [[6]](#ref-6)), one distils into a smaller isolated-word student [[7]](#ref-7), one states an 8-bit size figure, and none prunes a sentence-level lip reader (Appendix). The paper instead prunes a 250.4 M-parameter Conformer lip reader iteratively by weight magnitude.

**State of the art:** the paper's sparse models (19.5% at 10%, 19.6% at 50% sparsity) remain the lowest sparse LRS3 results; the [later] same-group MSRS (2024) reaches 23.2% at 39.7% sparsity when trained from scratch on the same 3,068 h [[8]](#ref-8).

The closest prior pruned video-only and audio-visual wake-word spotters by iterative lottery-ticket fine-tuning [[6]](#ref-6): a closed-set detector, not a transcriber. The target's own claim to "set the first sparse model benchmark in VSR" (Sec. 1) therefore holds for sentence-level lip reading, and the Appendix count supports it: no [concurrent] study prunes either, while two distil ([[9]](#ref-9), [[10]](#ref-10)) and others design small models from scratch ([[11]](#ref-11); [later] [[12]](#ref-12), [[13]](#ref-13)). Verdict: ahead by design: none of the 369 earlier lip-video recognisers prunes a sentence-level model (Appendix). The gain is label-matched and seen in two configurations: with LRS3 only, iterative rewinding at 50% sparsity gives 38.26% against the dense 39.30% for the small model (Table 1); with 3,068 h, 10% sparsity gives 19.5% against 20.3% for the large model (Table 2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS3 + VoxCeleb2 + AVSpeech, 3,068 h | LRS3 433 h, often with extra public video | – | standard |
| M02 Training-only supervision | ASR transcripts for the extra video | Human transcripts or ASR pseudo-labels | – | standard |
| M03 Training and adaptation | CTC + attention; visual-corruption augmentation; pruning rounds of 50 epochs | Hybrid CTC/attention training | – | standard |
| M04 Use-time action | Overt speech of TED and YouTube speakers | Overt speech | – | standard |
| M05 Sensors | Grayscale 96x96 mouth crop | Mouth crop video | – | standard |
| M06 Processing and decoding | Iterative unstructured magnitude pruning with learning-rate rewinding of a Conformer lip reader | No compression stage, 366 of 369 prior (366) | [[8]](#ref-8) (2024) 23.2% at 39.7% sparsity, trained from scratch; target 19.5% at 10% | ahead |
| M07 Lexicon and LM | 5,000 subwords, no LM | Beam search, often with an LM | – | standard |
| M08 Output | Text transcript | Text | – | standard |
| M09 Confirmation | None (offline) | Offline | – | not applicable |
| M10 Correction | None (offline) | Offline | – | not applicable |
| M11 Reference construction | LRS3 test transcripts, 1,321 utterances | LRS3 test set | – | standard |
| M12 Evaluation | LRS3 test WER, clean and 7 visual corruptions at 10 levels; one model each | LRS3 test WER, one run | – | standard |
| M13 Device and cost | Nonzero parameter counts only | Parameter counts, sometimes latency | – | not reported |

## Where the claims outrun the evidence

- **Extra training is not separated from sparsity.** With 10 rounds of 10% and 50 epochs each (Secs. 2.2.3, 3.3), the 10% model trains 50 and the 50% model 250 epochs beyond the dense model's 75<!--calc-->. In Table 1, at 10% sparsity, one-shot rewinding to the initial weights gives 39.11% against the dense 39.30%, while continuing from the trained weights with a reset learning rate gives 37.40%. In Sec. 4.3 the one extra-trained dense model, 75 epochs of quantisation-aware training, stays at 20.3%, but without a learning-rate reset or noise test. The 0.8-point gain at 10% sparsity<!--calc--> can therefore come from longer training.
- **"Sparse networks are more robust against noise"** (Sec. 5) rests on one 50% sparse and one dense model (Sec. 4.4), with the same training-length confound; the 14.7-point gap under unseen Gaussian noise at level 5 is one model pair at one level. The authors word the mechanism as "probably" (Sec. 4.4).
- **State-of-the-art wording omits concurrent work.** SynthVSR's 18.2% without a language model is not in Table 2 [[3]](#ref-3), and the Auto-AVSR value set against (20.5%) does not appear in the Auto-AVSR paper, which reports 19.1% with a language model [[14]](#ref-14).
- **Outperforming dense "up to 70% sparsity"** rests on margins of 0.1 to 0.7 points at 20-70% (19.6-20.2% against 20.3%), with one model per level (Table 2); these margins do not establish a difference.<!--calc-->
- **Efficiency is asserted, not measured.** The paper aims for a model "computationally and memory efficient" (Sec. 1) but reports only nonzero parameter counts; unstructured sparsity needs sparse kernels to save time. The 8-bit quantised dense model matches the dense WER (20.3%) at a quarter of the weight bits<!--calc-->, so the claimed advantage over quantisation is a matter of accuracy only. The authors concede the "huge computational cost" of iterative pruning (Sec. 2.2.3).

## What the field needs next

- M03: a dense control retrained for the same total epochs with the same learning-rate resets, at both sizes.
- M06: structured pruning of a sentence-level lip reader combined with quantisation, as the authors propose (Sec. 5).
- M12: several seeds per sparsity level and several sparse/dense pairs for the noise test.
- M13: measured latency, memory and storage on a named device.

## Questions for the authors

- Did a dense model retrained for 50 or 250 extra epochs with the same learning-rate reset improve as the 10% and 50% sparse models did?
- Where does the 20.5% for Auto-AVSR come from, and what would the sparse models score with the same language model?
- What inference speed or memory saving does a 70% sparse model give on real hardware?

## Appendix: literature search

- Slot M06, topic avsr-encoder-compression. Inclusion rule: lip-video recognisers (lip reading, VSR, AVSR, audio-visual keyword and wake-word spotting; versions merged by title; non-decoders removed; target excluded) labelled by the compression stage applied to the trained recogniser: weight pruning or sparsity, distillation into a smaller student, weight quantisation, or none. Labels come from reading every main-text keyword match (prune, sparsity, lottery ticket, magnitude-based, quantisation, model compression, distillation); decoding-beam pruning, vector quantisation of features, mentions, cross-modal distillation that does not shrink the model, and efficient architectures designed from scratch are not compression stages.
- Population: 755 unique studies, dated against first public 2023-07: prior 369, [concurrent] 96, [later] 258, date unresolved 32; 129 keyword-matched studies labelled.
- Prior designs: none 366; weight pruning 1 [[6]](#ref-6); distillation into a smaller student 1 [[7]](#ref-7); 8-bit quantisation 1 (MobiVSR, a size figure only); pruning of a sentence-level lip reader 0. [Concurrent]: pruning 0, distillation 2 [[9]](#ref-9), [[10]](#ref-10). [Later] pruning: [[8]](#ref-8) and joint distillation and pruning (Li et al. 2025). Tier: pattern match (design labels on keyword matches, main text).
- The topic table's own sentence-level population has 83 keyword-matched unique studies and 266 prior studies at its 2025 date.
- Known-item recall of the keyword set: 1.0 (6 of 6 known compression studies found).
- Read in full or at the matching passage: [[6]](#ref-6), [[2]](#ref-2), [[4]](#ref-4), [[14]](#ref-14), [[8]](#ref-8), [[5]](#ref-5); values for the [concurrent] LP Conformer (12.8% with 100,000 non-public hours [[15]](#ref-15)) taken from the USR 2.0 table.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Fernandez-Lopez, A., Chen, H., Ma, P., Haliassos, A., Petridis, S., Pantic, M. “SparseVSR: Lightweight and Noise Robust Visual Speech Recognition.” *Interspeech 2023*, 2023, 1603-1607. doi:[10.21437/Interspeech.2023-462](https://doi.org/10.21437/Interspeech.2023-462). arXiv:[2307.04552](https://arxiv.org/abs/2307.04552). Target. [wiki: arxiv-2307.04552](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.04552/article.md) [wiki: isca-fernandezlopez23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-fernandezlopez23_interspeech/article.md) [wiki: isca-fernandezlopez23-sparsevsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-fernandezlopez23-sparsevsr/article.md)
2. <a id="ref-2"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). Prior; 24.4% LRS3 visual-only WER without LM on public data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
3. <a id="ref-3"></a>Liu, X., Lakomkin, E., Vougioukas, K., Ma, P., Chen, H., Xie, R., et al. “SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision.” *2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18806-18815. doi:[10.1109/CVPR52729.2023.01803](https://doi.org/10.1109/CVPR52729.2023.01803). arXiv:[2303.17200](https://arxiv.org/abs/2303.17200). Overlapping authors; 18.2% LRS3 visual-only WER without LM on 3,068 h plus 3,652 h synthetic video. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/synthvsr-scaling-up-visual-speech-recognition-with-synthetic-supervision) [wiki: arxiv-2303.17200](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.17200/article.md) [wiki: cvf23-liu_synthvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf23-liu_synthvsr/article.md)
4. <a id="ref-4"></a>Serdyuk, D., Braga, O., Siohan, O. “Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video.” *Interspeech 2022*, 2022, 2833-2837. doi:[10.21437/Interspeech.2022-10920](https://doi.org/10.21437/Interspeech.2022-10920). arXiv:[2201.10439](https://arxiv.org/abs/2201.10439). Prior; 17.0% LRS3 WER with about 90k h of non-public video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video) [wiki: arxiv-2201.10439](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.10439/article.md) [wiki: isca-serdyuk22-videofrontend](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22-videofrontend/article.md) [wiki: isca-serdyuk22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22_interspeech/article.md)
5. <a id="ref-5"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). 17.6% LRS3 visual-only WER on public data without LM. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pay-attention-to-ctc-fast-and-robust-pseudo-labelling-for-unified-speech-recognition) [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
6. <a id="ref-6"></a>Zhou, H., Du, J., Yang, C. H., Xiong, S., Lee, C. “A Study of Designing Compact Audio-Visual Wake Word Spotting System Based on Iterative Fine-Tuning in Neural Network Pruning.” *ICASSP 2022 - 2022 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 7572-7576. doi:[10.1109/ICASSP43922.2022.9746360](https://doi.org/10.1109/ICASSP43922.2022.9746360). arXiv:[2202.08509](https://arxiv.org/abs/2202.08509). Prior; lottery-ticket iterative pruning of video-only and audio-visual wake-word spotters. [wiki: arxiv-2202.08509-lthwws](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.08509-lthwws/article.md)
7. <a id="ref-7"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *2021 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). Prior; distillation into smaller isolated-word lip-reading students. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-practical-lipreading-with-distilled-and-efficient-models) [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)
8. <a id="ref-8"></a>Fernandez-Lopez, A., Chen, H., Ma, P., Yin, L., Xiao, Q., Petridis, S., et al. “MSRS: Training Multimodal Speech Recognition Models from Scratch with Sparse Mask Optimization.” *Interspeech 2024*, 2024, 2820-2824. doi:[10.21437/Interspeech.2024-1153](https://doi.org/10.21437/Interspeech.2024-1153). arXiv:[2406.17614](https://arxiv.org/abs/2406.17614). same group; sparse masks learned while training from scratch. [later] [wiki: arxiv-2406.17614](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.17614/article.md) [wiki: isca-fernandezlopez24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-fernandezlopez24_interspeech/article.md)
9. <a id="ref-9"></a>Li, Z., Liang, C., Lohrenz, T., Sach, M., Möller, B., Fingscheidt, T. “An Efficient and Noise-Robust Audiovisual Encoder for Audiovisual Speech Recognition.” *Interspeech 2023*, 2023, 1583-1587. doi:[10.21437/Interspeech.2023-793](https://doi.org/10.21437/Interspeech.2023-793). distillation of an audio-visual encoder into a smaller student. [concurrent] [wiki: isca-li23k_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li23k_interspeech/article.md) [wiki: isca-li23k-avencoder](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-li23k-avencoder/article.md)
10. <a id="ref-10"></a>Laux, H., Mededovic, E., Hallawa, A., Martin, L., Peine, A., Schmeink, A. “LiteVSR: Efficient Visual Speech Recognition by Learning from Speech Representations of Unlabeled Data.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10391-10395. doi:[10.1109/ICASSP48485.2024.10448428](https://doi.org/10.1109/ICASSP48485.2024.10448428). arXiv:[2312.09727](https://arxiv.org/abs/2312.09727). distillation into a smaller visual-only student. [concurrent] [wiki: arxiv-2312.09727](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.09727/article.md)
11. <a id="ref-11"></a>Burchi, M., Timofte, R. “Audio-Visual Efficient Conformer for Robust Speech Recognition.” *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*, 2023, 2257-2266. doi:[10.1109/WACV56688.2023.00229](https://doi.org/10.1109/WACV56688.2023.00229). arXiv:[2301.01456](https://arxiv.org/abs/2301.01456). efficient audio-visual Conformer designed from scratch. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-efficient-conformer-for-robust-speech-recognition) [wiki: arxiv-2301.01456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.01456/article.md) [wiki: cvf-burchi23-avec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-burchi23-avec/article.md)
12. <a id="ref-12"></a>Gimeno-Gómez, D., Martínez-Hinarejos, C. D. “Tailored Design of Audio-Visual Speech Recognition Models using Branchformers.” *Computer Speech & Language*, 2025, 94, 101811. doi:[10.1016/j.csl.2025.101811](https://doi.org/10.1016/j.csl.2025.101811). arXiv:[2407.06606](https://arxiv.org/abs/2407.06606). compact audio-visual recognisers designed from scratch. [later] [wiki: arxiv-2407.06606](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2407.06606/article.md)
13. <a id="ref-13"></a>Wang, X., Jiang, H., Huang, H., Fang, Y., Xu, M., Wang, Q. “DCIM-AVSR: Efficient Audio-Visual Speech Recognition via Dual Conformer Interaction Module.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10890272](https://doi.org/10.1109/ICASSP49660.2025.10890272). arXiv:[2409.00481](https://arxiv.org/abs/2409.00481). efficient audio-visual recogniser designed from scratch. [later] [wiki: arxiv-2409.00481](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2409.00481/article.md)
14. <a id="ref-14"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *Proc. ICASSP*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). same group; 19.1% LRS3 visual-only WER with an LM on 3,448 h. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
15. <a id="ref-15"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformer is All You Need for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 10136-10140. doi:[10.1109/ICASSP48485.2024.10446532](https://doi.org/10.1109/ICASSP48485.2024.10446532). arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). 12.8% LRS3 WER with about 100,000 h of non-public video. [concurrent] [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)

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

- [Audio-Visual Efficient Conformer for Robust Speech Recognition](../audio-visual-efficient-conformer-for-robust-speech-recognition/) (2023). Intermediate CTC and Efficient Conformer back-ends: standard, each shown once; LRS3 1.8% is not state of the art on public data against prior AV-HuBERT 1.4%.
- [Audio-visual video-to-speech synthesis with synthesized input audio](../audio-visual-video-to-speech-synthesis-with-synthesized-input-audio/) (2023). A second synthesis pass on first-pass speech and modality dropout are standard; gains are small and inconsistent, earlier systems keep lower WER, and no equal-training control exists.
- [Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels](../auto-avsr-audio-visual-speech-recognition-with-automatic-labels/) (2023). ASR transcripts as training labels are standard (Afouras 2020, Ma 2022); scale cuts LRS3 VSR WER to 19.1%, but no run spread is reported and USR 2.0 reaches 17.6%.
- [AV-data2vec: Self-supervised Learning of Audio-Visual Speech Representations with Contextualized Target Representations](../av-data2vec-self-supervised-learning-of-audio-visual-speech-representations-with-contextualized-targ/) (2023). AV-data2vec moves data2vec's EMA-teacher objective into one AV encoder: standard, as concurrent AV2vec matched it; targets are audio-only and an ASR tie undercuts 'all settings'.
- [AVFormer: Injecting Vision into Frozen Speech Models for Zero-Shot AV-ASR](../avformer-injecting-vision-into-frozen-speech-models-for-zero-shot-av-asr/) (2023). First AV-ASR results from web pseudo-labels alone on three benchmarks, since passed (VisSpeech 16.6% vs 7.6% word error); the frozen-recogniser recipe carries the gain, video adds little.
- [Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition](../cross-modal-global-interaction-and-local-alignment-for-audio-visual-speech-recognition/) (2023). Cross-attention with a bottleneck and AV contrastive alignment are standard; the Transformer baseline trails the published from-scratch row, cutting its noisy gain to 9.8%.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

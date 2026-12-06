# Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition

Joanna Hong, Minsu Kim, Daehun Yoo, Yong Man Ro. Interspeech 2022. [doi:10.21437/Interspeech.2022-11311](https://doi.org/10.21437/Interspeech.2022-11311) · [arXiv:2207.06020](https://arxiv.org/abs/2207.06020)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced BBC/TED video | Voiced video |  | ● Standard (LRS2/LRS3 benchmark practice.) |
| M02 Teacher signal | Transcripts; CTC/attention | Hybrid CTC/attention |  | ● Standard (As in the Conformer baseline.) |
| M03 Train / calibrate | LRW init; DEMAND noise; SpecAugment | Noise-augmented |  | ● Standard (Training noise differs from test noise; the public code follows the later babble-trained recipe.) |
| M04 Use-time act | Noisy speech, lip video | Overt speech |  | ● Standard (Benchmark practice.) |
| M05 Sensing | 16 kHz log-mel; 112x112 lips, 25 fps | Mic plus camera |  | ● Standard (Benchmark practice.) |
| M06 Decoding | Audio-queried attention drives a sigmoid mask on audio; residual sum | Noisy audio, no enhancer | 80 of 105 | ● Standard (Gate inside one recogniser, mask before an AV recogniser, audio-queried attention and (in separation) an affinity-derived mask all came earlier; no ablation isolates attention.) |
| M07 Runtime aids | External LSTM LM | External LM |  | ● Standard (Benchmark practice.) |
| M08 Output | Text, 4,000 subwords | Subwords |  | ● Standard (Benchmark practice.) |
| M09 Confirmation | None | Offline |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None | Offline |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | Test partition and size not stated | Benchmark splits |  | ✕ Not reported (Test partition and utterance count not stated.) |
| M12 Evaluation | No spread; held-out babble; mixed baselines | Stated-SNR test | 63 of 105 | ● Standard (No spread; text overstates Table 1; Table 3 omits the baseline paper's own values.) |
| M13 Hardware & limits | No parameter count or runtime | Training cost only |  | ✕ Not reported (Parameter count of V-CAFE against the baseline not stated.) |

</details>

## Verdict

V-CAFE [[1]](#ref-1) changes processing (M06): audio frames attend over lip features and the context drives a residual sigmoid mask on audio features before fusion. Each element came earlier: a visual sigmoid gate on audio inside one recogniser [[2]](#ref-2), a visually generated mask [[3]](#ref-3) and audio-queried attention over video [[4]](#ref-4), [[5]](#ref-5) and, in separation, a mask from audio-visual affinity [[6]](#ref-6); the combination is standard. In Table 1 the gain over the reproduced baseline is large only at -5 dB babble, 2.79 and 3.32 points (11.1% and 11.7% relative), elsewhere at most 1.42; the largest, 4.90 points at -5 dB on LRS2 (Table 4, inference), is on overlapped speech seen in training; no spread is reported. No ablation separates attention, mask and residual sum, so visual context is not shown to cause the gain. Holding the NOISEX babble recording out of training (§4.1) is the strongest protocol choice, though DEMAND's cafeteria and restaurant scenes likely hold background talk (inference). The group's later re-implementation keeps V-CAFE ahead of the Conformer at -5 dB under joint corruption (LRS2 12.15% against 17.30%) but behind it on clean LRS3, 3.4% against 3.2% [[7]](#ref-7).

## Against the field, component by component

### M06 Processing: attention-driven mask on audio features

**Usual approach:** Of 105 AVSR decoders public before 2022-01, 80 name no audio enhancement (pattern match, Appendix), like the paper's baseline [[8]](#ref-8). On reading, 6 put a visually informed enhancement, separation or gate on the audio, 3 use audio-queried attention and none derives a mask from it (Appendix); outside recognition, CaffNet derives a soft mask from audio-visual affinity [[6]](#ref-6). V-CAFE adds such a mask and a residual sum to that baseline (§2).

**State of the art:** Under NOISEX babble at -5 dB with clean video, the [concurrent] AVEC (2023) reaches 9.7% on LRS2 and 11.2% on LRS3 trained with babble, 25% and 33.5% without (818 h, CTC with external LM) [[9]](#ref-9); V-CAFE has 22.43% and 25.15% with the NOISEX recording held out (Table 1).

Yu and colleagues multiply audio hidden states by a sigmoid of the visual stream inside one recogniser [[2]](#ref-2); Eqs. 3-4 do so from an attention context. Calling such work "a simple fusion of audio and visual modalities" (§1) undersells that gate. The attention matches AV Align, where each acoustic state "is correlated with all the entries" of the visual sequence [[4]](#ref-4), and the group's VCA-GAN, "based on the scaled dot product attention" with speech queries [[5]](#ref-5), which the authors credit (§1). No variant with a frame-aligned gate, no residual or matched parameters is run (§4). Verdict: standard.

### M12 Evaluation: held-out babble, no spread, mixed baselines

**Usual approach:** Of the 105 prior AVSR decoders, 63 name stated-SNR tests and 38 babble (pattern match, Appendix); 8 report variability or significance on reading, 2 on large-vocabulary corpora: five training runs on LRS2 [[4]](#ref-4) and 95% intervals on LRS3 [[10]](#ref-10). The baseline's authors train with NOISEX babble [[8]](#ref-8); V-CAFE holds that recording out (§4.1) and reports no spread.

**State of the art:** [Later] DPC-Net (2026) reports mean and standard deviation over five runs [[11]](#ref-11); its noise type is not stated.

The text overstates Table 1: "improved for all SNR levels" (§4.1), yet LRS2 at 10 dB is 5.52% for both; a gap that grows as SNR falls (§4.1), yet on LRS3 it is 0.24, 0.21, 0.24 and 0.23 points from 0 to 15 dB (inference). Table 3 lists the reproduction (§3.2), whose audio front end differs (§2.2), as the baseline paper's row (4.6% and 3.2%); that paper reports 3.7% and 2.3% with LRW plus each dataset, raw-waveform front end and Transformer LM [[8]](#ref-8), below V-CAFE's 4.3% and 2.9%; Verdict: standard, not behind: 2 prior large-vocabulary decoders report spread, fewer than three; the other 6 are small-vocabulary or speaker-dependent (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced BBC/TED video | Voiced video | – | standard |
| M02 Training-only supervision | Transcripts; CTC/attention | Hybrid CTC/attention | – | standard |
| M03 Training and adaptation | LRW init; DEMAND noise; SpecAugment | Noise-augmented | – | standard |
| M04 Use-time action | Noisy speech, lip video | Overt speech | – | standard |
| M05 Sensors | 16 kHz log-mel; 112x112 lips, 25 fps | Mic plus camera | – | standard |
| M06 Processing and decoding | Audio-queried attention drives a sigmoid mask on audio; residual sum | No enhancer; mentions in 105 prior AVSR (pattern match 80) | [[9]](#ref-9) (2023): 9.7% LRS2, babble -5 dB, babble-trained, CTC with external LM | standard |
| M07 Lexicon and LM | External LSTM LM | External LM | – | standard |
| M08 Output | Text, 4,000 subwords | Subwords | – | standard |
| M09 Confirmation | None | Offline | – | not applicable |
| M10 Correction | None | Offline | – | not applicable |
| M11 Reference construction | Test partition and size not stated | Benchmark splits | – | not reported |
| M12 Evaluation | No spread; held-out babble; mixed baselines | Stated SNR, no spread; mentions in 105 prior AVSR (pattern match 63) | [[11]](#ref-11) (2026): five runs, noise type not stated | standard |
| M13 Device and cost | No parameter count or runtime | Training cost only | – | not reported |

## Where the claims outrun the evidence

- "Better performs in noisy conditions" than two-stage systems (§4.2): V-CAFE trails Discriminative at 10 dB on LRS2 (5.52% against 5.29%) and at 10 and 15 dB on LRS3 (4.09% and 3.37% against 3.92% and 3.28%, Table 2); Xu and colleagues report 31.1% at -5 dB on LRS3 with other babble [[3]](#ref-3), not 27.27%, so it was re-run under NOISEX babble (inference).
- "Considering the visual context can further boost" robustness (§4.1): Fig. 3 has no audio-visual model without V-CAFE.
- The video drives the mask, yet all tests use clean video; with models trained on audio corruption only (Sec. 3.2), the authors' [later] paper finds V-CAFE "shows the worst performance than Conformer" when both streams are corrupted [[7]](#ref-7).
- Clean gains of 0.30 and 0.22 points (inference) carry no spread (Table 1); the later recipe gives V-CAFE 4.5% against 4.7% on LRS2 [[7]](#ref-7).
- The only public code (2023, shared with [[7]](#ref-7)) trains V-CAFE with babble (src/data/dataset.py:31) and raw-audio front ends, so it does not reproduce Table 1's condition.

## What the field needs next

- M06: ablate attention (against a frame-aligned gate [[2]](#ref-2)), mask and residual at matched parameters, three or more seeds.
- M12: train one model with held-out and with matched babble, since the Auto-AVSR authors credit "the overlapping noise type" for their babble WER [[12]](#ref-12).

## Questions for the authors

- On which data, noise and language model were Pseudo Visual and Discriminative trained?
- How many runs stand behind each row?
- Which split selected checkpoints, α and β, and which test partitions were used?
- How many parameters do V-CAFE and the baseline have?

## Appendix: literature search

- Shared population for both topics: lip-reading, VSR and AVSR decoders named in title or ledger (the population of the published review of [[3]](#ref-3), re-dated), non-decoders removed by title or on reading, versions merged (the three wiki folders of the target are one study), target excluded. Dated by first public month against 2022-07 (arXiv:2207.06020): prior before 2022-01, [concurrent] 2022-01 to 2023-01, [later] after 2023-01. 606 unique studies: prior 260, [concurrent] 30, [later] 283, date unresolved 33 (0 in the AVSR subset). AVSR subset: 254 (prior 105, [concurrent] 16, [later] 133). Counts are full-text pattern matches with reference lists removed (mention counts, upper bounds) unless marked on reading; every hit of the classes classified on reading was decided (0 unclassified). Same-group earlier papers: [[5]](#ref-5) (audio-queried attention, lip-to-speech) and [[13]](#ref-13) (audio recalled from video through memory); through the target's citations, CroMM-VSR (memory-augmented VSR) and visual voice memory (lip-to-speech); none masks noisy audio in a recogniser. Known-item recall 1.0 (9 of 9 AVSR decoders cited by the target).
- M06, avsr-audio-feature-denoising (published table, appended). Inclusion rule: the AVSR subset classified by mentions of any audio enhancement, audio-visual enhancement or separation, cross-modal attention and masks or gates; prior and [concurrent] hits of the last three classified on reading for a visually driven mask or gate on audio features and for audio-queried attention over video; lip-to-speech, enhancement and separation studies without a recogniser searched for counterexamples (any signal): one attention-derived mask, [[6]](#ref-6) (affinity-aligned visual features drive a soft spectrogram mask), and visually driven masks without attention (arXiv:1711.08789, arXiv:1804.03619, Afouras 2018). Ledger: 7,345 unique studies slot-filled for M06; 349 pattern match (published). Prior of 105: any audio enhancement 25 (80 without); audio-visual enhancement or separation 11 hits, 6 designs, among them [[2]](#ref-2) and [[3]](#ref-3); cross-modal attention 11 hits, 3 audio-queried designs ([[4]](#ref-4) among them), 1 modality weighting, 7 mentions; mask or gate 19 hits, 2 visually driven gates or masks on audio features, 2 other gated fusions, 15 not designs; attention-derived mask 0. [Concurrent] of 16: 0 designs on reading. [Later] of 133: any audio enhancement 40, cross-modal attention 47 (mention counts). Read (passages holding the cited design or value): [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3), [[6]](#ref-6) (prior); [[9]](#ref-9), [[12]](#ref-12), [[7]](#ref-7) (state of the art). Known-item recall 1.0 for this review's seeds (0.8 in the published table's seed set).
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: the same 254 AVSR decoders classified by mentions of stated-SNR tests, babble, SNR at or below -5 dB, held-out test noise, overlapped speech and run variability; variability and held-out hits classified on reading. Ledger: 6,960 unique studies slot-filled for M12; 349 pattern match (published). Prior of 105: stated SNR 63, babble 38, SNR at or below -5 dB 26, overlapped speech 14, run variability 10 hits (8 on reading; large-vocabulary 2, [[4]](#ref-4) and [[10]](#ref-10); 6 small-vocabulary or speaker-dependent: digits, GRID, AVICAR, one speaker, 13 speakers), held-out test noise 4 hits (0 on reading). [Concurrent] of 16: variability 2, held-out noise 1. Read (passages holding the cited design or value): [[8]](#ref-8), [[4]](#ref-4), [[10]](#ref-10) (prior); [[11]](#ref-11), [[7]](#ref-7) (state of the art). Known-item recall 1.0 (published).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Hong, J., Kim, M., Yoo, D., Ro, Y. M. “Visual Context-driven Audio Feature Enhancement for Robust End-to-End Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022, 2838-2842. doi:[10.21437/Interspeech.2022-11311](https://doi.org/10.21437/Interspeech.2022-11311). arXiv:[2207.06020](https://arxiv.org/abs/2207.06020). Target; code released with the 2023 follow-up at github.com/ms-dot-k/AVSR. [wiki: isca-hong22-viscontext](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hong22-viscontext/article.md) [wiki: arxiv-2207.06020](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.06020/article.md) [wiki: isca-hong22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hong22_interspeech/article.md)
2. <a id="ref-2"></a>Yu, J., Zhang, S., Wu, J., Ghorbani, S., Wu, B., Kang, S., et al. “Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 6984-6988. doi:[10.1109/ICASSP40776.2020.9054127](https://doi.org/10.1109/ICASSP40776.2020.9054127). arXiv:[2001.01656](https://arxiv.org/abs/2001.01656). Prior; cited by the target as [14]; sigmoid gate from the visual stream on audio features inside one recogniser (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset) [wiki: arxiv-2001.01656](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.01656/article.md)
3. <a id="ref-3"></a>Xu, B., Lu, C., Guo, Y., Wang, J. “Discriminative Multi-modality Speech Recognition.” *Proceedings of the IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2020, 14421-14430. doi:[10.1109/CVPR42600.2020.01444](https://doi.org/10.1109/CVPR42600.2020.01444). arXiv:[2005.05592](https://arxiv.org/abs/2005.05592). Prior; cited by the target as [13]; visually generated mask before an audio-visual recogniser (M06); Table 2 comparator. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/discriminative-multi-modality-speech-recognition) [wiki: cvf-xu20-aemsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-xu20-aemsr/article.md) [wiki: cvf-xu20-msr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-xu20-msr/article.md)
4. <a id="ref-4"></a>Sterpu, G., Saam, C., Harte, N. “How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2020, 28, 1052-1064. doi:[10.1109/TASLP.2020.2980436](https://doi.org/10.1109/TASLP.2020.2980436). arXiv:[2004.08250](https://arxiv.org/abs/2004.08250). Prior; AV Align, audio-queried attention over video in AVSR (M06); five repetitions with 95% intervals (M12). [wiki: arxiv-2004.08250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.08250/article.md)
5. <a id="ref-5"></a>Kim, M., Hong, J., Ro, Y. M. “Lip to Speech Synthesis with Visual Context Attentional GAN.” *35th Conference on Neural Information Processing Systems (NeurIPS 2021)*, 2021. arXiv:[2204.01726](https://arxiv.org/abs/2204.01726). Prior, same group; cited by the target as [16]; audio-queried scaled dot-product attention over visual features for lip-to-speech (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-with-visual-context-attentional-gan) [wiki: arxiv-2204.01726](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01726/article.md)
6. <a id="ref-6"></a>Lee, J., Chung, S., Kim, S., Kang, H., Sohn, K. “Looking into Your Speech: Learning Cross-modal Affinity for Audio-visual Speech Separation.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2021, 1336-1345. doi:[10.1109/CVPR46437.2021.00139](https://doi.org/10.1109/CVPR46437.2021.00139). arXiv:[2104.02775](https://arxiv.org/abs/2104.02775). Prior; separation without a recogniser; soft mask predicted from audio-visual affinity (M06 counterexample). [wiki: arxiv-2104.02775](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.02775/article.md)
7. <a id="ref-7"></a>Hong, J., Kim, M., Choi, J., Ro, Y. M. “Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18783-18794. doi:[10.1109/CVPR52729.2023.01801](https://doi.org/10.1109/CVPR52729.2023.01801). arXiv:[2303.08536](https://arxiv.org/abs/2303.08536). [later], same group; re-implements V-CAFE under joint audio-visual corruption (M06, M12). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling) [wiki: cvf-hong23-wol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-wol/article.md) [wiki: cvf-hong23-watchlisten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-watchlisten/article.md) [wiki: cvf-hong23-avrelscore](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-avrelscore/article.md) [wiki: arxiv-2303.08536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.08536/article.md) [wiki: doi-10.1109-cvpr52729.2023.01801](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-cvpr52729.2023.01801/article.md)
8. <a id="ref-8"></a>Ma, P., Petridis, S., Pantic, M. “End-To-End Audio-Visual Speech Recognition with Conformers.” *ICASSP 2021 - 2021 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; cited by the target as [11]; the reproduced baseline (M06, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
9. <a id="ref-9"></a>Burchi, M., Timofte, R. “Audio-Visual Efficient Conformer for Robust Speech Recognition.” *IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*, 2023, 2257-2266. doi:[10.1109/WACV56688.2023.00229](https://doi.org/10.1109/WACV56688.2023.00229). arXiv:[2301.01456](https://arxiv.org/abs/2301.01456). [concurrent]; NOISEX babble on LRS2/LRS3 with and without babble in training; state of the art for M06. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-efficient-conformer-for-robust-speech-recognition) [wiki: arxiv-2301.01456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.01456/article.md) [wiki: cvf-burchi23-avec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-burchi23-avec/article.md)
10. <a id="ref-10"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2019, 905-912. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). Prior; WER with 95% confidence intervals on LRS3 (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition) [wiki: arxiv-1911.04890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04890/article.md)
11. <a id="ref-11"></a>Xu, X., Xie, H., Qin, S. J., Li, L., Tao, X., Wang, F. L. “Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning.” *arXiv preprint*, 2026. arXiv:[2605.01673](https://arxiv.org/abs/2605.01673). [later]; five-run mean and standard deviation for AVSR at LRS2 -5 dB (M12 protocol yardstick). [later] [wiki: arxiv-2605-01673-dpcnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605-01673-dpcnet/article.md) [wiki: arxiv-2605.01673-dpcnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.01673-dpcnet/article.md) [wiki: arxiv-2605.01673](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.01673/article.md)
12. <a id="ref-12"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). [later]; LRS3 noise tests with babble seen in training and unseen pink and white noise (M06). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
13. <a id="ref-13"></a>Kim, M., Hong, J., Park, S. J., Ro, Y. M. “Multi-modality Associative Bridging through Memory: Speech Sound Recollected from Face Video.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2021, 296-306. doi:[10.1109/ICCV48922.2021.00036](https://doi.org/10.1109/ICCV48922.2021.00036). arXiv:[2204.01265](https://arxiv.org/abs/2204.01265). Prior, same group; audio representations recalled from video through memory, no noisy audio processed (M06 counterexample search). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-modality-associative-bridging-through-memory-speech-sound-recollected-from-face-video) [wiki: arxiv-2204.01265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01265/article.md) [wiki: cvf-kim21-mabm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim21-mabm/article.md)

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
- [`components/M06/avsr-audio-feature-denoising.csv`](../../components/M06/avsr-audio-feature-denoising.csv): M06 topic "avsr-audio-feature-denoising", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 29, 2 read in full)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory (M02) and multi-head, multi-depth addressing (M06) are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis](../fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis/) (2022). Parallel decoder, learned-feature GAN generator and transformer front end (M06) are standard; 9.14x mel speedup is real, but evaluation (M12) drops the STOI/ESTOI its Lip2Wav baseline reported.
- [Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction](../learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction/) (2022). AV-HuBERT's masked audio-visual cluster pre-training (M03) was a large step past distillation, but its LRS3 gains lack repeated runs and later work beats it at matched budgets.
- [Leveraging Unimodal Self-Supervised Learning for Multimodal Audio-Visual Speech Recognition](../leveraging-unimodal-self-supervised-learning-for-multimodal-audio-visual-speech-recognition/) (2022). Unimodal self-supervised front ends (M03) were new to AVSR but stay standard: one test set, no spread. The AVSR gain is the audio pipeline's; the visual side lacks an ImageNet control.
- [Lip-to-Speech Synthesis for Arbitrary Speakers in the Wild](../lip-to-speech-synthesis-for-arbitrary-speakers-in-the-wild/) (2022). VAE-GAN lip-to-speech with a reference-audio voice: a standard design whose gains are in distribution and sync metrics; no WER is reported, behind its own lineage on evaluation.
- [Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition](../lipreading-architecture-based-on-multiple-convolutional-neural-networks/) (2022). Stacked 3D CNN, 3D DenseNet and fused head on GRID: standard, as D3D (2018) and branch fusion (2019) came first; no spread, dropout and capacity confounds leave the gain unproven.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

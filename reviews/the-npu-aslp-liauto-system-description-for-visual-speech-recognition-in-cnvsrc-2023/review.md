# The NPU-ASLP-LiAuto System Description for Visual Speech Recognition in CNVSRC 2023

He Wang, Pengcheng Guo, Wei Chen, Pan Zhou, Lei Xie. arXiv preprint (CNVSRC 2023 Workshop, NCMMSC 2023), 2024. [doi:10.48550/arXiv.2401.06788](https://doi.org/10.48550/arXiv.2401.06788) · [arXiv:2401.06788](https://arxiv.org/abs/2401.06788)

## Verdict

On the CNVSRC 2023 single-speaker evaluation set, trained on challenge data only, the fused 34.76% character error rate (CER) was a new best against the 48.60% of the organisers' baseline (Table 1) [[1]](#ref-1), [[2]](#ref-2); today the best under the same data rules is 30.46% in the CNVSRC 2024 fixed track, and 30.06% with extra data in its open track [[3]](#ref-3) [later]. The lead was carried by output combination, which is ahead: none of 191 earlier lip-reading and audio-visual decoders combined visual-only open-vocabulary recognisers (Appendix), and voting cut 3.78 to 3.99 points on both tasks and sets<!--calc-->. Without it, the best single system (38.61%) would have trailed the [concurrent] runner-up's single system at 38.09% [[2]](#ref-2), [[4]](#ref-4). The ResNet3D front end and Branchformer-family encoders, carried over from the authors' MISP 2022 audio-visual system [[5]](#ref-5), and the crop-size sweep are standard. The 8.61-point drop from the baseline to the authors' own Conformer system is never attributed, and the claimed encoder ranking fails on the multi-speaker task (Table 1)<!--calc-->.

## Against the field, component by component

### M07 Use-time combination: ROVER over visual-only systems

**Usual approach:** 184 of 191 earlier decoders output one recogniser's hypothesis (Appendix). The 3 using ROVER pair video-only or audio-visual recognisers with audio-only ones, as in the authors' MISP 2022 system [[5]](#ref-5) (Appendix); the visual-only combinations ensemble word-level models [[6]](#ref-6) or fuse scores of single-view recognisers on a closed phrase set [[7]](#ref-7). The paper votes over open-vocabulary hypotheses of visual-only systems with no audio member, a narrow step that the visual-only task forces.

**State of the art:** 30.47% (30.46% on the leaderboard [[3]](#ref-3)) on the same set after two rounds of ROVER over eight systems and their fine-tuned versions, challenge data only (2024) [[8]](#ref-8) [later], against the paper's 34.76%.

The gain repeats on both tasks and sets, 3.99 and 3.85 points on single-speaker Dev and Eval and 3.78 and 3.81 on multi-speaker against the best single system (Table 1), a 10.0% relative cut on single-speaker Eval<!--calc-->. This repetition across two tasks is the only one offered; no repeated runs are reported (Table 1). Other teams [[2]](#ref-2) and the group on another corpus [[9]](#ref-9) also fused, both [concurrent]. Verdict: ahead by design; the priors read combine audio-bearing systems, word-level models or closed-set phrase scores, not open-vocabulary visual-only hypotheses (Appendix).

### M06 Processing: ResNet3D front end with Branchformer-family encoders

**Usual approach:** of 80 earlier decoders first public from 2021, 61 name a Transformer, 33 a Conformer and 1 the Branchformer family: the authors' MISP 2022 system, whose visual stream already used this 5-layer ResNet3D with a Branchformer encoder [[5]](#ref-5) (Appendix). The baseline uses a ResNet18 with one 3D layer and a Conformer [[2]](#ref-2).

**State of the art:** best single system 34.27% on the same set (2024) [[8]](#ref-8) [later], 4.34 points below the paper's 38.61%<!--calc-->.

With the encoder held at Conformer, the authors' recipe cuts 8.61 points on single-speaker Eval (48.60 to 39.99, Table 1)<!--calc-->. Speed perturbation is worth 1.81 points in the E-Branchformer pair, leaving about 6.8 points shared by the front end, the training recipe and a 24-layer language model with beam 48, none isolated<!--calc-->. The encoder swap is small: E-Branchformer beats Conformer by 1.38 points on single-speaker Eval and trails it by 0.07 on multi-speaker Eval<!--calc-->. Verdict: standard.

### M05 Measurement: crop size

**Usual approach:** 189 of 191 earlier decoders feed one fixed region per system; 2 compare facial coverage [[10]](#ref-10); none fuses systems trained on different crops (Appendix).

**State of the art:** crop 128 gave 37.04% against 36.79% at 112 before fine-tuning and 34.27% against 34.56% after it (2024) [[8]](#ref-8) [later].

CER falls 6.86 points from crop 48 to 112 (Table 1)<!--calc-->, read by the organisers as larger regions helping [[2]](#ref-2). Whether a larger crop adds facial area or pixels is not stated (Sec. 2.1), so coverage [[10]](#ref-10) and resolution stay confounded. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced read and internet speech video | Recorded or challenge corpus | – | standard |
| M02 Training-only supervision | None | None for visual-only recognisers | – | standard |
| M03 Training and adaptation | Augmentation, threefold speed perturbation, development sets in training | Supervised training on the benchmark split | – | standard |
| M04 Use-time action | Voiced speech, offline | Voiced speech | – | standard |
| M05 Sensors | Lip crops of 48 to 112 pixels, one system per size | One fixed facial region per system (189) | [[8]](#ref-8) 34.27% single system at crop 128 after development-set fine-tuning (CNVSRC-Single.Eval) | standard |
| M06 Processing and decoding | 5-layer ResNet3D; E-Branchformer, Branchformer or Conformer; joint CTC/attention | Transformer named by 61 of 80 decoders since 2021; Conformer 33 (61) | [[8]](#ref-8) 34.27% best single system (CNVSRC-Single.Eval) | standard |
| M07 Lexicon and LM | ROVER over visual-only systems; 24-layer Transformer LM, beam 48 | One recogniser output, no combination (184) | [[8]](#ref-8) 30.47% (leaderboard 30.46%) after two rounds of ROVER (CNVSRC-Single.Eval) | ahead |
| M08 Output | Chinese character transcript | Transcript | – | standard |
| M09 Confirmation | Offline output | No confirmation step | – | not applicable |
| M10 Correction | Offline output | No correction loop | – | not applicable |
| M11 Reference construction | Challenge transcripts | Dataset transcripts | – | standard |
| M12 Evaluation | One CER per system on Dev and Eval; development data also used for training | One error rate per system | – | not reported |
| M13 Device and cost | No size, compute or decoding cost | Offline benchmark studies | – | not reported |

## Where the claims outrun the evidence

- "the performance of the E-Branchformer surpasses that of the Branchformer and Conformer" (Sec. 3.3) holds on the single-speaker task only; on multi-speaker Dev and Eval the Conformer system is best (46.08 and 45.73, Table 1).
- The crop sweep omits speed perturbation (M4 to M8, Table 1), so the best single configuration is unknown; Sec. 1 lists four crop sizes, Table 1 five.
- Training used the development sets (Sec. 3.1), which teams could split freely [[2]](#ref-2); which part forms the Dev column is not stated, so only Eval is known to be held out.

## What the field needs next

- M07: ROVER ablations by member set, members listed.
- M06: ResNet3D against the baseline front end at a fixed recipe, to locate the unattributed gain.
- M05: crop size at fixed resolution against fixed coverage.

## Questions for the authors

- Which of M1 to M8 enter ROVER, with which settings?
- Why was the multi-speaker system, trained on challenge data only, entered in the open track?

## Appendix: literature search

- **M07, avsr-rover-system-combination.** Inclusion rule: lip-reading, VSR and AVSR decoders of the shared sentence-level population (candidates of the M06 encoder topic table), versions merged by key and title, target excluded, dated against 2024-01 (prior before 2023-07, [concurrent] 2023-07 to 2024-07); classified by use-time combination of several recognisers' outputs (ROVER, recogniser output voting, system combination or fusion, model ensembles, decision fusion of separate recognisers) and by whether all members are visual-only open-vocabulary recognisers; stream fusion inside one recogniser excluded; mentions without use not counted. Topic table counts: 119 slot-filled, 5 unique studies by keyword matches. This review: 632 candidates decided; 237 prior decoders included, 191 with source text. Keyword matches in the main text: 7 prior, 5 [concurrent], 5 [later]; a synonym check over the prior decoders without a match gave 26 matches, each checked at the matching passage, adding 1 combination [[7]](#ref-7). Prior designs among 191: output combination 7 (ROVER 3, all with audio members; other combinations 4), single output 184; combination of visual-only open-vocabulary recognisers 0. Known-item recall on 6 prior decoders: 1.0. Read: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8).
- **M06, sentence-lipreading-encoder-architecture.** Inclusion rule: the same population and dating, classified by the temporal encoder and front end named in the main text (mention counts; a study counts under every term it names), Branchformer matches read at the matching passage. Topic table counts: 7345 slot-filled, 633 unique studies by keyword matches. Prior, 191 with source text: recurrent 124, 3D or spatiotemporal convolution 83, Transformer 80, Conformer 33, Branchformer family 1 ([[5]](#ref-5)); first public 2021 to 2023-06, 80 with source text: Transformer 61, recurrent 56, 3D or spatiotemporal convolution 45, Conformer 33, Branchformer family 1; [concurrent] Branchformer matches 6. Known-item recall: 1.0. Read: [[5]](#ref-5), [[2]](#ref-2), [[8]](#ref-8).
- **M05, visual-speech-roi-selection.** Inclusion rule: the same population and dating, classified by whether crop size or facial coverage is compared as an experimental variable and whether systems trained on different crops are fused. Topic table counts: 7329 slot-filled, 1108 unique studies by keyword matches. This review: keyword matches in the main text 15 prior, 4 [concurrent], 8 [later], 4 date unresolved; every prior and [concurrent] match classified. Prior designs among 191 with source text: one fixed region per system 189; region-coverage comparison 2 ([[10]](#ref-10); arXiv 2205.14295); fusion across crops 0; 46 prior decoders without source text unresolved. Known-item recall: 1.0. Read: [[10]](#ref-10), [[8]](#ref-8).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, H., Guo, P., Chen, W., Zhou, P., Xie, L. “The NPU-ASLP-LiAuto System Description for Visual Speech Recognition in CNVSRC 2023.” *arXiv preprint (CNVSRC 2023 Workshop, NCMMSC 2023)*, 2024. doi:[10.48550/arXiv.2401.06788](https://doi.org/10.48550/arXiv.2401.06788). arXiv:[2401.06788](https://arxiv.org/abs/2401.06788). Target. [wiki: arxiv-2401.06788](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.06788/article.md)
2. <a id="ref-2"></a>Chen, C., Liu, Z., Li, X., Li, L., Wang, D. “CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge.” *Interspeech 2024*, 2024, 1930-1934. doi:[10.21437/Interspeech.2024-2509](https://doi.org/10.21437/Interspeech.2024-2509). arXiv:[2406.10313](https://arxiv.org/abs/2406.10313). Concurrent; organisers' baseline (released with the data in 2023) and leaderboard. [concurrent] [wiki: arxiv-2406.10313](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10313/article.md) [wiki: isca-chen24y-cnvsrc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chen24y-cnvsrc/article.md) [wiki: in24-cnvsrc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-cnvsrc/article.md)
3. <a id="ref-3"></a>Liu, Z., Li, X., Chen, C., Li, L., Wang, D. “CNVSRC 2024: The Second Chinese Continuous Visual Speech Recognition Challenge.” *Interspeech 2025*, 2025, 2705-2709. doi:[10.21437/Interspeech.2025-812](https://doi.org/10.21437/Interspeech.2025-812). arXiv:[2506.02010](https://arxiv.org/abs/2506.02010). Later; leaderboard on the same evaluation sets. [later] [wiki: arxiv-2506.02010](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02010/article.md) [wiki: isca-liu25g-cnvsrc2024](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu25g-cnvsrc2024/article.md)
4. <a id="ref-4"></a>Li, S., Lei, C., Ma, B., Zhang, B., Pan, F. “The GUA-Speech System Description for CNVSRC Challenge 2023.” *arXiv preprint*, 2023. doi:[10.48550/arXiv.2312.07254](https://doi.org/10.48550/arXiv.2312.07254). arXiv:[2312.07254](https://arxiv.org/abs/2312.07254). Concurrent; CNVSRC 2023 single-speaker fixed-track runner-up, one system. [concurrent] [wiki: arxiv-2312.07254](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.07254/article.md)
5. <a id="ref-5"></a>Guo, P., Wang, H., Mu, B., Zhang, A., Chen, P. “The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10097011](https://doi.org/10.1109/ICASSP49357.2023.10097011). arXiv:[2303.06341](https://arxiv.org/abs/2303.06341). Prior, same group: ResNet3D front end, Branchformer encoders, ROVER over audio-only and audio-visual systems. [wiki: arxiv-2303.06341](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.06341/article.md)
6. <a id="ref-6"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Prior; ensemble of visual-only word-level models. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
7. <a id="ref-7"></a>Zimmermann, M., Mehdipour Ghazi, M., Ekenel, H. K., Thiran, J. “Combining Multiple Views for Visual Speech Recognition.” *The 14th International Conference on Auditory-Visual Speech Processing (AVSP 2017)*, 2017, 47-52. doi:[10.21437/AVSP.2017-10](https://doi.org/10.21437/AVSP.2017-10). arXiv:[1710.07168](https://arxiv.org/abs/1710.07168). Prior; decision fusion of visual-only single-view recognisers on OuluVS2 phrases. [wiki: arxiv-1710.07168](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.07168/article.md)
8. <a id="ref-8"></a>Wang, H., Xie, L. “The NPU-ASLP System Description for Visual Speech Recognition in CNVSRC 2024.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2408.02369](https://doi.org/10.48550/arXiv.2408.02369). arXiv:[2408.02369](https://arxiv.org/abs/2408.02369). Later; same group's next system on the same evaluation sets. [later] [wiki: arxiv-2408.02369](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.02369/article.md)
9. <a id="ref-9"></a>Wang, H., Guo, P., Wan, X., Zhou, H., Xie, L. “Enhancing Lip Reading with Multi-Scale Video and Multi-Encoder.” *2024 IEEE International Conference on Multimedia and Expo Workshops (ICMEW)*, 2024, 1-6. doi:[10.1109/ICMEW63481.2024.10645400](https://doi.org/10.1109/ICMEW63481.2024.10645400). arXiv:[2404.05466](https://arxiv.org/abs/2404.05466). Concurrent, same group; ROVER over 16 visual-only systems on ChatCLR. [concurrent] [wiki: arxiv-2404.05466](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2404.05466/article.md)
10. <a id="ref-10"></a>Zhang, Y., Yang, S., Xiao, J., Shan, S., Chen, X. “Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition.” *2020 15th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020, 356-363. doi:[10.1109/FG47880.2020.00134](https://doi.org/10.1109/FG47880.2020.00134). arXiv:[2003.03206](https://arxiv.org/abs/2003.03206). Prior; region-coverage comparison on aligned faces. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition) [wiki: arxiv-2003.03206](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.03206/article.md)

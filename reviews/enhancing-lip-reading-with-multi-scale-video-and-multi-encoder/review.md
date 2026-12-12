# Enhancing Lip Reading with Multi-Scale Video and Multi-Encoder

He Wang, Pengcheng Guo, Xucheng Wan, Huan Zhou, Lei Xie. IEEE ICME Workshops (ICMEW), 2024; arXiv 2024. [doi:10.1109/ICMEW63481.2024.10645400](https://doi.org/10.1109/ICMEW63481.2024.10645400) · [arXiv:2404.05466](https://arxiv.org/abs/2404.05466)

## Verdict

The fused 78.17% character error rate (CER) on the ChatCLR Task 2 evaluation set, trained on challenge data only (Sec. 3.1) [[1]](#ref-1), had no published rival beyond a 99.7% baseline; it placed second, 0.6 points behind the [concurrent] winner's 77.6% [[2]](#ref-2), a gap no reported test resolves, and the best today is the [later] 77.3% of Zhang et al., who pretrain on about 750 hours of LRS3 and CN-CVS video and find no significant difference from the top teams [[3]](#ref-3)<!--calc-->. All three changed components are standard: multi-scale crops, ResNet3D with Branchformer-family encoders and ROVER fusion were already combined in the authors' CNVSRC 2023 system, the paper's stated starting point [[4]](#ref-4), and partly in their MISP 2022 system [[5]](#ref-5). Sizing each crop from the speaker's face box substitutes for the standard registration of faces to a mean face [[6]](#ref-6) and is tested against neither registration nor a fixed crop (Table 1). Fusion gains of 1.98 to 3.39 points across five fusion groups are the best-supported result (Table 1); the Branchformer-family lead over Conformer and Transformer (1.27 to 3.41 points) holds at three scales, while Branchformer over E-Branchformer (0.04 to 1.05 points) is not backed by repeated runs.

## Against the field, component by component

### M05 Measurement: crop coverage scaled to face size

**Usual approach:** 197 of 199 earlier lip-reading and audio-visual decoders (Appendix) feed one fixed facial region per system, and in the common pipeline that region is cut after registering each face to a mean face, which removes size differences [[6]](#ref-6), as does one of the two coverage comparisons [[7]](#ref-7). The paper replaces registration with a per-speaker scale from the mean face box at six factors (Sec. 2.1, Eq. 1).

**State of the art:** on the same set, Zhang et al. reach 77.3% ±1.5 with LRS3 and CN-CVS pretraining and an ensemble of lip-region and whole-face systems (2025) [[3]](#ref-3) [later]; the paper's scale-fused Branchformer systems give 79.58% from challenge data only (Table 1).

CER falls 4.31 points from scale 0.6 to 1.5 (Sec. 3.3.2), as it fell with crops from 48 to 112 pixels in the authors' CNVSRC 2023 system, which they credit (Sec. 2.1) [[4]](#ref-4). Verdict: standard.

### M06 Processing: deeper ResNet3D front end and Branchformer encoders

**Usual approach:** among the 88 earlier decoders first public from 2021, Transformer is named by 69, recurrent encoders by 59, Conformer by 39 and the Branchformer family by 1, the authors' MISP 2022 system pairing ResNet3D with Branchformer [[5]](#ref-5) (Appendix).

**State of the art:** best single system, a speaker-dependent whole-face model pretrained with CN-CVS, 81.4% ±1.3 (2025) [[3]](#ref-3) [later], level with the paper's 81.56%.

The deeper front end gains 1.48 points (Table 2) with 5.3 M more parameters<!--calc-->. Branchformer beats Conformer and Transformer by 1.27 to 3.41 points at all three scales, and E-Branchformer by 0.42, 0.04 and 1.05 points (Sec. 3.3.1), whereas E-Branchformer led in the authors' CNVSRC 2023 system [[4]](#ref-4). No repeated runs or paired test support the order within the Branchformer family. Verdict: standard.

### M07 Use-time combination: ROVER over 16 systems

**Usual approach:** 192 of the 199 earlier decoders output one recogniser's hypothesis; of the 7 that combine several, 4 use ROVER, all with audio-only or audio-visual members, among them the authors' MISP 2022 system [[5]](#ref-5); one ensembles visual-only word-level models [[6]](#ref-6) (Appendix).

**State of the art:** Zhang et al. 77.3% ±1.5 with four externally pretrained systems (2025) [[3]](#ref-3) [later]; the paper 78.17% with 16 (Table 1).

Fusion gives 3.39 points over the best single system, less than crop widening (4.31) or augmentation (3.61, Table 2), but recurs in every fusion group: 1.98 to 2.72 points within one scale and 1.98 across scales (Sec. 3.3.3)<!--calc-->. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | ChatCLR Task 2: 110.95 h free-talk Mandarin video, 2 to 6 speakers, far-field camera | Recorded or challenge corpus | – | standard |
| M02 Training-only supervision | None | None for visual-only recognisers | – | standard |
| M03 Training and adaptation | Augmentation, threefold speed perturbation, fine-tuning on evaluation speakers and 90% of the development set | Supervised training on the benchmark split | – | standard |
| M04 Use-time action | Voiced conversational speech | Voiced speech | – | standard |
| M05 Sensors | Lip-centred square sized from the mean face box, six scales (0.6 to 1.75), 112x112 | One fixed facial region per system (197) | [[3]](#ref-3) lip and face ensemble with LRS3 and CN-CVS pretraining, 77.3% CER (2025) | standard |
| M06 Processing and decoding | Deeper ResNet3D front end; Branchformer, E-Branchformer, Conformer, Transformer encoders at about 50 M parameters | Transformer named by 69 of 88 decoders since 2021; Conformer 39 (69) | [[3]](#ref-3) single system with CN-CVS pretraining, 81.4% CER (2025) | standard |
| M07 Lexicon and LM | ROVER over 16 systems; 16-layer Transformer LM, beam 64 | One recogniser output, no combination (192) | [[3]](#ref-3) four externally pretrained systems, 77.3% CER (2025) | standard |
| M08 Output | Chinese character transcript | Transcript | – | standard |
| M09 Confirmation | Offline output | No confirmation step | – | not applicable |
| M10 Correction | Offline output | No correction loop | – | not applicable |
| M11 Reference construction | Challenge transcripts | Dataset transcripts | – | standard |
| M12 Evaluation | One CER per system, no run spread; checkpoints and LM chosen on development data | One error rate per system | – | not reported |
| M13 Device and cost | Parameter counts (47.3 to 53.3 M); compute not stated | Offline benchmark studies | – | not reported |

## Where the claims outrun the evidence

- "We first propose a novel multi-scale lip motion extraction algorithm" (Abstract): the authors' CNVSRC 2023 system already fused systems on four crop sizes and three encoders ([[4]](#ref-4), Table 1; Appendix); Sec. 2.1 credits it, the abstract does not.
- The 21.52-point reduction (Abstract) is measured from a 99.7% baseline [[3]](#ref-3); the team comparison is the informative one.
- Checkpoints are averaged by development loss and the language model is trained on development text (Sec. 3.2), so the Dev column of Table 1 is not held out; Eval is the clean column.

## What the field needs next

- M05: face-box scaling against mean-face registration and a fixed crop at matched coverage, with repeated runs.
- M06 and M12: seeds or paired bootstrap tests for encoder comparisons on the 2.41-hour evaluation set.

## Questions for the authors

- How many training, development and evaluation segments does the 50% detection rule (Sec. 2.1) remove?
- Which ROVER settings were used, and what does decoding 16 systems cost?
- Did other teams also fine-tune on the evaluation speakers' training data and the development set?

## Appendix: literature search

- **M05, visual-speech-roi-selection.** Inclusion rule: lip-reading, VSR and AVSR decoders of the shared sentence-level population (candidates of the M06 encoder topic table), versions merged by key and title, target excluded, dated against 2024-04 (prior before 2023-10, [concurrent] 2023-10 to 2024-10); classified by whether region or crop coverage is compared as an experimental variable, whether the region is sized from the detected face, and whether systems trained on different coverages are fused. Topic table counts: 7329 slot-filled, 1108 unique studies by keyword matches; topic table known-item recall 1.0. This review: 632 candidates decided; 245 prior decoders included, 199 with source text, 46 without (design unresolved). Keyword matches in the main text: 15 prior, 5 [concurrent], 7 [later], 4 date unresolved; every prior and [concurrent] match classified. Prior designs: one fixed region per system 197; region-coverage comparison 2 ([[7]](#ref-7); arXiv 2205.14295); fusion across coverages 0. Same group [concurrent]: crop sizes 48 to 112 fused by ROVER [[4]](#ref-4). Known-item recall on the 6 prior decoders the target cites: 1.0. Read: [[7]](#ref-7), [[6]](#ref-6), [[4]](#ref-4), [[3]](#ref-3).
- **M06, sentence-lipreading-encoder-architecture.** Inclusion rule: the same population and dating, classified by the temporal encoder named in the main text (mention counts; a study counts under every encoder it names), Branchformer matches read at the matching passage. Topic table counts: 7345 slot-filled, 633 unique studies by keyword matches; topic table known-item recall 0.83. Prior, 199 with source text: recurrent 126, Transformer 88, 3D or spatiotemporal convolution 82, Conformer 39, Branchformer family 1 ([[5]](#ref-5)); first public 2021 to 2023-09, 88 with source text: Transformer 69, recurrent 59, Conformer 39, Branchformer family 1; [concurrent] Branchformer matches 8. Known-item recall in this population: 1.0. Read: [[5]](#ref-5), [[4]](#ref-4), [[3]](#ref-3).
- **M07, avsr-rover-system-combination.** Inclusion rule: the same population and dating, classified by use-time combination of several recognisers' outputs (ROVER, recogniser output voting, system combination or fusion, model ensembles) and by whether the members are visual-only; fusion inside one network excluded; mentions without use not counted. Topic table counts: 119 slot-filled, 5 unique studies by keyword matches. This review: keyword matches 8 prior, 5 [concurrent], 4 [later]; prior designs among 199 with source text: output combination 7 (ROVER 4, other ensembles 3), single output 192; visual-only sentence-level combination 0 prior, 1 same-group [concurrent] [[4]](#ref-4). Known-item recall: 1.0. Read: [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4), [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wang, H., Guo, P., Wan, X., Zhou, H., Xie, L. “Enhancing Lip Reading with Multi-Scale Video and Multi-Encoder.” *2024 IEEE International Conference on Multimedia and Expo Workshops (ICMEW)*, 2024, 1-6. doi:[10.1109/ICMEW63481.2024.10645400](https://doi.org/10.1109/ICMEW63481.2024.10645400). arXiv:[2404.05466](https://arxiv.org/abs/2404.05466). Target. [wiki: arxiv-2404.05466](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2404.05466/article.md)
2. <a id="ref-2"></a>Wan, G., Ye, Z. “Multi-Modal Knowledge Transfer for Target Speaker Lipreading with Improved Audio-Visual Pretraining and Cross-Lingual Fine-Tuning.” *2024 IEEE International Conference on Multimedia and Expo Workshops (ICMEW)*, 2024, 1-6. doi:[10.1109/ICMEW63481.2024.10645443](https://doi.org/10.1109/ICMEW63481.2024.10645443). Concurrent; ChatCLR Task 2 winner (77.6% CER, as listed by Zhang et al. 2025, Table 5). [concurrent]
3. <a id="ref-3"></a>Zhang, J., Mao, T., Guo, L., Li, J., Zhang, L. “Target Speaker Lipreading by Audio-Visual Self-Distillation Pretraining and Speaker Adaptation.” *Expert Systems with Applications*, 2025, 126741. doi:[10.1016/j.eswa.2025.126741](https://doi.org/10.1016/j.eswa.2025.126741). arXiv:[2502.05758](https://arxiv.org/abs/2502.05758). Later; best ChatCLR Task 2 evaluation CER (77.3%, 95% CI ±1.5) and challenge leaderboard. [later] [wiki: arxiv-2502.05758](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.05758/article.md) [wiki: doi-10.1016-j.eswa.2025.126741](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.eswa.2025.126741/article.md)
4. <a id="ref-4"></a>Wang, H., Guo, P., Chen, W., Zhou, P., Xie, L. “The NPU-ASLP-LiAuto System Description for Visual Speech Recognition in CNVSRC 2023.” *arXiv preprint*, 2024. doi:[10.48550/arXiv.2401.06788](https://doi.org/10.48550/arXiv.2401.06788). arXiv:[2401.06788](https://arxiv.org/abs/2401.06788). Same group's earlier system, the target's starting point [17]: multi-scale crops, Branchformer-family encoders, ROVER. [concurrent] [wiki: arxiv-2401.06788](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.06788/article.md)
5. <a id="ref-5"></a>Guo, P., Wang, H., Mu, B., Zhang, A., Chen, P. “The NPU-ASLP System for Audio-Visual Speech Recognition in MISP 2022 Challenge.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. doi:[10.1109/ICASSP49357.2023.10097011](https://doi.org/10.1109/ICASSP49357.2023.10097011). arXiv:[2303.06341](https://arxiv.org/abs/2303.06341). Prior, same group: ResNet3D front end, Branchformer encoders, ROVER over AVSR systems. [wiki: arxiv-2303.06341](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.06341/article.md)
6. <a id="ref-6"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Prior; ensemble of visual-only word-level models. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
7. <a id="ref-7"></a>Zhang, Y., Yang, S., Xiao, J., Shan, S., Chen, X. “Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition.” *2020 15th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020, 356-363. doi:[10.1109/FG47880.2020.00134](https://doi.org/10.1109/FG47880.2020.00134). arXiv:[2003.03206](https://arxiv.org/abs/2003.03206). Prior; region-coverage comparison on aligned faces. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition) [wiki: arxiv-2003.03206](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.03206/article.md)

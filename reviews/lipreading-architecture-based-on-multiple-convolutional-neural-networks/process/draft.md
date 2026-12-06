# Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition

Jeon, S., Elsharkawy, A., Kim, M. S. · Sensors 22(1), 72 · 2022 (online December 2021) · [doi:10.3390/s22010072](https://doi.org/10.3390/s22010072)

## Verdict

The paper [[1]](#ref-1) changes one component, the visual front end (M06): a 3D convolution, a 3D DenseNet-121 and a three-branch fused 3D convolution head stacked before LipNet's Bi-GRU and CTC [[2]](#ref-2). It is standard: the 3D convolution plus 3D DenseNet part is the D3D front end of 2018 [[3]](#ref-3), and parallel fusion of a 3D DenseNet with another CNN dates from 2019 [[4]](#ref-4); the paper cites neither (Appendix). The evaluation (M12) follows the LipNet split and is standard. The headline numbers are not evidence for the design: the gain over the Model D ablation is reported with no spread, with dropout and spatial dropout added only in the new head (Sec. 4.3), no stated validation or selection rule, and a retrained LipNet baseline far below its published result. Its 5.059% unseen-speaker WER is 4.581 points (inference) below the best later result on the same split [[5]](#ref-5) and remains unreplicated.

## Against the field, component by component

### M06 Processing: stacked and fused 3D CNN front end

**Usual approach:** Of 29 GRID decoder studies first public before 2021-06, 14 name 3D convolution, typically LipNet's three-layer spatiotemporal stack [[2]](#ref-2); none uses a deep 3D front end or parallel visual CNN branches on GRID (0 and 0 on reading; Appendix). The paper replaces the shallow stack with a 3D DenseNet-121 (Sec. 3.2) and a head of three 64-channel 3D convolutions on the DenseNet output, concatenated to 192 channels (Sec. 3.3, 3.4).

**State of the art:** On the same LipNet split, the best later result read is 9.64% WER unseen and 1.45% overlapped (2023) [[5]](#ref-5) [later]; the lowest GRID WER read is 0.99% (2026) on a 24,750/8,250 split whose speaker condition is not named [[6]](#ref-6) [later]. The paper's 1.011% overlapped WER is 0.021 points (inference) from that figure; its 5.059% unseen WER is lower than any later unseen result read.

The novelty claim (Sec. 5) holds only within GRID (Appendix). D3D already put a 3D convolution before a 3D DenseNet and a two-layer bidirectional recurrent back end [[3]](#ref-3), which is Model D here apart from the CTC output, and reached 78.0% on LRW against 83.0% for a shallower 3D+2D front end. Multi-grained lip reading ran a 52-layer 3D-DenseNet and a ResNet-34 in parallel and fused them, 82.98% against 81.70% per branch on LRW [[4]](#ref-4). What is new is the fused head of three identical convolutions that differ only in dropout. Its effect is large on paper (Table 2): unseen WER falls from 10.286% (Model D) to 5.059%, −5.227 points or −50.8% (inference). Overlapped WER falls from 8.529% to 1.011%, −7.518 points or −88.1% (inference). But Model E alone gets dropout and spatial dropout (Sec. 4.3), and no row has a single head branch, so fusion and regularisation are not separated. Verdict: standard; one corpus, no seeds and the confound fall short of the repetition ahead needs.

### M12 Evaluation: GRID protocol and comparison table

**Usual approach:** Of the 29 prior GRID decoders, 18 name an overlapped-speaker split and 13 an unseen-speaker split; none names seeds or repeated runs (0) and 8 report variability or significance (pattern match; Appendix). The paper uses LipNet's held-out speakers 1, 2, 20 and 22 and 255 random sentences per speaker (Sec. 4.1), one value per cell.

**State of the art:** 9.64% unseen and 1.45% overlapped WER (2023) on the same split [[5]](#ref-5) [later]; 1.83% overlapped and 10.21% unseen (2024) [[7]](#ref-7) [later].

The state-of-the-art claim (Sec. 4.6) rests on Table 2, which mixes rows with and without a language model (LipNet with a character 5-gram model at 4.800% against LipNet-NoLM at 5.600% overlapped [[2]](#ref-2)) while the paper's own language-model condition is not stated (Sec. 3.5, 4.3). Against the strongest row, a [concurrent] TCN model at 6.200% unseen and 1.100% overlapped [[8]](#ref-8), the margins are 1.141 and 0.089 points (inference), with no spread. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training action | Overt GRID sentences | Overt speech | – | standard |
| M02 Supervision | Character transcripts; LipNet augmentation | Transcript labels | – | standard |
| M03 Training/adaptation | Scratch on GRID; no seeds | Supervised training | – | standard |
| M04 Use-time action | Overt speech video, whole clip | Overt speech video | – | standard |
| M05 Sensors | RGB camera, 100x50 mouth crop | Mouth crop | – | standard |
| M06 Decoding | 3D conv, 3D DenseNet-121, three-branch fused 3D conv head; Bi-GRU, CTC | 3D convolution: 14 of 29 GRID decoders before 2021-06 (pattern match 14) | [[6]](#ref-6) 0.99% GRID WER; [[5]](#ref-5) 9.64% unseen, same split | standard |
| M07 Lexicon/LM | Not stated | Grammar, lexicon or LM | – | not reported |
| M08 Output | Character transcript | Text | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference | GRID transcripts; LipNet split; unseeded draw | Benchmark splits | – | standard |
| M12 Evaluation | CER/WER; unseen and overlapped speakers; no spread | Overlapped split named: 18 of 29 GRID decoders before 2021-06 (pattern match 18) | [[5]](#ref-5) 9.64% unseen, 1.45% overlapped; [[7]](#ref-7) 1.83% overlapped | standard |
| M13 Device/cost | Parameters, epoch time; offline | Offline benchmark | – | standard |

## Where the claims outrun the evidence

- The retrained baseline scores 16.341% unseen and 14.779% overlapped WER against LipNet's published 11.400% and 4.800% (Table 2; Sec. 4.3); the authors concede this. A pipeline that weakens LipNet threefold on overlapped speakers (inference) yet yields 1.011% for Model E needs the selection rule, which is absent (Sec. 4.5).
- Sec. 4.2 adds individual-word clips with decay 0.925 for all models, Sec. 4.3 says word clips were not used.
- Sec. 4.5 finds Model E's unseen-speaker train/validation gap larger than the baseline's, then calls it the lowest of all.
- Sec. 4.6 reports "no significant differences" with no test.
- The parameter saving is 10 M in Sec. 4.7 and 11.2 M in Sec. 5; Table 1 gives 45.7 M against 34.5 M.

## What the field needs next

- M06: a Model D plus single-branch head with the same dropout, to separate fusion from regularisation, over several seeds.
- M06: the same front ends with a word-level control on LRW, where D3D and two-branch baselines exist [[3]](#ref-3), [[4]](#ref-4).
- M12: a rerun of the 5.059% unseen-speaker result with seeds and a fixed validation speaker set, since the best later same-split result is 9.64% [[5]](#ref-5).

## Questions for the authors

- Which data selected the reported checkpoint, and how many runs were made?
- Was an external language model or lexicon used in the CTC beam search, and with what beam width?
- Were individual-word clips used in training (Sec. 4.2 against Sec. 4.3)?
- Which random draw defines the 255 overlapped-speaker sentences?

## Appendix: literature search

- Setting for both topics: GRID lip-reading decoders (recognition or synthesis), the population of the published M12 GRID table: 87 unique studies after merging versions by real title and removing the target; dated at 2021-12 (first public, Sensors online December 2021): prior before 2021-06, [concurrent] 2021-06 to 2022-06. Prior: 38 keys, minus 9 exclusions (2 surveys, 1 dataset, 2 enhancement, 1 statistics study, 3 that only mention GRID) = 29 decoder studies; [concurrent] decoders 3; [later] 35; date unresolved 1. Counts are full-text pattern matches, mentions included, unless marked as on reading.
- M06, articulator-video-spatiotemporal-front-end (published table, appended). Inclusion rule: the published rule; for this review the 29 prior GRID decoders classified by 3D convolution, a deep 3D network and parallel or multi-stream branches, each match classified on reading; word-level priors combining a 3D DenseNet with other CNNs read on any dataset. Ledger: 7,345 unique studies slot-filled; 1,342 pattern match (published). Prior: 3D convolution 14, deep 3D network 1 (an LRW experiment; 0 on GRID), parallel or multi-stream 9 (0 visual CNN branches on reading). Read: [[3]](#ref-3), [[4]](#ref-4) (prior, not cited by the target); [[6]](#ref-6) (state of the art). Known-item recall 1.0 (published).
- M12, grid-sentence-lipreading-protocol (published table, appended). Inclusion rule: the published rule plus a seeds or repeated-runs regex, dated at 2021-06. Ledger: 6,960 unique studies slot-filled; 93 unique studies pattern match (published, target included). Prior: overlapped-speaker 18, unseen-speaker 13, variability or significance 8, seeds or repeated runs 0. Read: [[2]](#ref-2) (prior); [[5]](#ref-5), [[7]](#ref-7), [[6]](#ref-6) (state of the art). Strongest Table 2 row: [[8]](#ref-8) [concurrent]. Known-item recall 1.0 (published).

## References

Numbered by first citation. BibTeX in the same order and keys: [lipreading-architecture-based-on-multiple-convolutional-neural-networks.bib](lipreading-architecture-based-on-multiple-convolutional-neural-networks.bib).

1. <a id="ref-1"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Target. Version of record, published online 23 December 2021. [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)
2. <a id="ref-2"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; the target's baseline and the source of its split and augmentation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
3. <a id="ref-3"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *14th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2019)*, 2019, 1-8. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). Prior; D3D front end (3D convolution then 3D DenseNet) with a two-layer bidirectional recurrent back end; not cited by the target. [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
4. <a id="ref-4"></a>Wang, C. “Multi-Grained Spatio-temporal Modeling for Lip-reading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1908.11618](https://doi.org/10.48550/arXiv.1908.11618). arXiv:[1908.11618](https://arxiv.org/abs/1908.11618). Prior; 3D-DenseNet and ResNet-34 branches in parallel, fused; not cited by the target. [wiki: arxiv-1908.11618](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.11618/article.md)
5. <a id="ref-5"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33(9), 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). GRID unseen and overlapped speakers on the LipNet split. [later] [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md) [wiki: doi-10.1109-tcsvt.2023.3282224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcsvt.2023.3282224/article.md)
6. <a id="ref-6"></a>Xue, F., Zhu, B., Jia, W., Li, S., Li, Y., Zhang, J., et al. “LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2026, 40, 11505-11513. doi:[10.1609/aaai.v40i14.38133](https://doi.org/10.1609/aaai.v40i14.38133). Lowest GRID WER read; 24,750 training and 8,250 test utterances. [later] [wiki: aaai-38133-linprovsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/aaai-38133-linprovsr/article.md)
7. <a id="ref-7"></a>Wu, L., Zhang, X., Zhang, Y., Zheng, C., Liu, T., Xie, L., et al. “Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization.” *arXiv preprint*, 2024. arXiv:[2403.16071](https://arxiv.org/abs/2403.16071). GRID overlapped (255 per speaker) and unseen-speaker WER. [later] [wiki: arxiv-2403.16071](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.16071/article.md)
8. <a id="ref-8"></a>Zhang, T., He, L., Li, X., Feng, G. “Efficient End-to-End Sentence-Level Lipreading with Temporal Convolutional Networks.” *Applied Sciences*, 2021, 11(15), 6975. doi:[10.3390/app11156975](https://doi.org/10.3390/app11156975). The 3D-ResNet50-TCN-CTC row of the target's Table 2 (reference 47). [concurrent]

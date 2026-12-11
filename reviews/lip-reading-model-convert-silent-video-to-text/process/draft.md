# LIP READING MODEL – CONVERT SILENT VIDEO TO TEXT

Pradnya Kasture, Titiksha Chaudhari, Vishwa Patil, Snehal Chougule. International Research Journal of Modernization in Engineering Technology and Science 7(11), 7629-7633, 2025. [doi:10.56726/IRJMETS86256](https://doi.org/10.56726/IRJMETS86256)

## Verdict

The paper's GRID word error rates, 7.9% and 8.2% [[1]](#ref-1), name no split or speaker condition and so share no measure with earlier work; under either condition they trail the best earlier results, 1.011% on overlapped and 5.059% on unseen speakers [[2]](#ref-2), and the lowest GRID figure today is 0.99% ([concurrent]) [[3]](#ref-3). The 8.2% equals the figure reported for LipSyncNet [[4]](#ref-4), listed as 0.082 in a [concurrent] comparison [[5]](#ref-5), and the paper takes that system's name and design, with the LipSyncNet article's running header left inside its fourth reference. The recognition network (M06) is therefore standard: 15 of 36 earlier GRID decoders with a stated network pair 3D convolution, a bidirectional recurrent layer and CTC (Appendix). Evaluation (M12) is behind: 32 of 36 earlier GRID decoders with source text state how their test set was formed (Appendix), while this paper states none. Its claim to outperform LipNet and LCANet fails on overlapped speakers, where they report 4.8% and 2.9% [[6]](#ref-6) [[7]](#ref-7), and on unseen speakers LipSound2, its first reference, reports 7.3% [[8]](#ref-8).

## Against the field, component by component

### M06 Recognition network: LipSyncNet's 3D-CNN, EfficientNetB0, BiLSTM and CTC

**Usual approach:** 15 of 36 earlier GRID text decoders with a stated network pass 3D-convolution features to a bidirectional recurrent layer trained with CTC (Appendix), the design LipNet introduced in 2016 [[6]](#ref-6). Six use a BiLSTM, among them LipSyncNet (August 2024), a 3D-CNN enhanced through EfficientNetB0 followed by a BLSTM and CTC [[5]](#ref-5). The paper adopts this design under the same name (Abstract); Sec. II even leaves the back-end open, "Bi-LSTM or Transformer" and "CTC or Attention".

**State of the art:** within this family, Jeon et al. (2022) reach 5.059% word error rate on unseen and 1.011% on overlapped speakers on LipNet's splits [[2]](#ref-2); across designs the lowest GRID figure is 0.99% ([concurrent]) [[3]](#ref-3). The paper's 7.9% is about 7.8 times the best overlapped and 1.6 times the best unseen figure<!--calc-->.

No ablation isolates EfficientNetB0 or the recurrent cell, and the design had been published about 15 months earlier<!--calc-->. Verdict: standard.

### M12 Evaluation: no split, LipSyncNet's figure and an unrelated comparison table

**Usual approach:** 32 of 36 earlier GRID decoders with source text state the test partition or speaker condition (Appendix). LipNet holds out speakers 1, 2, 20 and 22 [[6]](#ref-6), LCANet tests on 255 sentences of each speaker [[7]](#ref-7), and LipSound2 reports both conditions on earlier splits [[8]](#ref-8). This paper names no partition, test speakers or test-set size (Sec. II, Sec. IV), and its only comparison table scores five other classifiers at 82.3-89.4% accuracy, none of them the proposed network (Table 1) [[1]](#ref-1).

**State of the art:** 1.011% overlapped and 5.059% unseen-speaker word error rate on LipNet's splits (2022) [[2]](#ref-2); 0.99% with the split type not named ([concurrent]) [[3]](#ref-3).

This undoes the conclusion of Sec. II, "outperforming earlier lip-reading systems such as LipNet and LCANet". On overlapped speakers LipNet's 4.8% and LCANet's 2.9% [[6]](#ref-6) [[7]](#ref-7) are below both of the paper's figures. On unseen speakers LipNet's 11.4% is higher, but LipSound2 reported 7.3% without and 6.4% with a language model [[8]](#ref-8). The 8.2% is LipSyncNet's published figure [[5]](#ref-5); Sec. II pairs it with 100 training epochs, while Sec. IV reports 7.9% after 30 epochs in PyTorch [[1]](#ref-1). Verdict: behind against the best comparable work; LipNet, LCANet, LipSound2 and Jeon et al., all read, state their test condition.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read GRID command sentences (34 speakers) | Read or broadcast sentences | – | standard |
| M02 Training-only supervision | GRID transcripts as character targets | Human transcripts | – | standard |
| M03 Training and adaptation | Supervised training on GRID; 100 epochs (Sec. II) or 30 epochs (Sec. IV) | Supervised training on the benchmark's training set | – | standard |
| M04 Use-time action | Voiced speech video, visual stream only | Voiced speech video | – | standard |
| M05 Sensors | Mouth crop from Dlib landmarks, grayscale, 140 x 46 pixels | Mouth-region crop video | – | standard |
| M06 Processing and decoding | 3D-CNN with EfficientNetB0, BiLSTM, character CTC (LipSyncNet's design) | 3D-convolution front-end, bidirectional recurrent back-end, CTC (15) (15) | GRID 5.059% WER on unseen and 1.011% on overlapped speakers, LipNet's splits (2022) [[2]](#ref-2) | standard |
| M07 Lexicon and LM | CTC decoding; beam search and language model not stated | Beam search, often with a language model | – | not reported |
| M08 Output | Characters | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | GRID transcripts as reference | Corpus transcripts | – | standard |
| M12 Evaluation | WER 7.9% and 8.2% with no split or speaker condition; 8.2% equals LipSyncNet's published figure; Table 1 scores five other classifiers | Test partition or speaker condition stated, published results tabulated (32) (32) | GRID 1.011% WER on overlapped and 5.059% on unseen speakers, LipNet's splits (2022) [[2]](#ref-2) | behind |
| M13 Device and cost | Streamlit web demo via ngrok; parameter count not given | Offline evaluation; parameter count sometimes reported | – | standard |

## Where the claims outrun the evidence

- **Result from another paper.** Sec. II presents 8.2% word error rate and 96.7% accuracy as this model's result [[1]](#ref-1); the 8.2% matches LipSyncNet's reported value [[5]](#ref-5), and no experiment in the paper is tied to it.
- **Lightweight.** Sec. II calls the architecture lightweight [[1]](#ref-1); LipSyncNet is listed at 307,595,340 parameters and 46.8 h of training [[5]](#ref-5), and the paper gives no parameter count.
- **Robustness and fusion.** The Abstract claims robustness to speaker and lighting variations and improved multimodal fusion [[1]](#ref-1); only video is used (Sec. II) and no speaker or lighting condition is tested.
- **Internal consistency.** The Introduction's result sentence, "The model achieved a outperforming prior architectures", has lost its number (Sec. I) [[1]](#ref-1).

## What the field needs next

- M12: results on LipNet's overlapped and unseen-speaker splits, with LipNet, LCANet, LipSound2 and LipSyncNet in the same table, from a documented run.
- M06: if EfficientNetB0 inside the 3D front-end is the contribution, an ablation against LipNet's plain 3D-convolution front-end on the same split.

## Questions for the authors

- Which speakers and how many utterances form the test set, and is the split overlapped or unseen-speaker?
- Which run produced 7.9% and which 8.2%, and did you train the model that produced 8.2%?
- Is CTC decoding greedy or beam search, and is a language model used?

## Appendix: literature search

- **M06 grid-sentence-lipreading-network-family.** Inclusion rule: GRID text-output lip-reading decoders first public 2016-01 to 2025-04 (prior to the target's 2025-11; [concurrent] 2025-05 to 2026-05), labelled by the method passage that defines the network: 3D-convolution front-end, bidirectional recurrent back-end (BiLSTM or BiGRU) and CTC, or another design; speech synthesis with no text output, enhancement, Lombard GRID, studies that only mention GRID and pre-2016 HMM systems excluded; synthesis-then-recognition systems with GRID word error rates included; versions merged. Keyword matches: 93 unique studies (slot-filled 7,345). Population: 37 prior decoders; 3D convolution, bidirectional recurrence and CTC 15 of 36 with a stated network (BiLSTM 6: Kandala et al. 2019, Margam et al. 2019, Lip2Text 2024, LipSyncNet 2024, Cherif 2024, Metipatil and SK 2025; BiGRU 9); other designs 21; network not stated 1. LipSyncNet has no source text in the collection and is labelled from its abstract and the description in [[5]](#ref-5). Works the target cites and excluded: two surveys and one review (its references 2, 3 and 10); Li et al. 2023 and Jeon and Kim 2022 (GRID not used); Sheng et al. 2022, Wang et al. 2022 and Miled et al. 2023 (word-level benchmarks); Haq et al. 2022 (Mandarin data); Ramadan 2021 (attack detection). Tier: confirmed (design labels per study). Read in full: [[6]](#ref-6), [[2]](#ref-2), [[8]](#ref-8), [[5]](#ref-5). Known-item recall: 3 of 3 (1.0; LipNet, LCANet and LipSound2, the GRID decoders the target names that are in the collection).
- **M12 grid-sentence-lipreading-protocol.** Inclusion rule: the M06 population, labelled by the passage that describes the evaluation data: test partition or speaker condition stated (held-out speakers, 255 sentences per speaker, or a stated train/test ratio) or none. Keyword matches: 93 unique studies (slot-filled 6,960). States the test condition: 32 of 36 with source text; none stated: 4 (arXiv 2003.03983, the 2021 ISPRS paper, Research Square rs-2932736, Metipatil and SK 2025); LipSyncNet unclassified. Tier: confirmed. Read in full: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2), [[3]](#ref-3), [[5]](#ref-5). State of the art: 1.011% overlapped and 5.059% unseen [[2]](#ref-2); 0.99% [[3]](#ref-3). Known-item recall: 3 of 3 (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [lip-reading-model-convert-silent-video-to-text.bib](lip-reading-model-convert-silent-video-to-text.bib).

1. <a id="ref-1"></a>Kasture, P., Chaudhari, T., Patil, V., Chougule, S. “Lip Reading Model – Convert Silent Video to Text.” *International Research Journal of Modernization in Engineering Technology and Science (IRJMETS)*, 2025, 7(11), 7629-7633. doi:[10.56726/IRJMETS86256](https://doi.org/10.56726/IRJMETS86256). Target. Volume 07 Issue 11, November 2025. [wiki: irjmets-86256-lipmodel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/irjmets-86256-lipmodel/article.md) [wiki: irjmets-86256-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/irjmets-86256-lipread/article.md)
2. <a id="ref-2"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Prior. GRID WER 5.059% unseen and 1.011% overlapped on LipNet's splits. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)
3. <a id="ref-3"></a>Xue, F., Zhu, B., Jia, W., Li, S., Li, Y., Zhang, J., et al. “LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2026, 40(14), 11505-11513. doi:[10.1609/aaai.v40i14.38133](https://doi.org/10.1609/aaai.v40i14.38133). GRID WER 0.99%, visual only, split type not named. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/linprovsr-linguistics-knowledge-guided-progressive-disambiguation-network-for-visual-speech-recognition) [wiki: aaai-38133-linprovsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/aaai-38133-linprovsr/article.md)
4. <a id="ref-4"></a>Jeevakumari, S. A. A., Dey, K. “LipSyncNet: A Novel Deep Learning Approach for Visual Speech Recognition in Audio-Challenged Situations.” *IEEE Access*, 2024, 12, 110891-110904. doi:[10.1109/ACCESS.2024.3436931](https://doi.org/10.1109/ACCESS.2024.3436931). Prior; the target's reference [4] carries its running header. 3D-CNN with EfficientNetB0, BiLSTM and CTC on GRID.
5. <a id="ref-5"></a>Madhavi, G., Vamsi, D., Veeraiah, R. “LipSyncLite: An Efficient Lip-movement-based Visual Speech Recognition.” *International Journal of Engineering Research & Technology (IJERT)*, 2026, 15(4). doi:[10.5281/zenodo.19695886](https://doi.org/10.5281/zenodo.19695886). Table VI lists LipSyncNet at 0.082 WER, 307,595,340 parameters and 46.8 h of training. [concurrent] [wiki: zenodo-19695886-lipsynclite](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/zenodo-19695886-lipsynclite/article.md) [wiki: zenodo-19695887-lipsynclite](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/zenodo-19695887-lipsynclite/article.md)
6. <a id="ref-6"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; the target claims to outperform it. GRID WER 4.8% overlapped and 11.4% unseen (speakers 1, 2, 20, 22 held out). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
7. <a id="ref-7"></a>Xu, K., Li, D., Cassimatis, N., Wang, X. “LCANet: End-to-End Lipreading with Cascaded Attention-CTC.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG)*, 2018, 548-555. arXiv:[1803.04988](https://arxiv.org/abs/1803.04988). Prior; the target claims to outperform it. GRID WER 2.9% with 255 test sentences per speaker. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lcanet-end-to-end-lipreading-with-cascaded-attention-ctc) [wiki: arxiv-1803.04988](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1803.04988/article.md)
8. <a id="ref-8"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35(2), 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). Prior; the target's reference [1]. GRID WER 1.9% speaker-dependent and 7.3% speaker-independent (1.5% and 6.4% with a language model). [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md) [wiki: doi-10.1109-tnnls.2022.3191677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnnls.2022.3191677/article.md)

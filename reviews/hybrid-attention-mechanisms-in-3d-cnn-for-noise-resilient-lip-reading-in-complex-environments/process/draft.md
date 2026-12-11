# Hybrid Attention Mechanisms in 3D CNN for Noise-Resilient Lip Reading in Complex Environments

Prabhuraj Metipatil, Pranav SK. Computer Science & Engineering: An International Journal (CSEIJ) 15(1), 83-93, 2025. [doi:10.5121/cseij.2025.15110](https://doi.org/10.5121/cseij.2025.15110)

## Verdict

The GRID result has no shared measure with earlier work: the paper reports a word error rate of 0.0033 and an accuracy of 88.7% with no test split [[1]](#ref-1), while the best earlier visual-only GRID word error rates were 1.45% on seen speakers [[2]](#ref-2) (1.1 is tabulated for a 2023 model [[3]](#ref-3)) and 9.59% on unseen speakers [[4]](#ref-4), and the best today are 0.79 and 6.23, in a column labelled CER ([concurrent]) [[5]](#ref-5). Read as a fraction, 0.0033 would be three to four times lower than the best earlier seen-speaker figures, and the paper's own 88.7% sequence accuracy contradicts it<!--calc-->. The changed component, the recognition network (M06), is standard: three Conv3D layers, two BiLSTM layers and character CTC follow LipNet's design [[6]](#ref-6), and the "hybrid attention mechanisms" of the title appear nowhere in the method (Sec. 3.2, Sec. 4.2), matching the 33 of 35 earlier GRID or CMLR decoders with no front-end attention (Appendix). Evaluation (M12) is behind: 26 of 29 earlier GRID decoders state how their test set was formed (Appendix), this paper does not, and Table 1 sets its number beside word-classification accuracies from another benchmark.

## Against the field, component by component

### M06 Recognition network: 3D-CNN, BiLSTM and CTC, presented as hybrid attention

**Usual approach:** 33 of 35 earlier GRID or CMLR text decoders pass 3D-CNN or ResNet features to the sequence model with no attention module in the front-end (Appendix). The paper's network, three Conv3D layers, two bidirectional LSTM layers and a character softmax trained with CTC (Sec. 3.4, Sec. 4.2), is LipNet's 2016 design with LSTM in place of GRU [[6]](#ref-6). The two earlier front-end attention designs on GRID, 3D-FPA's pixel-level spatio-temporal mask [[7]](#ref-7) and LipFormer's channel attention [[2]](#ref-2), are neither cited (References) nor matched.

**State of the art:** on GRID, LipFormer (2023) reaches 1.45% word error rate on seen and 9.64% on unseen speakers [[2]](#ref-2) and Luo et al. (2023) 9.59% unseen [[4]](#ref-4); SIFLip (2025) reports 0.79 and 6.23 in a column labelled CER ([concurrent]) [[5]](#ref-5). The paper gives no figure on either split, so its gap to them is unknown.

Neither Sec. 3.2 nor the layer list in Sec. 4.2 computes an attention weight. The only departure from LipNet is the web front-end (M13), and a Flask application around the same model on GRID appeared three months earlier ([concurrent]) [[8]](#ref-8)<!--calc-->. Verdict: standard; the architecture is the field's default for GRID and the claimed attention does not exist.

### M12 Evaluation: no test split, and incompatible metrics

**Usual approach:** 26 of 29 earlier GRID text decoders state how the test set was formed: held-out speakers, 255 random sentences per speaker, or a train/test ratio (Appendix). LipNet defines both splits [[6]](#ref-6). The paper states only that GRID has 34 speakers (Sec. 4.1) and that "the evaluation was conducted across multiple epochs" (Sec. 4.2).

**State of the art:** per split, as in M06; best now SIFLip (2025) [[5]](#ref-5).

The omission undoes the headline. Accuracy, precision, recall and F1 are all 0.887 (Sec. 4.2), and accuracy is plotted over training epochs (Fig. 3). A word error rate of 0.0033 is incompatible with 88.7% of sequences correct (Sec. 4.2), since one wrong word already makes a six-word GRID sentence wrong<!--calc-->; LipNet reached 95.2% word accuracy at 4.8% WER on overlapped speakers [[6]](#ref-6). Table 1 sets 87.65% top-1 against rows such as "3D-Conv + ResNet18 + KD" at 88.5% and 36.4 million parameters, which match LRW word-classification results [[9]](#ref-9), so the claim of "competitive performance" (Sec. 4.2) compares across benchmarks. Verdict: behind against the best comparable work, LipNet [[6]](#ref-6): like most earlier GRID decoders (Appendix) it states the split this paper omits, and without one neither the 0.0033 nor Table 1 can be placed.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read GRID command sentences (34 speakers) | Read or broadcast sentences | – | standard |
| M02 Training-only supervision | GRID alignment transcripts, silence removed | Human transcripts | – | standard |
| M03 Training and adaptation | Supervised training on GRID | Supervised training on the benchmark's training set | – | standard |
| M04 Use-time action | Voiced speech video, clean recordings only | Voiced speech video | – | standard |
| M05 Sensors | Static mouth-region crop | Mouth-region crop video | – | standard |
| M06 Processing and decoding | Three Conv3D layers, two BiLSTM layers, character CTC; no attention module | No attention module in the visual front-end (33) | GRID 1.45% WER seen speakers, 9.59% unseen, before the paper [[2]](#ref-2), [[4]](#ref-4); 0.79 and 6.23 (column labelled CER) in 2025 [[5]](#ref-5) | standard |
| M07 Lexicon and LM | Decoding and language model not stated | Beam search, often with a language model | – | not reported |
| M08 Output | Characters | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | GRID transcripts as reference | Corpus transcripts | – | standard |
| M12 Evaluation | WER, CER, accuracy, precision, recall and F1 over training epochs; no test partition stated | Test partition or speaker condition stated (26) | – | behind |
| M13 Device and cost | Streamlit web application, about 20 M parameters | Offline evaluation; some systems add a demo application | – | standard |

## Where the claims outrun the evidence

- **Noise resilience.** GRID is described as clean data "with minimal background noise" (Sec. 4.1) and no degraded test exists; the authors themselves defer "videos with noisy backgrounds" to future work (Sec. 5).
- **Attention.** No attention layer, ablation or map appears in Sec. 3 or Sec. 4; the abstract names only 3D-CNN and BiLSTM.
- **Headline numbers.** Accuracy is 88.7% (Sec. 4.2), 87.65% (Table 1) and 87% (Sec. 5).
- **Related work.** Reference 2 is credited to "X. Zhao, S. Li, Y. Liu, and X. Zhu" in 2023 with 76.6% accuracy and 23.4% WER on GRID (Sec. 2); the paper with that title is by Jeon et al. and reports 16.341% WER on unseen and 14.779% on overlapped speakers [[10]](#ref-10). Later related-work entries are shifted against the reference list (Sec. 2).

## What the field needs next

- M12: GRID results on both LipNet splits, with test sizes, against LipFormer on the same partition.
- M06: if attention is meant, an ablation against 3D-FPA's mask and LipFormer's channel attention on one split.
- M04: a noisy or occluded GRID test, since the title claims noise resilience.

## Questions for the authors

- Which speakers and sentences form the test set, and how many utterances?
- Are 0.0033 and 0.0008 fractions or percentages, and on which data were they computed relative to the 88.7% accuracy?
- Where is the hybrid attention?
- Which decoding and language model, if any, were used?
- Which dataset do the Table 1 rows come from?

## Appendix: literature search

- **M06 grid-cmlr-lipreading-front-end-attention.** Inclusion rule: the topic's standing rule (GRID or CMLR text-output lip-reading decoders, classified by attention inside the visual front-end), re-dated so that prior means first public before 2024-08. Keyword matches: 104 unique studies (slot-filled 7,345). Prior decoders with source text: 35; no front-end attention 33 of 35, front-end attention 2 (3D-FPA [[7]](#ref-7); LipFormer [[2]](#ref-2)); 9 prior studies without source text. Tier: confirmed (design labels per study). Read in full: [[2]](#ref-2), [[7]](#ref-7), [[5]](#ref-5). Known-item recall: 1 of 1 for this review's seed (the cited GRID decoder [[10]](#ref-10)); 0.875 for the topic's earlier eight-seed set.
- **M12 grid-sentence-lipreading-protocol.** Inclusion rule: GRID text-output decoders taking lip or face video, first public 2016-01 to 2024-07, with source text, labelled by the passage describing the evaluation data; synthesis-only systems, studies that only mention GRID, the Lombard GRID corpus and pre-2016 HMM systems are excluded; concurrent work is listed but not counted. Keyword matches: 93 unique studies. Population: 29 decoders; test partition or speaker condition stated 26 of 29; not stated 3. Tier: confirmed (design labels per study). Read in full: [[6]](#ref-6), [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[8]](#ref-8); LRW comparison [[9]](#ref-9). Known-item recall: 1 of 1.

## References

Numbered by first citation. BibTeX in the same order and keys: [hybrid-attention-mechanisms-in-3d-cnn-for-noise-resilient-lip-reading-in-complex-environments.bib](hybrid-attention-mechanisms-in-3d-cnn-for-noise-resilient-lip-reading-in-complex-environments.bib).

1. <a id="ref-1"></a>Metipatil, P., SK, P. “Hybrid Attention Mechanisms in 3D CNN for Noise-Resilient Lip Reading in Complex Environments.” *Computer Science & Engineering: An International Journal (CSEIJ)*, 2025, 15(1), 83-93. doi:[10.5121/cseij.2025.15110](https://doi.org/10.5121/cseij.2025.15110). Target. Vol 15, No 1, February 2025. [wiki: cseij-15110-hybatten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cseij-15110-hybatten/article.md)
2. <a id="ref-2"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33(9), 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). Prior; GRID 1.45% overlapped and 9.64% unseen WER; front-end channel attention. [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md) [wiki: doi-10.1109-tcsvt.2023.3282224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcsvt.2023.3282224/article.md)
3. <a id="ref-3"></a>Ai, X., Fang, B. “Cross-Modal Language Modeling in Multi-Motion-Informed Context for Lip Reading.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2023, 31, 2220-2232. doi:[10.1109/TASLP.2023.3282109](https://doi.org/10.1109/TASLP.2023.3282109). Prior; GRID seen-speaker 1.1 as tabulated by SIFLip.
4. <a id="ref-4"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). Prior; GRID unseen-speaker 9.59% WER without target-speaker data. [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
5. <a id="ref-5"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). GRID seen 0.79, unseen 6.23 (LipNet division). [concurrent] [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
6. <a id="ref-6"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; 3D-CNN, bidirectional GRU and CTC on GRID with both splits defined. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
7. <a id="ref-7"></a>Xiao, J. “3D Feature Pyramid Attention Module for Robust Visual Speech Recognition.” *arXiv preprint*, 2018. arXiv:[1810.06178](https://arxiv.org/abs/1810.06178). Prior; pixel-level spatio-temporal attention mask in LipNet's front-end on GRID. [wiki: arxiv-1810.06178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06178/article.md)
8. <a id="ref-8"></a>Cherif, A. “Real-Time Lip Reading and Speech Synthesis Using CTC-CNN-BiLSTM Networks with Flask Deployment.” *OSF Preprints*, 2024. <https://osf.io/ncdtp_v1/> 3D-CNN, BiLSTM and CTC on GRID with a Flask web application. [concurrent] [wiki: osf-ncdtp_v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/osf-ncdtp_v1/article.md)
9. <a id="ref-9"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *2021 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). Prior; LRW word classification 88.5% and 36.4 M-parameter ResNet-18 MS-TCN. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-practical-lipreading-with-distilled-and-efficient-models) [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)
10. <a id="ref-10"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Prior; the target's reference [2]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)

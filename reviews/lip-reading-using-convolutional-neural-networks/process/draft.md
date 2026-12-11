# Lip Reading Using Convolutional Neural Networks

Chirag Khatiwada, Bishesh Pokharel, Mahim Rawal, Rowel Maharjan. Journal of Engineering Issues and Solutions 4(1), 187-198, 2025. [doi:10.3126/joeis.v4i1.81574](https://doi.org/10.3126/joeis.v4i1.81574)

## Verdict

No earlier GRID result shares this paper's protocol (two training speakers, 50 test videos of one held-out speaker); on the nearest measure, unseen-speaker word error rate, its 17.06% [[1]](#ref-1) is above LipNet's 11.4% (13.6% without a language model) on four held-out speakers [[2]](#ref-2) and the best earlier 5.059% [[3]](#ref-3), still the lowest today; SIFLip reports 6.23 ([concurrent]) [[4]](#ref-4). The recognition network (M06) is standard: three Conv3D and two bidirectional LSTM layers are LipNet's design with LSTM for GRU [[2]](#ref-2), also used by a [concurrent] GRID system [[5]](#ref-5), so the "novel deep-learning architecture" (Abstract) is not novel. Evaluation (M12) is behind: all 12 of the 33 earlier GRID decoders that test unseen speakers hold out four or more of them (Appendix), while this paper tests one unnamed speaker. The strongest overreach is Sec. 3.3.3, which calls its 83% unseen-speaker word accuracy favourable against LipNet's 95.2%, an overlapped-speaker figure; LipNet's unseen-speaker figure is 88.6% [[2]](#ref-2). The "strong generalization" of Sec. 4 rests on one speaker and does not separate the network from a training set roughly fourteen times smaller than LipNet's<!--calc-->.

## Against the field, component by component

### M06 Processing and decoding: LipNet's convolutional and recurrent stack

**Usual approach:** LipNet's 2016 template, a spatiotemporal CNN feeding a bidirectional GRU trained with CTC [[2]](#ref-2), is what later GRID decoders vary, for example with a 3D-2D-CNN and bidirectional LSTM [[6]](#ref-6). The paper keeps it: Conv3D layers of 128, 256 and 75 filters, two bidirectional LSTM layers of 256 units, a 41-unit softmax (Sec. 2.4.1). It departs only in LSTM for GRU and a loss named "categorical cross-entropy"; CTC does not appear in Sec. 2.4.1, so whether the 41 classes are trained per frame against the alignments (Sec. 2.2.1) or as a sequence is unclear.

**State of the art:** Jeon et al. (2022), with parallel CNN front-ends, reach 5.059% word error rate on LipNet's unseen-speaker split and 1.011% on overlapped speakers [[3]](#ref-3); SIFLip reports 6.23 and 0.79 in columns labelled CER ([concurrent]) [[4]](#ref-4). With another split and training set, the paper measures no gap to either.

No ablation or baseline on the same two speakers exists, so the "Architecture Validation" of Sec. 3.5.2 is unsupported. Verdict: standard; the stack is the GRID default and no gain is attributed to it.

### M12 Evaluation: one held-out speaker after two training speakers

**Usual approach:** of 33 earlier GRID text decoders, 12 test unseen speakers and all 12 hold out four or more, mostly speakers 1, 2, 20 and 22 with 3,971 test videos [[2]](#ref-2) [[6]](#ref-6) [[3]](#ref-3) [[7]](#ref-7) [[8]](#ref-8); the other 21 test seen speakers only (Appendix). The paper trains on two speakers, 1600 videos plus 400 for validation (Sec. 3.2), against LipNet's 28,775 [[2]](#ref-2), and tests 50 videos of one unnamed male speaker (Sec. 2.2.1, Sec. 3.2).

**State of the art:** 5.059% unseen-speaker word error rate on LipNet's split (2022) [[3]](#ref-3); Wu et al. reach 10.21% (2024) [[7]](#ref-7) and Luo et al. 9.59% without adaptation data [[8]](#ref-8).

The 17.06% is 25% above LipNet without a language model (13.6%) and about 3.4 times the best prior 5.059%<!--calc-->. The authors themselves attribute part of the gap to using "a condensed subset of the full GRID corpus" (Sec. 3.4.3). The closest earlier small-training study trains on few GRID speakers (four, for example) but evaluates ten held-out speakers, at word level [[9]](#ref-9). One test speaker gives no spread across speakers, so the 17.06% does not support "strong generalization capabilities on unseen data" (Sec. 4). Verdict: behind against the best comparable work; LipNet [[2]](#ref-2), Margam et al. [[6]](#ref-6), Jeon et al. [[3]](#ref-3) and Wu et al. [[7]](#ref-7) each test four held-out speakers.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read GRID sentences, two speakers | Read or broadcast sentences | – | standard |
| M02 Training-only supervision | GRID transcripts and alignments | Human transcripts | – | standard |
| M03 Training and adaptation | Two GRID speakers, about 2000 videos | The benchmark's training speakers | – | standard |
| M04 Use-time action | Voiced speech video, controlled recordings | Voiced speech video | – | standard |
| M05 Sensors | Fixed pixel crop of the mouth region | Mouth-region crop video | – | standard |
| M06 Processing and decoding | Three Conv3D, two BiLSTM layers, 41-unit softmax | LipNet template: 3D-CNN, bidirectional RNN, CTC | Unseen-speaker WER 5.059%, LipNet split (2022) [[3]](#ref-3) | standard |
| M07 Lexicon and LM | Decoding and language model not stated | Beam search, sometimes a language model | – | not reported |
| M08 Output | Characters | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | GRID transcripts as reference | Corpus transcripts | – | standard |
| M12 Evaluation | One held-out speaker, 50 videos | Four or more held-out test speakers, of 33 GRID decoders (12) | Unseen-speaker WER 5.059%, LipNet split (2022) [[3]](#ref-3) | behind |
| M13 Device and cost | Offline, pre-recorded video | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- **LipNet comparison.** Sec. 3.3.3 sets 83% unseen-speaker word accuracy beside LipNet's 95.2%, which is overlapped-speaker accuracy; on unseen speakers LipNet reports 88.6% [[2]](#ref-2).
- **Validation figures as a gain.** The roughly 2% word error rate at epoch 50 (Sec. 3.3.2), from training curves on the two training speakers, is called "a substantial improvement over existing methods"; the best earlier seen-speaker figure is 1.011% [[3]](#ref-3).
- **Loss comparison.** Sec. 3.3.1 calls its convergence "superior" to Miled et al. by final loss, a quantity not comparable across models and datasets.
- **Efficiency.** Sec. 3.3.4 claims "reasonable computational requirements"; Sec. 3.4.3 concedes no real-time processing, alongside the authors' own caveats on fixed 360x288 resolution and 25 fps.

## What the field needs next

- M12: the same network on LipNet's unseen-speaker split (speakers 1, 2, 20, 22), so that 17.06% can be placed against 11.4% and 5.059%.
- M03 with M12: a curve over training speakers (2, 4, 8, all) on fixed held-out speakers, the question a two-speaker setup could answer at sentence level.
- M06: CTC against frame-wise cross-entropy, and GRU against LSTM, on one split.

## Questions for the authors

- Which GRID speakers were used for training and testing, and how were the 50 test videos chosen from the held-out speaker's recordings?
- Is the loss CTC, or cross-entropy per frame against the alignments, and what are the 41 output classes?
- Is decoding greedy or beam search, and is any language model used?
- Was the epoch-50 model chosen on validation data, and were runs repeated?

## Appendix: literature search

- **M12 grid-sentence-lipreading-protocol.** Inclusion rule: GRID text-output lip-reading decoders taking lip or face video, first public 2016-01 to 2024-12 (prior to the target, first public 2025-07), with source text, each labelled by the passage describing its evaluation split: unseen-speaker test on four or more held-out speakers, on fewer than four, or no unseen-speaker test; synthesis, enhancement, voice-activity detection, analysis-only studies and studies that only mention GRID are excluded; versions merged; 2025-01 to 2026-01 work is [concurrent] and not counted. Keyword matches: 93 unique studies (slot-filled 6,960). Population: 33 prior decoders; unseen-speaker test on four or more held-out speakers 12; fewer than four 0; no unseen-speaker test 21. Tier: confirmed (design labels per study). Read at the evaluation passage: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9); [concurrent] [[4]](#ref-4), [[5]](#ref-5). Known-item recall: 1.0 (1 of 1 GRID decoder cited by the target).

## References

Numbered by first citation. BibTeX in the same order and keys: [lip-reading-using-convolutional-neural-networks.bib](lip-reading-using-convolutional-neural-networks.bib).

1. <a id="ref-1"></a>Khatiwada, C., Pokharel, B., Rawal, M., Maharjan, R. “Lip Reading Using Convolutional Neural Networks.” *Journal of Engineering Issues and Solutions*, 2025, 4(1), 187-198. doi:[10.3126/joeis.v4i1.81574](https://doi.org/10.3126/joeis.v4i1.81574). Target. Published online 21 July 2025. [wiki: doi-10.3126-joeis.v4i1.81574](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3126-joeis.v4i1.81574/article.md) [wiki: nepjol-81574-cnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/nepjol-81574-cnnlip/article.md)
2. <a id="ref-2"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; spatiotemporal CNN, bidirectional GRU and CTC on GRID; unseen-speaker split of speakers 1, 2, 20 and 22. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
3. <a id="ref-3"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Prior. GRID WER 5.059% unseen and 1.011% overlapped on LipNet's splits. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)
4. <a id="ref-4"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). GRID seen 0.79, unseen 6.23 on LipNet's division (columns labelled CER, text names WER). [concurrent] [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
5. <a id="ref-5"></a>Metipatil, P., SK, P. “Hybrid Attention Mechanisms in 3D CNN for Noise-Resilient Lip Reading in Complex Environments.” *Computer Science & Engineering: An International Journal (CSEIJ)*, 2025, 15(1), 83-93. doi:[10.5121/cseij.2025.15110](https://doi.org/10.5121/cseij.2025.15110). Three Conv3D layers, two BiLSTM layers and CTC on GRID. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hybrid-attention-mechanisms-in-3d-cnn-for-noise-resilient-lip-reading-in-complex-environments) [wiki: cseij-15110-hybatten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cseij-15110-hybatten/article.md)
6. <a id="ref-6"></a>Margam, D. K., Aralikatti, R., Sharma, T., Thanda, A., A K, P., Roy, S., et al. “LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models.” *arXiv preprint*, 2019. arXiv:[1906.12170](https://arxiv.org/abs/1906.12170). Prior; GRID 1.3% seen and 8.6% unseen WER on LipNet's splits. [wiki: arxiv-1906.12170](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.12170/article.md)
7. <a id="ref-7"></a>Wu, L., Zhang, X., Zhang, Y., Zheng, C., Liu, T., Xie, L., et al. “Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization.” *arXiv preprint*, 2024. arXiv:[2403.16071](https://arxiv.org/abs/2403.16071). Prior; GRID LipNet unseen split 10.21% WER. [wiki: arxiv-2403.16071](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.16071/article.md)
8. <a id="ref-8"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). Prior; GRID unseen speakers 9.59% WER without adaptation data, four held-out test speakers. [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
9. <a id="ref-9"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Proc. Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). Prior; cross-speaker GRID word lipreading with few training speakers and ten held-out evaluation speakers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training) [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md) [wiki: isca-wand17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_interspeech/article.md) [wiki: isca-wand17-domainadv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17-domainadv/article.md) [wiki: isca-wand17_dalip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_dalip/article.md) [wiki: isca-wand17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_lipread/article.md)

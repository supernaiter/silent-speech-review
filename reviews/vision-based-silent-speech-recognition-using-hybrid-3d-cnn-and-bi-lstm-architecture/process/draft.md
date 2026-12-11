# Vision-Based Silent Speech Recognition Using Hybrid 3D-CNN and Bi-LSTM Architecture

Kaushal Kumar, C P Gokul, Nakul Bharadwaj, Ujjval Sharma, Nazia Tabassum. IRE Journals 9(6), 2295-2303, 2025. [doi:10.64388/IREV9I6-1713196](https://doi.org/10.64388/IREV9I6-1713196)

## Verdict

At publication the paper's 17.06% word error rate on held-out GRID speakers [[1]](#ref-1) was below the best earlier visual-only unseen-speaker result, 5.059% [[2]](#ref-2), and below LipNet's 2016 figures of 11.4% with and 13.6% without a language model [[3]](#ref-3); 5.059% is still the lowest unseen-speaker figure today (Appendix). The one changed component, the recognition network (M06), is standard: 3D convolution, a bidirectional LSTM and character CTC is LipNet's design with LSTM for GRU, shared by 14 of 34 earlier GRID decoders with a stated network (Appendix), and its 2D-versus-3D ablation repeats LipNet's Baseline-2D comparison [[3]](#ref-3). Evaluation (M12) is behind: Table I holds only models the authors trained, the test speakers are not named, and no published GRID figure is set beside 17.06%, although LipNet is the paper's reference 2. Its claimed 10-12% "intrinsic visual ambiguity limit" (Sec. IV.F) sits above unseen-speaker results of 11.4%, 8.6% and 5.059% published before it [[3]](#ref-3) [[4]](#ref-4) [[2]](#ref-2).

## Against the field, component by component

### M06 Recognition network: 3D-CNN, BiLSTM and CTC

**Usual approach:** 14 of 34 earlier GRID text decoders with a stated network pass 3D-convolution features to a bidirectional recurrent layer trained with CTC (Appendix), the design LipNet introduced in 2016 [[3]](#ref-3) and that the paper itself credits to LipNet as "3D-CNNs followed by Bi-GRUs and CTC loss" (Sec. II.E). Five of the 14 use a BiLSTM, as here, among them Margam et al. [[4]](#ref-4), Cherif [[5]](#ref-5) and Metipatil and SK [[6]](#ref-6). The paper's three 3D convolutional blocks, one Bi-LSTM layer and character CTC differ from LipNet in the recurrent cell and the crop pipeline [[1]](#ref-1).

**State of the art:** within this family, Jeon et al. (2022) reach 5.059% WER on unseen and 1.011% on overlapped speakers on LipNet's split with CTC beam search [[2]](#ref-2); with a BiLSTM, Margam et al. (2019) report 8.6% and 1.3% [[4]](#ref-4). The paper's 17.06% is about 3.4 times the best unseen-speaker figure, on a different set of held-out speakers<!--calc-->.

Its ablation (Table II) gives 21.40% WER with 2D convolution and 17.06% with 3D [[1]](#ref-1); LipNet's Baseline-2D answered the same question in 2016, 26.7% against 11.4% on unseen speakers [[3]](#ref-3). The unidirectional-LSTM row at 19.2%, which LipNet lacks, rests on one run each with no spread stated [[1]](#ref-1). Verdict: standard; the network is the most common GRID design before it (Appendix).

### M12 Evaluation: self-trained baselines and unnamed test speakers

**Usual approach:** earlier decoders of this family test on LipNet's held-out speakers 1, 2, 20 and 22 and list published GRID results beside their own: LipNet against earlier systems [[3]](#ref-3), Margam et al. and Jeon et al. against LipNet's 11.4% [[4]](#ref-4) [[2]](#ref-2). The paper uses an 80/10/10 "speaker-independent partitioning" with unnamed speakers and compares only with models it trained itself [[1]](#ref-1).

**State of the art:** 5.059% unseen-speaker WER on LipNet's held-out speakers (2022) [[2]](#ref-2), still the lowest unseen-speaker figure (Appendix).

This undoes the "superior performance" of the Abstract [[1]](#ref-1). The nearest published condition is LipNet's Baseline-NoLM, the same design without a language model: 13.6% WER and 6.7% CER on unseen speakers [[3]](#ref-3). The paper names no language model and lists one as future work, and its 17.06% and 7.12% are 3.46 and 0.42 points higher<!--calc-->. The speaker sets differ, so this is not a matched comparison, yet Table I gives no published figure at all [[1]](#ref-1). Verdict: behind against the best comparable work; LipNet, Margam et al. and Jeon et al., all read, meet the condition the paper does not.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read GRID command sentences (34 speakers) | Read or broadcast sentences | – | standard |
| M02 Training-only supervision | GRID transcripts as character targets | Human transcripts | – | standard |
| M03 Training and adaptation | Supervised training on GRID, 70 epochs, no pre-training | Supervised training on the benchmark's training set | – | standard |
| M04 Use-time action | Voiced speech video, frontal and clean | Voiced speech video | – | standard |
| M05 Sensors | Mouth crop from face-mesh landmarks, 96 x 96 grayscale | Mouth-region crop video | – | standard |
| M06 Processing and decoding | Three 3D convolutional blocks, one BiLSTM layer, character CTC | 3D-convolution front-end, bidirectional recurrent back-end, CTC (14) | GRID 5.059% WER on unseen and 1.011% on overlapped speakers, LipNet's held-out speakers (2022) [[2]](#ref-2) | standard |
| M07 Lexicon and LM | Decoding not stated; language model listed as future work | Beam search, often with a language model | – | not reported |
| M08 Output | Characters | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | GRID transcripts as reference | Corpus transcripts | – | standard |
| M12 Evaluation | WER and CER on a speaker-independent split with unnamed test speakers; self-trained baselines only | Held-out speakers 1, 2, 20, 22 with published GRID results tabulated | GRID 5.059% WER on unseen speakers (2022) [[2]](#ref-2) | behind |
| M13 Device and cost | 8.2 M parameters; 12 frames per second on CPU, 40 on GPU | Offline evaluation; parameter count sometimes reported | – | standard |

## Where the claims outrun the evidence

- **Ambiguity limit.** The 10-12% limit [[1]](#ref-1) is uncited and lies above published unseen-speaker results: 11.4% [[3]](#ref-3), 8.6% [[4]](#ref-4) and 5.059% [[2]](#ref-2).
- **Arithmetic.** Against the HMM row of Table I (38.5% WER), 17.06% is a 55.7% relative reduction, not the stated 44.3%, while the 20.3%, 11.1% and 28.3% figures match the table [[1]](#ref-1)<!--calc-->.
- **Scope.** The authors themselves state that GRID's 51-word vocabulary and controlled recording "significantly simplify the recognition task" and expect 30-40% WER on larger datasets [[1]](#ref-1).

## What the field needs next

- M12: results on LipNet's held-out speakers and the overlapped split, with LipNet, Margam et al. and Jeon et al. in the same table.
- M06: a BiLSTM-versus-BiGRU comparison on one split with repeated runs, since the cell is what separates the network from LipNet.
- M07: decoding with and without a language model; LipNet's language model was worth 2.2 points on unseen speakers<!--calc-->.

## Questions for the authors

- Which speakers form the test set, and how many utterances does it hold?
- Is decoding greedy or beam search?
- How was the HMM baseline built, and which value yields the 44.3% reduction?
- How many training runs stand behind 17.06%, and what is their spread?
- Why is LipNet's published result, your reference 2, absent from Table I?

## Appendix: literature search

- **M06 grid-sentence-lipreading-network-family.** Inclusion rule: GRID text-output lip-reading decoders first public 2016-01 to 2025-05 (prior to the target's 2025-12; [concurrent] 2025-06 to 2026-06), labelled by the method passage that defines the network: 3D-convolution front-end, bidirectional recurrent back-end (BiLSTM or BiGRU) and CTC, or another design; synthesis, enhancement, Lombard GRID, studies that only mention GRID and pre-2016 HMM systems excluded; versions merged. Keyword matches: 93 unique studies (slot-filled 7,345). Population: 35 prior decoders; 3D convolution, bidirectional recurrence and CTC 14 of 34 with a stated network (BiLSTM 5: Kandala et al. 2019, Margam et al. 2019, Lip2Text 2024, Cherif 2024, Metipatil and SK 2025; BiGRU 9); other designs 20; network not stated 1. Tier: confirmed (design labels per study). Read in full: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2), [[6]](#ref-6), [[5]](#ref-5). Known-item recall: 1 of 1 (LipNet, the GRID decoder in the target's references).
- **M12 grid-sentence-lipreading-protocol.** Inclusion rule: the M06 population; deciding priors are the earlier decoders of the same family that test on speakers 1, 2, 20 and 22 and tabulate published GRID results, read at the split and comparison-table passages. Keyword matches: 93 unique studies (slot-filled 6,960). No design count for this slot. Read in full: [[3]](#ref-3), [[4]](#ref-4), [[2]](#ref-2). State of the art: 5.059% unseen-speaker WER [[2]](#ref-2). Known-item recall: 1 of 1.

## References

Numbered by first citation. BibTeX in the same order and keys: [vision-based-silent-speech-recognition-using-hybrid-3d-cnn-and-bi-lstm-architecture.bib](vision-based-silent-speech-recognition-using-hybrid-3d-cnn-and-bi-lstm-architecture.bib).

1. <a id="ref-1"></a>Kumar, K., Gokul, C. P., Bharadwaj, N., Sharma, U., Tabassum, N. “Vision-Based Silent Speech Recognition Using Hybrid 3D-CNN and Bi-LSTM Architecture.” *Iconic Research and Engineering Journals (IRE Journals)*, 2025, 9(6), 2295-2303. doi:[10.64388/IREV9I6-1713196](https://doi.org/10.64388/IREV9I6-1713196). Target. Volume 9 Issue 6, December 2025. [wiki: doi-10.64388-irev9i6-1713196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64388-irev9i6-1713196/article.md) [wiki: irej-1713196-hybrid](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/irej-1713196-hybrid/article.md)
2. <a id="ref-2"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Prior. GRID WER 5.059% unseen and 1.011% overlapped on LipNet's held-out speakers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)
3. <a id="ref-3"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; the target's reference [2]. 3D convolution, BiGRU and CTC on GRID; unseen-speaker WER 11.4% (13.6% without language model), 2D-convolution ablation 26.7%. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
4. <a id="ref-4"></a>Margam, D. K., Aralikatti, R., Sharma, T., Thanda, A., A K, P., Roy, S., et al. “LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models.” *arXiv preprint*, 2019. arXiv:[1906.12170](https://arxiv.org/abs/1906.12170). Prior; 3D-2D CNN, BLSTM and word CTC. GRID 1.3% seen and 8.6% unseen WER on LipNet's held-out speakers. [wiki: arxiv-1906.12170](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.12170/article.md)
5. <a id="ref-5"></a>Cherif, A. “Real-Time Lip Reading and Speech Synthesis Using CTC-CNN-BiLSTM Networks with Flask Deployment.” *OSF Preprints*, 2024. <https://osf.io/ncdtp_v1/> Prior. Cover page dated November 2024. 3D-CNN, BiLSTM and CTC on GRID. [wiki: osf-ncdtp_v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/osf-ncdtp_v1/article.md)
6. <a id="ref-6"></a>Metipatil, P., SK, P. “Hybrid Attention Mechanisms in 3D CNN for Noise-Resilient Lip Reading in Complex Environments.” *Computer Science & Engineering: An International Journal (CSEIJ)*, 2025, 15(1), 83-93. doi:[10.5121/cseij.2025.15110](https://doi.org/10.5121/cseij.2025.15110). Prior (February 2025). Three Conv3D layers, two BiLSTM layers and CTC on GRID. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hybrid-attention-mechanisms-in-3d-cnn-for-noise-resilient-lip-reading-in-complex-environments) [wiki: cseij-15110-hybatten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cseij-15110-hybatten/article.md)

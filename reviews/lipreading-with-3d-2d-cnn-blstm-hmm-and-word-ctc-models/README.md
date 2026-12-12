# LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models

Dilip Kumar Margam, Rohith Aralikatti, Tanay Sharma, Abhinav Thanda, Pujitha A K, Sharad Roy, Shankar M Venkatesan. arXiv preprint, 2019. [arXiv:1906.12170](https://arxiv.org/abs/1906.12170)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read GRID sentences; own Indian English corpus (81 speakers) | Read benchmark sentences |  | ● Standard |
| M02 Teacher signal | Transcripts as character or word targets; HMM state alignments for the hybrid | Corpus transcripts |  | ● Standard |
| M03 Train / calibrate | Supervised, word-to-sentence curriculum | Supervised training on the benchmark |  | ● Standard (Curriculum taken from Chung et al.) |
| M04 Use-time act | Voiced speech video | Voiced speech video |  | ● Standard |
| M05 Sensing | Lip crop, 100 x 50 RGB | Mouth-region crop video |  | ● Standard |
| M06 Decoding | 3D-2D-CNN, 48-d bottleneck, two BLSTMs; bottleneck BLSTM-HMM with frame duplication | 3D-convolution front-end, bidirectional recurrent back-end, CTC (LipNet family) | 3 of 11 | ● Standard (Bottleneck features into a BLSTM were the same group's 2016 design; with characters the network trails LipNet on unseen speakers.) |
| M07 Runtime aids | CTC beam search, no language model; hybrid grammar not described | Beam search, often with a language model |  | ✕ Not reported (The grammar in the hybrid's decoding graph is not described.) |
| M08 Output | Word labels (51 GRID words) in the CTC loss | Characters | 5 of 11 | ▲ Ahead (Same network: 3.2% to 1.3% (seen) and 15.2% to 8.6% (unseen) when characters are replaced by words.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Corpus transcripts as reference | Corpus transcripts |  | ● Standard |
| M12 Evaluation | LipNet's GRID splits; no repeated runs | LipNet's GRID splits |  | ● Standard (Table 4 does not name its split.) |
| M13 Hardware & limits | Fewer parameters than LipNet claimed, no count | Parameter count sometimes reported |  | ✕ Not reported (No parameter count is given for the 'fewer parameters' claim.) |

</details>

## Verdict

At publication the word-label model's 1.3% WER on GRID's overlapped speakers and 8.6% on LipNet's held-out speakers [[1]](#ref-1) were the best on both splits, ahead of LCANet's 2.9% [[2]](#ref-2) and LipNet's 11.4% [[3]](#ref-3), with a [concurrent] convolutional sequence model at the same 1.3% on an unstated split [[4]](#ref-4); today a character-CTC system holds LipNet's exact splits at 1.011% and 5.059% [[5]](#ref-5) ([later]), and 0.99% is reported on a 250-per-speaker overlapped split [[6]](#ref-6) ([later]). The gain comes from one change, the output unit (M08), which is ahead: the same network trained on characters scores 3.2% and 15.2% (Table 3), and none of the 11 earlier GRID text decoders trains a sequence loss on word labels (Appendix). The network and the bottleneck-feature BLSTM-HMM hybrid (M06) are standard: the group's own 2016 recogniser already fed deep bottleneck features to a BLSTM on GRID [[7]](#ref-7). The word labels are GRID's fixed 51-word lexicon, a limit the authors state themselves (Sec. 5). The feature-duplication gain is real in Table 4, but the 53% GRID figure matches neither of its rows.

## Against the field, component by component

### M08 Output unit: word labels in the CTC loss

**Usual approach:** of the 11 GRID text decoders first public before December 2018, 5 output characters, among them LipNet [[3]](#ref-3), WAS [[8]](#ref-8), LCANet [[2]](#ref-2) and the group's 2016 recogniser [[7]](#ref-7); 3 classify words cut out of the sentence beforehand, as Wand et al. do for 51 words [[9]](#ref-9); 3 use phoneme-state HMMs, one the group's 2017 DNN-HMM [[10]](#ref-10) (Appendix). The paper keeps CTC but makes each GRID word a label (Sec. 3.3).

**State of the art:** on LipNet's split, 1.011% overlapped and 5.059% unseen-speaker WER with character CTC (2022) [[5]](#ref-5) ([later]); 3.59% unseen with five minutes of labelled video per test speaker [[11]](#ref-11) ([later]).

In the paper's label-matched ablation (same network, data and training) WER falls from 3.2% to 1.3% on seen, 15.2% to 8.6% on unseen and 19.6% to 12.3% on Indian English speakers (Table 3), a 59% and 43% relative reduction on GRID<!--calc-->. Against LCANet's 2.9% under the same 255-utterances-per-speaker protocol [[2]](#ref-2) the lead is 1.6 points<!--calc-->. On unseen speakers 8.6% is below LipNet's 11.4% with a language model and 13.6% without one [[3]](#ref-3). No lip-reading study in the collection trained CTC on word labels before this paper (Appendix), as the authors themselves say (Sec. 2); the same group adopted it three months later, 8.6% to 7.3% with visual i-vector adaptation [[12]](#ref-12) ([concurrent]). Verdict: ahead, by result on a matched split with the gain isolated by the ablation, repeated on both GRID splits and a second 81-speaker corpus (one run each), and by design. The authors concede the unit "is not scalable with vocabulary size" (Sec. 5); on GRID the 51 labels are the whole lexicon. Characters later went lower [[5]](#ref-5) ([later]), so the word unit was a route to the 2019 result, not a requirement.

### M06 Recognition network and bottleneck-feature hybrid

**Usual approach:** 3 of the 11 earlier GRID text decoders use LipNet's 3D convolution, bidirectional recurrent layer and CTC [[3]](#ref-3) [[2]](#ref-2); 1, the group's 2016 system, feeds bottleneck features computed from DCT to a BLSTM with CTC [[7]](#ref-7) (Appendix). The paper adds 2D convolutions with a 48-dimensional bottleneck and reuses it in a BLSTM-HMM (Sec. 3.1-3.2).

**State of the art:** the LipNet family still holds the best matched result, 5.059% unseen-speaker WER (2022) [[5]](#ref-5) ([later]).

With characters the network scores 3.2% seen and 15.2% unseen (Table 3), 0.3 points behind LCANet and 3.8 behind LipNet<!--calc-->, and "fewer parameters compared to lipnet" (Sec. 2) has no count. The hybrid beats the DCT hybrid on all three test sets (Table 3), extending the group's 2016 use of bottleneck features, which there aided RNN convergence [[7]](#ref-7). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read GRID sentences; own Indian English corpus (81 speakers) | Read benchmark sentences | – | standard |
| M02 Training-only supervision | Transcripts as character or word targets; HMM state alignments for the hybrid | Corpus transcripts | – | standard |
| M03 Training and adaptation | Supervised, word-to-sentence curriculum | Supervised training on the benchmark | – | standard |
| M04 Use-time action | Voiced speech video | Voiced speech video | – | standard |
| M05 Sensors | Lip crop, 100 x 50 RGB | Mouth-region crop video | – | standard |
| M06 Processing and decoding | 3D-2D-CNN, 48-d bottleneck, two BLSTMs; bottleneck BLSTM-HMM with frame duplication | 3D-convolution front-end, bidirectional recurrent back-end, CTC (LipNet family) (3) | GRID 5.059% WER, unseen speakers (2022) [[5]](#ref-5) | standard |
| M07 Lexicon and LM | CTC beam search, no language model; hybrid grammar not described | Beam search, often with a language model | – | not reported |
| M08 Output | Word labels (51 GRID words) in the CTC loss | Characters (5) | GRID 1.011% WER, overlapped speakers, LipNet's split (2022) [[5]](#ref-5); 0.99% on a 250-per-speaker split (2026) [[6]](#ref-6) | ahead |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Corpus transcripts as reference | Corpus transcripts | – | standard |
| M12 Evaluation | LipNet's GRID splits; no repeated runs | LipNet's GRID splits | GRID 5.059% unseen, 1.011% overlapped (2022) [[5]](#ref-5) | standard |
| M13 Device and cost | Fewer parameters than LipNet claimed, no count | Parameter count sometimes reported | – | not reported |

## Where the claims outrun the evidence

- **Hybrid against end-to-end.** "BLSTM-HMM models performs better than 3D-2D-CNN-BLSTM ch-CTC" (Sec. 6) is false on seen speakers, 5.2% against 3.2% (Table 3), and the two decode differently: an HCLG graph with an undescribed grammar (Sec. 3.2) against beam search with nearest-word correction (Sec. 4.2).
- **Duplication arithmetic.** Table 4 gives 25.5% to 8.9% and 8.6% to 5.3% on GRID; these are reductions of 65% and 38%<!--calc-->, not the 53% of Sec. 5. The duplicated hybrid reads 5.3% there and 5.2% in Table 3, and Table 4 names no split.
- **Why duplication helps.** Identical copies add no visual information (Sec. 3.2.1); an untested reading is that they let a three-state phone model fit phones shorter than three frames<!--calc-->.

## What the field needs next

- M08: word, character and sub-word labels compared on a benchmark with out-of-vocabulary test words.
- M06: hybrid and end-to-end models decoded with the same lexicon and grammar.
- M06: duplication factors crossed with HMM topologies that allow one-frame phones.

## Questions for the authors

- What grammar is inside the HCLG graph, and does it encode GRID's six-slot structure?
- Which split do the Table 4 rows use, and how was the 53% figure computed?
- How many training runs stand behind each Table 3 row?

## Appendix: literature search

- **M08 / vsr-output-token-unit.** Inclusion rule (this review): the prior GRID text decoders of the M06 topic below (first public before 2018-12; [concurrent] 2018-12 to 2019-12), labelled by the output unit their method passage names; audio-only GRID work, synthesis and studies that only mention GRID excluded; versions merged. Design counts (confirmed labels, 10 unique studies in the collection plus the group's 2017 DCT DNN-HMM from the target's reference list [[10]](#ref-10), 11 in all): characters 5, word classes on segmented words 3, phoneme-state HMMs 3, word labels in a sentence-level sequence loss 0. The topic table covers 633 sentence-level lip-reading studies (pattern match; 3,268 slot-filled), usual design phonemes or visemes in 120 (pattern match). Keyword search for word-label CTC (word-level CTC, word-CTC, CTC with word labels, acoustic-to-word) over all 8,995 source texts, reference lists included: 20 unique studies; before 2019-06 every match is a citation of acoustic-to-word speech recognition; known-item recall 1.0 (this paper and [[12]](#ref-12), [concurrent]); [[4]](#ref-4) ([concurrent]) excluded as concurrent. Read: [[2]](#ref-2), [[3]](#ref-3), [[8]](#ref-8), [[7]](#ref-7), [[9]](#ref-9) (prior); [[5]](#ref-5) ([later], state of the art); also in the topic table [[13]](#ref-13) ([later]), [[14]](#ref-14) ([later]), [[15]](#ref-15) ([concurrent]).
- **M06 / grid-sentence-lipreading-network-family.** Inclusion rule (this review): the same GRID text-decoder population dated against 2019-06, labelled by the recognition network their method passage defines. The topic table holds 93 GRID studies (pattern match; 7,345 slot-filled) and 34 labelled decoders, 14 of them LipNet family across all years. Dated against this paper: LipNet family 3 of 11 prior (10 in the collection plus [[10]](#ref-10)), isolated-word classifiers 3, HMM-based 3, attention decoder 1, bottleneck-feature BLSTM with CTC 1. Known-item recall 1.0. Read: [[7]](#ref-7), [[3]](#ref-3) (prior); [[5]](#ref-5) ([later], state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Margam, D. K., Aralikatti, R., Sharma, T., Thanda, A., K, P. A., Roy, S., et al. “LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models.” *arXiv preprint*, 2019. arXiv:[1906.12170](https://arxiv.org/abs/1906.12170). Target. arXiv v1, 25 June 2019. [wiki: arxiv-1906.12170](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.12170/article.md)
2. <a id="ref-2"></a>Xu, K., Li, D., Cassimatis, N., Wang, X. “LCANet: End-to-End Lipreading with Cascaded Attention-CTC.” *2018 13th IEEE International Conference on Automatic Face & Gesture Recognition (FG 2018)*, 2018, 548-555. doi:[10.1109/FG.2018.00088](https://doi.org/10.1109/FG.2018.00088). arXiv:[1803.04988](https://arxiv.org/abs/1803.04988). Prior; the target's reference [8]. 2.9% WER on GRID overlapped speakers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lcanet-end-to-end-lipreading-with-cascaded-attention-ctc) [wiki: arxiv-1803.04988](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1803.04988/article.md)
3. <a id="ref-3"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; the target's reference [7]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
4. <a id="ref-4"></a>Zhang, X., Cheng, F., Wang, S. “Spatio-Temporal Fusion Based Convolutional Sequence Learning for Lip Reading.” *Proc. IEEE/CVF International Conference on Computer Vision (ICCV)*, 2019, 713-722. doi:[10.1109/ICCV.2019.00080](https://doi.org/10.1109/ICCV.2019.00080). Concurrent. 1.3% WER on GRID. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/spatio-temporal-fusion-based-convolutional-sequence-learning-for-lip-reading) [wiki: cvf-zhang19-stfcsl](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-zhang19-stfcsl/article.md)
5. <a id="ref-5"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Later. 1.011% overlapped and 5.059% unseen-speaker WER on GRID. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)
6. <a id="ref-6"></a>Xue, F., Zhu, B., Jia, W., Li, S., Li, Y., Zhang, J., et al. “LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2026, 40(14), 11505-11513. doi:[10.1609/aaai.v40i14.38133](https://doi.org/10.1609/aaai.v40i14.38133). Later. 0.99% GRID WER. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/linprovsr-linguistics-knowledge-guided-progressive-disambiguation-network-for-visual-speech-recognition) [wiki: aaai-38133-linprovsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/aaai-38133-linprovsr/article.md)
7. <a id="ref-7"></a>Thanda, A., Venkatesan, S. M. “Audio Visual Speech Recognition Using Deep Recurrent Neural Networks.” *Multimodal Pattern Recognition of Social Signals in Human-Computer-Interaction (MPRSS 2016), LNCS 10183*, 2017, 98-109. doi:[10.1007/978-3-319-59259-6_9](https://doi.org/10.1007/978-3-319-59259-6_9). arXiv:[1611.02879](https://arxiv.org/abs/1611.02879). Prior, same group; the target's reference [10]. [wiki: arxiv-1611.02879](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.02879/article.md)
8. <a id="ref-8"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior; the target's reference [6]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
9. <a id="ref-9"></a>Wand, M., Koutník, J., Schmidhuber, J. “Lipreading with Long Short-Term Memory.” *2016 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016. doi:[10.1109/ICASSP.2016.7472852](https://doi.org/10.1109/ICASSP.2016.7472852). arXiv:[1601.08188](https://arxiv.org/abs/1601.08188). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-with-long-short-term-memory) [wiki: arxiv-1601.08188](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.08188/article.md) [wiki: doi-10.1109-icassp.2016.7472852](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472852/article.md)
10. <a id="ref-10"></a>Thanda, A., Venkatesan, S. M. “Multi-task learning of deep neural networks for audio visual automatic speech recognition.” *arXiv preprint*, 2017. arXiv:[1701.02477](https://arxiv.org/abs/1701.02477). Prior, same group; the target's reference [1]; not in the collection.
11. <a id="ref-11"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). Later. [later] [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
12. <a id="ref-12"></a>Kandala, P. A., Thanda, A., Margam, D. K., Aralikatti, R. C., Sharma, T., Roy, S., et al. “Speaker Adaptation for Lip-reading Using Visual Identity Vectors.” *Proc. Interspeech 2019*, 2019, 2758-2762. doi:[10.21437/Interspeech.2019-3237](https://doi.org/10.21437/Interspeech.2019-3237). Concurrent, same group. [concurrent] [wiki: isca-kandala19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19_interspeech/article.md) [wiki: isca-kandala19-vivectors](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kandala19-vivectors/article.md)
13. <a id="ref-13"></a>Liu, J., Ren, Y., Zhao, Z., Zhang, C., Huai, B., Yuan, N. J. “FastLR: Non-Autoregressive Lipreading Model with Integrate-and-Fire.” *Proceedings of the 28th ACM International Conference on Multimedia*, 2020, 4328-4336. doi:[10.1145/3394171.3413740](https://doi.org/10.1145/3394171.3413740). arXiv:[2008.02516](https://arxiv.org/abs/2008.02516). Later. [later] [wiki: arxiv-2008.02516](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.02516/article.md)
14. <a id="ref-14"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
15. <a id="ref-15"></a>Makino, T., Liao, H., Assael, Y., Shillingford, B., Garcia, B., Braga, O., et al. “Recurrent Neural Network Transducer for Audio-Visual Speech Recognition.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2019. doi:[10.1109/ASRU46091.2019.9004036](https://doi.org/10.1109/ASRU46091.2019.9004036). arXiv:[1911.04890](https://arxiv.org/abs/1911.04890). Concurrent. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/recurrent-neural-network-transducer-for-audio-visual-speech-recognition) [wiki: arxiv-1911.04890](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.04890/article.md) [wiki: doi-10.1109-asru46091.2019.9004036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru46091.2019.9004036/article.md)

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
- [`components/M06/grid-sentence-lipreading-network-family.csv`](../../components/M06/grid-sentence-lipreading-network-family.csv): M06 topic "grid-sentence-lipreading-network-family", every candidate paper with its decision (7345 slot-filled, 93 pattern match, usual design in 14, 7 read in full)
- [`components/M08/vsr-output-token-unit.csv`](../../components/M08/vsr-output-token-unit.csv): M08 topic "vsr-output-token-unit", every candidate paper with its decision (3268 slot-filled, 633 pattern match, usual design in 120, 5 read in full)


## More reviews in Lip & face video

- [A Cascade Sequence-to-Sequence Model for Chinese Mandarin Lip Reading](../a-cascade-sequence-to-sequence-model-for-chinese-mandarin-lip-reading/) (2019). Explicit tone stage is new in Mandarin lip reading but standard: no repeated runs, and its 1.59-point CER margin bundles tone with video attention; tone without video is worse (42.23%).
- [Automatic Detection of the Temporal Segmentation of Hand Movements in British English Cued Speech](../automatic-detection-of-the-temporal-segmentation-of-hand-movements-in-british-english-cued-speech/) (2019). First British English cued speech hand-position result (65.38%, four positions, one cuer); the diphthong timing adds about 2 points, with constants apparently fitted on the full dataset.
- [Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory](../automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho/) (2019). No shared measure: 88.2% on a private six-speaker digit set split at random by clip. Attention over frames had a 2016 precedent, and its 3.3-point lead rests on one run.
- [Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition](../investigating-the-lombard-effect-influence-on-end-to-end-audio-visual-speech-recognition/) (2019). First speaker-independent lip-reading results on Lombard speech (25.0% vs 27.8% word error with Lombard training); it misstates the sign of the plain-trained Lombard result.
- [Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading](../learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading/) (2019). Deep 3D and flow each had priors, only their pairing was new; Kinetics pre-training is new and carries the gain, unrepeated; the margin over the published 83.0% is 1.07.
- [Lip Reading Using Convolutional Neural Networks with and without Pre-Trained Models](../lip-reading-using-convolutional-neural-networks-with-and-without-data-augmentation/) (2019). 54.62% on AVLetters letters, about ten points below the best earlier same-split result without audio (65.13%); its model ranking is a test-set pick, its augmentation gain unsized.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

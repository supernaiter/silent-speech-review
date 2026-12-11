# A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms

Pamidi Eswar, A. C. Priya Ranjani, Tummapudi Sunil, Patchala Srinivas, Cherukuri Usha. International Journal of Computer Information Systems and Industrial Management Applications 18(6s), 2026. [DOI 10.70917/ijcisim-2026-2986](https://doi.org/10.70917/ijcisim-2026-2986)

## Verdict

The headline 3.0% word error rate (WER) on unseen GRID speakers, 1.8% with a trigram language model [[1]](#ref-1), is lower than the best earlier unseen-speaker figure, 5.059% on LipNet's held-out speakers 1, 2, 20 and 22 [[2]](#ref-2), which still stands today, but it comes from three unnamed test speakers of the paper's own split, so it has no matched counterpart at publication or now. The one changed component, soft attention between a 3D ResNet-18 and a Bi-GRU with CTC (M06), is standard: 14 of 45 earlier GRID decoders already learn attention over video time steps, LCANet with the same 3D-CNN, Bi-GRU and attention-CTC stack [[3]](#ref-3) (Appendix). As written (Sec. 3.3, 3.4), it appends one clip-level vector to every frame and leaves silent frames unweighted, and its credited gain also swaps the recurrent unit. Evaluation (M12) is behind: the paper ranks itself against two uncited rows while two works it cites report error on the shared split [[2]](#ref-2), [[4]](#ref-4).

## Against the field, component by component

### M06 Processing: attention between the 3D front end and the Bi-GRU

**Usual approach:** 31 of 45 earlier GRID decoders pass 3D-CNN or ResNet features to a recurrent or convolutional back end with no learned weighting over time steps, as LipNet's spatiotemporal convolutions, Bi-GRU and CTC do [[5]](#ref-5); the 3D-convolution-plus-ResNet front end comes from word-level work [[6]](#ref-6) (Appendix).

**State of the art:** The lowest unseen-speaker GRID WER, then and now, is 5.059% (2021) [[2]](#ref-2), from a multi-CNN front end without attention; the closest attention design, LCANet (2018), reports 3.0% WER on overlapped speakers with 255 test sentences per speaker [[3]](#ref-3).

WLAS's decoder uses attention "to select the appropriate period of the input visual" sequence [[7]](#ref-7), LCANet cascades attention with CTC over Bi-GRU states [[3]](#ref-3), and attention on the inputs of a recurrent back end was used on word-level data to "select important frames" [[8]](#ref-8). The paper's module is weaker: its score depends only on each encoder state, one softmax runs over the clip, and the pooled vector is concatenated with every frame (Sec. 3.3, 3.4), so frames enter the Bi-GRU unweighted and the "temporal filter" of Sec. 3.3 is not what the equations compute. Verdict: standard.

### M12 Evaluation: GRID split and the comparison table

**Usual approach:** Earlier GRID decoders compare WER within a shared split: LipNet's held-out speakers 1, 2, 20 and 22 [[5]](#ref-5), also used by Jeon et al. [[2]](#ref-2) and by speaker-adaptive padding [[4]](#ref-4), both cited by the paper. The paper calls its 28/2/3-speaker split "standard" (Sec. 5) without naming the test speakers.

**State of the art:** On LipNet's unseen split, 5.059% WER (2021) [[2]](#ref-2), against LipNet's 11.4% with a character language model [[5]](#ref-5) and 11.12% for the unadapted baseline of [[4]](#ref-4); no [concurrent] or [later] GRID decoder in the Appendix population reports lower on that split.

Three read earlier works meet the shared-split condition, Jeon et al. lowest, so the verdict is behind against the best comparable work. It undoes the conclusion that 3.0% is "better than 2D and 3D baselines" (Sec. 7): Table 2 holds only an unattributed "Baseline Model" at 7.3% and an "Existing 3D Model" at 4.1% with no source, split or decoding, while the cited works with shared-split numbers are left out. Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID read sentences | Public read-speech video corpora | – | standard |
| M02 Training-only supervision | Character transcripts, CTC | Character or subword transcripts | – | standard |
| M03 Training and adaptation | GRID only, from scratch; flips and frame dropping | Training on the target corpus | – | standard |
| M04 Use-time action | Voiced speech, video only | Voiced speech video | – | standard |
| M05 Sensors | Grayscale 96x96 mouth crops | Mouth crops from face video | – | standard |
| M06 Processing and decoding | 3D ResNet-18, pooled attention vector, Bi-GRU, CTC | No attention over time steps; of 45 prior GRID decoders (31) | [[2]](#ref-2) 5.059% WER, GRID unseen speakers (2021) | standard |
| M07 Lexicon and LM | Beam width 5, GRID trigram language model | Beam search with an n-gram language model, as in LipNet | – | standard |
| M08 Output | Sentence text | Text | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | GRID transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Own 28/2/3 speaker split, test speakers unnamed; five runs | WER on a shared GRID split | [[2]](#ref-2) 5.059% WER, unseen speakers 1, 2, 20, 22 (2021) | behind |
| M13 Device and cost | 18 ms per sentence on GPU, 85 MB | Offline GPU inference | – | standard |

## Where the claims outrun the evidence

- The gain over the 3D ResNet-LSTM row is 1.1 points, 27% relative<!--calc-->, not the stated "2.7%" (Sec. 6.3), and that row also uses LSTM rather than Bi-GRU (Table 2), so it is not evidence for attention.
- The confusion examples "blue"/"due" and "place"/"play" (Sec. 6.3, Fig. 6.2) include two words outside GRID's fixed vocabulary [[5]](#ref-5), so the figure is not a confusion matrix of GRID test transcripts.
- Table 3 gives 18 ms per sentence and calls it 55 fps (Sec. 6.4); a GRID sentence has 75 frames, so 18 ms per sentence would be about 4,200 fps, while 55 fps means about 18 ms per frame<!--calc-->.
- A statistical difference "was verified through various independent runs" (Sec. 7); Table 1 gives five-run spreads and no test.
- The trigram model is trained on "the GRID Corpus transcripts" (Sec. 5.3.2) with no exclusion of test sentences; under GRID's fixed grammar the 3.0% to 1.8% drop shows a grammar prior, not that residual errors are "decoding errors only" (Sec. 7). LipNet already decoded with a character 5-gram [[5]](#ref-5).
- The reference list gives wrong authors for speaker-adaptive padding and Hearing Lips [[4]](#ref-4), [[9]](#ref-9) and includes unrelated entries, such as brain-tumour MRI segmentation (References).

The authors themselves note that only GRID, with its constrained vocabulary, was tested, and plan LRS2 and LRS3 (Sec. 7).

## What the field needs next

- M12: WER on LipNet's held-out speakers beside [[2]](#ref-2) and [[5]](#ref-5), with and without the language model.
- M06: an ablation removing only the attention under the same Bi-GRU, and per-step attention or frame gating that can down-weight frames.
- M07: a language model trained on transcripts disjoint from the test sentences, with greedy and beam results.

## Questions for the authors

- Which three speakers form the test set, and why is the 28/2/3 split called standard?
- What are the sources, splits and decoding of the Table 2 rows?
- Were the test sentences in the language-model training transcripts?
- Is 18 ms the time per sentence or per frame?

## Appendix: literature search

Target first public 2026-07 (IJCISIM 18(6s), issued 2026-07-08, online 2026-07-10); prior means first public before 2026-01, [concurrent] 2026-01 to 2027-01. One population serves both topics.

- Population: the 117 GRID records of the shared GRID-protocol topic table (records whose classified study text names optical-camera input, GRID and lip reading), merged by title, plus the GRID decoders the target cites. Every record received a decision: 45 prior GRID text decoders included, 11 [concurrent] or later (LinProVSR, LipCoordNet and 2026 records without a month), and the rest excluded (synthesis or enhancement without a text decoder, word-level or LRS-only studies, the Lombard GRID corpus, studies that only mention GRID, datasets, surveys and the target's two versions). Known-item recall over the GRID decoders the target cites that are in the collection (Jeon et al., speaker-adaptive padding): 1.0; its other references are not GRID decoders or are not in the collection under the cited titles.
- M06, grid-cmlr-lipreading-front-end-attention. Inclusion rule: the prior GRID decoders above, labelled by whether the recognizer learns weights over video time steps (frame attention or attention pooling before the sequence model, an attention or attention-CTC decoder over visual encoder states, or a self-attention temporal encoder); attention named only in related or future work does not count. Topic-table counts: slot-filled 7,345 unique studies; keyword matches 104 unique GRID or CMLR studies; the topic table's own seed set gives known-item recall 0.875. Design labels over the 45 prior GRID decoders (confirmed): no learned attention over time steps 31; attention over time steps 14 (WLAS, LCANet, 3D-FPA, LipFormer, SimulLR, FastLR, the landmark-guided reader, SIFLip and six others). Read in full or at the matching passage: [[3]](#ref-3), [[7]](#ref-7), [[8]](#ref-8), [[6]](#ref-6), [[5]](#ref-5); state of the art: [[2]](#ref-2).
- M12, grid-sentence-lipreading-protocol. Inclusion rule: the same 45 prior GRID decoders; condition: error rate reported on a named shared split and compared within it. Topic-table counts: slot-filled 6,960 unique studies; keyword matches 93 unique GRID studies. Known-item recall 1.0, as above. Deciding studies read: [[5]](#ref-5), [[2]](#ref-2), [[4]](#ref-4); attribution of Hearing Lips checked against [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio.bib](a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio.bib).

1. <a id="ref-1"></a>Eswar, P., Priya Ranjani, A. C., Sunil, T., Srinivas, P., Usha, C. “A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms.” *International Journal of Computer Information Systems and Industrial Management Applications*, 2026, 18(6s), 782-796. doi:[10.70917/ijcisim-2026-2986](https://doi.org/10.70917/ijcisim-2026-2986). [wiki: ijcisim-2026-2986](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ijcisim-2026-2986/article.md) [wiki: ijcisim-2986-3dconv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ijcisim-2986-3dconv/article.md)
2. <a id="ref-2"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Cited by the target as [11]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)
3. <a id="ref-3"></a>Xu, K., Li, D., Cassimatis, N., Wang, X. “LCANet: End-to-End Lipreading with Cascaded Attention-CTC.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG)*, 2018, 548-555. arXiv:[1803.04988](https://arxiv.org/abs/1803.04988). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lcanet-end-to-end-lipreading-with-cascaded-attention-ctc) [wiki: arxiv-1803.04988](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1803.04988/article.md)
4. <a id="ref-4"></a>Kim, M., Kim, H., Ro, Y. M. “Speaker-adaptive Lip Reading with User-dependent Padding.” *Computer Vision – ECCV 2022*, 2022. doi:[10.1007/978-3-031-20059-5_33](https://doi.org/10.1007/978-3-031-20059-5_33). arXiv:[2208.04498](https://arxiv.org/abs/2208.04498). Cited by the target as [15] under other author names. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speaker-adaptive-lip-reading-with-user-dependent-padding) [wiki: arxiv-2208.04498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2208.04498/article.md) [wiki: ecva-kim22-udp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ecva-kim22-udp/article.md)
5. <a id="ref-5"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
6. <a id="ref-6"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: isca-stafylakis17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_interspeech/article.md) [wiki: isca-stafylakis17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_lipread/article.md)
7. <a id="ref-7"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md)
8. <a id="ref-8"></a>Wang, C. “Multi-Grained Spatio-temporal Modeling for Lip-reading.” *British Machine Vision Conference (BMVC)*, 2019. arXiv:[1908.11618](https://arxiv.org/abs/1908.11618). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-grained-spatio-temporal-modeling-for-lip-reading) [wiki: arxiv-1908.11618](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.11618/article.md)
9. <a id="ref-9"></a>Zhao, Y., Xu, R., Wang, X., Hou, P., Tang, H., Song, M. “Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34(4). doi:[10.1609/aaai.v34i04.6174](https://doi.org/10.1609/aaai.v34i04.6174). arXiv:[1911.11502](https://arxiv.org/abs/1911.11502). Cited by the target as [20] under other author names and another arXiv number. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hearing-lips-improving-lip-reading-by-distilling-speech-recognizers) [wiki: arxiv-1911.11502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.11502/article.md) [wiki: doi-10.1609-aaai.v34i04.6174](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v34i04.6174/article.md)

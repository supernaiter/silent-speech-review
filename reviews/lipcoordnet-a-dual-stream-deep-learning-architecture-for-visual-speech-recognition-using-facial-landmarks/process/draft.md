# LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks

Wissem Karous, Hanen Lajnef, Tehani Dammak. Malaysian Journal of Computer Science 38(4), 2026. [DOI 10.22452/mjcs.vol38no4.4](https://doi.org/10.22452/mjcs.vol38no4.4)

## Verdict

The 1.7% GRID word error rate (WER) of LipCoordNet [[1]](#ref-1) was not the best result when it appeared in 2026: on the overlapped-speaker protocol of the rows it claims to beat, LipFormer [[2]](#ref-2) had reported 1.45% in 2023, and SIFLip 0.79 on seen speakers in 2025 in a column it labels CER [[3]](#ref-3), so the claim of the lowest GRID error is wrong at publication and today. The one component it changes, a GRU over lip-landmark coordinates concatenated with a 3D-CNN video stream (M06), is standard: 2 of 46 earlier GRID sentence decoders already fused landmark coordinates with pixels (Appendix). Its WER, character error rate and validation loss equal those of a public LipCoordNet model released in December 2023 [[4]](#ref-4) and labelled there as overlapped-speaker validation results, whereas the paper claims a speaker-disjoint split (Table 1) and does not cite the release. The 76.1% WER reduction credited to landmarks is confounded with five other changes (Table 2). Evaluation (M12) is behind: the paper ranks an unshared split against rows from other protocols and datasets (Tables 3 and 4).

## Against the field, component by component

### M06 Processing: landmark-coordinate stream beside the video stream

**Usual approach:** 42 of 46 earlier GRID sentence decoders use pixels only, with landmarks at most for cropping, as LipNet [[5]](#ref-5) and LCANet [[6]](#ref-6) do (Appendix). LipCoordNet adds a bidirectional GRU over dlib lip points 49–67, concatenated with the video features before a CTC output layer (Fig. 6).

**State of the art:** The best landmark-plus-pixel GRID system is LipFormer (2023) [[2]](#ref-2), with 1.45% WER on overlapped and 9.64% on unseen speakers (Table V); LipCoordNet's 1.7% is 17% higher than the overlapped figure<!--calc-->, and no [concurrent] landmark system reports a lower GRID number (Appendix).

LipFormer joins a 3D-CNN and Bi-GRU lip stream with a landmark stream [[2]](#ref-2), and Wu et al. [[7]](#ref-7) feed inter-frame differences of lip-landmark coordinates beside landmark-centred patches, reaching 1.83% WER on overlapped speakers; neither is among the paper's 66 references<!--calc-->. The paper's claim that no prior work joined landmark sequences, 3D CNNs and CTC at sentence level is contradicted by these two read studies (Appendix); its two cited precedents [[8]](#ref-8), [[9]](#ref-9) use landmarks only to crop the mouth.

The landmark credit does not survive Table 2: against the 7.1% baseline, LipCoordNet also swaps LSTM for GRU, lowers the learning rate from 0.0001 to 2×10⁻⁵, raises the batch from 2 to 8, starts from the trained baseline and is tested on 240 rather than 220 videos. Verdict: standard.

### M12 Evaluation: GRID split and the comparison table

**Usual approach:** Earlier GRID decoders report error on a shared split, overlapped speakers or held-out speakers 1, 2, 20 and 22, and compare within it, as LipNet [[5]](#ref-5), LipFormer [[2]](#ref-2) and Wu et al. [[7]](#ref-7) do; LipCoordNet uses its own split with unlisted "disjoint" speakers (Table 1).

**State of the art:** On overlapped speakers, LipFormer's 1.45% WER (2023) [[2]](#ref-2) and SIFLip's 0.79 (2025, column labelled CER) [[3]](#ref-3) were both below 1.7% before this paper; [concurrent] LinProVSR reports 0.99% WER, speaker condition not named [[10]](#ref-10). On unseen speakers the best earlier figure is 6.23 (SIFLip) [[3]](#ref-3).

Three earlier studies meet this condition, LipFormer the best, so the verdict is behind against the best comparable work; it undoes the paper's lowest-error conclusion (Sec. 5.1). Read as unseen-speaker, 1.7% would cut SIFLip's 6.23 by 73% from 1,000 training videos<!--calc-->, a jump the paper never discusses; read as overlapped-speaker, as the release labels the identical values on 7,187 validation videos from its 24 training speakers<!--calc-->, it trails LipFormer. The rows compared are also wrong: the "LipNet" row (5.6% WER) is LipNet's no-language-model baseline, not LipNet's 4.8% [[5]](#ref-5); the Afouras et al. GRID row is "estimated" for an LRS2-only study [[11]](#ref-11); Ma et al.'s 2.3% is audio-visual LRS3, against 43.3% visual-only [[12]](#ref-12). Five seeds (Sec. 5.2) settle variance, not protocol. Verdict: behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID read sentences | Public read-speech video corpora | – | standard |
| M02 Training-only supervision | Character transcripts, CTC | Character or subword transcripts | – | standard |
| M03 Training and adaptation | 1,000 GRID videos; visual stream initialised from the baseline | Training on the target corpus | – | standard |
| M04 Use-time action | Voiced speech, video only | Voiced speech video | – | standard |
| M05 Sensors | Grayscale 46x140 lip crops plus dlib lip points | Mouth crops from face video | – | standard |
| M06 Processing and decoding | Lip-point Bi-GRU concatenated with 3D-CNN/Bi-GRU video stream, CTC | Pixel-only front end; of 46 prior GRID decoders (42) | [[2]](#ref-2) 1.45% WER, GRID overlapped (2023) | standard |
| M07 Lexicon and LM | CTC; search and language model not stated | Greedy or beam CTC, with or without a language model | – | not reported |
| M08 Output | Sentence text | Text | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | GRID transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Own 1,000/202/240 split; five seeds; rows from other protocols | WER on a shared GRID split | [[2]](#ref-2) 1.45% WER overlapped; [[3]](#ref-3) 0.79 seen | behind |
| M13 Device and cost | 287 ms per video on GPU | Offline GPU inference | – | standard |

## Where the claims outrun the evidence

- The paper describes grayscale 75×46×140 input (Table 2), while the 2023 release, whose checkpoint name carries the same three values (options.py), takes three-channel input (model.py) [[4]](#ref-4); the paper does not explain this match.
- The abstract claims significance testing, but Sec. 5.2 gives no test; cross-validation, LSTM against GRU and fusion variants come without numbers; and the 95% interval for WER (1.66% to 1.82%) equals the mean plus or minus one standard deviation; a t interval over five runs is about ±0.10 points<!--calc-->.
- "Robust generalization" (Sec. 8) outruns a GRID-only test whose biases the authors themselves concede (Sec. 7).

## What the field needs next

- M12: speaker lists and GRID WER on both shared splits under one stated decoding setting.
- M06: a matched ablation with and without the coordinate stream (same cell, learning rate, batch, initialisation, epochs and test set) on unseen speakers.

## Questions for the authors

- Which speakers form each set, and why does the baseline use 220 test videos (Table 2)?
- How does the paper relate to the December 2023 LipCoordNet release with the same WER, CER and loss?
- Is CTC output decoded greedily or by beam search, with or without a language model?
- How were the Afouras et al. GRID values estimated?

## Appendix: literature search

Target first public 2026-05 (journal issue 38(4), issued 2026-05-21, submitted 2025-12-17); prior means first public before 2025-11, [concurrent] 2025-11 to 2026-11. One population serves both topics.

- Population: the 117 GRID records of the shared GRID-protocol topic table (records whose classified study text names optical-camera input, GRID and lip reading), merged by title into 84 studies<!--calc-->, plus Margam et al. [[13]](#ref-13), a GRID decoder the target cites that the keyword rule missed. Every record received a decision: 60 GRID text decoders included (46 prior, 6 [concurrent], 8 from 2026 with month not resolved, concurrent or later); 25 excluded (synthesis or enhancement without a text decoder, LRW or LRS only, datasets, surveys, analyses without a decoder, and the target's two versions). Known-item recall over the GRID decoders the target cites (LipNet, LCANet, Wand et al. 2016, WLAS, Margam et al.): 4 of 5 (0.8); Margam et al. was missed and added.
- M06, lip-landmark-geometric-stream. Inclusion rule: GRID sentence-level text decoders labelled by whether landmark coordinates or geometric lip features enter the recognizer next to the pixel stream; landmarks used only to crop or align do not count. Topic-table counts: slot-filled 7,345 unique studies; keyword matches 1,116 unique lip-reading, VSR or AVSR studies, of which 368 name a pixel-only front end (mention count, all years). Design labels over the 46 prior GRID decoders (confirmed): no landmark stream 42; landmark coordinates fused with pixels 2 (LipFormer [[2]](#ref-2), Wu et al. [[7]](#ref-7)); geometric features without a pixel stream 1; unclassified 1. [concurrent] or later: 1 landmark-plus-pixel study (NestLipGNN, LRW result). Outside the collection: the 2023 LipCoordNet release [[4]](#ref-4), same design. Read in full or at the matching passage: [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9).
- M12, grid-sentence-lipreading-protocol. Inclusion rule: the same 46 prior GRID decoders; condition: error rate reported on a named split shared with other studies and compared within it. Topic-table counts: slot-filled 6,960 unique studies; keyword matches 93 unique GRID studies. Known-item recall of the topic rule 1.0 (5 of 5: LipNet, LCANet, Wand et al. 2016, WLAS, LipFormer). Deciding studies read: [[5]](#ref-5), [[2]](#ref-2), [[7]](#ref-7); state of the art read at the matching passage: [[3]](#ref-3), [[10]](#ref-10); comparison rows checked: [[11]](#ref-11), [[12]](#ref-12).

## References

Numbered by first citation. BibTeX in the same order and keys: [lipcoordnet-a-dual-stream-deep-learning-architecture-for-visual-speech-recognition-using-facial-landmarks.bib](lipcoordnet-a-dual-stream-deep-learning-architecture-for-visual-speech-recognition-using-facial-landmarks.bib).

1. <a id="ref-1"></a>Karous, W., Lajnef, H., Dammak, T. “LIPCOORDNET: A Dual-Stream Deep Learning Architecture for Visual Speech Recognition Using Facial Landmarks.” *Malaysian Journal of Computer Science*, 2026, 38(4), 354-369. doi:[10.22452/mjcs.vol38no4.4](https://doi.org/10.22452/mjcs.vol38no4.4). [wiki: doi-10.22452-mjcs.vol38no4.4](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.22452-mjcs.vol38no4.4/article.md) [wiki: mjcs-38-4-lipcoordnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mjcs-38-4-lipcoordnet/article.md)
2. <a id="ref-2"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33(9), 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md) [wiki: doi-10.1109-tcsvt.2023.3282224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcsvt.2023.3282224/article.md)
3. <a id="ref-3"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
4. <a id="ref-4"></a>SilentSpeak “LipCoordNet: Enhanced Lip Reading with Landmark Coordinates (model release with code, README and checkpoint).” *Hugging Face model repository*, 2023. <https://huggingface.co/SilentSpeak/LipCoordNet> Public model release, December 2023; not cited by the target.
5. <a id="ref-5"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
6. <a id="ref-6"></a>Xu, K., Li, D., Cassimatis, N., Wang, X. “LCANet: End-to-End Lipreading with Cascaded Attention-CTC.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG)*, 2018, 548-555. arXiv:[1803.04988](https://arxiv.org/abs/1803.04988). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lcanet-end-to-end-lipreading-with-cascaded-attention-ctc) [wiki: arxiv-1803.04988](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1803.04988/article.md)
7. <a id="ref-7"></a>Wu, L., Zhang, X., Zhang, Y., Zheng, C., Liu, T., Xie, L., et al. “Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization.” *arXiv preprint*, 2024. arXiv:[2403.16071](https://arxiv.org/abs/2403.16071). [wiki: arxiv-2403.16071](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.16071/article.md)
8. <a id="ref-8"></a>Lu, Y., Li, H. “Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory.” *Applied Sciences*, 2019, 9(8), 1599. doi:[10.3390/app9081599](https://doi.org/10.3390/app9081599). [wiki: doi-10.3390-app9081599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app9081599/article.md)
9. <a id="ref-9"></a>Yang, S., Zhang, Y., Feng, D., Yang, M., Wang, C., Xiao, J., et al. “LRW-1000: A Naturally-Distributed Large-Scale Benchmark for Lip Reading in the Wild.” *14th IEEE International Conference on Automatic Face & Gesture Recognition (FG 2019)*, 2019, 1-8. doi:[10.1109/FG.2019.8756582](https://doi.org/10.1109/FG.2019.8756582). arXiv:[1810.06990](https://arxiv.org/abs/1810.06990). [wiki: arxiv-1810.06990](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06990/article.md)
10. <a id="ref-10"></a>Xue, F., Zhu, B., Jia, W., Li, S., Li, Y., Zhang, J., et al. “LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence (AAAI-26)*, 2026. doi:[10.1609/aaai.v40i14.38133](https://doi.org/10.1609/aaai.v40i14.38133). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/linprovsr-linguistics-knowledge-guided-progressive-disambiguation-network-for-visual-speech-recognition) [wiki: aaai-38133-linprovsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/aaai-38133-linprovsr/article.md)
11. <a id="ref-11"></a>Afouras, T., Chung, J. S., Zisserman, A. “Deep Lip Reading: a comparison of models and an online application.” *Proc. Interspeech 2018*, 2018. arXiv:[1806.06053](https://arxiv.org/abs/1806.06053). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-lip-reading-a-comparison-of-models-and-an-online-application) [wiki: arxiv-1806.06053](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1806.06053/article.md)
12. <a id="ref-12"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
13. <a id="ref-13"></a>Margam, D. K., Aralikatti, R., Sharma, T., Thanda, A., K, P. A., Roy, S., et al. “LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models.” *arXiv preprint*, 2019. arXiv:[1906.12170](https://arxiv.org/abs/1906.12170). [wiki: arxiv-1906.12170](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.12170/article.md)

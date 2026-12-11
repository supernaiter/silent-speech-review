# Re-synchronization using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition

Li Liu, Gang Feng, Denis Beautemps, Xiao-Ping Zhang. IEEE Transactions on Multimedia 23:292-305, 2021 (first public January 2020). [DOI 10.1109/TMM.2020.2976493](https://doi.org/10.1109/TMM.2020.2976493) · [arXiv 2001.00854](https://arxiv.org/abs/2001.00854)

## Verdict

On the one-cuer French corpus (476 sentences, sentence-disjoint 80/20 splits, no lexicon or language model), the system [[1]](#ref-1) reaches 72.67% phoneme correctness with automatically extracted hand positions, level with the 73.3% the same group reported in 2018 for its synchronous CNN-HMM [[2]](#ref-2); the headline 76.63% needs manually annotated hand positions at test time, and today's best result on this corpus is 24.8% character error rate [[3]](#ref-3), an insertion-inclusive measure the paper does not report. Shifting the hand streams by fixed lags before fusion is ahead by design for cued speech: neither of the two earlier recognisers that fuse lips and hands compensates the hand advance at decoding (Appendix), and a [later] study finds the constant shift close to finer lag models [[4]](#ref-4). The strongest overreach is the abstract's "4.6%" gain over "the state-of-the-art architecture (72.04%)": both numbers use annotated hand positions, and with the automatic positions of the published baseline the gain is 1.67 points, inside the 4% confidence interval the 2018 paper gives for this corpus. The paper reports correctness only, which ignores insertions, although its own baseline paper showed accuracy about 12 points lower <!--calc-->. Unsupported: a gain for a fully automatic recogniser, and any advantage over a decoder that models asynchrony itself.

## Against the field, component by component

### M06 Fusion: compensating the hand advance before decoding

**Usual approach:** before 2020, recognisers that combined lips and hands fused them frame by frame (concatenation or a synchronous multi-stream HMM), 2 of 2 earlier fusing systems (Appendix) [[5]](#ref-5), [[2]](#ref-2); the paper itself describes the cited Heracleous systems as direct concatenation (Sec. I) [[6]](#ref-6). It instead delays hand position by 140 ms and hand shape by 60 ms (Eq. 8-9) before a three-stream HMM-GMM.

**State of the art:** on the same French corpus the best result is 24.8% character error rate (2024) from a fusion transformer that learns the alignment [[3]](#ref-3), after 74.2% accuracy (2021) [[7]](#ref-7); a 2022 RNN-CTC system on the same data argues that middle fusion learns the hand advance [[8]](#ref-8).

The design claim holds within cued speech. The 2018 baseline handled the hand advance only when labelling CNN training data (Sec. 2.1.3) [[2]](#ref-2); Heracleous 2009 fused "synchronous" features [[5]](#ref-5). The group had flagged the "desynchronization delay" since 2006 [[9]](#ref-9), and the shift first appeared in the authors' conference paper [[10]](#ref-10), acknowledged on p. 1. Asynchrony modelling itself is older: Heracleous 2009 already cites product HMMs for multimodal asynchrony [[5]](#ref-5), and the paper never tests such a decoder. The [later] Mandarin study supports the mechanism: five-cuer vowel accuracy is 95.76% with the paper's mean shift, 96.06% with a learned lag model and 96.56% with annotated targets, against 90.01% for audio-based segmentation [[4]](#ref-4). Verdict: ahead by design. The vowel and consonant gains (Tables III-IV) also use annotated hand positions, so the effect on automatic input rests on the 1.67-point phoneme gain.

### M12 Evaluation: the baseline and the metric behind the headline

**Usual approach:** the same group's 2018 baseline reported both correctness and insertion-inclusive accuracy on this corpus over ten random sentence-disjoint splits, with a 4% confidence interval [[2]](#ref-2). The paper keeps the splits but drops accuracy.

**State of the art:** later work on this corpus (2022, 2024) reports accuracy or character error rate [[8]](#ref-8), [[3]](#ref-3).

This undoes the named conclusion of a 4.6-point gain over the state of the art: the 72.04% is the paper's own re-run with annotated hand positions (Sec. VI-C), not the published 73.3% [[2]](#ref-2). With automatic positions, S3 gives 71.0% and the re-synchronized system 72.67%, an improvement the authors call "weak" (Sec. VI-C). The significance rests on standard deviations below 0.5% across splits (Fig. 10), which do not cover the cross-paper gap. Because correctness ignores insertions, and the baseline lost about 12 points from correctness to accuracy (73.3% to 61.5%) <!--calc-->, no number in the paper can be placed against later systems. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | One French cuer, 238 sentences twice | One cuer, read sentences | – | standard |
| M02 Training-only supervision | Phoneme labels from audio alignment | Phoneme labels | – | standard |
| M03 Training and adaptation | Small CNNs from scratch; lag-shifted hand training segments | Trained on cued speech data | – | standard |
| M04 Use-time action | Cueing while speaking aloud | Cueing while speaking | – | standard |
| M05 Sensors | RGB video, no markers | RGB video | – | standard |
| M06 Processing and decoding | Hand streams delayed by 140 ms and 60 ms before a 3-stream HMM | Frame-synchronous fusion (2) | 24.8% CER, French single cuer [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Phoneme sequence | Phoneme sequence | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Audio forced alignment, manual check | Audio alignment | – | standard |
| M12 Evaluation | Not reported: accuracy with insertions (correctness only) | Correctness and accuracy | – | not reported |
| M13 Device and cost | Offline GPU training | Offline | – | standard |

## Where the claims outrun the evidence

- "Practical" recogniser (Sec. VII): the headline needs manually tracked hand positions at test time (Sec. VI-C); the fully automatic system (72.67%) does not exceed the published baseline (73.3%) [[2]](#ref-2).
- "Outperforms the state-of-the-art 74.4%" (Sec. VI-C): that number is for isolated phonemes with given boundaries and colour marks [[6]](#ref-6), a different task.
- The 140 ms and 60 ms lags were tuned on the same cuer's data, the 60 ms by test accuracy of hand-shape recognition (Sec. IV-C, Fig. 6); the authors state the model is speaker-dependent (Sec. VI-C).

## What the field needs next

- M06: compare the fixed shift with an asynchronous decoder (product or coupled HMM) and with learned alignment on automatic hand features, with accuracy reported.
- M06: estimate the lag from held-out cuers, as the [later] normalised model does [[4]](#ref-4), and test it on hearing-impaired cuers.
- M12: report insertion-inclusive accuracy next to correctness on the public split protocol, so cued speech results remain comparable.

## Questions for the authors

- What is the accuracy, including insertions, of S3 and the re-synchronized system with automatic hand positions?
- Why does the re-run S3 with automatic positions (71.0%) fall below the 73.3% reported in 2018 on the same corpus and protocol?
- Were the 140 ms and 60 ms lags fixed before the phoneme test splits were drawn, or estimated on sentences that later appear in test sets?

## Appendix: literature search

**M06 / cued-speech-lip-hand-asynchrony.** Inclusion rule: automatic cued speech recognition systems (hand cues, lips or both, from video to phonemes, syllables or words) classified by how lip and hand streams are combined in time: lip only; frame-synchronous fusion with no lag compensation at decoding; fixed or modelled hand lag applied before fusion; learned alignment. Cue synthesis, perception and neuroimaging studies, temporal segmentation or hand-only classification without a lip-hand recogniser, and system definitions are excluded; versions count once; first public within six months of 2020-01 is concurrent. Counts: slot-filled 7,345 unique studies; keyword matches 44 unique studies; 165 candidates, each given an include or exclude decision. Prior systems: 5 unique (confirmed): lip only 3; frame-synchronous fusion 2 of 2 fusing systems [[5]](#ref-5), [[2]](#ref-2); lag applied before fusion 0; learned alignment 0. Concurrent: none. Later: 13 unique systems, among them a modelled-lag successor [[4]](#ref-4) and learned-alignment systems [[7]](#ref-7), [[8]](#ref-8), [[3]](#ref-3). Cited by the target and not in the collection, excluded from the count: Heracleous et al. 2010 [[6]](#ref-6) and 2012 (described by the target as direct concatenation), Liu et al. 2018 [[11]](#ref-11) and Burger et al. 2005 (hand-only classification), Aboutabit et al. 2006 (hand-flow segmentation analysis), and the authors' conference version [[10]](#ref-10). Read: [[2]](#ref-2), [[5]](#ref-5), [[9]](#ref-9), [[3]](#ref-3), [[4]](#ref-4), [[8]](#ref-8), [[7]](#ref-7). Known-item recall 1.0 (5 of 5).

## References

Numbered by first citation. BibTeX in the same order and keys: [re-synchronization-using-the-hand-preceding-model-for-multi-modal-fusion-in-automatic-continuous-cue.bib](re-synchronization-using-the-hand-preceding-model-for-multi-modal-fusion-in-automatic-continuous-cue.bib).

1. <a id="ref-1"></a>Liu, L., Feng, G., Beautemps, D., Zhang, X. “Re-synchronization Using the Hand Preceding Model for Multi-modal Fusion in Automatic Continuous Cued Speech Recognition.” *IEEE Transactions on Multimedia*, 2021, 23, 292-305. doi:[10.1109/TMM.2020.2976493](https://doi.org/10.1109/TMM.2020.2976493). arXiv:[2001.00854](https://arxiv.org/abs/2001.00854). [wiki: arxiv-2001.00854](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.00854/article.md)
2. <a id="ref-2"></a>Liu, L., Hueber, T., Feng, G., Beautemps, D. “Visual Recognition of Continuous Cued Speech Using a Tandem CNN-HMM Approach.” *Interspeech 2018*, 2018, 2643-2647. doi:[10.21437/Interspeech.2018-2434](https://doi.org/10.21437/Interspeech.2018-2434). [wiki: isca-liu18h_cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h_cuedspeech/article.md) [wiki: isca-liu18h-cuedspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu18h-cuedspeech/article.md)
3. <a id="ref-3"></a>Liu, L., Liu, L., Li, H. “Computation and Parameter Efficient Multi-Modal Fusion Transformer for Cued Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 1559-1572. doi:[10.1109/TASLP.2024.3363446](https://doi.org/10.1109/TASLP.2024.3363446). arXiv:[2401.17604](https://arxiv.org/abs/2401.17604). [later] [wiki: arxiv-2401.17604](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.17604/article.md)
4. <a id="ref-4"></a>Gao, L., Huang, S., Liu, L. “A Novel Interpretable and Generalizable Re-synchronization Model for Cued Speech based on a Multi-Cuer Corpus.” *Interspeech 2023*, 2023, 3407-3411. doi:[10.21437/Interspeech.2023-663](https://doi.org/10.21437/Interspeech.2023-663). arXiv:[2306.02596](https://arxiv.org/abs/2306.02596). [later] [wiki: arxiv-2306.02596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.02596/article.md) [wiki: isca-gao23c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gao23c_interspeech/article.md)
5. <a id="ref-5"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech Recognition for Augmentative Communication in Normal-hearing and Hearing-impaired Subjects.” *Interspeech 2009*, 2009, 1383-1386. doi:[10.21437/Interspeech.2009-427](https://doi.org/10.21437/Interspeech.2009-427). [wiki: isca-heracleous09_cuedrecog](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_cuedrecog/article.md) [wiki: isca-heracleous09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous09_interspeech/article.md)
6. <a id="ref-6"></a>Heracleous, P., Beautemps, D., Aboutabit, N. “Cued Speech Automatic Recognition in Normal-hearing and Deaf Subjects.” *Speech Communication*, 2010, 52, 504-512. doi:[10.1016/j.specom.2010.03.001](https://doi.org/10.1016/j.specom.2010.03.001).
7. <a id="ref-7"></a>Wang, J., Tang, Z., Li, X., Yu, M., Fang, Q., Liu, L. “Cross-Modal Knowledge Distillation Method for Automatic Cued Speech Recognition.” *Interspeech 2021*, 2021, 2986-2990. doi:[10.21437/Interspeech.2021-432](https://doi.org/10.21437/Interspeech.2021-432). arXiv:[2106.13686](https://arxiv.org/abs/2106.13686). [later] [wiki: arxiv-2106.13686-cmkdcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.13686-cmkdcs/article.md)
8. <a id="ref-8"></a>Sankar, S., Beautemps, D., Hueber, T. “Multistream Neural Architectures for Cued Speech Recognition Using a Pre-trained Visual Feature Extractor and Constrained CTC Decoding.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2022)*, 2022, 8477-8481. doi:[10.1109/ICASSP43922.2022.9746976](https://doi.org/10.1109/ICASSP43922.2022.9746976). arXiv:[2204.04965](https://arxiv.org/abs/2204.04965). [later] [wiki: arxiv-2204.04965](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.04965/article.md)
9. <a id="ref-9"></a>Aboutabit, N., Beautemps, D., Besacier, L. “Characterization of Cued Speech Vowels from the Inner Lip Contour.” *Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-8](https://doi.org/10.21437/Interspeech.2006-8). [wiki: isca-aboutabit06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-aboutabit06_interspeech/article.md)
10. <a id="ref-10"></a>Liu, L., Feng, G., Beautemps, D., Zhang, X. “A Novel Resynchronization Procedure for Hand-Lips Fusion Applied to Continuous French Cued Speech Recognition.” *27th European Signal Processing Conference (EUSIPCO 2019)*, 2019, 1-5. doi:[10.23919/EUSIPCO.2019.8903053](https://doi.org/10.23919/EUSIPCO.2019.8903053). [concurrent]
11. <a id="ref-11"></a>Liu, L., Feng, G., Beautemps, D. “Automatic Temporal Segmentation of Hand Movements for Hand Positions Recognition in French Cued Speech.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018, 3061-3065. doi:[10.1109/ICASSP.2018.8462090](https://doi.org/10.1109/ICASSP.2018.8462090).

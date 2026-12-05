# Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset

Yu, J., Zhang, S.-X., Wu, J., Ghorbani, S., Wu, B., Kang, S., Liu, S., Liu, X., Meng, H., Yu, D. · ICASSP 2020 · [doi:10.1109/ICASSP40776.2020.9054127](https://doi.org/10.1109/ICASSP40776.2020.9054127) · [arXiv:2001.01656](https://arxiv.org/abs/2001.01656)

## Verdict

The paper [[1]](#ref-1) changes processing (M06) twice: a gated audio-visual front end inside one LF-MMI recogniser for two-talker mixtures, and a hybrid LF-MMI back end on LRS2; both are standard. Audio-visual fusion weights for a competing talker [[2]](#ref-2) and recognition straight from the mixture with lip features [[3]](#ref-3) came first. Gating beats concatenation, 15.20% to 10.31% average WER (Table 3), but in a lone run per system, with deeper gated networks (Fig. 2, inference) and no clean row. The lip-reading state-of-the-art claim fails: Table 1 lists Afouras et al. without their language model (49.8%), while with it they report 48.3% [[4]](#ref-4) against 48.86% here. The test-mixture recipe is unstated, unlike three earlier mixture studies (M12, behind); [later] work reaches 6.4% WER at -5 dB on LRS2 [[5]](#ref-5) against 14.22% here.

## Against the field, component by component

### M06 Processing: gated audio-visual fusion in an integrated recogniser

**Usual approach:** Of 89 AVSR decoders public before 2019-07 (pattern match, Appendix), 60 mention feature concatenation and 45 stream weighting; on reading, 4 were tested on mixtures, with concatenation [[3]](#ref-3), stream weights from audio-visual likelihoods [[2]](#ref-2), visual cues in fragment decoding [[6]](#ref-6) and a jointly trained audio-visual enhancer [[7]](#ref-7). The paper gates AudioNet states from video or both streams (§3.1).

**State of the art:** [Later] (2025) AV-HuBERT fine-tuned on LRS2, VoxCeleb2 and 1449 h of AVYT gives 6.4% and 2.8% WER at -5 and 10 dB with one interferer on LRS2 test, 2.1% clean [[5]](#ref-5); the best gated system here gives 14.22% and 7.55% (Table 3), with less data and another recipe.

The first-gated-network claim (§1) holds only for neural gates: 0 of 89 prior AVSR decoders mention gating with overlapped speech (Appendix), and gated fusion for large-vocabulary AVSR was published [[8]](#ref-8) and is cited. Naming Chao et al. as the only prior overlap work (§1) does not hold: Shao and Barker drove fusion weights with audio-visual likelihoods on two-talker mixtures and found the audio-visual estimator better than the audio-only one, with a "small" gain [[2]](#ref-2); V⊗A (12.57%) against AV⊗A (10.80%) repeats that contrast on LRS2 instead of 41 words. At 0 dB concatenation takes the audio-only 52.45% to 16.25% and gating to 10.71% (34% relative, inference); at 10 dB V⊗A (9.05%) is worse than concatenation (8.69%). The gated systems add 6 TDNN-F layers each for AudioNet and VisualNet and 3 for FusionNet, which concatenation lacks (§3.1, Fig. 2). Integrated against pipelined is 10.31% against 10.92% (5.6% relative, inference); joint training, which the authors defer (§5), existed [[7]](#ref-7) and their [concurrent] follow-up uses it [[9]](#ref-9). Verdict: standard.

### M06 Processing: hybrid LF-MMI back end on LRS2

**Usual approach:** All 6 LRS2 decoders public before 2019-07 mention end-to-end objectives and a language model (pattern match, Appendix), e.g. [[4]](#ref-4) and [[10]](#ref-10). The paper uses a Kaldi TDNN with LF-MMI and a 4-gram LM (§4.1).

**State of the art:** [Later] (2025) Auto-AVSR scores 1.7% WER on clean LRS2 test, trained on LRS2, VoxCeleb2, LRS3 and AVSpeech [[5]](#ref-5), against 5.93% here (Table 1).

Table 1 takes the no-LM TM-seq2seq row (49.8, 10.5, 9.4); with the LM it gives 48.3%, 9.7% and 8.5% (V, A, A+V) [[4]](#ref-4). So 48.86% lip reading is not ahead, while audio (6.71%) and audio-visual (5.93%) beat those values and 7.0% from hybrid CTC/attention with an RNN-LM [[10]](#ref-10) (15% relative, inference), in a lone run. The authors credit sequence training (CE TDNN 8.95%, §4.2), the only controlled contrast. Verdict: standard.

### M12 Evaluation: simulated two-talker test protocol

**Usual approach:** Of the 89 prior AVSR decoders (pattern match, Appendix), 54 mention stated-SNR tests and 5 run variability; 3 of the 4 tested on mixtures state the test source and size: 2000 male-target, female-masker mixtures [[2]](#ref-2), 600 pairs per TMR [[6]](#ref-6), 540 test utterances with other talkers [[3]](#ref-3). The paper samples references "from the training or test set" (§4.1) with no interferer source, count or speaker split.

**State of the art:** [Later] (2025) clean, one-interferer and two-interferer LRS2 tests in one table [[5]](#ref-5); the [concurrent] same-group study adds 1.2k replayed utterances and finds a gap of around 13% between simulated and replayed data [[9]](#ref-9).

Every test SNR is a training level (§4.1), each system runs once and Tables 2–3 have no clean column. The authors defer real cocktail-party tests (§5). Verdict: behind the best comparable work, the three read mixture studies.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS2 speech | Voiced speech video | – | standard |
| M02 Training-only supervision | Clean-target alignments; LipNet pre-training | Audio-derived alignments | – | standard |
| M03 Training and adaptation | Clean plus mixtures, 15 to -5 dB | Multi-condition training | – | standard |
| M04 Use-time action | Two-talker mixture, target lips | Overt speech plus video | – | standard |
| M05 Sensors | 16 kHz mic; 112x112 mouth, 100 fps | Mic plus camera | – | standard |
| M06 Processing and decoding | Gated AV fusion in one LF-MMI TDNN | Concatenation, mentions in 89 prior AVSR (pattern match 60) | [[5]](#ref-5) (2025): 6.4% WER, LRS2, -5 dB, one interferer | standard |
| M07 Lexicon and LM | 4-gram LM, LRS2 text | External LM | – | standard |
| M08 Output | Grapheme-state units | Characters or subwords | – | standard |
| M09 Confirmation | None | Offline | – | not applicable |
| M10 Correction | None | Offline | – | not applicable |
| M11 Reference construction | LRS2 splits; test pairing not stated | Benchmark splits | – | not reported |
| M12 Evaluation | Simulated mixtures, no spread, no clean row | Stated SNR, mentions in 89 prior AVSR (pattern match 54) | [[5]](#ref-5) (2025): clean plus 1-2 interferers | behind |
| M13 Device and cost | No size, compute or latency | Not reported | – | not reported |

## Where the claims outrun the evidence

- Pipelines are said to need impractical parallel clean targets (§1), yet the integrated system trains on alignments of "the corresponding clean target speech" (§4.1).
- Gating "significantly" outperforms concatenation (§4.4) on lone runs with unmatched depth.
- "Comparable to a more complex pipelined system" (Abstract; Table 2, Table 3) has no parameter count, compute or latency (M13).

## What the field needs next

- M06: match depth between concatenation and gating, add a clean row, run three seeds.
- M06: train the integrated model without clean-target alignments.
- M12: release the test-mixture lists and add replayed speech, as [concurrent] work began [[9]](#ref-9).

## Questions for the authors

- Which split supplies test interferers, and are speakers disjoint from training?
- How many test mixtures per SNR, and how is AVE averaged?
- What are the parameter counts of the concatenation and gated systems?
- How do the gated systems score on clean LRS2 test audio?

## Appendix: literature search

- Shared population for all topics. Inclusion rule: lip-reading, VSR and AVSR decoders named in title or ledger (short-ledger rows kept when the full text names a recogniser); surveys, datasets, perception, neuroimaging, education, enhancement or separation without own recognition, synthesis, talking-head, forgery, synchronisation and keyword-spotting studies removed by title and on reading; Audio-Visual Speech Fragment Decoding [[6]](#ref-6) and two enhancement studies with their own recogniser added on reading; versions merged; target excluded. Dated by first public month against 2020-01: prior before 2019-07, [concurrent] 2019-07 to 2020-07. 611 unique studies: prior 188, [concurrent] 29, date unresolved 4, [later] 390. AVSR subset 265 (prior 89, [concurrent] 7, [later] 169); LRS2 subset 120 (prior 6, [concurrent] 8, date unresolved 1, [later] 105). All design counts are full-text mention counts (pattern match, reference lists removed, upper bounds) with their denominators.
- M06, avsr-stream-fusion-and-weighting (published table, reused). Inclusion rule: AVSR decoders of the shared population, classified by overlapped or competing speech, feature concatenation, stream weighting or modality attention and gated fusion; overlap hits read for designs tested on mixtures. Ledger: 7,345 unique studies slot-filled for M06, 349 pattern match (published). Prior counts of 89: concatenation 60, stream weighting or attention 45, overlapped or competing speech 15 (4 tested on mixtures on reading: [[2]](#ref-2), [[6]](#ref-6), [[3]](#ref-3), [[7]](#ref-7)), gated fusion 1 (not on mixtures), gating with overlap 0, stream weighting with overlap 9 (1 on reading, [[2]](#ref-2)). [Concurrent] 7: overlap 3 (2 tested on mixtures, one [[9]](#ref-9)), gated fusion 3. Cited by the target, outside the population: [[8]](#ref-8). Read in full: [[2]](#ref-2), [[6]](#ref-6), [[3]](#ref-3), [[7]](#ref-7), [[9]](#ref-9), [[5]](#ref-5). Known-item recall 1.0 (published and this review, 4 seeds).
- M06, sentence-lipreading-sequence-objective (published table, reused). Inclusion rule: LRS2 decoders of the shared population, classified by end-to-end objective, hybrid HMM, LF-MMI or sequence training and a language-model statement; keyword spotting removed. Ledger: 7,345 unique studies slot-filled for M06, 633 pattern match (published). Prior counts of 6: end-to-end 6, language model 6, hybrid HMM 2 and LF-MMI or sequence training 2 (mentions). [Concurrent] 8: end-to-end 8, hybrid 2, LF-MMI or sequence training 1. Read in full: [[4]](#ref-4), [[10]](#ref-10), [[5]](#ref-5). Known-item recall 1.0 (published and this review, 3 seeds).
- M12, avsr-noise-and-run-variability-protocol (published table, reused). Inclusion rule: the same AVSR decoders, classified by stated-SNR tests, babble, overlapped speech, simulated-overlap wording, run variability or significance and a language-model statement; overlap and variability hits read. Ledger: 6,960 unique studies slot-filled for M12, 349 pattern match (published). Prior counts of 89: stated SNR 54, babble 36, overlapped speech 15 (4 on mixtures, 3 stating recipe and size on reading), simulated-overlap wording 2 (1 on reading), language model 15, run variability 5 (3 on reading). [Concurrent] 7: overlap 3, run variability 3, replayed overlap 1 ([[9]](#ref-9)). Read in full: [[2]](#ref-2), [[6]](#ref-6), [[3]](#ref-3), [[9]](#ref-9), [[5]](#ref-5). Known-item recall 1.0 (published and this review, 4 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset.bib](audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset.bib).

1. <a id="ref-1"></a>Yu, J., Zhang, S., Wu, J., Ghorbani, S., Wu, B., Kang, S., et al. “Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 6984-6988. doi:[10.1109/ICASSP40776.2020.9054127](https://doi.org/10.1109/ICASSP40776.2020.9054127). arXiv:[2001.01656](https://arxiv.org/abs/2001.01656). Target. Read as arXiv v1 (2020-01-06, the only arXiv version); DOI and pages from Crossref. [wiki: arxiv-2001.01656](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.01656/article.md)
2. <a id="ref-2"></a>Shao, X., Barker, J. “Audio-Visual Speech Recognition in the Presence of a Competing Speaker.” *Interspeech 2006 (ICSLP)*, 2006. doi:[10.21437/Interspeech.2006-380](https://doi.org/10.21437/Interspeech.2006-380). Prior; deciding prior for M06 (fusion weights driven by audio-visual likelihoods on two-talker mixtures) and M12 (test-mixture recipe). Not cited by the target. [wiki: isca-shao06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shao06_interspeech/article.md)
3. <a id="ref-3"></a>Chao, G., Chan, W., Lane, I. “Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments.” *Interspeech 2016*, 2016, 2120-2124. doi:[10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599). arXiv:[1906.05962](https://arxiv.org/abs/1906.05962). Prior; cited by the target as [23] (arXiv version); deciding prior for M06 and M12. [wiki: isca-chao16-spktarget](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16-spktarget/article.md) [wiki: isca-chao16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16_interspeech/article.md)
4. <a id="ref-4"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2022, 44(12), 8717-8727. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior (online 2018); cited by the target as [11]; source of the TM-CTC and TM-seq2seq rows of the target's Table 1 (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [wiki: doi-10.1109-tpami.2018.2889052](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)
5. <a id="ref-5"></a>Nguyen, T., Pham, N. Q., Waibel, A. “Cocktail-Party Audio-Visual Speech Recognition.” *Interspeech 2025*, 2025, 1828-1832. doi:[10.21437/Interspeech.2025-676](https://doi.org/10.21437/Interspeech.2025-676). arXiv:[2506.02178](https://arxiv.org/abs/2506.02178). Later; state of the art for M06 and M12 (LRS2 test with interfering speakers; Table 1 read from the rendered layout). [later] [wiki: arxiv-2506.02178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02178/article.md) [wiki: isca-nguyen25b-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b-cocktail/article.md) [wiki: isca-nguyen25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b_interspeech/article.md)
6. <a id="ref-6"></a>Barker, J., Shao, X. “Audio-Visual Speech Fragment Decoding.” *Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/barker07_avsp.html> Prior; deciding prior for M06 (visual cues for separation inside the decoder) and M12 (test-mixture recipe). Not cited by the target. [wiki: isca-barker07-avsfd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07-avsfd/article.md)
7. <a id="ref-7"></a>Pasa, L., Morrone, G., Badino, L. “An Analysis of Speech Enhancement and Recognition Losses in Limited Resources Multi-Talker Single Channel Audio-Visual ASR.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 7309-7313. doi:[10.1109/ICASSP40776.2020.9054697](https://doi.org/10.1109/ICASSP40776.2020.9054697). arXiv:[1904.08248](https://arxiv.org/abs/1904.08248). Prior; audio-visual enhancement jointly optimised with recognition on speech mixtures (M06). Not cited by the target. [wiki: arxiv-1904.08248](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.08248/article.md)
8. <a id="ref-8"></a>Tao, F., Busso, C. “Gating Neural Network for Large Vocabulary Audiovisual Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2018, 26(7), 1290-1302. doi:[10.1109/TASLP.2018.2815268](https://doi.org/10.1109/TASLP.2018.2815268). Prior; cited by the target as [27]; described through the target’s citation (M06).
9. <a id="ref-9"></a>Yu, J., Wu, B., Gu, R., Zhang, S., Chen, L., Xu, Y., et al. “Audio-Visual Multi-Channel Recognition of Overlapped Speech.” *Interspeech 2020*, 2020, 3496-3500. doi:[10.21437/Interspeech.2020-2346](https://doi.org/10.21437/Interspeech.2020-2346). arXiv:[2005.08571](https://arxiv.org/abs/2005.08571). [concurrent]; same group; jointly fine-tuned separation and recognition, replayed overlapped test set (M06, M12). [concurrent] [wiki: arxiv-2005.08571](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.08571/article.md) [wiki: isca-yu20f-avmc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yu20f-avmc/article.md) [wiki: isca-yu20f_avmcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yu20f_avmcs/article.md)
10. <a id="ref-10"></a>Petridis, S., Stafylakis, T., Ma, P., Tzimiropoulos, G., Pantic, M. “Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture.” *IEEE Spoken Language Technology Workshop (SLT)*, 2018, 513-520. doi:[10.1109/SLT.2018.8639643](https://doi.org/10.1109/SLT.2018.8639643). arXiv:[1810.00108](https://arxiv.org/abs/1810.00108). Prior; cited by the target as [30]; source of the CTC/Attention row of the target's Table 1 (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture) [wiki: arxiv-1810.00108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.00108/article.md) [wiki: doi-10.1109-slt.2018.8639643](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt.2018.8639643/article.md)

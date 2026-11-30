# Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset

Yu, J., Zhang, S., Wu, J., Ghorbani, S., Wu, B., Kang, S., Liu, S., Liu, X., Meng, H., Yu, D. · ICASSP 2020 · [doi:10.1109/ICASSP40776.2020.9054127](https://doi.org/10.1109/ICASSP40776.2020.9054127) · [arXiv:2001.01656](https://arxiv.org/abs/2001.01656)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS2 speech | Voiced speech video |  | ● Standard (Inherited.) |
| M02 Teacher signal | Clean-target alignments; LipNet pre-training | Audio-derived alignments |  | ● Standard (Inherited (Chao et al. 2016 also train on GMM-HMM alignments); needs the clean target audio.) |
| M03 Train / calibrate | Clean plus mixtures, 15 to -5 dB | Multi-condition training |  | ● Standard (No selection or validation data stated.) |
| M04 Use-time act | Two-talker mixture, target lips | Overt speech plus video |  | ● Standard (Inherited.) |
| M05 Sensing | 16 kHz mic; 112x112 mouth, 100 fps | Mic plus camera |  | ● Standard (Inherited; feature normalisation not stated.) |
| M06 Decoding | Gated AV fusion in one LF-MMI TDNN | AVSR fusion on mixed audio | 60 of 89 | ● Standard (AV-likelihood stream weights for a competing talker (2006) and mixture recognition with lips (2016) predate it; no seeds; 24 vs 15 layers (inference).) |
| M07 Runtime aids | 4-gram LM, LRS2 text | External LM |  | ● Standard (Table 1 sets it against no-LM rows of Afouras et al.) |
| M08 Output | Grapheme-state units | Characters or subwords |  | ● Standard (Inherited.) |
| M09 Confirmation | None | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | None | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | LRS2 splits as released | Benchmark splits |  | ● Standard (Test-mixture pairing is judged under M12; LRS2 has no speaker labels (§4.1).) |
| M12 Evaluation | Interferer source and count unstated; no seeds | Stated-SNR test, one run | 54 of 89 | ▼ Behind (Barker and Shao 2007, Shao and Barker 2006 and Chao et al. 2016 state interferer source and test size; this paper states references, truncation and SNRs only.) |
| M13 Hardware & limits | No size, compute or latency | Not reported |  | ✕ Not reported (The integrated model is called compact against a more complex pipeline without figures.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes processing (M06) twice: a gated audio-visual front end inside one LF-MMI recogniser for two-talker mixtures, and a hybrid LF-MMI back end on LRS2; both are standard. Audio-visual fusion weights for a competing talker [[2]](#ref-2) and recognition from the mixture with lip features [[3]](#ref-3), which the authors cite, came first. Gating beats concatenation, 15.20% to 10.31% average WER (Table 3), with no seeds or variance, 24 against 15 TDNN-F layers (Fig. 2, inference) and no clean-test column. The lip-reading state-of-the-art claim fails: Table 1 lists Afouras et al. without their language model (49.8%); with it they report 48.3% [[4]](#ref-4) against 48.86% here. The test-interferer source and mixture count are unstated, unlike three earlier mixture studies (M12, behind); [later] work reaches 6.4% WER at -5 dB on LRS2 [[5]](#ref-5) against 14.22% here.

## Against the field, component by component

### M06 Processing: gated audio-visual fusion in an integrated recogniser

**Usual approach:** Of 89 AVSR decoders public before 2019-07 (pattern match, Appendix), 60 mention feature concatenation and 45 stream weighting; on reading, 4 were tested on mixtures, with concatenation [[3]](#ref-3), stream weights from audio-visual likelihoods [[2]](#ref-2), visual cues in fragment decoding [[6]](#ref-6) and a jointly trained enhancer [[7]](#ref-7). The paper gates AudioNet states (§3.1).

**State of the art:** [Later] (2025) AV-HuBERT fine-tuned on LRS2, VoxCeleb2 and AVYT (1449 h talking-face, 77 h silent-face) gives 6.4% and 2.8% WER at -5 and 10 dB with one interferer on LRS2 test, 2.1% clean, no LM stated [[5]](#ref-5); the best gated system here gives 14.22% and 7.55% with a 4-gram LM (Table 3).

The authors name Chao et al. as, "to the best of our knowledge, the only previous work in this direction" (§1); it is not: Shao and Barker set stream weights from an MLP on audio-visual likelihoods for two-talker mixtures, with a "small" gain over an audio-only estimator [[2]](#ref-2). What is new is learned feature-level gating on overlapped speech: 0 of 89 prior decoders mention gating with overlap (Appendix); gated fusion existed for clean large-vocabulary AVSR [[8]](#ref-8) and, from the same group, for disordered speech [[9]](#ref-9) ([concurrent], cited). At 0 dB concatenation takes the audio-only 52.45% to 16.25% and gating to 10.71% (34% relative, inference); at 10 dB V⊗A (9.05%) is worse than concatenation (8.69%). RecogNet shrinks from 15 to 12 or 9 layers (Fig. 2): the audio path stays at 15 to 18 layers, but the total rises from 15 to 24 (inference), with no parameter count. Integrated against pipelined is 10.31% against 10.92% (5.6% relative, inference); joint training, which the authors defer (§5), existed [[7]](#ref-7) and their [concurrent] follow-up uses it [[10]](#ref-10). Verdict: standard.

### M06 Processing: hybrid LF-MMI back end on LRS2

**Usual approach:** All 6 LRS2 decoders public before 2019-07 mention end-to-end objectives and a language model (pattern match, Appendix), e.g. [[4]](#ref-4) and [[11]](#ref-11). The paper uses a Kaldi TDNN with LF-MMI and a 4-gram LM (§4.1).

**State of the art:** [Later] (2025) Auto-AVSR, trained on LRS2, VoxCeleb2, LRS3 and AVSpeech, scores 1.7% WER on clean LRS2 test as re-evaluated by Nguyen et al., no LM stated [[5]](#ref-5), against 5.93% here (Table 1).

Table 1 takes the no-LM TM-seq2seq row (49.8, 10.5, 9.4); with its 26M-word LM it gives 48.3%, 9.7% and 8.5% (V, A, A+V) [[4]](#ref-4), against an LM of over 2 million words here. So 48.86% lip reading is not ahead, while audio (6.71%) and audio-visual (5.93%) beat those values and 7.0% from hybrid CTC/attention with an RNN-LM [[11]](#ref-11) (15% relative, inference). The authors credit sequence training (CE TDNN 8.95%, §4.2). Verdict: standard.

### M12 Evaluation: simulated two-talker test protocol

**Usual approach:** Of the 89 prior AVSR decoders (pattern match, Appendix), 54 mention stated-SNR tests and 5 run variability; 3 of the 4 tested on mixtures state the interferer source and test size: 2000 male-target, female-masker mixtures [[2]](#ref-2), 600 pairs per TMR in three speaker relations [[6]](#ref-6) and 540 test utterances at one equal-weight SNR [[3]](#ref-3). The paper states test-set references, truncation and four SNRs (§4.1), not the interferer source or mixture count.

**State of the art:** [Later] (2025) clean, one-interferer and two-interferer LRS2 tests in one table [[5]](#ref-5); the [concurrent] same-group study adds 1.2k replayed utterances and finds a gap of around 13% between simulated and replayed data for multi-channel audio-only systems [[10]](#ref-10).

Every test SNR is a training level (§4.1). Verdict: behind on reporting the test mixtures; the rule is met by three earlier read studies, the best being [[6]](#ref-6).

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
| M11 Reference construction | LRS2 splits as released | Benchmark splits | – | standard |
| M12 Evaluation | Interferer source and count unstated; no seeds | Stated SNR, mentions in 89 prior AVSR (pattern match 54) | [[5]](#ref-5) (2025): clean plus 1-2 interferers | behind |
| M13 Device and cost | No size, compute or latency | Not reported | – | not reported |

## Where the claims outrun the evidence

- Pipelines are said to need impractical parallel clean targets (§1), yet the integrated system trains on alignments of "the corresponding clean target speech" (§4.1).
- Gating "significantly" outperforms concatenation (§4.4) without seeds and with 9 more layers (Fig. 2, inference).

## What the field needs next

- M06: match parameter count between concatenation and gating, add a clean test, run three seeds.
- M06: train the integrated model without clean-target alignments.
- M12: release the test-mixture lists and add replayed speech, as [concurrent] work began [[10]](#ref-10).

## Questions for the authors

- Which split supplies test interferers, and do test programmes overlap with training?
- How many test mixtures per SNR, and how is AVE averaged?
- What are the parameter counts of the concatenation and gated systems?
- How do the gated systems score on clean test audio?

## Appendix: literature search

- Shared population for all topics. Inclusion rule: lip-reading, VSR and AVSR decoders named in title or ledger (short-ledger rows kept when the full text names a recogniser); surveys, datasets, perception, neuroimaging, education, enhancement or separation without own recognition, synthesis, talking-head, forgery, synchronisation and keyword-spotting studies removed by title and on reading; Audio-Visual Speech Fragment Decoding [[6]](#ref-6) and two enhancement studies with their own recogniser added on reading; versions merged; target excluded. Dated by first public month against 2020-01: prior before 2019-07, [concurrent] 2019-07 to 2020-07. 611 unique studies: prior 188, [concurrent] 29, date unresolved 4, [later] 390. AVSR subset 265 (prior 89, [concurrent] 7, [later] 169); LRS2 subset 120 (prior 6, [concurrent] 8, date unresolved 1, [later] 105). All design counts are full-text mention counts (pattern match, reference lists removed, upper bounds) with their denominators.
- M06, avsr-stream-fusion-and-weighting (published table, reused). Inclusion rule: AVSR decoders of the shared population, classified by overlapped or competing speech, feature concatenation, stream weighting or modality attention and gated fusion; overlap hits read for designs tested on mixtures. Ledger: 7,345 unique studies slot-filled for M06, 349 pattern match (published). Prior counts of 89: concatenation 60, stream weighting or attention 45, overlapped or competing speech 15 (4 tested on mixtures on reading: [[2]](#ref-2), [[6]](#ref-6), [[3]](#ref-3), [[7]](#ref-7)), gated fusion 1 (not on mixtures), gating with overlap 0, stream weighting with overlap 9 (1 on reading, [[2]](#ref-2)). [Concurrent] 7: overlap 3 (2 tested on mixtures, one [[10]](#ref-10)), gated fusion 3. Cited by the target, outside the population: [[8]](#ref-8). Read in full: [[2]](#ref-2), [[6]](#ref-6), [[3]](#ref-3), [[7]](#ref-7), [[10]](#ref-10), [[5]](#ref-5). Known-item recall 1.0 (published and this review, 4 seeds).
- M06, sentence-lipreading-sequence-objective (published table, reused). Inclusion rule: LRS2 decoders of the shared population, classified by end-to-end objective, hybrid HMM, LF-MMI or sequence training and a language-model statement; keyword spotting removed. Ledger: 7,345 unique studies slot-filled for M06, 633 pattern match (published). Prior counts of 6: end-to-end 6, language model 6, hybrid HMM 2 and LF-MMI or sequence training 2 (mentions). [Concurrent] 8: end-to-end 8, hybrid 2, LF-MMI or sequence training 1. Read in full: [[4]](#ref-4), [[11]](#ref-11), [[5]](#ref-5). Known-item recall 1.0 (published and this review, 3 seeds).
- M12, avsr-noise-and-run-variability-protocol (published table, reused). Inclusion rule: the same AVSR decoders, classified by stated-SNR tests, babble, overlapped speech, simulated-overlap wording, run variability or significance and a language-model statement; overlap and variability hits read. Ledger: 6,960 unique studies slot-filled for M12, 349 pattern match (published). Prior counts of 89: stated SNR 54, babble 36, overlapped speech 15 (4 on mixtures, 3 stating recipe and size on reading), simulated-overlap wording 2 (1 on reading), language model 15, run variability 5 (3 on reading). [Concurrent] 7: overlap 3, run variability 3, replayed overlap 1 ([[10]](#ref-10)). Read in full: [[2]](#ref-2), [[6]](#ref-6), [[3]](#ref-3), [[10]](#ref-10), [[5]](#ref-5). Known-item recall 1.0 (published and this review, 4 seeds).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yu, J., Zhang, S., Wu, J., Ghorbani, S., Wu, B., Kang, S., et al. “Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 6984-6988. doi:[10.1109/ICASSP40776.2020.9054127](https://doi.org/10.1109/ICASSP40776.2020.9054127). arXiv:[2001.01656](https://arxiv.org/abs/2001.01656). Target. [wiki: arxiv-2001.01656](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.01656/article.md)
2. <a id="ref-2"></a>Shao, X., Barker, J. “Audio-Visual Speech Recognition in the Presence of a Competing Speaker.” *Interspeech 2006 (ICSLP)*, 2006. doi:[10.21437/Interspeech.2006-380](https://doi.org/10.21437/Interspeech.2006-380). Prior; deciding prior for M06 (fusion weights driven by audio-visual likelihoods on two-talker mixtures) and M12 (test-mixture recipe). Not cited by the target. [wiki: isca-shao06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shao06_interspeech/article.md)
3. <a id="ref-3"></a>Chao, G., Chan, W., Lane, I. “Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments.” *Interspeech 2016*, 2016, 2120-2124. doi:[10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599). arXiv:[1906.05962](https://arxiv.org/abs/1906.05962). Prior; cited by the target as [23] (arXiv version); deciding prior for M06 and M12. [wiki: isca-chao16-spktarget](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16-spktarget/article.md) [wiki: isca-chao16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16_interspeech/article.md)
4. <a id="ref-4"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2022, 44(12), 8717-8727. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior (online 2018); cited by the target as [11]; source of the TM-CTC and TM-seq2seq rows of the target's Table 1 (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [wiki: doi-10.1109-tpami.2018.2889052](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)
5. <a id="ref-5"></a>Nguyen, T., Pham, N. Q., Waibel, A. “Cocktail-Party Audio-Visual Speech Recognition.” *Interspeech 2025*, 2025, 1828-1832. doi:[10.21437/Interspeech.2025-676](https://doi.org/10.21437/Interspeech.2025-676). arXiv:[2506.02178](https://arxiv.org/abs/2506.02178). Later; state of the art for M06 and M12 (LRS2 test with interfering speakers). [later] [wiki: arxiv-2506.02178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02178/article.md) [wiki: isca-nguyen25b-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b-cocktail/article.md) [wiki: isca-nguyen25b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b_interspeech/article.md)
6. <a id="ref-6"></a>Barker, J., Shao, X. “Audio-Visual Speech Fragment Decoding.” *Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/barker07_avsp.html> Prior; deciding prior for M06 (visual cues for separation inside the decoder) and M12 (test-mixture recipe). Not cited by the target. [wiki: isca-barker07-avsfd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07-avsfd/article.md)
7. <a id="ref-7"></a>Pasa, L., Morrone, G., Badino, L. “An Analysis of Speech Enhancement and Recognition Losses in Limited Resources Multi-Talker Single Channel Audio-Visual ASR.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020, 7309-7313. doi:[10.1109/ICASSP40776.2020.9054697](https://doi.org/10.1109/ICASSP40776.2020.9054697). arXiv:[1904.08248](https://arxiv.org/abs/1904.08248). Prior; audio-visual enhancement jointly optimised with recognition on speech mixtures (M06). Not cited by the target. [wiki: arxiv-1904.08248](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.08248/article.md)
8. <a id="ref-8"></a>Tao, F., Busso, C. “Gating Neural Network for Large Vocabulary Audiovisual Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2018, 26(7), 1290-1302. doi:[10.1109/TASLP.2018.2815268](https://doi.org/10.1109/TASLP.2018.2815268). Prior; cited by the target as [27]; described through the target’s citation (M06).
9. <a id="ref-9"></a>Liu, S., Hu, S., Wang, Y., Yu, J., Su, R., Liu, X., et al. “Exploiting Visual Features Using Bayesian Gated Neural Networks for Disordered Speech Recognition.” *Interspeech 2019*, 2019, 4120-4124. doi:[10.21437/Interspeech.2019-1536](https://doi.org/10.21437/Interspeech.2019-1536). [concurrent]; same group; cited by the target as [26]; gated audio-visual fusion for disordered speech (M06). [concurrent] [wiki: isca-liu19j-bayesianav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-liu19j-bayesianav/article.md)
10. <a id="ref-10"></a>Yu, J., Wu, B., Gu, R., Zhang, S., Chen, L., Xu, Y., et al. “Audio-Visual Multi-Channel Recognition of Overlapped Speech.” *Interspeech 2020*, 2020, 3496-3500. doi:[10.21437/Interspeech.2020-2346](https://doi.org/10.21437/Interspeech.2020-2346). arXiv:[2005.08571](https://arxiv.org/abs/2005.08571). [concurrent]; same group; jointly fine-tuned separation and recognition, replayed overlapped test set (M06, M12). [concurrent] [wiki: arxiv-2005.08571](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.08571/article.md) [wiki: isca-yu20f-avmc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yu20f-avmc/article.md) [wiki: isca-yu20f_avmcs](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yu20f_avmcs/article.md)
11. <a id="ref-11"></a>Petridis, S., Stafylakis, T., Ma, P., Tzimiropoulos, G., Pantic, M. “Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture.” *IEEE Spoken Language Technology Workshop (SLT)*, 2018, 513-520. doi:[10.1109/SLT.2018.8639643](https://doi.org/10.1109/SLT.2018.8639643). arXiv:[1810.00108](https://arxiv.org/abs/1810.00108). Prior; cited by the target as [30]; source of the CTC/Attention row of the target's Table 1 (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture) [wiki: arxiv-1810.00108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.00108/article.md) [wiki: doi-10.1109-slt.2018.8639643](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt.2018.8639643/article.md)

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
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)
- [`components/M06/sentence-lipreading-sequence-objective.csv`](../../components/M06/sentence-lipreading-sequence-objective.csv): M06 topic "sentence-lipreading-sequence-objective", every candidate paper with its decision (7345 slot-filled, 633 pattern match, usual design in 291, 6 read in full)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [ASR is all you need: cross-modal distillation for lip reading](../asr-is-all-you-need-cross-modal-distillation-for-lip-reading/) (2020). ASR-teacher labels (M02) replaced transcribed-data alignment targets; standard: LRS2 parity holds, but effects differ across datasets, one WER each, and distillation is not isolated.
- [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/) (2020). Face Cutout (M03) is ahead but untested on mouth crops; the face RoI (M05) is standard, as face and mouth were compared before; the GRID 2.9% claim relies on an LM.
- [Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers](../hearing-lips-improving-lip-reading-by-distilling-speech-recognizers/) (2020). Recognizer-to-lip-reader distillation (M02) is ahead of the prior record and repeats over two datasets and three teachers; the audio rationale is untested and the LRS2 state-of-the-art claim fails.
- [Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis](../learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis/) (2020). Lip2Wav's per-speaker natural corpus (M03) is ahead; its attention decoder (M06) is standard, since LipSound had one in 2019; two Table 2 baseline WERs match another recognizer's values.
- [Lipreading using Temporal Convolutional Networks](../lipreading-using-temporal-convolutional-networks/) (2020). Multi-scale TCN (M06) and variable-length cropping (M03) are standard: head and augmentation are not separated, no run counts, robustness comes from the cropping; 85.3% LRW trails 93.2% today.
- [Speech Prediction in Silent Videos using Variational Autoencoders](../speech-prediction-in-silent-videos-using-variational-autoencoders/) (2020). Variational autoencoder model for speech synthesis from silent lip video that models one-to-many ambiguity; on GRID reports STOI 0.724, ESTOI 0.540 and PESQ 1.932, leading Lip2Wav on ESTOI and PESQ.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

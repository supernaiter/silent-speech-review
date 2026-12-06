# Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition

George Papandreou, Athanassios Katsamanis, Vassilis Pitsikalis, Petros Maragos. IEEE Transactions on Audio, Speech, and Language Processing 17(3), 2009. [doi:10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515)

## Verdict

The paper [[1]](#ref-1) changes fusion (M06), adding each stream's per-frame feature uncertainty to the model variances, and visual speaker normalisation (M03). M06 is standard: no prior AVSR decoder of 53 names uncertainty compensation (pattern match 0, Appendix), but confidence-driven frame-level weights existed [[2]](#ref-2) and the mechanism is audio-only variance compensation [[3]](#ref-3) carried to two streams. The claim of highly adaptive fusion fails where it matters: over a tuned stream weight the gain is 2.3 WACC points with multi-stream HMMs and 0.6 with Product-HMMs, and at 0 and -5 dB the tuned audio weight is 0.0, which leaves the visual-only recogniser (§VI-C, Fig. 8). No adaptive-weight baseline is run, and only the audio is corrupted although face mistracking is the motivating case (§I, §VI-A). M03 is standard (mean normalisation named in 20 of 78 prior decoders, Appendix), and the AAM superiority claim rests on a visual-only comparison (§VI-B, Fig. 7). M12 is standard, with one defect: the enhancement model behind every audio uncertainty is trained on all CUAVE clean speech, test speakers included (§VI-B).

## Against the field, component by component

### M06 Processing: uncertainty-compensated stream likelihoods

**Usual approach:** Of 53 prior AVSR decoders, 23 name feature concatenation and 21 weighted multi-stream HMMs; 15 name reliability- or SNR-driven weights and none uncertainty compensation (pattern match, Appendix). One global weight is typical, about 80% audio on XM2VTS digits [[4]](#ref-4); Potamianos and Neti already set local exponents from stream confidence, trained on held-out data [[2]](#ref-2). The paper replaces that map with each stream's measurement covariance; weights emerge only under assumptions that "will typically not hold in practice" (§III-B).

**State of the art:** In 2026 UBG-Net puts aleatoric uncertainty into a Bayesian gate over pre-trained backbones: 5.2% WER on LRS2 with one interfering speaker at -5 dB against 6.4% for its baseline (Table 1) [[5]](#ref-5) [later]; corpus, noise and metric differ from CUAVE digits, so no gap is stated. Under 0 dB LRS3 babble the best same-recipe pair, 2.9% against 6.1%, uses concatenation [[6]](#ref-6) [later].

The authors credit audio-only uncertainty modelling [[3]](#ref-3) and multiband stream combination [[7]](#ref-7) and name their preliminary versions [[8]](#ref-8) [[9]](#ref-9) (§I); the [concurrent] alternative learns a reliability-to-weight map [[10]](#ref-10). Verdict: standard; the mechanism is new to AVSR (Appendix), but its benefit over one tuned weight is small (§VI-C).

### M03 Calibration: per-speaker AAM means

**Usual approach:** Of 78 prior lip-reading and AVSR decoders, 20 name feature or speaker mean normalisation and 7 MLLR or MAP; a speaker-specific mean inside an appearance model has 0 matches, and AAM is named in 7 against DCT in 32 and PCA in 33 (pattern match, Appendix). The paper subtracts each speaker's mean shape and texture from ten frames at 1-s spacing at the start of the recording (§V-A), crediting the idea for transform features (their ref. 44).

**State of the art:** In 2023 speaker-adaptive lip reading reached 90.45% on LRW-ID unseen speakers with 5 minutes of adaptation, against 87.91% unadapted [[11]](#ref-11) [later]; the paper reports no AAM without per-speaker means, so its normalisation gain is unmeasured.

The 83% against 71% WACC (Fig. 7) compares AAM with PCA, both with per-speaker means; no audio-visual run uses PCA. The EM for training under uncertain features (§IV) is not run; the authors cite "a further small improvement" from the MMSP paper (§VI-C). Verdict: standard.

### M12 Evaluation: babble on CUAVE digits, rotated folds

**Usual approach:** 41 of 53 prior AVSR decoders name additive noise at stated SNRs, 34 without a run-variability match; babble is named in 18, speaker rotation in 9, a held-out set in 7 (pattern match, Appendix). The paper exceeds this: six speaker-disjoint folds, one reserved for weight selection (§VI-A), per-fold gains (Fig. 9).

**State of the art:** In 2026 USR 2.0 reports mean and standard deviation over three random seeds [[12]](#ref-12) [later]; noise in both modalities was tested in 2007 [[13]](#ref-13).

The clean-speech model behind enhanced features and their uncertainty is "trained on all CUAVE database clean recordings" (§VI-B), while digit HMMs use 30 speakers per fold (§VI-A). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | CUAVE, 36 speakers, isolated digits | Voiced speech | – | standard |
| M02 Training-only supervision | Digit labels | Transcripts or labels | – | standard |
| M03 Training and adaptation | Per-speaker AAM means from ten initial frames | Mean normalisation named, among 78 prior (pattern match 20) | [[11]](#ref-11) 90.45% LRW-ID, 5 min adaptation (2023) | standard |
| M04 Use-time action | Voiced digits, offline | Voiced speech | – | standard |
| M05 Sensors | Microphone; camera, mouth RoI | Mouth RoI | – | standard |
| M06 Processing and decoding | Per-frame feature uncertainty added to stream variances | Concatenation (23) or weighted multi-stream HMM (21) of 53 prior (pattern match 23) | [[5]](#ref-5) 5.2% WER, LRS2, interferer, -5 dB (2026) | standard |
| M07 Lexicon and LM | Ten digits, no LM | Closed vocabulary | – | standard |
| M08 Output | Recognised digit | Words or classes | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | CUAVE labels | Corpus labels | – | standard |
| M12 Evaluation | Babble on test audio, 20 to -5 dB; six speaker folds | Stated SNRs, no variability (34 of 53 prior) (pattern match 34) | [[12]](#ref-12) three seeds (2026) | standard |
| M13 Device and cost | Studio video; no runtime | Rarely reported | – | standard |

## Where the claims outrun the evidence

- "Highly adaptive" fusion (Abstract): at 0 and -5 dB the selected audio weight is 0.0, and Fig. 9(b) resets it to 0.1 outside the selection protocol; the authors blame "an overestimation of the confidence" of the audio enhancement (§VI-C).
- "Consistent improvement" (§VI-C) is agreement over five folds, untested for significance (Fig. 9).
- The enhancement model sees the test speakers' clean speech (§VI-B), favouring every UC result.

## What the field needs next

- M06: uncertainty compensation against confidence-driven local weights [[2]](#ref-2) and a learned reliability map [[10]](#ref-10) on one corpus, with fold-level significance.
- M06 and M12: corrupted video, so the visual uncertainty is exercised, as in [[13]](#ref-13).
- M06 today: analytic variance compensation as a baseline for learned uncertainty gates on the LRS2 interfering-speaker protocol [[5]](#ref-5).

## Questions for the authors

- Did the enhancement GMM include each test fold's clean speech, and what changes without it?
- What are the per-SNR values behind Fig. 8?
- Does the AAM fitting covariance ever shift the visual weight on CUAVE?

## Appendix: literature search

- Dating and population: target first public 2009-02 (IEEE TASLP 17(3), current version published 2009-02-11); prior before 2008-08, [concurrent] 2008-08 to 2009-08, [later] after 2009-08. One shared population of lip-reading, VSR and AVSR decoders named in the title or the ledger slots, plus 12 decoders added on reading; surveys, datasets, perception, neuroimaging, enhancement or separation without recognition and synthesis removed; versions merged; target excluded. Full population 618 unique studies: 78 prior, 9 [concurrent], 528 [later], 3 date unresolved. AVSR subset 272 unique studies: 53 prior, 6 [concurrent], 212 [later], 1 date unresolved. Counts are full-text pattern matches with reference lists removed (mention counts, upper bounds). Same-group versions: ICSLP 2006 [[8]](#ref-8), MMSP 2007 [[9]](#ref-9), EUSIPCO 2006 (target ref. 8); a 2008 book chapter with the same title is [concurrent].
- M06, avsr-stream-fusion-and-weighting (published table, appended). Inclusion rule: AVSR decoders of the subset classified by multi-stream or coupled HMMs, stream weights, automatic or adaptive weighting, reliability- or SNR-driven weights, uncertainty compensation of the likelihood, and feature concatenation; the authors' own preliminary versions are versions. Ledger counts: 7,345 unique studies slot-filled for M06; 349 unique AVSR studies pattern match in the published table. Prior (53): feature concatenation 23; multi-stream HMM or stream weights 21; automatic or adaptive weighting 12; reliability-, confidence- or SNR-driven weights 15; uncertainty compensation 0. [Concurrent] (6): uncertainty compensation 0; neural reliability-to-weight mapping [[10]](#ref-10). Uncertainty-compensation pattern across all 7,388 unique studies with text: 31 matches, none first public before the target. Further prior adaptive-weight AVSR designs cited by the target: Rogozan and Deleglise 1998, Glotin et al. 2001, Heckmann et al. 2002 (target refs. 30 to 32); antecedents outside AVSR cited by the target: [[3]](#ref-3), [[7]](#ref-7). Read in full: [[2]](#ref-2), [[4]](#ref-4) (prior); [[10]](#ref-10) ([concurrent]); [[5]](#ref-5), [[6]](#ref-6) (state of the art). Known-item recall 1.0 (4 of 4 prior AVSR stream-weighting decoders).
- M03, visual-speech-speaker-adaptation (published table, appended). Inclusion rule: lip-reading and AVSR decoders of the full population classified by feature or speaker mean normalisation, MLLR or MAP, speaker adaptation named, and a speaker-specific mean inside an appearance model; AAM, DCT and PCA front ends counted alongside. Ledger counts: 1,526 unique studies slot-filled for M03; 76 unique studies pattern match in the published table. Prior (78): mean normalisation 20, MLLR or MAP 7, speaker adaptation named 8, speaker-specific appearance-model mean 0; PCA 33, DCT 32, AAM 7. [Concurrent] (9): mean normalisation 6, AAM 1. State of the art read: [[11]](#ref-11). Known-item recall 1.0 (published table).
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: the AVSR subset classified by additive noise at stated SNRs, babble, run variability or significance testing, speaker rotation, a held-out or development set, and degraded or occluded video. Ledger counts: 6,960 unique studies slot-filled for M12; 349 unique AVSR studies pattern match in the published table. Prior (53): stated SNR 41 (34 without a variability match), babble 18, run variability 9, speaker rotation 9, held-out set 7, degraded or occluded video 13 hits; noise in both modalities on reading [[13]](#ref-13). [Concurrent] (6): stated SNR 4, babble 2. Read: [[13]](#ref-13) (prior); [[12]](#ref-12) (state of the art). Known-item recall 1.0 (published table).

## References

Numbered by first citation. BibTeX in the same order and keys: [adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn.bib](adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn.bib).

1. <a id="ref-1"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423-435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). Target. [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)
2. <a id="ref-2"></a>Potamianos, G., Neti, C. “Stream confidence estimation for audio-visual speech recognition.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 3, 746-749. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; deciding prior for M06 (local stream exponents from stream confidence, trained on held-out data). [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
3. <a id="ref-3"></a>Deng, L., Droppo, J., Acero, A. “Dynamic compensation of HMM variances using the feature enhancement uncertainty computed from a parametric model of speech distortion.” *IEEE Transactions on Speech and Audio Processing*, 2005, 13(3), 412-421. doi:[10.1109/TSA.2005.845814](https://doi.org/10.1109/TSA.2005.845814). Prior; audio-only variance compensation that the target extends (target ref. [14]).
4. <a id="ref-4"></a>Dean, D., Lucey, P., Sridharan, S., Wark, T. “Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition.” *Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/dean07_avsp.html> Prior; one global stream weight varied on XM2VTS digits (M06). [wiki: isca-dean07-mshmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dean07-mshmm/article.md)
5. <a id="ref-5"></a>Fu, J., Chen, H., Guo, W., Zhang, Z., Li, K., Gao, P. “UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition.” *arXiv*, 2026. arXiv:[2607.06892](https://arxiv.org/abs/2607.06892). State of the art for M06 (uncertainty-aware gating; LRS2 with interfering speakers). [later] [wiki: arxiv-2607.06892](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.06892/article.md) [wiki: arxiv-2607-06892-ubgnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-06892-ubgnet/article.md) [wiki: arxiv-2607.06892-ubgnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.06892-ubgnet/article.md)
6. <a id="ref-6"></a>Serdyuk, D., Braga, O., Siohan, O. “Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video.” *Interspeech 2022*, 2022, 2833-2837. doi:[10.21437/Interspeech.2022-10920](https://doi.org/10.21437/Interspeech.2022-10920). arXiv:[2201.10439](https://arxiv.org/abs/2201.10439). Babble 0 dB LRS3 pair, 2.9% audio-visual against 6.1% audio-only, concatenation fusion (M06). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video) [wiki: arxiv-2201.10439](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.10439/article.md) [wiki: isca-serdyuk22-videofrontend](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22-videofrontend/article.md) [wiki: isca-serdyuk22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22_interspeech/article.md)
7. <a id="ref-7"></a>Morris, A., Hagen, A., Glotin, H., Bourlard, H. “Multi-stream adaptive evidence combination for noise robust ASR.” *Speech Communication*, 2001, 34, 25-40. doi:[10.1016/S0167-6393(00)00044-3](https://doi.org/10.1016/S0167-6393(00)00044-3). Prior; multiband multi-stream combination credited by the target (ref. [16]).
8. <a id="ref-8"></a>Pitsikalis, V., Katsamanis, A., Papandreou, G., Maragos, P. “Adaptive multimodal fusion by uncertainty compensation.” *Interspeech 2006 (ICSLP)*, 2006, 2458-2461. doi:[10.21437/Interspeech.2006-616](https://doi.org/10.21437/Interspeech.2006-616). Same authors; preliminary version of the target (target Sec. I, ref. [9]).
9. <a id="ref-9"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Multimodal Fusion and Learning with Uncertain Features Applied to Audiovisual Speech Recognition.” *IEEE 9th Workshop on Multimedia Signal Processing (MMSP 2007)*, 2007, 264-267. doi:[10.1109/MMSP.2007.4412868](https://doi.org/10.1109/MMSP.2007.4412868). Same authors; preliminary version of the target with uncertainty-aware training (target refs. [10]).
10. <a id="ref-10"></a>Lee, J., Park, C. H. “Adaptive Decision Fusion for Audio-Visual Speech Recognition.” *Speech Recognition (InTech)*, 2008. doi:[10.5772/6364](https://doi.org/10.5772/6364). Neural-network mapping of stream reliabilities to an integration weight (M06). [concurrent] [wiki: doi-10.5772-6364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5772-6364/article.md)
11. <a id="ref-11"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). State of the art for M03 (speaker adaptation of lip readers). [later] [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
12. <a id="ref-12"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Protocol yardstick for M12 (three random seeds). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
13. <a id="ref-13"></a>Seymour, R., Stewart, D., Ming, J. “Audio-Visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors.” *Interspeech*, 2007, 654-657. doi:[10.21437/Interspeech.2007-282](https://doi.org/10.21437/Interspeech.2007-282). Prior; tests with noise in both modalities (M12). [wiki: isca-seymour07-mwsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour07-mwsp/article.md) [wiki: isca-seymour07_mwsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour07_mwsp/article.md)

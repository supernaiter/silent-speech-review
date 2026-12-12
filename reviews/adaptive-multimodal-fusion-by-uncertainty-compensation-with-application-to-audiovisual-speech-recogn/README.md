# Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition

George Papandreou, Athanassios Katsamanis, Vassilis Pitsikalis, Petros Maragos. IEEE Transactions on Audio, Speech, and Language Processing 17(3), 2009. [doi:10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | CUAVE, 36 speakers, isolated digits | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Digit labels | Transcripts or labels |  | ● Standard (Unchanged.) |
| M03 Train / calibrate | Per-speaker AAM means from ten initial frames | Mean normalisation outside cepstral, among 78 prior | 16 of 78 | ● Standard (No run without it.) |
| M04 Use-time act | Voiced digits, offline | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Microphone; camera, mouth RoI | Mouth RoI |  | ● Standard (Unchanged.) |
| M06 Decoding | Per-frame feature uncertainty added to stream variances | Concatenation (23) or weighted multi-stream HMM (21) of 53 prior from other groups | 23 of 53 | ● Standard (Same-group design since 2006; gain over per-SNR tuned weights 2.3 / 0.6 WACC points.) |
| M07 Runtime aids | Ten digits, no LM | Closed vocabulary |  | ● Standard (Unchanged.) |
| M08 Output | Recognised digit | Words or classes |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | CUAVE labels | Corpus labels |  | ● Standard (Corpus labels used as given.) |
| M12 Evaluation | Babble on test audio, 20 to -5 dB; six speaker folds | Stated SNRs, no variability (34 of 53 prior) | 34 of 53 | ● Standard (Enhancement model saw clean test utterances.) |
| M13 Hardware & limits | Studio video; no runtime | Rarely reported |  | ● Standard (Unchanged.) |

</details>

## Verdict

The paper [[1]](#ref-1) changes fusion (M06), adding each stream's per-frame feature uncertainty to the model variances, and visual speaker normalisation (M03). M06 is standard: 0 of 53 prior AVSR decoders from other groups name uncertainty compensation (Appendix), but the design is the authors' own since 2006-09 [[2]](#ref-2) and carries audio-only variance compensation [[3]](#ref-3) to two streams. Over weights tuned per SNR level with the test SNR known, the gain is 2.3 WACC points (19.4% relative WER reduction) with multi-stream HMMs and 0.6 with Product-HMMs; highly adaptive fusion is not shown below 5 dB, where the tuned audio weight is 0.0 and only the visual stream remains (§VI-C, Fig. 8). No adaptive-weight baseline is run, and only the audio is corrupted although face mistracking is the motivating case (§I, §VI-A). M03 is standard (non-acoustic mean normalisation named in at most 16 of 78 prior decoders, Appendix), and the AAM superiority claim rests on a visual-only comparison (§VI-B, Fig. 7). M12 is standard; the enhancement model behind every audio feature and uncertainty is trained on all CUAVE clean recordings, the clean test utterances included (§VI-B).

## Against the field, component by component

### M06 Processing: uncertainty-compensated stream likelihoods

**Usual approach:** Of 53 prior AVSR decoders from other groups, 23 name feature concatenation and 21 weighted multi-stream HMMs; 15 name reliability- or SNR-driven weights and none uncertainty compensation (Appendix). Weights are usually tuned per condition on held-out data and then fixed, as the authors note (§III-A); Dean et al. find about 80% audio best on XM2VTS digits [[4]](#ref-4). Potamianos and Neti already set local exponents from stream confidence [[5]](#ref-5).

**State of the art:** In 2026 UBG-Net puts aleatoric uncertainty into a Bayesian gate over pre-trained backbones: 5.2% WER on LRS2 with one interfering speaker at -5 dB against 6.4% for its baseline (Table 1) [[6]](#ref-6) [later]; corpus, noise and metric differ from CUAVE digits, so no gap is stated. A system trained on large-scale YouTube data reaches 2.9% audio-visual against 6.1% audio-only WER on LRS3 at 0 dB babble with concatenation [[7]](#ref-7) [later].

The authors credit audio-only uncertainty modelling [[3]](#ref-3) and multiband stream combination [[8]](#ref-8) and call their earlier papers [[2]](#ref-2) [[9]](#ref-9) a preliminary version (§I); the [concurrent] alternative learns a reliability-to-weight map [[10]](#ref-10). Verdict: standard; the mechanism dates from the authors' 2006 paper.

### M03 Calibration: per-speaker AAM means

**Usual approach:** Of 78 prior lip-reading and AVSR decoders, at most 16 name feature or speaker mean normalisation outside cepstral normalisation and 7 MLLR or MAP; a speaker-specific mean inside an appearance model has 0 matches (Appendix). The paper subtracts each speaker's mean shape and texture from ten frames at 1-s spacing at the start of the recording (§V-A; their ref. 44).

**State of the art:** In 2023 speaker-adaptive lip reading reached 90.45% on LRW-ID unseen speakers with 5 minutes of adaptation, against 87.91% unadapted (Table 4) [[11]](#ref-11) [later]; the paper reports no AAM without per-speaker means, so its normalisation gain is unmeasured, as the authors concede, deferring the comparison (§V-A).

The 83% against 71% WACC (Fig. 7) compares AAM with PCA, both with per-speaker means; no audio-visual run uses PCA. Verdict: standard.

### M12 Evaluation: babble on CUAVE digits, rotated folds

**Usual approach:** 41 of 53 prior AVSR decoders name additive noise at stated SNRs, 34 without a run-variability match; babble is named in 18, speaker rotation in 9, a held-out set in 7 (Appendix). The paper exceeds this: six speaker-disjoint folds, one reserved for weight selection (§VI-A), per-fold gains (Fig. 9).

**State of the art:** In 2026 USR 2.0 reports mean and SD over three seeds only for its 50-epoch low-resource runs (App. Table 13), seed rather than speaker variance [[12]](#ref-12) [later].

Noise in both modalities was tested before [[13]](#ref-13). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | CUAVE, 36 speakers, isolated digits | Voiced speech | – | standard |
| M02 Training-only supervision | Digit labels | Transcripts or labels | – | standard |
| M03 Training and adaptation | Per-speaker AAM means from ten initial frames | Mean normalisation outside cepstral, among 78 prior (16) | [[11]](#ref-11) 90.45% LRW-ID, 5 min adaptation (2023) | standard |
| M04 Use-time action | Voiced digits, offline | Voiced speech | – | standard |
| M05 Sensors | Microphone; camera, mouth RoI | Mouth RoI | – | standard |
| M06 Processing and decoding | Per-frame feature uncertainty added to stream variances | Concatenation (23) or weighted multi-stream HMM (21) of 53 prior from other groups (23) | [[6]](#ref-6) 5.2% WER, LRS2, interferer, -5 dB (2026) | standard |
| M07 Lexicon and LM | Ten digits, no LM | Closed vocabulary | – | standard |
| M08 Output | Recognised digit | Words or classes | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | CUAVE labels | Corpus labels | – | standard |
| M12 Evaluation | Babble on test audio, 20 to -5 dB; six speaker folds | Stated SNRs, no variability (34 of 53 prior) (34) | [[12]](#ref-12) seed SD, low-resource runs only (2026) | standard |
| M13 Device and cost | Studio video; no runtime | Rarely reported | – | standard |

## Where the claims outrun the evidence

- "Highly adaptive" fusion (Abstract): at 0 and -5 dB the selected audio weight is 0.0, and Fig. 9(b) resets it to 0.1 outside the selection protocol; the authors blame "an overestimation of the confidence" of the audio enhancement (§VI-C).
- "Consistent improvement" (§VI-C) is agreement over five folds; the paper cites significance-testing work but runs no test (§VI-C, Fig. 9).
- The enhancement GMM, "trained on all CUAVE database clean recordings" (§VI-B), saw the clean audio of the test utterances (§VI-A), inflating every enhanced-audio result, baselines included (§VI-C); its effect on the UC gain is unmeasured.

## What the field needs next

- M06: uncertainty compensation against confidence-driven local weights [[5]](#ref-5) and a learned reliability map [[10]](#ref-10) on one corpus, with fold-level significance.
- M06 and M12: corrupted video, so the visual uncertainty is exercised, as in [[13]](#ref-13).
- M06 today: analytic variance compensation as a baseline for learned uncertainty gates [[6]](#ref-6).

## Questions for the authors

- What changes when the enhancement GMM excludes each test fold's clean recordings?
- What are the per-SNR values behind Fig. 8?
- Does the 2.3-point AV-W-UC gain average the 0.0 or the 0.1 audio weight at 0 and -5 dB?

## Appendix: literature search

- Dating and population: target first public 2009-02 (IEEE TASLP 17(3), current version published 2009-02-11); prior before 2008-08, [concurrent] 2008-08 to 2009-08, [later] after 2009-08. One shared population of lip-reading, VSR and AVSR decoders named in the title or the ledger slots, plus 12 decoders added on reading; surveys, datasets, perception, neuroimaging, enhancement or separation without recognition and synthesis removed; versions merged; target excluded. Full population 618 unique studies: 78 prior, 9 [concurrent], 528 [later], 3 date unresolved. AVSR subset 272 unique studies: 53 prior, 6 [concurrent], 212 [later], 1 date unresolved. Counts are full-text pattern matches with reference lists removed (mention counts, upper bounds). Same-group priors: ICSLP 2006 [[2]](#ref-2) (uncertainty-compensated multi-stream and Product-HMM fusion, CUAVE babble at 0 to 10 dB, MFCC audio), EUSIPCO 2006 (target ref. 8), MMSP 2007 [[9]](#ref-9) (training under uncertainty); a 2008 book chapter with the same title (doi:10.1007/978-0-387-76316-3_4, 2008-09) is [concurrent].
- M06, avsr-stream-fusion-and-weighting (published table, appended). Inclusion rule: AVSR decoders of the subset classified by multi-stream or coupled HMMs, stream weights, automatic or adaptive weighting, reliability- or SNR-driven weights, uncertainty compensation of the likelihood, and feature concatenation; the authors' own earlier papers are same-group priors. Ledger counts: 7,345 unique studies slot-filled for M06; 349 unique AVSR studies pattern match in the published table. Prior (53, other groups): feature concatenation 23; multi-stream HMM or stream weights 21; automatic or adaptive weighting 12; reliability-, confidence- or SNR-driven weights 15; uncertainty compensation 0. Same-group priors: 3. [Concurrent] (6): uncertainty compensation 0; neural reliability-to-weight mapping [[10]](#ref-10). Uncertainty-compensation pattern across all 7,388 unique studies with text: 31 matches, none first public before the target. Related prior designs: missing-data likelihoods in AV fragment decoding [[14]](#ref-14); Yoma's audio-only uncertainty-weighted Viterbi (target refs. 13, 15, 17); adaptive-weight AVSR by Rogozan and Deleglise 1998, Glotin et al. 2001, Heckmann et al. 2002 (target refs. 30 to 32); antecedents outside AVSR: [[3]](#ref-3), [[8]](#ref-8). Read in full: [[5]](#ref-5), [[4]](#ref-4), [[14]](#ref-14), [[2]](#ref-2) (prior); [[10]](#ref-10) ([concurrent]); [[6]](#ref-6), [[7]](#ref-7) (state of the art). Known-item recall 1.0 (4 of 4 prior AVSR stream-weighting decoders).
- M03, visual-speech-speaker-adaptation (published table, appended). Inclusion rule: lip-reading and AVSR decoders of the full population classified by feature or speaker mean normalisation, MLLR or MAP, speaker adaptation named, and a speaker-specific mean inside an appearance model; AAM, DCT and PCA front ends counted alongside. Ledger counts: 1,526 unique studies slot-filled for M03; 76 unique studies pattern match in the published table. Prior (78): mean normalisation 20 with cepstral matches, at most 16 without; MLLR or MAP 7, speaker adaptation named 8, speaker-specific appearance-model mean 0; PCA 33, DCT 32, AAM 7. [Concurrent] (9): mean normalisation 4 without cepstral matches, AAM 1. State of the art read: [[11]](#ref-11). Known-item recall 1.0 (published table).
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: the AVSR subset classified by additive noise at stated SNRs, babble, run variability or significance testing, speaker rotation, a held-out or development set, and degraded or occluded video. Ledger counts: 6,960 unique studies slot-filled for M12; 349 unique AVSR studies pattern match in the published table. Prior (53): stated SNR 41 (34 without a variability match), babble 18, run variability 9, speaker rotation 9, held-out set 7, degraded or occluded video 13 hits; noise in both modalities on reading [[13]](#ref-13). [Concurrent] (6): stated SNR 4, babble 2. Read: [[13]](#ref-13) (prior); [[12]](#ref-12) (state of the art). Known-item recall 1.0 (published table).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423-435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). Target. [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)
2. <a id="ref-2"></a>Pitsikalis, V., Katsamanis, A., Papandreou, G., Maragos, P. “Adaptive multimodal fusion by uncertainty compensation.” *Interspeech 2006 (ICSLP)*, 2006, 2458-2461. doi:[10.21437/Interspeech.2006-616](https://doi.org/10.21437/Interspeech.2006-616). Same-group prior (2006-09): uncertainty-compensated multi-stream and Product-HMM fusion on CUAVE babble with MFCC audio; the target calls it a preliminary version (Sec. I, ref. [9]).
3. <a id="ref-3"></a>Deng, L., Droppo, J., Acero, A. “Dynamic compensation of HMM variances using the feature enhancement uncertainty computed from a parametric model of speech distortion.” *IEEE Transactions on Speech and Audio Processing*, 2005, 13(3), 412-421. doi:[10.1109/TSA.2005.845814](https://doi.org/10.1109/TSA.2005.845814). Prior; audio-only variance compensation that the target extends (target ref. [14]).
4. <a id="ref-4"></a>Dean, D., Lucey, P., Sridharan, S., Wark, T. “Weighting and Normalisation of Synchronous HMMs for Audio-Visual Speech Recognition.” *Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/dean07_avsp.html> Prior; one global stream weight varied on XM2VTS digits (M06). [wiki: isca-dean07-mshmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dean07-mshmm/article.md)
5. <a id="ref-5"></a>Potamianos, G., Neti, C. “Stream confidence estimation for audio-visual speech recognition.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 3, 746-749. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; deciding prior for M06 (local stream exponents from stream confidence, trained on held-out data). [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
6. <a id="ref-6"></a>Fu, J., Chen, H., Guo, W., Zhang, Z., Li, K., Gao, P. “UBG-Net: An Uncertainty-aware Bayesian Gating Network for Robust Audio-Visual Speech Recognition.” *arXiv*, 2026. arXiv:[2607.06892](https://arxiv.org/abs/2607.06892). State of the art for M06 (uncertainty-aware gating; LRS2 with interfering speakers). [later] [wiki: arxiv-2607.06892](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.06892/article.md) [wiki: arxiv-2607-06892-ubgnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-06892-ubgnet/article.md) [wiki: arxiv-2607.06892-ubgnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.06892-ubgnet/article.md)
7. <a id="ref-7"></a>Serdyuk, D., Braga, O., Siohan, O. “Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video.” *Interspeech 2022*, 2022, 2833-2837. doi:[10.21437/Interspeech.2022-10920](https://doi.org/10.21437/Interspeech.2022-10920). arXiv:[2201.10439](https://arxiv.org/abs/2201.10439). Babble 0 dB LRS3 pair, 2.9% audio-visual against 6.1% audio-only, concatenation fusion (M06). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video) [wiki: arxiv-2201.10439](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.10439/article.md) [wiki: isca-serdyuk22-videofrontend](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22-videofrontend/article.md) [wiki: isca-serdyuk22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22_interspeech/article.md)
8. <a id="ref-8"></a>Morris, A., Hagen, A., Glotin, H., Bourlard, H. “Multi-stream adaptive evidence combination for noise robust ASR.” *Speech Communication*, 2001, 34, 25-40. doi:[10.1016/S0167-6393(00)00044-3](https://doi.org/10.1016/S0167-6393(00)00044-3). Prior; multiband multi-stream combination credited by the target (ref. [16]).
9. <a id="ref-9"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Multimodal Fusion and Learning with Uncertain Features Applied to Audiovisual Speech Recognition.” *IEEE 9th Workshop on Multimedia Signal Processing (MMSP 2007)*, 2007, 264-267. doi:[10.1109/MMSP.2007.4412868](https://doi.org/10.1109/MMSP.2007.4412868). Same-group prior (2007-10): adds training under uncertain features; the target cites it for a further small improvement (refs. [10]).
10. <a id="ref-10"></a>Lee, J., Park, C. H. “Adaptive Decision Fusion for Audio-Visual Speech Recognition.” *Speech Recognition (InTech)*, 2008. doi:[10.5772/6364](https://doi.org/10.5772/6364). Neural-network mapping of stream reliabilities to an integration weight (M06). [concurrent] [wiki: doi-10.5772-6364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5772-6364/article.md)
11. <a id="ref-11"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). State of the art for M03 (speaker adaptation of lip readers). [later] [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
12. <a id="ref-12"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Protocol yardstick for M12 (three random seeds). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
13. <a id="ref-13"></a>Seymour, R., Stewart, D., Ming, J. “Audio-Visual Integration for Robust Speech Recognition Using Maximum Weighted Stream Posteriors.” *Interspeech*, 2007, 654-657. doi:[10.21437/Interspeech.2007-282](https://doi.org/10.21437/Interspeech.2007-282). Prior; tests with noise in both modalities (M12). [wiki: isca-seymour07-mwsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour07-mwsp/article.md) [wiki: isca-seymour07_mwsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-seymour07_mwsp/article.md)
14. <a id="ref-14"></a>Barker, J., Shao, X. “Audio-Visual Speech Fragment Decoding.” *Auditory-Visual Speech Processing (AVSP 2007)*, 2007, paper L5-2. <https://www.isca-archive.org/avsp_2007/barker07_avsp.html> Prior; missing-data likelihoods with clean-speech HMMs inside an AV decoder (M06). [wiki: isca-barker07-avsfd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07-avsfd/article.md) [wiki: isca-barker07_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07_avsp/article.md)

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
- [`components/M03/visual-speech-speaker-adaptation.csv`](../../components/M03/visual-speech-speaker-adaptation.csv): M03 topic "visual-speech-speaker-adaptation", every candidate paper with its decision (1526 slot-filled, 76 pattern match, usual design in 19, 3 read in full)
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Lip & face video

- [Comparison of human and machine-based lip-reading](../comparison-of-human-and-machine-based-lip-reading/) (2009). Machine beat untrained viewers on six silent letters only with shape-only displays (74% vs 43%), on talkers it had trained on; with real video the gap was 3.6 points and not significant.
- [Information Theoretic Feature Extraction for Audio-Visual Speech Recognition](../information-theoretic-feature-extraction-for-audio-visual-speech-recognition/) (2009). Its 92.0% connected-digit accuracy at 10 dB babble noise has no matched comparison; the redundancy-aware selection comes from the authors' 2007 paper, which this article extends.
- [Multistream Articulatory Feature-Based Models for Visual Speech Recognition](../multistream-articulatory-feature-based-models-for-visual-speech-recognition/) (2009). Beats the authors’ own 2005 results on the same data (rank 125.6 vs 149.4; 79% vs 65.8%), via a teeth feature and retrained classifiers; one or two speakers, no tests.
- [Voice activity detection based on fusion of audio and visual information](../voice-activity-detection-based-on-fusion-of-audio-and-visual-information/) (2009). No shared measure: 4.7% clean and 8.0% at 0 dB detection error on its own corpus, but weights were tuned on test results and the fusion ranking shifts with noise and confounds features.
- [A robust audio-visual speech recognition using audio-visual voice activity detection](../a-robust-audio-visual-speech-recognition-using-audio-visual-voice-activity-detection/) (2010). No shared measure: an audio-visual speech detector before audio-visual digit recognition adds 3.3 and 1.4 points at 5 dB, but the pairing existed in 2009 and the gains carry no spread or test.
- [A Study of Influence of Word Lip Reading by Change of Frame Rate](../a-study-of-influence-of-word-lip-reading-by-change-of-frame-rate/) (2010). No shared measure: 94.6% on its own 25-word Japanese corpus with 60 fps video, 90% or more at matched rates down to 10 fps; its claim that test frame rate matters more may stem from the matcher.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

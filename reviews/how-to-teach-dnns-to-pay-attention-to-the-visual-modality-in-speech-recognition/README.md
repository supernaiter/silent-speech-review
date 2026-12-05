# How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition

George Sterpu, Christian Saam, Naomi Harte. IEEE/ACM Transactions on Audio, Speech, and Language Processing 28:1052-1064, 2020. [doi:10.1109/TASLP.2020.2980436](https://doi.org/10.1109/TASLP.2020.2980436) · [arXiv:2004.08250](https://arxiv.org/abs/2004.08250)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech video | Voiced video |  | ● Standard (TCD-TIMIT and LRS2, as in AVSR benchmark practice.) |
| M02 Teacher signal | Action-unit regression (AU25, AU26) | No visual auxiliary target | 84 of 85 | ▲ Ahead (No prior AVSR or lip-reading decoder regresses action units; earlier visual-stream targets use other target types; gain holds over five LRS2 runs and in AV Cat, absent for AV Align on TCD-TIMIT SD; no control isolates the action units.) |
| M03 Train / calibrate | Noise curriculum, no pre-training | Supervised, noise-augmented |  | ● Standard (Curriculum from the authors' 2018 AV Align study.) |
| M04 Use-time act | Noisy speech with lip video | Overt speech |  | ● Standard (Benchmark practice.) |
| M05 Sensing | Log-mel audio; 36x36 RGB lip crops | Mic plus camera |  | ● Standard (Low-resolution crops; frame rates not stated.) |
| M06 Decoding | AV Align cross-modal attention | Feature concatenation | 55 of 85 | ● Standard (Design from the authors' 2018 paper; its earlier LRS2 failure was public and the authors concede it; fusion variants not significant.) |
| M07 Runtime aids | No external LM; beam 10 | Mixed |  | ● Standard (The paper treats external LMs as a confound; the code configures none.) |
| M08 Output | Characters | Characters or subwords |  | ● Standard (Benchmark practice.) |
| M09 Confirmation | None | Offline |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None | Offline |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | TCD-TIMIT splits; LRS2 test | Benchmark splits |  | ● Standard (Stated 1,222 LRS2 test sentences differ from the 1,100-ID released list.) |
| M12 Evaluation | Five runs; one noise type, seen in training | Stated-SNR tests, no run variability | 47 of 85 | ● Standard (Repetition above field practice; matched noise and test-set selection below it.) |
| M13 Hardware & limits | No runtime or size figures | Rarely reported |  | ● Standard (Offline benchmark.) |

</details>

## Verdict

The paper changes training-only supervision (M02): two lip action units estimated by OpenFace are regressed from the visual encoder as an auxiliary loss [[1]](#ref-1); earlier visual-stream targets exist, but no prior AVSR or lip-reading decoder regresses action units (Appendix). Against the same model without the loss, the gain holds over five LRS2 runs (§IV-D.3), carries to AV Cat (§IV-H) and the [concurrent] Transformer [[2]](#ref-2), is clearest in noise and absent for AV Align on TCD-TIMIT SD (§IV-D.1), though test-set scoring in the released code (M12) weakens these runs. So the design is ahead; no control swaps action units for another visual target or word-level pre-training [[3]](#ref-3). LRS2 stays weak in absolute terms: 15.57% CER clean [[2]](#ref-2) against 3.6% for a pre-trained system with a language model [[3]](#ref-3), audio baselines 16.38% and 4.4%, so "a fraction of the training data" (§V) compares gains over very different baselines. The fusion (M06), the authors' 2018 AV Align [[4]](#ref-4), is standard; its earlier LRS2 failure is conceded (§I) and was reproduced on Mandarin [[5]](#ref-5). Evaluation (M12) is standard: five runs beat field practice, but one noise type is trained and tested at equal SNRs.

## Against the field, component by component

### M02 Training-only supervision: action-unit regression

**Usual approach:** 84 of 85 prior AVSR decoders put no auxiliary target on the visual stream (pattern match complement, Appendix); am-LSTM adds class-label losses to speed convergence [[6]](#ref-6). Other visual-stream targets: acoustic-feature reconstruction (§II-b, [[7]](#ref-7)), cross-modal reconstruction [[8]](#ref-8), an adversarial speaker loss [[9]](#ref-9). New is the target type, action units (AU25, AU26, §III-B). LRS2 systems used word-level pre-training [[3]](#ref-3), [[10]](#ref-10) and babble [[10]](#ref-10).

**State of the art:** Of 164 [later] AVSR studies only the authors' group trains with action units (Appendix). With 30 h of labelled LRS3, USR 2.0 (2026) reaches 2.2% AV WER from unlabelled video [[11]](#ref-11); low-label AVSR now leans on unlabelled data, not targets from an external face model.

The [concurrent] Transformer matches audio without the loss (13.06% against 13.65% CER), with it 12.08% [[2]](#ref-2). For AV Align on TCD-TIMIT the loss gives no mean gain (SD, §IV-D.1; SI, §IV-D.2, where the authors report lower variance); for AV Cat on TCD-TIMIT SD it does (§IV-H). Verdict: ahead.

### M06 Processing: cross-modal attention fusion

**Usual approach:** 55 of 85 prior AVSR decoders mention feature concatenation and 3 use one decoder attention per modality, like WLAS [[12]](#ref-12); the 3 cross-modal attention hits are no designs (Appendix); gating is older [[13]](#ref-13). AV Align is from 2018 [[4]](#ref-4); the new variants are insignificant (§IV-G).

**State of the art:** Serdyuk et al. (2022) reach 2.9% LRS3 WER with video against 6.1% audio-only under 0 dB babble [[14]](#ref-14); Whisper-Flamingo lists 1.9% for another system [[15]](#ref-15). The paper's 0 dB gain is 26.7% (inference, [[2]](#ref-2)), on another corpus, noise and metric.

AV Align scored 14.1% against 14.3% CER audio-only on LRS2 [[3]](#ref-3); on Mandarin broadcast speech in white noise, 19.21% against 18.65% at 0 dB while WLAS gained 33.8% relative [[5]](#ref-5). That staged-trained WLAS contradicts a problem "both data and model invariant" (§IV-H); as the authors state, AV Cat omits WLAS pre-training and alternating training (§IV-H), so it does not rank fusions. Verdict: standard.

### M12 Evaluation: repetitions, one noise type, test-set checkpoints

**Usual approach:** 47 of 85 prior AVSR decoders test stated SNRs with no run variability; none repeats initialisations (Appendix). The paper runs five repetitions with 95% intervals (§IV-D) and justifies one noise type as the hardest earlier (§IV-C), but trains at the test SNRs; Petridis and colleagues test eight unseen noise types [[3]](#ref-3).

**State of the art:** USR 2.0 (2026) reports LRS3 low-resource AV WER of 2.9±0.1% over three seeds [[11]](#ref-11).

"The mean error of the best system" (§IV-D) leaves the choice among runs open. The released LRS2 example (audio-only configuration) defines only train and test records, and its loop scores the test set every 5 epochs (experiment_lrs2.py; avsr/avsr.py); LRS2 has 1,082 validation utterances [[3]](#ref-3). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech video | Voiced video | – | standard |
| M02 Training-only supervision | Action-unit regression (AU25, AU26) | No auxiliary target on the visual stream (prior AVSR, 85) (pattern match 84) | [[11]](#ref-11) (2026): 2.2% LRS3 AV WER, 30 h labelled | ahead |
| M03 Training and adaptation | Noise curriculum, no pre-training | Supervised, noise-augmented | – | standard |
| M04 Use-time action | Noisy speech with lip video | Overt speech | – | standard |
| M05 Sensors | Log-mel audio; 36x36 RGB lip crops | Mic plus camera | – | standard |
| M06 Processing and decoding | AV Align cross-modal attention | Feature concatenation (prior AVSR, 85) (pattern match 55) | [[14]](#ref-14) (2022): 2.9% LRS3 WER, 0 dB babble | standard |
| M07 Lexicon and LM | No external LM; beam 10 | Mixed | – | standard |
| M08 Output | Characters | Characters or subwords | – | standard |
| M09 Confirmation | None | Offline | – | not applicable |
| M10 Correction | None | Offline | – | not applicable |
| M11 Reference construction | TCD-TIMIT splits; LRS2 test | Benchmark splits | – | standard |
| M12 Evaluation | Five runs; one noise type, seen in training | Stated SNRs, no run variability (prior AVSR, 85) (pattern match 47) | [[11]](#ref-11) (2026): 2.9±0.1% LRS3 AV WER, three seeds | standard |
| M13 Device and cost | No runtime or size figures | Rarely reported | – | standard |

## Where the claims outrun the evidence

- The claim that AV Align alone models the alignment (§I) is contradicted by §II, which describes Tao and Busso's per-frame visual context vector [[7]](#ref-7).
- Attention over the full visual memory ignores order (§III-A), so "identical" error after time reversal (§IV-F) follows by construction and cannot separate content from position (inference).
- The clean gain of 6.4% (§IV-D.3) has overlapping intervals, as the authors note; their [concurrent] table implies 4.9% (inference) [[2]](#ref-2).
- The authors concede the systems "do not fall back to audio-only performance" (§IV-I).

## What the field needs next

- M02: compare action units with a visual transcript loss, shuffled targets, word-level pre-training and babble, over three or more seeds.
- M06: staged-trained WLAS against AV Align, with and without the loss.
- M12: unseen noise types as in [[3]](#ref-3) and absolute error rates beside published LRS2 systems.

## Questions for the authors

- Which run is "the best system", and was it, and λ = 10 (§III-B), chosen on the test set?
- The paper gives 1,222 LRS2 test sentences, [[3]](#ref-3) 1,243; the released list holds 1,100 IDs. Which produced Fig. 5?
- Is the clean gain 6.4% or the 4.9% implied by the Interspeech 2020 table?
- What CER does the visual stream reach alone?

## Appendix: literature search

- Shared population for all topics: lip-reading, VSR and AVSR decoders named in title or ledger (the population of the earlier AVSR reviews, re-dated), non-decoders removed by title or on reading, versions merged, target excluded. Dated by first public month against 2020-03 (IEEE early access; Crossref record 2020-03-13): prior before 2019-09, [concurrent] 2019-09 to 2020-09, [later] after 2020-09. 605 unique studies: prior 187, [concurrent] 29, [later] 387, date unresolved 2. AVSR subset 256: prior 85, [concurrent] 7, [later] 164. Counts are full-text pattern matches with reference lists removed (mention counts, upper bounds) unless marked on reading; 0 unclassified. Same-group priors: sentence lipreading (arxiv-1805.11685), active appearance models (arxiv-1805.11688), AV Align [[4]](#ref-4) (named by citation); none has an auxiliary visual target. The group's Interspeech 2020 paper [[2]](#ref-2) is [concurrent]. Named by citation through the target: Tao and Busso [[7]](#ref-7), [[13]](#ref-13). Known-item recall 1.0 (5 of 5 seeds).
- M02, avsr-visual-stream-auxiliary-supervision (new table). Inclusion rule: AVSR subset classified for action-unit targets, landmark or lip-shape regression, auxiliary or multi-task losses, word-level visual pre-training and modality dropout; prior and [concurrent] hits read; output-level hybrid CTC/attention and landmark-based mouth cropping do not count. Ledger: 31 unique studies slot-filled for M02; 349 pattern match. Prior of 85: action units 0; landmark or shape targets 0 on reading (1 false hit); auxiliary or multi-task 4 (1 visual-stream loss on reading, [[6]](#ref-6)); word-level visual pre-training 2 on reading ([[3]](#ref-3), [[10]](#ref-10)); usual design no visual auxiliary target, 84 (complement count). [Concurrent] of 7: action-unit loss 1, same authors. [Later] of 164: action units 3 (1 loss, same group), word-level pre-training 20, modality dropout 27. Lip-reading and AVSR population, prior 187: action units 0; landmark 2 hits, 0 designs; auxiliary 10 hits, 3 visual-stream targets on reading ([[6]](#ref-6), [[9]](#ref-9), [[8]](#ref-8)), 7 not (output objectives, keyword spotting, reference lists). Full-text pattern for action units and landmarks: 96 full-text-only hits, recall sample of 30 read, 0 prior designs missed. Whole wiki: sentences pairing action units with a loss, regression or auxiliary term occur only in the target, the group's own and later work, and a [concurrent] citing study; none prior. Read: [[6]](#ref-6), [[3]](#ref-3), [[10]](#ref-10), [[9]](#ref-9), [[8]](#ref-8) (prior); [[11]](#ref-11) (state of the art).
- M06, avsr-stream-fusion-and-weighting (published table, appended). Inclusion rule: AVSR subset classified for feature concatenation, dual decoder attention, cross-modal attention, gating or stream weights and alignment or asynchrony; attention hits read; a citation of AV Align is not a use. Ledger: 7,345 unique studies slot-filled for M06; 349 pattern match. Prior of 85: concatenation 55, gating or stream weights 37, alignment or asynchrony 21, dual decoder attention 3 (3 designs), cross-modal attention 3 (0 designs: 2 citations, 1 re-implementation as baseline). [Concurrent] of 7: cross-modal attention 2 (1 design, same authors). [Later] of 164: cross-modal attention 50. Read: [[5]](#ref-5), [[3]](#ref-3), [[10]](#ref-10) (prior); [[14]](#ref-14), [[15]](#ref-15) (state of the art).
- M12, avsr-noise-and-run-variability-protocol (published table, appended). Inclusion rule: AVSR subset classified for stated-SNR tests, babble, held-out test noise, run variability or significance, and language-model statements; variability and held-out hits read. Ledger: 6,960 unique studies slot-filled for M12; 349 pattern match. Prior of 85: stated SNR 50 (47 without run variability), babble 32, language model 15, run variability 5 (significance tests across speakers or sets; repeated initialisations 0), held-out test noise 3 hits (1 on reading, plus [[3]](#ref-3) found on reading). [Concurrent] of 7: run variability 1 (repeated initialisations 0). Read: [[3]](#ref-3), [[10]](#ref-10) (prior); [[11]](#ref-11) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Sterpu, G., Saam, C., Harte, N. “How to Teach DNNs to Pay Attention to the Visual Modality in Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2020, 28, 1052-1064. doi:[10.1109/TASLP.2020.2980436](https://doi.org/10.1109/TASLP.2020.2980436). arXiv:[2004.08250](https://arxiv.org/abs/2004.08250). Target; code at github.com/georgesterpu/Sigmedia-AVSR. [wiki: arxiv-2004.08250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2004.08250/article.md)
2. <a id="ref-2"></a>Sterpu, G., Saam, C., Harte, N. “Should we Hard-Code the Recurrence Concept or Learn it Instead? Exploring the Transformer Architecture for Audio-Visual Speech Recognition.” *Interspeech 2020*, 2020, 3506-3509. doi:[10.21437/Interspeech.2020-2480](https://doi.org/10.21437/Interspeech.2020-2480). arXiv:[2005.09297](https://arxiv.org/abs/2005.09297). Same authors; action-unit loss on an audio-visual Transformer; Table 2 tabulates the target's LRS2 CERs (M02, M12). [concurrent] [wiki: arxiv-2005.09297](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.09297/article.md) [wiki: isca-sterpu20-transformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sterpu20-transformer/article.md) [wiki: isca-sterpu20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sterpu20_interspeech/article.md)
3. <a id="ref-3"></a>Petridis, S., Stafylakis, T., Ma, P., Tzimiropoulos, G., Pantic, M. “Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture.” *IEEE Spoken Language Technology Workshop (SLT)*, 2018, 513-520. doi:[10.1109/SLT.2018.8639643](https://doi.org/10.1109/SLT.2018.8639643). arXiv:[1810.00108](https://arxiv.org/abs/1810.00108). Prior; LRW word pre-training, LRS2 CER, AV Align listed on LRS2, unseen test noise types (M02, M06, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture) [wiki: arxiv-1810.00108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.00108/article.md) [wiki: doi-10.1109-slt.2018.8639643](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt.2018.8639643/article.md)
4. <a id="ref-4"></a>Sterpu, G., Saam, C., Harte, N. “Attention-based Audio-Visual Fusion for Robust Automatic Speech Recognition.” *Proceedings of the 20th ACM International Conference on Multimodal Interaction (ICMI)*, 2018, 111-115. doi:[10.1145/3242969.3243014](https://doi.org/10.1145/3242969.3243014). arXiv:[1809.01728](https://arxiv.org/abs/1809.01728). Prior; same authors; AV Align cross-modal attention (M06); named by citation.
5. <a id="ref-5"></a>Zhou, P., Yang, W., Chen, W., Wang, Y., Jia, J. “Modality Attention for End-to-End Audio-visual Speech Recognition.” *ICASSP 2019 - IEEE International Conference on Acoustics, Speech and Signal Processing*, 2019, 6565-6569. doi:[10.1109/ICASSP.2019.8683733](https://doi.org/10.1109/ICASSP.2019.8683733). arXiv:[1811.05250](https://arxiv.org/abs/1811.05250). Prior; re-implements AV Align and WLAS on Mandarin broadcast speech in white Gaussian noise (M06). [wiki: arxiv-1811.05250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.05250/article.md)
6. <a id="ref-6"></a>Tian, C., Ji, W. “Auxiliary Multimodal LSTM for Audio-visual Speech Recognition and Lipreading.” *arXiv preprint*, 2017. doi:[10.48550/arXiv.1701.04224](https://doi.org/10.48550/arXiv.1701.04224). arXiv:[1701.04224](https://arxiv.org/abs/1701.04224). Prior; video and audio auxiliary losses on the main label (M02). [wiki: arxiv-1701.04224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.04224/article.md)
7. <a id="ref-7"></a>Tao, F., Busso, C. “Aligning Audiovisual Features for Audiovisual Speech Recognition.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2018, 1-6. doi:[10.1109/ICME.2018.8486455](https://doi.org/10.1109/ICME.2018.8486455). Prior; attention of audio frames over visual features, visual features trained to reconstruct acoustic features (M02, M06); named by citation (target ref [31]).
8. <a id="ref-8"></a>Ngiam, J., Khosla, A., Kim, M., Nam, J., Lee, H., Ng, A. Y. “Multimodal Deep Learning.” *Proceedings of the 28th International Conference on Machine Learning (ICML)*, 2011, 689-696. <https://ai.stanford.edu/~ang/papers/icml11-MultimodalDeepLearning.pdf> Prior; autoencoder reconstructing audio and video from video alone (M02). [wiki: w2076462394-ngiamavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2076462394-ngiamavsr/article.md)
9. <a id="ref-9"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). Prior; domain-adversarial speaker loss on an intermediate layer of a visual lipreader (M02). [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md) [wiki: isca-wand17-domainadv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17-domainadv/article.md) [wiki: isca-wand17_dalip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_dalip/article.md) [wiki: isca-wand17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_interspeech/article.md) [wiki: isca-wand17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_lipread/article.md)
10. <a id="ref-10"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2018, 44(12), 8717-8727. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior; MV-LRS word pre-training and babble injection against audio dominance (M02, M06); early access 2018, issue 44(12) 2022. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md) [wiki: doi-10.1109-tpami.2018.2889052](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tpami.2018.2889052/article.md)
11. <a id="ref-11"></a>Haliassos, A., Mira, R., Petridis, S. “Pay Attention to CTC: Fast and Robust Pseudo-Labelling for Unified Speech Recognition.” *International Conference on Learning Representations (ICLR)*, 2026. arXiv:[2602.19316](https://arxiv.org/abs/2602.19316). Low-resource (30 h labelled) LRS3 audio-visual WER (M02); three-seed mean and standard deviation, Table 13 (M12). [later] [wiki: arxiv-2602.19316](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2602.19316/article.md)
12. <a id="ref-12"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior; WLAS, one attention per modality in the decoder (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
13. <a id="ref-13"></a>Tao, F., Busso, C. “Gating Neural Network for Large Vocabulary Audiovisual Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2018, 26(7), 1290-1302. doi:[10.1109/TASLP.2018.2815268](https://doi.org/10.1109/TASLP.2018.2815268). Prior; gating unit scaling audio-visual features before concatenation (M06); named by citation (target ref [33]).
14. <a id="ref-14"></a>Serdyuk, D., Braga, O., Siohan, O. “Transformer-Based Video Front-Ends for Audio-Visual Speech Recognition for Single and Multi-Person Video.” *Interspeech 2022*, 2022, 2833-2837. doi:[10.21437/Interspeech.2022-10920](https://doi.org/10.21437/Interspeech.2022-10920). arXiv:[2201.10439](https://arxiv.org/abs/2201.10439). LRS3-TED WER under 0 dB babble, audio-only 6.1% and audio-visual 2.9% (M06). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video) [wiki: arxiv-2201.10439](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.10439/article.md) [wiki: isca-serdyuk22-videofrontend](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22-videofrontend/article.md) [wiki: isca-serdyuk22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-serdyuk22_interspeech/article.md)
15. <a id="ref-15"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Table 3 tabulates LRS3 WER under 0 dB babble, including the 2022 ViT 3D result and LP Conformer (M06). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md)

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
- [`components/M02/avsr-visual-stream-auxiliary-supervision.csv`](../../components/M02/avsr-visual-stream-auxiliary-supervision.csv): M02 topic "avsr-visual-stream-auxiliary-supervision", every candidate paper with its decision (31 slot-filled, 349 pattern match, usual design in 84, 7 read in full)
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)
- [`components/M12/avsr-noise-and-run-variability-protocol.csv`](../../components/M12/avsr-noise-and-run-variability-protocol.csv): M12 topic "avsr-noise-and-run-variability-protocol", every candidate paper with its decision (6960 slot-filled, 349 pattern match, usual design in 183, 3 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A comparison of oscillatory characteristics in covert speech and speech perception](../a-comparison-of-oscillatory-characteristics-in-covert-speech-and-speech-perception/) (2020). Perception-then-covert dyads (M04) and t-CWT band analysis with pseudo-PAC (M06) are standard; evaluation (M12) is behind: no chance level, features chosen on all trials.
- [Brain2Char: a deep architecture for decoding text from brain recordings](../brain2char-a-deep-architecture-for-decoding-text-from-brain-recordings/) (2020). Character CTC decoding from ECoG; all changes are standard. The 7.0-10.6% WER relies on repeated sentences, as the authors concede, and unseen sentences average 80% WER.
- [Continuous Silent Speech Recognition using EEG](../continuous-silent-speech-recognition-using-eeg/) (2020). Standard on silent reading (M04) and CTC decoding (M06); 83% WER on 30 sentences repeated in training, with an undisclosed 4-gram LM and no chance baseline, does not show EEG decoding.
- [Decoding Imagined and Spoken Phrases From Non-invasive Neural (MEG) Signals](../decoding-imagined-and-spoken-phrases-from-non-invasive-neural-meg-signals/) (2020). Scalogram CNNs (M06) and ImageNet weights (M03) were new for imagined speech but standard: effects not isolated; 93% imagination sits on a 43.77% pre-stimulus floor (Table 1).
- [Decoding spoken English from intracortical electrode arrays in dorsal precentral gyrus](../decoding-spoken-english-from-intracortical-electrode-arrays-in-dorsal-precentral-gyrus/) (2020). 39-phoneme decoding from dorsal Utah arrays (M06) and overt-speech confound controls (M12) are standard: both have read priors, T5 alone carries them, and folds share words.
- [Discriminative Multi-modality Speech Recognition](../discriminative-multi-modality-speech-recognition/) (2020). Enhance-then-AV-recognise (M06) is standard: video used twice predates it (2002, 2013); LRS3 0 dB WER 41.1% to 25.5%, but a lone run, a clean-trained AV baseline and copied baselines.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

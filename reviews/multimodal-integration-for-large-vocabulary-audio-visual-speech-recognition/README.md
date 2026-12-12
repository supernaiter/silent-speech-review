# Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition

Wentao Yu, Steffen Zeiler, Dorothea Kolossa. Proc. 28th European Signal Processing Conference (EUSIPCO), 2020, pp. 341-345. DOI: [10.23919/EUSIPCO47968.2020.9287841](https://doi.org/10.23919/EUSIPCO47968.2020.9287841); arXiv: [2007.14223](https://arxiv.org/abs/2007.14223)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS2 broadcast speech, training set (45,839 sentences) | Voiced audio-visual corpora (LRS2, LRS3) |  | ● Standard (–) |
| M02 Teacher signal | State targets from forced alignment of clean audio, also used for the video models | Transcripts; frame alignments in hybrid systems |  | ● Standard (–) |
| M03 Train / calibrate | Kaldi DNN-HMM per stream; weight network trained on the development set | Per-stream or joint supervised training |  | ● Standard (–) |
| M04 Use-time act | Overt speech, offline | Overt speech, offline |  | ● Standard (–) |
| M05 Sensing | Single-channel audio (MFCC); grayscale mouth region and face-shape parameters from one camera | Audio plus mouth-region video |  | ● Standard (–) |
| M06 Decoding | Network maps twelve reliability measures to time-varying weights on three streams’ state posteriors | Fixed or tuned decision weights | 33 of 93 | ● Standard (Earlier reliability-weighting design, now at large vocabulary) |
| M07 Runtime aids | Kaldi decoding graph; language model not described | Lexicon and n-gram or neural language model |  | ✕ Not reported (–) |
| M08 Output | Word sequences | Word sequences |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | LRS2 transcripts; MUSAN ambient, music and babble noise at -9 to 9 dB | Benchmark transcripts; added noise at fixed SNRs |  | ● Standard (–) |
| M12 Evaluation | WER per SNR and clean; one run each | WER on the benchmark test set, one run each |  | ● Standard (–) |
| M13 Hardware & limits | No latency or compute figures | Cost often not reported |  | ✕ Not reported (–) |

</details>

## Verdict

Trained on the LRS2 training set alone, the system best on average reaches 14.46% WER on clean LRS2 (13.45% for the best clean row, Table II) [[1]](#ref-1), against 5.93% for an earlier Kaldi hybrid also trained on LRS2 [[2]](#ref-2) and 7.0% for an end-to-end recognizer with 380 hours [[3]](#ref-3); today's best is 1.5% with 3,448 hours [[4]](#ref-4), and the gap already sits in the audio-only model (14.20% against 6.71% [[2]](#ref-2)). The one changed component, a feed-forward network that turns twelve reliability measures into time-varying weights for three streams' state posteriors, is standard: 13 of 93 earlier audio-visual recognizers drive stream weights from reliability measures, including the authors' group's network over 31 model- and signal-based reliability features [[5]](#ref-5) (Appendix). Applied to a DNN-HMM hybrid on LRS2, it lowers average WER over the paper's noise protocol from 39.84% to 29.89%, 60% of the way to oracle weights<!--calc-->. Its claim that video helps in noise holds; its credit to the reliability indicators does not, because no fixed-weight baseline is run (Table II), and the group's 2014 network did not beat optimal global fixed weights [[5]](#ref-5). Its lead over end-to-end recognition rests on a baseline listed at 30.5% clean WER [[3]](#ref-3), when 8.2% had been reached [[6]](#ref-6).

## Against the field, component by component

### M06 Processing: reliability-driven stream weights for a large-vocabulary hybrid recognizer

**Usual approach:** 33 of 93 earlier audio-visual recognizers combine stream decisions with fixed or tuned weights, 18 fuse stream encodings inside one network, the end-to-end default [[6]](#ref-6), [[3]](#ref-3), and 13 set time-varying weights from reliability measures (Appendix).

**State of the art:** best prior on clean LRS2 at publication 5.93% (2020, Kaldi hybrid, 223 hours of LRS2) [[2]](#ref-2), best end-to-end 7.0% (2018, 380 hours) [[3]](#ref-3); today (2023) 1.5% with 3,448 hours [[4]](#ref-4) [later]. On the paper's own measure the nearest later result is the same group's 13.75% average over the same SNRs with ambient noise only [[7]](#ref-7) [later], against 29.89% here; the three-noise mix is not repeated.

The closest prior is the same group's 2014 coupled-HMM system: an MLP maps 31-dimensional reliability vectors to stream weights and cuts errors on GRID by 23.72% relative to the best earlier reliability mapping, and from 36.61% to 9.55% against audio alone, yet stays at 90.45% against 90.52% word accuracy for optimal global fixed weights [[5]](#ref-5)<!--calc-->. A neural weight estimator also appears for isolated words [[8]](#ref-8), and the per-stream DNN posterior weighting follows the authors' earlier work [[9]](#ref-9) (Sec. I). Local stream exponents had been tested on a 40-hour large-vocabulary database for phone classification [[10]](#ref-10).

The 24.97% relative reduction over audio alone (Sec. VI) comes from noise: in clean speech CE-trained weights improve on audio alone by 0.75 points and the MM system is 0.26 points worse (Table II)<!--calc-->. Both streams start weak: audio at about twice the WER of the earlier hybrid<!--calc-->, video at 83.44% and 88.18% (Table II) against 48.3% for an earlier lip reader [[6]](#ref-6), which the authors blame on too little video training data (Sec. VI). Verdict: standard; the design repeats earlier reliability weighting and the result trails the best prior clean LRS2 systems.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2 broadcast speech, training set (45,839 sentences) | Voiced audio-visual corpora (LRS2, LRS3) | – | standard |
| M02 Training-only supervision | State targets from forced alignment of clean audio, also used for the video models | Transcripts; frame alignments in hybrid systems | – | standard |
| M03 Training and adaptation | Kaldi DNN-HMM per stream; weight network trained on the development set | Per-stream or joint supervised training | – | standard |
| M04 Use-time action | Overt speech, offline | Overt speech, offline | – | standard |
| M05 Sensors | Single-channel audio (MFCC); grayscale mouth region and face-shape parameters from one camera | Audio plus mouth-region video | – | standard |
| M06 Processing and decoding | Network maps twelve reliability measures to time-varying weights on three streams’ state posteriors | Fixed or tuned decision weights (33) | Clean LRS2: 1.5% WER [[4]](#ref-4) | standard |
| M07 Lexicon and LM | Kaldi decoding graph; language model not described | Lexicon and n-gram or neural language model | – | not reported |
| M08 Output | Word sequences | Word sequences | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS2 transcripts; MUSAN ambient, music and babble noise at -9 to 9 dB | Benchmark transcripts; added noise at fixed SNRs | – | standard |
| M12 Evaluation | WER per SNR and clean; one run each | WER on the benchmark test set, one run each | – | standard |
| M13 Device and cost | No latency or compute figures | Cost often not reported | – | not reported |

## Where the claims outrun the evidence

- The abstract states: "One aspect, which is shown to provide much benefit here, is the use of dynamic stream reliability indicators, which allow for hybrid architectures to strongly profit from the inclusion of visual information whenever the audio channel is distorted even slightly." Table II has no fixed-weight fusion of the same streams, and in the group's 2014 study learned weights only approached optimal fixed ones [[5]](#ref-5). Table III separates the full set from the best subset by 1.14 points, one run each<!--calc-->. In the authors' [later] BLSTM fusion network under ambient noise, the full set is no better than none (16.09% against 16.00%, not significant), while audio-based reliabilities alone reach 13.82% and the set without image-distortion measures 13.75% (both p ≤ 0.001) [[7]](#ref-7); which indicators help depends on the set, and the 2020 paper cannot isolate them.
- "Dramatically outperforms" the end-to-end baseline (Sec. VII) uses values from the appendix of the authors' reference 11 (Sec. VI), a system listed at 30.5% clean LRS2 WER [[3]](#ref-3). The paper cites but skips an audio-visual model at 8.2% clean and 23.6% with 0 dB babble noise [[6]](#ref-6).
- The early-integration baseline is worse than audio alone from 3 dB upward (38.99% against 34.28% at 3 dB; 24.58% against 14.20% clean) [[1]](#ref-1), as the authors note for the average; beating it proves little.

## What the field needs next

- M06: the same weights over competitive streams, at the level of [[2]](#ref-2) and [[6]](#ref-6), against a fixed-weight baseline on the same posteriors.
- M11: hybrid and end-to-end systems decoded on one shared noisy LRS2 test set.

## Questions for the authors

- Which language model builds the Kaldi decoding graph?
- Were the per-stream models trained on clean or noise-augmented data?
- Do the end-to-end values from reference 11 use the same noise types and SNRs?

## Appendix: literature search

Target first public 2020-07-28 (arXiv v1; EUSIPCO 2020, August 2020). Prior before 2020-01-28; [concurrent] 2020-01-28 to 2021-01-28; [later] after.

- M06, topic avsr-posterior-level-fusion-network. Inclusion rule: audio-visual speech recognizers that output words, characters or phones and report an error rate, merged by real title, plus every audio-visual recognizer the target cites; one fusion label per study. Design under test: time-varying stream weights predicted by a trained network from model- and signal-based reliability measures, applied to the state posteriors of separately trained per-stream DNN-HMM models on a large-vocabulary task. Fixed, tuned or oracle weights count as fixed or tuned stream weighting; learned modality weights computed from the encodings count as neural fusion of stream encodings. Excluded: perception studies, corpora without a recognizer, visual-only lip reading and enhancement-only systems. Population: the records of the M06 topic table (slot-filled 7,345 unique studies; keyword matches 349 candidate studies, every one decided), re-dated against the target, plus 10 recognizers without a record (7 from the topic table; Estellers 2011, Zeiler 2016 and Sterpu 2018, cited by the target). Included: 93 prior, 8 [concurrent], 197 [later], 1 date unresolved. Per-study labels, prior: fixed or tuned stream weights 33 of 93; neural fusion of stream encodings 18; reliability-driven time-varying weights 13, all HMM or hybrid; feature concatenation 9; trained network over single-modality outputs 1; not determined 19. Garg et al. 2003, named in [[5]](#ref-5) and not cited by the target, has no source text and is excluded from the count. Target references: 26, all decided (9 recognizers included, 17 excluded). Read: [[3]](#ref-3), [[6]](#ref-6), [[5]](#ref-5), [[8]](#ref-8), [[10]](#ref-10), [[4]](#ref-4), [[7]](#ref-7), [[2]](#ref-2). Known-item recall 1.0 (3 of 3 cited audio-visual recognizers with a record).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yu, W., Zeiler, S., Kolossa, D. “Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition.” *Proc. 28th European Signal Processing Conference (EUSIPCO)*, 2020, 341-345. doi:[10.23919/EUSIPCO47968.2020.9287841](https://doi.org/10.23919/EUSIPCO47968.2020.9287841). arXiv:[2007.14223](https://arxiv.org/abs/2007.14223). Target. [wiki: arxiv-2007.14223](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.14223/article.md)
2. <a id="ref-2"></a>Yu, J., Zhang, S., Wu, J., Ghorbani, S., Wu, B., Kang, S., et al. “Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset.” *Proc. ICASSP*, 2020, 6984-6988. doi:[10.1109/ICASSP40776.2020.9054127](https://doi.org/10.1109/ICASSP40776.2020.9054127). arXiv:[2001.01656](https://arxiv.org/abs/2001.01656). Prior; Kaldi hybrid trained on LRS2 only; best clean LRS2 result before the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset) [wiki: arxiv-2001.01656](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.01656/article.md)
3. <a id="ref-3"></a>Petridis, S., Stafylakis, T., Ma, P., Tzimiropoulos, G., Pantic, M. “Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture.” *Proc. IEEE Spoken Language Technology Workshop (SLT)*, 2018, 513-520. doi:[10.1109/SLT.2018.8639643](https://doi.org/10.1109/SLT.2018.8639643). arXiv:[1810.00108](https://arxiv.org/abs/1810.00108). Prior; best earlier audio-visual result on clean LRS2; lists the target's end-to-end baseline at 30.5% WER. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture) [wiki: arxiv-1810.00108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.00108/article.md)
4. <a id="ref-4"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *Proc. ICASSP*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Later; best clean LRS2 result. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
5. <a id="ref-5"></a>Abdelaziz, A. H., Kolossa, D. “Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition Using Multilayer Perceptrons.” *Proc. Interspeech*, 2014, 1144-1148. doi:[10.21437/Interspeech.2014-292](https://doi.org/10.21437/Interspeech.2014-292). Prior; same group; MLP from reliability measures to stream weights on GRID. [wiki: isca-abdelaziz14-streamw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz14-streamw/article.md) [wiki: isca-abdelaziz14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz14_interspeech/article.md)
6. <a id="ref-6"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2022, 44(12), 8717-8727. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior; cited by the target as ref. [3]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md)
7. <a id="ref-7"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22(15), 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; same group; reliability ablation of a fusion network under ambient noise. [later] [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md) [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
8. <a id="ref-8"></a>Lee, J., Park, C. H. “Adaptive Decision Fusion for Audio-Visual Speech Recognition.” *Speech Recognition (InTech)*, 2008. doi:[10.5772/6364](https://doi.org/10.5772/6364). Prior; neural network maps reliabilities to a stream weight; isolated words. [wiki: doi-10.5772-6364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5772-6364/article.md)
9. <a id="ref-9"></a>Meutzner, H., Ma, N., Nickel, R., Schymura, C., Kolossa, D. “Improving Audio-Visual Speech Recognition Using Deep Neural Networks with Dynamic Stream Reliability Estimates.” *Proc. ICASSP*, 2017, 5320-5324. doi:[10.1109/ICASSP.2017.7953172](https://doi.org/10.1109/ICASSP.2017.7953172). Prior; same group; the target's ref. [4], per-stream DNN posteriors with dynamic stream weights.
10. <a id="ref-10"></a>Potamianos, G., Neti, C. “Stream Confidence Estimation for Audio-Visual Speech Recognition.” *Proc. ICSLP*, 2000, 3, 746-749. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; local stream exponents on a large-vocabulary database, phone classification. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)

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
- [`components/M06/avsr-posterior-level-fusion-network.csv`](../../components/M06/avsr-posterior-level-fusion-network.csv): M06 topic "avsr-posterior-level-fusion-network", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [ASR is all you need: cross-modal distillation for lip reading](../asr-is-all-you-need-cross-modal-distillation-for-lip-reading/) (2020). ASR-teacher labels replaced transcribed-data alignment targets; standard: LRS2 parity holds, but effects differ across datasets, one WER each, and distillation is not isolated.
- [Audio-visual Multi-channel Recognition of Overlapped Speech](../audio-visual-multi-channel-recognition-of-overlapped-speech/) (2020). First to train a lip-steered microphone-array front end jointly with a lip-fed recognizer: 16.85% vs 39.07% WER on replayed two-talker speech; video in the recognizer alone gives most of that gain.
- [Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset](../audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset/) (2020). Gated AV fusion for overlapped speech is standard: AV-driven fusion weights (2006) and mixture recognition with lips (2016) came first; 15.20% to 10.31% WER, no seeds; test interferers unstated.
- [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/) (2020). Face Cutout is ahead but untested on mouth crops; the face RoI is standard, as face and mouth were compared before; the GRID 2.9% claim relies on an LM.
- [Deformation Flow Based Two-Stream Network for Lip Reading](../deformation-flow-based-two-stream-network-for-lip-reading/) (2020). Learned deformation-flow stream and two-way distillation: standard; flow ties PWC-Net in a like pipeline; 0.06-point LRW margin omits a prior 84.33%; LRW-1000 +3.74.
- [Disentangling Homophemes in Lip Reading using Perplexity Analysis](../disentangling-homophemes-in-lip-reading-using-perplexity-analysis/) (2020). First pre-trained language model as a lip-reading word stage, but tested only on perfect visemes from transcripts (18.0% LRS2 WER); no bigram baseline, and a later GRU halves the error.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

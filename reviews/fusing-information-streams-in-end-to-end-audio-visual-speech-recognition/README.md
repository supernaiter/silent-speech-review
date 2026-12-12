# Fusing Information Streams in End-to-End Audio-Visual Speech Recognition

Wentao Yu, Steffen Zeiler, Dorothea Kolossa. Proc. ICASSP 2021, pp. 3430-3434. DOI: [10.1109/ICASSP39728.2021.9414553](https://doi.org/10.1109/ICASSP39728.2021.9414553); arXiv: [2104.09482](https://arxiv.org/abs/2104.09482)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS2 and LRS3 broadcast speech | Voiced audio-visual corpora (LRS2, LRS3) |  | ● Standard (–) |
| M02 Teacher signal | Transcripts only | Transcripts |  | ● Standard (–) |
| M03 Train / calibrate | Unimodal CTC/transformer models pretrained on LRS2 and LRS3, fine-tuned on LRS2; fusion model initialised from them | Per-stream or joint supervised training |  | ● Standard (–) |
| M04 Use-time act | Overt speech, offline | Overt speech, offline |  | ● Standard (–) |
| M05 Sensing | Single-channel audio; mouth-region video; face-detector confidence and lip action units | Audio plus mouth-region video |  | ● Standard (–) |
| M06 Decoding | Networks over audio and video output posteriors plus reliability embeddings, re-timed to tokens by decoder attention | End-to-end: neural fusion of encodings (21 of 97); overall: fixed or tuned decision weights (33) | 21 of 97 | ▲ Ahead (No earlier end-to-end recognizer feeds measured reliability to its fusion.) |
| M07 Runtime aids | Character RNN language model trained on LibriSpeech, shallow fusion | Word or character language model, shallow fusion |  | ● Standard (–) |
| M08 Output | Character sequences, scored as words | Word or character sequences |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | LRS2 transcripts; MUSAN ambient noise in training; ambient and music test noise of unstated source, -12 to 12 dB; distorted video | Benchmark transcripts; added noise at fixed SNRs |  | ● Standard (–) |
| M12 Evaluation | WER per SNR on LRS2 test; no repeated runs or significance tests | WER on the benchmark test set, one run each |  | ● Standard (–) |
| M13 Hardware & limits | No parameter count, latency or compute figures | Cost often not reported |  | ✕ Not reported (–) |

</details>

## Verdict

On clean LRS2 the fused system reaches 2.4% WER (Table 2) [[1]](#ref-1), a new best at the time against 5.93% for a Kaldi hybrid [[2]](#ref-2) and 7.0% for the best earlier end-to-end model [[3]](#ref-3); today the best is 1.5% with 3,448 hours of training data [[4]](#ref-4). Most of that margin comes from the audio recognizer: the paper's audio-only model reaches 4.2% and its audio-visual baseline 4.0% (Table 2). The changed component, networks mapping each stream's output posteriors plus reliability measures to fused posteriors, re-timed to tokens by decoder attention, is ahead by design: none of 97 earlier audio-visual recognizers does this, and the 14 that steer fusion by reliability are all HMM-based (Appendix). It beats the authors' end-to-end baseline in all 40 conditions of Table 2 and cuts clean WER by 40% relative<!--calc-->. The paper never isolates the reliability inputs; the authors' [later] ablation credits them with under half of the gain in noise but 1.3 of 1.6 points in clean speech, which suggests they act as extra speech features<!--calc-->. The abstract's "significant improvements" on "LRS2 and LRS3" outrun a paper with no significance test and no LRS3 test result.

## Against the field, component by component

### M06 Processing: reliability-guided fusion over output posteriors in an end-to-end recognizer

**Usual approach:** 33 of 97 earlier audio-visual recognizers combine stream decisions with fixed or tuned weights, and 21 fuse stream encodings inside one network, the end-to-end default, such as the context-vector and encoder-output concatenation of [[5]](#ref-5) that the paper's baseline reimplements (Sec. 5); 14 drive time-varying weights from reliability measures, all in HMM or hybrid recognizers, including the authors' own [[6]](#ref-6) (Appendix). The paper fuses posteriors and reliability embeddings with networks, re-timing the embeddings to tokens with the last decoder block's attention matrix (Sec. 3, Eq. 5).

**State of the art:** on clean LRS2, 1.5% in 2023 [[4]](#ref-4) against 2.4% here, with [concurrent] conformers at 3.7% [[7]](#ref-7); on this noise protocol only the authors' republished numbers exist, 6.1% average under ambient noise [[8]](#ref-8).

The closest end-to-end prior computes modality weights per decoding step from the context vectors [[9]](#ref-9), and an earlier encoder weights inputs by agreement with the fused state [[10]](#ref-10); neither takes an SNR estimate, a detector confidence or a posterior as input. Networks over single-modality outputs worked only at word level, in a prior perceptron [[11]](#ref-11) and a [concurrent] logit-fusion network [[12]](#ref-12); reliability-to-weight networks fed HMM fusion [[13]](#ref-13). The paper does not cite [[9]](#ref-9), its nearest end-to-end precedent. The gain repeats across noise types and video distortions, not seeds or test sets; the [later] paper finds it significant (Table 9 of [[8]](#ref-8)). Data and labels match, but only the fusion model is said to start from the unimodal models (Sec. 4.3). Verdict: ahead by design; the [concurrent] hybrid version is the authors' own [[14]](#ref-14).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2 and LRS3 broadcast speech | Voiced audio-visual corpora (LRS2, LRS3) | – | standard |
| M02 Training-only supervision | Transcripts only | Transcripts | – | standard |
| M03 Training and adaptation | Unimodal CTC/transformer models pretrained on LRS2 and LRS3, fine-tuned on LRS2; fusion model initialised from them | Per-stream or joint supervised training | – | standard |
| M04 Use-time action | Overt speech, offline | Overt speech, offline | – | standard |
| M05 Sensors | Single-channel audio; mouth-region video; face-detector confidence and lip action units | Audio plus mouth-region video | – | standard |
| M06 Processing and decoding | Networks over audio and video output posteriors plus reliability embeddings, re-timed to tokens by decoder attention | End-to-end: neural fusion of encodings (21 of 97); overall: fixed or tuned decision weights (33) (21) | Clean LRS2: 1.5% [[4]](#ref-4); noise protocol: only the authors' republished 6.1% [[8]](#ref-8) | ahead |
| M07 Lexicon and LM | Character RNN language model trained on LibriSpeech, shallow fusion | Word or character language model, shallow fusion | – | standard |
| M08 Output | Character sequences, scored as words | Word or character sequences | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS2 transcripts; MUSAN ambient noise in training; ambient and music test noise of unstated source, -12 to 12 dB; distorted video | Benchmark transcripts; added noise at fixed SNRs | – | standard |
| M12 Evaluation | WER per SNR on LRS2 test; no repeated runs or significance tests | WER on the benchmark test set, one run each | – | standard |
| M13 Device and cost | No parameter count, latency or compute figures | Cost often not reported | – | not reported |

## Where the claims outrun the evidence

- The paper attributes the gain to reliability information, yet Table 2 has no network without reliability inputs; the authors leave "the contribution of such reliability-guided fusion" to future work (Sec. 6). Their [later] ablation gives 7.5% without them against 6.1% under ambient noise, and 3.7% against 2.4% on clean audio (Table 10 of [[8]](#ref-8)).
- Beside an SNR estimate and face-detector confidence, the reliability set includes five MFCCs, f0, its derivative and probability of voicing (also in the audio input, Sec. 4.2) and six mouth-region action units, yet the paper says it extracts no speech information from them (Sec. 2.1.3). In clean speech adding them (3.7% to 2.4%, Table 10 of [[8]](#ref-8)) helps more than the network itself (4.0% to 3.7%)<!--calc-->; no control feeds them as ordinary inputs.
- Two clean audio-only figures appear, 3.7% (Sec. 2.1) and 4.2% (Table 2); the [later] paper calls the first an additional audio-only model trained on LRS2 (Sec. 6.2 of [[8]](#ref-8)). Only the weaker one has noisy results (Table 2), so the 43% average rests on it.
- In Table 2 the -3 and 0 dB columns are identical in the three video-only rows and both music-noise audio-visual rows, but not in the audio-only row (8.4 against 6.3); video-only WER on unchanged video spans 58.7% to 69.6% across acoustic columns. Either columns hold different utterances or were copied, so per-SNR trends are unreliable and the 0 dB music-noise cells may not be measurements; the same values recur in Table 8 of [[8]](#ref-8).

## What the field needs next

- M06: the reliability features given as plain inputs, and shuffled in time, to separate reliability from added speech features.
- M06: the re-timing on a current backbone near 1.5% clean WER, also on LRS3.

## Questions for the authors

- Do the SNR columns of Table 2 hold the same 1,243 utterances, and why are the -3 and 0 dB columns identical in five rows?
- How many parameters do the fusion networks add, given layers of 8,192 and 4,096 units?

## Appendix: literature search

Target first public 2021-04 (arXiv v1, 19 April 2021; ICASSP 2021 proceedings, June 2021). Prior before 2020-10; [concurrent] 2020-10 to 2021-10; [later] after.

- M06, topic avsr-posterior-level-fusion-network. Inclusion rule: audio-visual speech recognizers that output words, characters or phones and report an error rate, merged by real title, plus every audio-visual recognizer the target cites; one fusion label per study. Design under test: a trained network that maps the streams' output posteriors and signal-based reliability measures to fused posteriors inside an end-to-end recognizer. Learned modality weights computed from the encodings count as neural fusion of stream encodings. Excluded: perception studies, corpora without a recognizer, visual-only lip reading and enhancement-only systems. Population: the records of the M06 topic table (slot-filled 7,345 unique studies; keyword matches 349 candidate studies, every one decided), re-dated against the target, plus 9 recognizers without a record (7 from the topic table; Estellers 2011 and Zeiler 2016, cited by the target). Included: 97 prior, 11 [concurrent], 190 [later], 1 date unresolved. Per-study labels, prior: fixed or tuned stream weights 33 of 97; neural fusion of stream encodings 21; reliability-driven time-varying weights 14, all HMM or hybrid; feature concatenation 9; trained network over single-modality outputs 1 [[11]](#ref-11); not determined 19; design under test 0. Absence check over the main text of 88 prior recognizers (reliability, confidence, SNR-estimate or stream-weight terms within 150 characters of end-to-end, attention, transformer, CTC or sequence-to-sequence terms): 6 hits, each read at the matching passage; two learned modality weightings without reliability measures [[9]](#ref-9), [[10]](#ref-10), two hybrid reliability systems including [[6]](#ref-6), two false matches. Target references: 28, all decided (7 recognizers included, 21 excluded). Read: [[9]](#ref-9), [[10]](#ref-10), [[6]](#ref-6), [[11]](#ref-11), [[13]](#ref-13), [[5]](#ref-5), [[2]](#ref-2), [[8]](#ref-8), [[4]](#ref-4), [[3]](#ref-3). Known-item recall 1.0 (4 of 4 cited audio-visual recognizers with a record).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yu, W., Zeiler, S., Kolossa, D. “Fusing Information Streams in End-to-End Audio-Visual Speech Recognition.” *Proc. ICASSP*, 2021, 3430-3434. doi:[10.1109/ICASSP39728.2021.9414553](https://doi.org/10.1109/ICASSP39728.2021.9414553). arXiv:[2104.09482](https://arxiv.org/abs/2104.09482). Target. [wiki: arxiv-2104.09482](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.09482/article.md)
2. <a id="ref-2"></a>Yu, J., Zhang, S., Wu, J., Ghorbani, S., Wu, B., Kang, S., et al. “Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset.” *Proc. ICASSP*, 2020, 6984-6988. doi:[10.1109/ICASSP40776.2020.9054127](https://doi.org/10.1109/ICASSP40776.2020.9054127). arXiv:[2001.01656](https://arxiv.org/abs/2001.01656). Prior; best clean LRS2 audio-visual result before the target (hybrid, LRS2 only). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset) [wiki: arxiv-2001.01656](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.01656/article.md)
3. <a id="ref-3"></a>Petridis, S., Stafylakis, T., Ma, P., Tzimiropoulos, G., Pantic, M. “Audio-Visual Speech Recognition with a Hybrid CTC/Attention Architecture.” *Proc. IEEE Spoken Language Technology Workshop (SLT)*, 2018, 513-520. doi:[10.1109/SLT.2018.8639643](https://doi.org/10.1109/SLT.2018.8639643). arXiv:[1810.00108](https://arxiv.org/abs/1810.00108). Prior; best earlier end-to-end audio-visual result on clean LRS2. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-with-a-hybrid-ctc-attention-architecture) [wiki: arxiv-1810.00108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.00108/article.md)
4. <a id="ref-4"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *Proc. ICASSP*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Later; best clean LRS2 result. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
5. <a id="ref-5"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2022, 44(12), 8717-8727. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior; source of the target's audio-visual baseline. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md)
6. <a id="ref-6"></a>Yu, W., Zeiler, S., Kolossa, D. “Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition.” *Proc. EUSIPCO*, 2020, 341-345. doi:[10.23919/EUSIPCO47968.2020.9287841](https://doi.org/10.23919/EUSIPCO47968.2020.9287841). arXiv:[2007.14223](https://arxiv.org/abs/2007.14223). Prior; same group; reliability-driven stream weights in a hybrid recognizer on LRS2. [wiki: arxiv-2007.14223](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.14223/article.md)
7. <a id="ref-7"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *Proc. ICASSP*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Concurrent; end-to-end conformer on clean LRS2. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
8. <a id="ref-8"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22(15), 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; same group; repeats the target's Table 2 and adds the reliability ablation (Table 10). [later] [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md) [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
9. <a id="ref-9"></a>Zhou, P., Yang, W., Chen, W., Wang, Y., Jia, J. “Modality Attention for End-to-end Audio-visual Speech Recognition.” *Proc. ICASSP*, 2019, 6565-6569. doi:[10.1109/ICASSP.2019.8683733](https://doi.org/10.1109/ICASSP.2019.8683733). arXiv:[1811.05250](https://arxiv.org/abs/1811.05250). Prior; per-decoding-step modality weights in an end-to-end recognizer; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/modality-attention-for-end-to-end-audio-visual-speech-recognition) [wiki: arxiv-1811.05250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.05250/article.md)
10. <a id="ref-10"></a>Yang, X., Ramesh, P., Chitta, R., Madhvanath, S., Bernal, E. A., Luo, J. “Deep Multimodal Representation Learning from Temporal Data.” *Proc. CVPR*, 2017, 5066-5074. doi:[10.1109/CVPR.2017.538](https://doi.org/10.1109/CVPR.2017.538). arXiv:[1704.03152](https://arxiv.org/abs/1704.03152). Prior; dynamic modality weighting from input agreement. [wiki: arxiv-1704.03152](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.03152/article.md)
11. <a id="ref-11"></a>Talle, B., Wichert, A. “Audio-visual sensorfusion with neural architectures.” *Proc. Auditory-Visual Speech Processing (AVSP)*, 1999. <https://www.isca-archive.org/avsp_1999/talle99_avsp.html> Prior; perceptron over per-channel class hypotheses. [wiki: openaccess_avsp_talle99](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openaccess_avsp_talle99/article.md)
12. <a id="ref-12"></a>Wand, M., Schmidhuber, J. “Fusion Architectures for Word-based Audiovisual Speech Recognition.” *Proc. Interspeech*, 2020, 3491-3495. doi:[10.21437/Interspeech.2020-2117](https://doi.org/10.21437/Interspeech.2020-2117). Concurrent; trained fusion network over single-modality word logits. [concurrent] [wiki: isca-wand20-fusionarch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand20-fusionarch/article.md)
13. <a id="ref-13"></a>Lee, J., Park, C. H. “Adaptive Decision Fusion for Audio-Visual Speech Recognition.” *Speech Recognition (InTech)*, 2008. doi:[10.5772/6364](https://doi.org/10.5772/6364). Prior; neural network maps reliabilities to a stream weight. [wiki: doi-10.5772-6364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5772-6364/article.md)
14. <a id="ref-14"></a>Yu, W., Zeiler, S., Kolossa, D. “Large-vocabulary Audio-visual Speech Recognition in Noisy Environments.” *2021 IEEE 23rd International Workshop on Multimedia Signal Processing (MMSP)*, 2021, 1-6. doi:[10.1109/MMSP53017.2021.9733452](https://doi.org/10.1109/MMSP53017.2021.9733452). arXiv:[2109.04894](https://arxiv.org/abs/2109.04894). Concurrent; same group; frame-level fusion network over HMM state posteriors. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-vocabulary-audio-visual-speech-recognition-in-noisy-environments) [wiki: arxiv-2109.04894](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2109.04894/article.md)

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

- [An Attention Self-supervised Contrastive Learning based Three-stage Model for Hand Shape Feature Representation in Cued Speech](../an-attention-self-supervised-contrastive-learning-based-three-stage-model-for-hand-shape-feature-rep/) (2021). No shared measure: 20.37% French phoneme error vs 29.12% before, both on undocumented random splits; contrastive hand-encoder pretraining helps single frames, barely whole sentences.
- [Analysis of Visual Features for Continuous Lipreading in Spanish](../analysis-of-visual-features-for-continuous-lipreading-in-spanish/) (2021). No shared measure: 23.7% WER on Spanish TV video, but with a language model built from the 120 test sentences; open decoding exceeded 90%. The feature ranking is within the error bars.
- [Audio-Visual Information Fusion Using Cross-modal Teacher-Student Learning for Voice Activity Detection in Realistic Environments](../audio-visual-information-fusion-using-cross-modal-teacher-student-learning-for-voice-activity-detect/) (2021). No shared benchmark: 95.73% frame accuracy on a private car test set, 0.99 points over its own audio-only detector. Bilinear fusion and teacher-student training each add under a point.
- [Audio-Visual Multi-Talker Speech Recognition in A Cocktail Party](../audio-visual-multi-talker-speech-recognition-in-a-cocktail-party/) (2021). With a same-conference rival, first to transcribe two overlapping talkers from every face in one encoder: 9.10% WER, half its audio-only baseline. No matched earlier result or face-order control.
- [Audio-Visual Speech Recognition is Worth 32x32x8 Voxels](../audio-visual-speech-recognition-is-worth-32x32x8-voxels/) (2021). Tubelet-transformer lip-reading front end with no prior match (decoding, Appendix), but standard: 5.3x baseline parameters, no spread; video-only gain on two test sets, AV gain absent.
- [Automatic Lip-Reading with Hierarchical Pyramidal Convolution and Self-Attention for Image Sequences with No Word Boundaries](../lip-reading-with-hierarchical-pyramidal-convolution-and-self-attention/) (2021). New LRW best over prior work in 2020 (86.83% vs 85.3%), already behind concurrent systems; the multi-scale front end carries the gain, while the attention pooling repeats earlier frame weighting.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Large-vocabulary Audio-visual Speech Recognition in Noisy Environments

Wentao Yu, Steffen Zeiler, Dorothea Kolossa. 2021 IEEE 23rd International Workshop on Multimedia Signal Processing (MMSP), 2021, pp. 1-6. DOI: [10.1109/MMSP53017.2021.9733452](https://doi.org/10.1109/MMSP53017.2021.9733452); arXiv: [2109.04894](https://arxiv.org/abs/2109.04894)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS2 broadcast speech, pre-train plus training sets | Voiced audio-visual corpora (LRS2, LRS3) |  | ● Standard (–) |
| M02 Teacher signal | Frame-level state targets from forced alignment of clean audio | Transcripts; frame alignments in hybrid systems |  | ● Standard (–) |
| M03 Train / calibrate | Kaldi hybrid per stream; fusion network trained on noise-augmented data | Per-stream or joint supervised training |  | ● Standard (Audio-only baseline weaker than a cited hybrid.) |
| M04 Use-time act | Overt speech, offline (BLSTM); unidirectional variant offered for real time | Overt speech, offline |  | ● Standard (–) |
| M05 Sensing | Single-channel audio; grayscale mouth region and face-shape parameters from one camera | Audio plus mouth-region video |  | ● Standard (–) |
| M06 Decoding | BLSTM network from stream posteriors and reliability measures to fused posteriors | Stream-weighted decision fusion with fixed or tuned weights | 33 of 100 | ▲ Ahead (First frame-level recurrent network over HMM state posteriors; reliability inputs add nothing as configured.) |
| M07 Runtime aids | Kaldi WFST decoding graph; language model not described | Lexicon and n-gram or neural language model |  | ✕ Not reported (Language model not stated.) |
| M08 Output | Word sequences | Word sequences |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | LRS2 transcripts; MUSAN ambient noise, -9 to 9 dB; reverberation | Benchmark transcripts; added noise at fixed SNRs |  | ● Standard (–) |
| M12 Evaluation | WER per SNR, clean and far-field; no repeated runs or significance tests | WER on the benchmark test set, one run each |  | ● Standard (–) |
| M13 Hardware & limits | No latency or compute figures | Cost often not reported |  | ✕ Not reported (Real-time claim without latency.) |

</details>

## Verdict

On clean LRS2 the fused system reaches 7.84% WER (Table III) [[1]](#ref-1), behind the best earlier audio-visual results, 4.2% for an end-to-end model trained on LRS2 alone with an external transformer language model [[2]](#ref-2) and 5.93% for a Kaldi hybrid trained on the same LRS2 sets [[3]](#ref-3); today the best is 1.5% with 3,448 hours of training data [[4]](#ref-4), and on the paper's noise protocol the authors' later version reaches 13.75% average WER against 16.09% [[5]](#ref-5). The changed component, a frame-level recurrent network that maps the streams' HMM state posteriors to fused posteriors for a large-vocabulary decoder, is ahead by design: 2 of 100 earlier audio-visual recognizers train a network over single-modality outputs, both at word level for small vocabularies [[6]](#ref-6), [[7]](#ref-7), and none does it frame by frame over state posteriors (Appendix). With the same single-stream models and inputs it cuts average WER from 24.65% for trained stream weighting to 16.09% (Table III). Two claims go further than the data: that reliability measures guide the network, when the authors' later ablation finds the full indicator set worth nothing because image-distortion estimates cancel the gain from the acoustic ones [[5]](#ref-5); and a "fundamentally superior" architecture to oracle weighting, which it beats in 4 of 8 noise conditions and loses to under reverberation<!--calc-->. The 42.18% relative reduction starts from an audio-only baseline at 10.12% clean WER, against 6.71% for the hybrid audio model the paper cites [[3]](#ref-3), which the fused system (7.84%) does not reach.

## Against the field, component by component

### M06 Processing: a fusion network over stream posteriors

**Usual approach:** 33 of 100 earlier audio-visual recognizers combine stream decisions with fixed or tuned weights in multi-stream, coupled or product HMMs, and 24 fuse stream encodings inside one network, the default among the 2018-2021 systems (Appendix); 13 drive time-varying weights from reliability measures, including the authors' own net on LRS2 [[8]](#ref-8). The paper replaces the weighted sum with feed-forward and BLSTM layers over 3 × 3,856 state posteriors plus 41 reliability indicators (Sec. V-C).

**State of the art:** in 2022 the same group's [later] model reaches 13.75% average WER on this noise protocol by dropping the image-distortion estimates [[5]](#ref-5).

The closest decision-level design trains a network on the frozen word logits of single-modality recognizers, per utterance on GRID, with no reliability input [[7]](#ref-7); the earliest combines per-channel class hypotheses with a perceptron [[6]](#ref-6). Against cross-entropy stream weighting with the same inputs, the network wins at every SNR and on clean speech (Table III): 8.56 points or 34.7% relative on the average<!--calc-->. The gain repeats across conditions and architectures, not seeds or datasets: it holds under reverberation (15.28% against 19.44%, Table IV), for the unidirectional variant (a 4.36-point lead<!--calc-->) and for a 512-cell BLSTM (16.14%, Sec. VI). Verdict: ahead by design, in this frame-level, large-vocabulary form.

The [later] paper reports 16.00% average WER without reliability inputs and 16.09% with the paper's full set, not significantly different (Table 7 of [[5]](#ref-5)), which suggests the gain comes from the posterior mapping rather than the reliability inputs. With no recurrent early-integration baseline (Sec. II-A, Sec. V-C), temporal context and posterior-level fusion are not separated.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2 broadcast speech, pre-train plus training sets | Voiced audio-visual corpora (LRS2, LRS3) | – | standard |
| M02 Training-only supervision | Frame-level state targets from forced alignment of clean audio | Transcripts; frame alignments in hybrid systems | – | standard |
| M03 Training and adaptation | Kaldi hybrid per stream; fusion network trained on noise-augmented data | Per-stream or joint supervised training | – | standard |
| M04 Use-time action | Overt speech, offline (BLSTM); unidirectional variant offered for real time | Overt speech, offline | – | standard |
| M05 Sensors | Single-channel audio; grayscale mouth region and face-shape parameters from one camera | Audio plus mouth-region video | – | standard |
| M06 Processing and decoding | BLSTM network from stream posteriors and reliability measures to fused posteriors | Stream-weighted decision fusion with fixed or tuned weights (33) | Same noise protocol: 13.75% average WER [[5]](#ref-5) | ahead |
| M07 Lexicon and LM | Kaldi WFST decoding graph; language model not described | Lexicon and n-gram or neural language model | – | not reported |
| M08 Output | Word sequences | Word sequences | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LRS2 transcripts; MUSAN ambient noise, -9 to 9 dB; reverberation | Benchmark transcripts; added noise at fixed SNRs | – | standard |
| M12 Evaluation | WER per SNR, clean and far-field; no repeated runs or significance tests | WER on the benchmark test set, one run each | – | standard |
| M13 Device and cost | No latency or compute figures | Cost often not reported | – | not reported |

## Where the claims outrun the evidence

- "Outperforms even optimal dynamic stream weighting" (Sec. VI) [[1]](#ref-1) holds for the average only: the BLSTM-DFN wins at -9, -6, 0 and 6 dB, loses at -3, 3, 9 dB and clean, and the 0 dB column alone carries 4.90 of the 8.08 summed points of its lead<!--calc-->. Under reverberation oracle weighting stays ahead (12.70% against 15.28%), as the authors concede (Sec. VI).
- "Clearly outperforms the end-to-end WLAS model" (Sec. VII) [[1]](#ref-1) rests on a baseline at 29.32% clean WER with no explicit language model, as the authors note; end-to-end audio-visual models were already at 4.2% [[2]](#ref-2).
- The visual streams average 87.25% and 87.68% WER (Table III), against 48.86% [[3]](#ref-3) and 39.1% [[2]](#ref-2) for earlier lip readers; what a competitive visual stream adds is untested.
- Early integration, stream weighting and oracle weighting are worse at 0 dB than at -3 dB (Table III) [[1]](#ref-1); SNRs are drawn at random (Sec. V-A), and the paper does not say whether each column holds the same utterances.

## What the field needs next

- M06: the same network over a modern visual front-end and a lattice-free MMI audio model.
- M12: every test utterance at every SNR, with repeated runs, to judge 1-point differences against oracle weighting.

## Questions for the authors

- Is each of the 1,243 test utterances decoded at all seven SNRs?
- Which language model builds the decoding graph?
- What latency does the LSTM-DFN reach, given the real-time claim (Sec. VII)?

## Appendix: literature search

Target first public 2021-09 (arXiv v1, 10 September 2021; MMSP 2021 proceedings, 6 October 2021). Prior before 2021-03; [concurrent] 2021-03 to 2022-03; [later] after.

- M06, topic avsr-posterior-level-fusion-network. Inclusion rule: audio-visual speech recognizers that output words, characters or phones and report an error rate, merged by real title, plus every audio-visual recognizer the target cites; one label per study for how streams are combined. Excluded: perception studies, corpora without a recognizer, visual-only lip reading, lip tracking or segmentation, enhancement-only and generation systems (23 removed from the prior candidates, 7 versions merged). Population: the records of the M06 topic table avsr-time-resolved-modality-reliability (slot-filled 7,345 unique studies; keyword matches 349 candidate studies, every one decided), re-dated against the target, plus 7 cited recognizers without a record (Meutzner 2017, Gurban 2008, Abdelaziz 2015, Heckmann 2002, Luettin 2001, Nefian 2002, Receveur 2016), labelled from the target's own description. Included: 100 prior, 12 [concurrent], 184 [later], 1 date unresolved; 25 prior without source text. Per-study labels, prior: fixed or tuned stream weights 33 of 100; neural fusion of stream encodings 24; reliability-driven time-varying weights 13; feature concatenation 9; trained network over single-modality outputs 2 [[6]](#ref-6), [[7]](#ref-7); frame-level recurrent network over HMM state posteriors 0; not determined 19. [concurrent]: the same group's reliability-guided end-to-end fusion [[9]](#ref-9). Absence check over the main text of the 75 prior recognizers with source text (logits, class hypotheses, output scores, posteriors or likelihoods near network and fusion terms): 7 hits, each read at the matching passage; two output-level networks [[6]](#ref-6), [[7]](#ref-7), posterior averaging or weighting [[8]](#ref-8), and four false matches. Target references: 36, all decided (15 recognizers included, 21 excluded). Read: [[8]](#ref-8), [[7]](#ref-7), [[6]](#ref-6), [[10]](#ref-10), [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5). Known-item recall 1.0 (8 of 8 cited audio-visual recognizers with a record in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yu, W., Zeiler, S., Kolossa, D. “Large-vocabulary Audio-visual Speech Recognition in Noisy Environments.” *2021 IEEE 23rd International Workshop on Multimedia Signal Processing (MMSP)*, 2021, 1-6. doi:[10.1109/MMSP53017.2021.9733452](https://doi.org/10.1109/MMSP53017.2021.9733452). arXiv:[2109.04894](https://arxiv.org/abs/2109.04894). Target. [wiki: arxiv-2109.04894](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2109.04894/article.md)
2. <a id="ref-2"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *Proc. ICASSP*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; state of the art on clean LRS2 at the time. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
3. <a id="ref-3"></a>Yu, J., Zhang, S., Wu, J., Ghorbani, S., Wu, B., Kang, S., et al. “Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset.” *Proc. ICASSP*, 2020, 6984-6988. doi:[10.1109/ICASSP40776.2020.9054127](https://doi.org/10.1109/ICASSP40776.2020.9054127). arXiv:[2001.01656](https://arxiv.org/abs/2001.01656). Prior; hybrid LF-MMI TDNN baseline on clean LRS2. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset) [wiki: arxiv-2001.01656](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.01656/article.md)
4. <a id="ref-4"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *Proc. ICASSP*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Later; best clean LRS2 result in the collection. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
5. <a id="ref-5"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22(15), 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; same group; extends the target with reliability ablations and an end-to-end variant. [later] [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md) [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
6. <a id="ref-6"></a>Talle, B., Wichert, A. “Audio-visual sensorfusion with neural architectures.” *Proc. Auditory-Visual Speech Processing (AVSP)*, 1999. <https://www.isca-archive.org/avsp_1999/talle99_avsp.html> Prior; perceptron over per-channel class hypotheses. [wiki: openaccess_avsp_talle99](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/openaccess_avsp_talle99/article.md)
7. <a id="ref-7"></a>Wand, M., Schmidhuber, J. “Fusion Architectures for Word-based Audiovisual Speech Recognition.” *Proc. Interspeech*, 2020, 3491-3495. doi:[10.21437/Interspeech.2020-2117](https://doi.org/10.21437/Interspeech.2020-2117). Prior; trained fusion network over single-modality word logits. [wiki: isca-wand20-fusionarch](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand20-fusionarch/article.md)
8. <a id="ref-8"></a>Yu, W., Zeiler, S., Kolossa, D. “Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition.” *Proc. EUSIPCO*, 2020, 341-345. doi:[10.23919/EUSIPCO47968.2020.9287841](https://doi.org/10.23919/EUSIPCO47968.2020.9287841). arXiv:[2007.14223](https://arxiv.org/abs/2007.14223). Prior; same group; reliability-driven dynamic stream weights on LRS2. [wiki: arxiv-2007.14223](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.14223/article.md)
9. <a id="ref-9"></a>Yu, W., Zeiler, S., Kolossa, D. “Fusing Information Streams in End-to-End Audio-Visual Speech Recognition.” *Proc. ICASSP*, 2021, 3430-3434. doi:[10.1109/ICASSP39728.2021.9414553](https://doi.org/10.1109/ICASSP39728.2021.9414553). arXiv:[2104.09482](https://arxiv.org/abs/2104.09482). Concurrent; same group. [concurrent] [wiki: arxiv-2104.09482](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.09482/article.md)
10. <a id="ref-10"></a>Lee, J., Park, C. H. “Adaptive Decision Fusion for Audio-Visual Speech Recognition.” *Speech Recognition (InTech)*, 2008. doi:[10.5772/6364](https://doi.org/10.5772/6364). Prior; neural network maps reliabilities to a stream weight. [wiki: doi-10.5772-6364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5772-6364/article.md)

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

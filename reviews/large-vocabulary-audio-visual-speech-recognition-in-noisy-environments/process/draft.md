# Large-vocabulary Audio-visual Speech Recognition in Noisy Environments

Wentao Yu, Steffen Zeiler, Dorothea Kolossa. 2021 IEEE 23rd International Workshop on Multimedia Signal Processing (MMSP), 2021, pp. 1-6. DOI: [10.1109/MMSP53017.2021.9733452](https://doi.org/10.1109/MMSP53017.2021.9733452); arXiv: [2109.04894](https://arxiv.org/abs/2109.04894)

## Verdict

On clean LRS2 the fused system reaches 7.84% WER (Table III) [[1]](#ref-1), behind the best earlier audio-visual results, 4.2% for an end-to-end model trained on LRS2 alone [[2]](#ref-2) and 5.93% for a Kaldi hybrid trained on the same LRS2 sets [[3]](#ref-3); today the best is 1.5% with 3,448 hours of training data [[4]](#ref-4), and on the paper's own noise protocol the authors' later version reaches 13.75% average WER against 16.09% here [[5]](#ref-5). The changed component, a trained recurrent network that maps the streams' state posteriors to fused posteriors, is ahead by design: none of 130 earlier audio-visual recognizers fuses stream posteriors through such a network, and the 12 that use reliability measures turn them into scalar stream weights (Appendix). With the same single-stream models and inputs it cuts average WER from 24.65% for trained stream weighting to 16.09% (Table III). Two claims go further than the data: that reliability measures guide the network, which the authors' later ablation finds worth nothing in this configuration [[5]](#ref-5), and a "fundamentally superior" architecture to oracle weighting, which it beats in 4 of 8 noise conditions and loses to under reverberation<!--calc-->. The 42.18% relative reduction starts from an audio-only baseline at 10.12% clean WER, against 6.71% for the hybrid audio model the paper cites [[3]](#ref-3).

## Against the field, component by component

### M06 Processing: a fusion network over stream posteriors

**Usual approach:** 118 of 130 earlier audio-visual recognizers use no reliability-guided decision fusion (Appendix); the other 12 turn reliability measures into time-varying scalar weights on stream log-posteriors, including a neural network that maps two reliabilities to one weight [[6]](#ref-6) and the authors' own net that maps reliability measures to per-stream weights on LRS2 [[7]](#ref-7). The paper replaces the weighted sum with feed-forward and BLSTM layers that take 3 × 3,856 state posteriors plus 41 reliability indicators (Sec. V-C).

**State of the art:** in 2022 the same group's [later] model reaches 13.75% average WER on this noise protocol by dropping the image-distortion estimates [[5]](#ref-5). On clean LRS2, end-to-end models reached 4.2% before the paper [[2]](#ref-2) and 1.5% in 2023 [[4]](#ref-4), against 7.84% here.

The closest earlier recurrent design fuses BGRU stream encodings with a further BGRU, without reliability inputs, on a 500-word task [[8]](#ref-8). Against cross-entropy stream weighting with the same inputs, the network wins at every SNR and on clean speech (Table III): 8.56 points or 34.7% relative on the average<!--calc-->. The unidirectional variant keeps a 4.36-point lead<!--calc-->, so the gain does not need future context. Verdict: ahead by design.

The explanation is weaker than the result: the [later] paper reports 16.00% average WER for the same network without reliability inputs and 16.09% with them, a difference it finds not significant (Table 7 of [[5]](#ref-5)), so the gain comes from the posterior mapping itself. The paper also reports no early-integration baseline with recurrent layers (Sec. II-A, Sec. V-C), so temporal context and posterior-level fusion are not separated.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2 broadcast speech, pre-train plus training sets | Voiced audio-visual corpora (LRS2, LRS3) | – | standard |
| M02 Training-only supervision | Frame-level state targets from forced alignment of clean audio | Transcripts; frame alignments in hybrid systems | – | standard |
| M03 Training and adaptation | Kaldi hybrid per stream; fusion network trained on noise-augmented data | Per-stream or joint supervised training | – | standard |
| M04 Use-time action | Overt speech, offline (BLSTM); unidirectional variant offered for real time | Overt speech, offline | – | standard |
| M05 Sensors | Single-channel audio; grayscale mouth region and face-shape parameters from one camera | Audio plus mouth-region video | – | standard |
| M06 Processing and decoding | BLSTM network from stream posteriors and reliability measures to fused posteriors | No reliability-guided decision fusion; else scalar stream weights from reliability measures (118) | Same protocol: 13.75% average WER [[5]](#ref-5); clean LRS2: 1.5% [[4]](#ref-4) | ahead |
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
- The fused system on clean speech (7.84%) is worse than the earlier hybrid's audio-only model on the same LRS2 sets (6.71%) [[3]](#ref-3).
- The visual streams average 87.25% and 87.68% WER (Table III), against 48.86% for the earlier hybrid [[3]](#ref-3) and 39.1% for an end-to-end lip reader [[2]](#ref-2); what a competitive visual stream adds is untested.
- Early integration, stream weighting and oracle weighting are worse at 0 dB than at -3 dB (Table III) [[1]](#ref-1); SNRs are drawn at random (Sec. V-A), and the paper does not say whether each column holds the same utterances.

## What the field needs next

- M06: the same network over a modern visual front-end and a lattice-free MMI audio model.
- M06: early integration with the same BLSTM layers and parameter count.
- M12: every test utterance at every SNR, with repeated runs, to judge 1-point differences against oracle weighting.

## Questions for the authors

- Is each test utterance decoded at all seven SNRs, or does each column cover a random subset of the 1,243 utterances?
- Which language model builds the decoding graph?
- What latency does the LSTM-DFN reach, given the real-time claim (Sec. VII)?

## Appendix: literature search

Target first public 2021-09 (arXiv v1, 10 September 2021; MMSP 2021 proceedings, 6 October 2021). Prior before 2021-03; [concurrent] 2021-03 to 2022-03; [later] after.

- M06, topic avsr-posterior-level-fusion-network. Inclusion rule: audio-visual speech recognizers that output words, characters or phones and report an error rate, merged by real title, plus every audio-visual recognizer the target cites; classified by how streams are combined at decision level (no reliability-guided decision fusion; time-varying stream weights from reliability measures combined log-linearly; a trained network from per-stream state posteriors to fused posteriors). Excluded: perception studies, corpora without a recognizer, visual-only lip reading and enhancement-only systems. Fixed or oracle weights count as no reliability-guided fusion; fusion of encoder outputs counts as no network over stream posteriors. Population: the records of the M06 topic table avsr-time-resolved-modality-reliability (slot-filled 7,345 unique studies; keyword matches 349 candidate studies, every one decided), re-dated against the target, plus 7 cited recognizers without a record (Meutzner 2017, Gurban 2008, Abdelaziz 2015, Heckmann 2002, Luettin 2001, Nefian 2002, Receveur 2016), labelled from the target's own description. Included: 130 prior, 12 [concurrent], 184 [later], 1 date unresolved; 35 prior without source text. Per-study labels, prior: no reliability-guided decision fusion 118 of 130; reliability-driven time-varying stream weights 12 of 130; trained network over stream posteriors 0 of 130. [concurrent]: the same group's reliability-guided end-to-end fusion [[9]](#ref-9). Absence check: posterior or likelihood terms near network and fusion terms over the main text of the 95 prior recognizers with source text: 1 hit, a weighted sum of state posteriors [[7]](#ref-7). Target references: 36, all decided (15 recognizers included, 21 excluded as perception, visual-only, review, tool or front-end work). Read: [[7]](#ref-7), [[8]](#ref-8), [[6]](#ref-6), [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5). Known-item recall 1.0 (8 of 8 cited audio-visual recognizers with a record in the collection).

## References

Numbered by first citation. BibTeX in the same order and keys: [large-vocabulary-audio-visual-speech-recognition-in-noisy-environments.bib](large-vocabulary-audio-visual-speech-recognition-in-noisy-environments.bib).

1. <a id="ref-1"></a>Yu, W., Zeiler, S., Kolossa, D. “Large-vocabulary Audio-visual Speech Recognition in Noisy Environments.” *2021 IEEE 23rd International Workshop on Multimedia Signal Processing (MMSP)*, 2021, 1-6. doi:[10.1109/MMSP53017.2021.9733452](https://doi.org/10.1109/MMSP53017.2021.9733452). arXiv:[2109.04894](https://arxiv.org/abs/2109.04894). Target. [wiki: arxiv-2109.04894](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2109.04894/article.md)
2. <a id="ref-2"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *Proc. ICASSP*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; state of the art on clean LRS2 at the time. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
3. <a id="ref-3"></a>Yu, J., Zhang, S., Wu, J., Ghorbani, S., Wu, B., Kang, S., et al. “Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset.” *Proc. ICASSP*, 2020, 6984-6988. doi:[10.1109/ICASSP40776.2020.9054127](https://doi.org/10.1109/ICASSP40776.2020.9054127). arXiv:[2001.01656](https://arxiv.org/abs/2001.01656). Prior; hybrid LF-MMI TDNN baseline on clean LRS2. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset) [wiki: arxiv-2001.01656](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.01656/article.md)
4. <a id="ref-4"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *Proc. ICASSP*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Later; best clean LRS2 result in the collection. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
5. <a id="ref-5"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22(15), 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; same group; extends the target with reliability ablations and an end-to-end variant. [later] [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md) [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
6. <a id="ref-6"></a>Lee, J., Park, C. H. “Adaptive Decision Fusion for Audio-Visual Speech Recognition.” *Speech Recognition (InTech)*, 2008. doi:[10.5772/6364](https://doi.org/10.5772/6364). Prior; neural network maps reliabilities to a stream weight. [wiki: doi-10.5772-6364](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5772-6364/article.md)
7. <a id="ref-7"></a>Yu, W., Zeiler, S., Kolossa, D. “Multimodal Integration for Large-Vocabulary Audio-Visual Speech Recognition.” *Proc. EUSIPCO*, 2020, 341-345. doi:[10.23919/EUSIPCO47968.2020.9287841](https://doi.org/10.23919/EUSIPCO47968.2020.9287841). arXiv:[2007.14223](https://arxiv.org/abs/2007.14223). Prior; same group; reliability-driven dynamic stream weights on LRS2. [wiki: arxiv-2007.14223](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.14223/article.md)
8. <a id="ref-8"></a>Petridis, S., Stafylakis, T., Ma, P., Cai, F., Tzimiropoulos, G., Pantic, M. “End-to-End Audiovisual Speech Recognition.” *Proc. ICASSP*, 2018, 6548-6552. doi:[10.1109/ICASSP.2018.8461326](https://doi.org/10.1109/ICASSP.2018.8461326). arXiv:[1802.06424](https://arxiv.org/abs/1802.06424). Prior; recurrent fusion of stream encodings. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audiovisual-speech-recognition) [wiki: arxiv-1802.06424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06424/article.md)
9. <a id="ref-9"></a>Yu, W., Zeiler, S., Kolossa, D. “Fusing Information Streams in End-to-End Audio-Visual Speech Recognition.” *Proc. ICASSP*, 2021, 3430-3434. doi:[10.1109/ICASSP39728.2021.9414553](https://doi.org/10.1109/ICASSP39728.2021.9414553). arXiv:[2104.09482](https://arxiv.org/abs/2104.09482). Concurrent; same group. [concurrent] [wiki: arxiv-2104.09482](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.09482/article.md)

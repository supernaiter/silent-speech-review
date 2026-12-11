# Lip Reading Using Convolutional Neural Networks

Chirag Khatiwada, Bishesh Pokharel, Mahim Rawal, Rowel Maharjan. Journal of Engineering Issues and Solutions 4(1), 187-198, 2025. [doi:10.3126/joeis.v4i1.81574](https://doi.org/10.3126/joeis.v4i1.81574)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read GRID sentences, two speakers | Read or broadcast sentences |  | ● Standard |
| M02 Teacher signal | GRID transcripts and alignments | Human transcripts |  | ● Standard |
| M03 Train / calibrate | Two GRID speakers, about 2000 videos | 28-29 training speakers (LipNet split) |  | ▼ Behind (Two training speakers against 28-29 in LipNet, Jeon et al. and Wu et al.; see M12. The authors cite compute limits (Sec. 3.4.3).) |
| M04 Use-time act | Voiced speech video, controlled recordings | Voiced speech video |  | ● Standard |
| M05 Sensing | Fixed pixel crop of the mouth region | Mouth-region crop video |  | ● Standard |
| M06 Decoding | Three Conv3D, two BiLSTM layers, 41-unit softmax; CTC not named | LipNet template: 3D-CNN, bidirectional RNN, CTC |  | ● Standard (LipNet's stack with LSTM for GRU; no ablation.) |
| M07 Runtime aids | Decoding and language model not stated | Beam search, sometimes a language model |  | ✕ Not reported |
| M08 Output | Characters | Text |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | GRID transcripts as reference | Corpus transcripts |  | ● Standard |
| M12 Evaluation | One held-out speaker, 50 videos | Four or more held-out test speakers, of 37 GRID decoders | 17 of 37 | ▼ Behind (One unnamed test speaker; comparison with LipNet uses its overlapped-speaker figure.) |
| M13 Hardware & limits | Offline, pre-recorded video | Offline evaluation |  | ● Standard (The authors state the system cannot run in real time (Sec. 3.4.3).) |

</details>

## Verdict

No earlier GRID result shares this paper's protocol (two training speakers, 50 test videos of one held-out speaker); on the nearest measure, unseen-speaker word error rate, its 17.06% [[1]](#ref-1) is above LipNet's 11.4% (13.6% without a language model) on four held-out speakers [[2]](#ref-2) and the best earlier result without data from the test speakers, 5.059% [[3]](#ref-3), still the lowest today; SIFLip reports 6.23 ([concurrent]) [[4]](#ref-4). The recognition network (M06) is standard: three Conv3D and two bidirectional LSTM layers are LipNet's design with LSTM for GRU [[2]](#ref-2), also used by a [concurrent] GRID system [[5]](#ref-5), so the "novel deep-learning architecture" (Abstract) is not novel. Evaluation (M12) is behind: all 17 of the 37 earlier GRID decoders with an unseen-speaker result hold out four or more speakers (Appendix), while this paper tests one unnamed speaker after training on two. The strongest overreach is Sec. 3.3.3, which calls its 83% unseen-speaker word accuracy favourable against LipNet's 95.2%, an overlapped-speaker figure, while LipNet's unseen-speaker figure is 88.6% [[2]](#ref-2). The same 17.06% and 7.12% reappear in a December 2025 paper by other authors with a different network and split, uncited [[6]](#ref-6).

## Against the field, component by component

### M06 Processing and decoding: LipNet's convolutional and recurrent stack

**Usual approach:** LipNet's 2016 template, a spatiotemporal CNN feeding a bidirectional GRU trained with CTC [[2]](#ref-2), is what later GRID decoders vary, for example with a 3D-2D-CNN and bidirectional LSTM [[7]](#ref-7). The paper keeps it: Conv3D layers of 128, 256 and 75 filters, two bidirectional LSTM layers of 256 units, a 41-unit softmax (Sec. 2.4.1). CTC is named nowhere in the paper, whose loss is "categorical cross-entropy" (Sec. 2.4.1). A per-frame 41-way softmax after bidirectional LSTMs fits 40 characters plus a CTC blank, so the stated loss is more likely a description error than a design change<!--calc-->.

**State of the art:** Jeon et al. (2022), with parallel CNN front-ends, reach 5.059% word error rate on LipNet's unseen-speaker split and 1.011% on overlapped speakers [[3]](#ref-3). The paper's split and training set differ, so it measures no gap to this.

With no ablation or same-data baseline, the "Architecture Validation" of Sec. 3.5.2 is unsupported. Verdict: standard.

### M12 Evaluation: one held-out speaker after two training speakers

**Usual approach:** of 37 earlier GRID text decoders, 17 report unseen-speaker results and all hold out four or more speakers, mostly speakers 1, 2, 20 and 22 with 3,971 test videos [[2]](#ref-2) [[7]](#ref-7) [[3]](#ref-3) [[8]](#ref-8) [[9]](#ref-9); the other 20 report no unseen-speaker test (Appendix). The paper trains on two speakers, 1600 videos plus 400 for validation (Sec. 3.2), against LipNet's 28,775 training videos [[2]](#ref-2), about 18 times more<!--calc-->, and tests 50 videos of one unnamed male speaker (Sec. 2.2.1, Sec. 3.2).

**State of the art:** without test-speaker data, 5.059% on LipNet's split (2022) [[3]](#ref-3); with 5 minutes of labelled video from each test speaker, Kim et al. reach 4.17% (2023) [[10]](#ref-10).

The number itself carries little: Jeon et al.'s rerun of LipNet on its own split gives 16.341% [[3]](#ref-3) and SIFLip's table lists LipNet at 17.5 ([concurrent]) [[4]](#ref-4), both near this paper's 17.06%. The verdict rests on the protocol. The closest earlier small-training study, Zhang et al., trains on six GRID speakers and falls from 82.82% on them to 50.32% on nine unseen speakers, at word level [[11]](#ref-11); Wand and Schmidhuber evaluate ten held-out speakers [[12]](#ref-12). One test speaker gives no such spread, so the 17.06% does not support "strong generalization capabilities on unseen data" (Sec. 4); the authors themselves note they used "a condensed subset of the full GRID corpus" (Sec. 3.4.3). Kumar et al. (December 2025) report the identical 17.06% and 7.12% for Conv3D blocks of 64 to 256 filters with CTC and an 80/10/10 speaker-independent split [[6]](#ref-6). Verdict: behind against the best comparable work; LipNet [[2]](#ref-2), Margam et al. [[7]](#ref-7), Jeon et al. [[3]](#ref-3) and Wu et al. [[8]](#ref-8) each test four held-out speakers after training on the rest.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read GRID sentences, two speakers | Read or broadcast sentences | – | standard |
| M02 Training-only supervision | GRID transcripts and alignments | Human transcripts | – | standard |
| M03 Training and adaptation | Two GRID speakers, about 2000 videos | 28-29 training speakers (LipNet split) | – | behind |
| M04 Use-time action | Voiced speech video, controlled recordings | Voiced speech video | – | standard |
| M05 Sensors | Fixed pixel crop of the mouth region | Mouth-region crop video | – | standard |
| M06 Processing and decoding | Three Conv3D, two BiLSTM layers, 41-unit softmax; CTC not named | LipNet template: 3D-CNN, bidirectional RNN, CTC | – | standard |
| M07 Lexicon and LM | Decoding and language model not stated | Beam search, sometimes a language model | – | not reported |
| M08 Output | Characters | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | GRID transcripts as reference | Corpus transcripts | – | standard |
| M12 Evaluation | One held-out speaker, 50 videos | Four or more held-out test speakers, of 37 GRID decoders (17) | Nearest protocol: unseen-speaker WER 5.059% without test-speaker data, LipNet split (2022) [[3]](#ref-3) | behind |
| M13 Device and cost | Offline, pre-recorded video | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- **LipNet comparison.** Sec. 3.3.3 adds "considering the differences in evaluation methodology and dataset complexity", but the hedge does not cure the mismatch of split (Verdict).
- **Validation figures as a gain.** The roughly 2% word error rate at epoch 50 (Sec. 3.3.2), from training curves on the two training speakers, is called "a substantial improvement over existing methods"; the best earlier seen-speaker figure is 1.011% [[3]](#ref-3).
- **Efficiency.** Sec. 3.3.4 claims "reasonable computational requirements"; Sec. 3.4.3 concedes no real-time processing.

## What the field needs next

- M12: the same network on LipNet's unseen-speaker split (speakers 1, 2, 20, 22), so that 17.06% can be placed against 11.4% and 5.059%.
- M03 with M12: a curve over training speakers (2, 4, 8, all) on fixed held-out speakers.
- M06: the loss actually used, and GRU against LSTM, on one split.

## Questions for the authors

- Which GRID speakers were trained and tested, and how were the 50 test videos chosen?
- Is the loss CTC, or cross-entropy per frame against the alignments, and what are the 41 output classes?
- Is decoding greedy or beam search, with any language model?
- Was the epoch-50 model chosen on validation data, and were runs repeated?
- How do the identical 17.06% and 7.12% in Kumar et al. relate to this work?

## Appendix: literature search

- **M12 grid-sentence-lipreading-protocol.** Inclusion rule: GRID text-output lip-reading decoders taking lip or face video, first public 2016-01 to 2024-12 (prior to the target, first public 2025-07), each labelled by the passage describing its evaluation split: unseen-speaker test on four or more held-out speakers, on fewer than four, or no unseen-speaker test; earlier unseen-speaker GRID decoders listed in the comparison tables of read papers but without source text are added and labelled from those tables; synthesis, enhancement, voice-activity detection, analysis-only studies and studies that only mention GRID are excluded; versions merged; 2025-01 to 2026-01 work is [concurrent] and not counted. Keyword matches: 93 unique studies (slot-filled 6,960). Population: 37 prior decoders (33 with source text, 4 without: LRNeuNet, LipNet + LipsID and 3D-ResNet50-TCN-CTC from Jeon et al.'s Table 2, LCSNet from SIFLip's Table 1); unseen-speaker result on four or more held-out speakers 17 (13 from their own text, 4 from those tables); fewer than four 0; no unseen-speaker test 20; none unclassified. Tier: confirmed (design labels per study). Read at the evaluation passage: [[2]](#ref-2), [[3]](#ref-3), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12); [concurrent] [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6). Known-item recall: 1.0 (1 of 1 GRID decoder cited by the target).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Khatiwada, C., Pokharel, B., Rawal, M., Maharjan, R. “Lip Reading Using Convolutional Neural Networks.” *Journal of Engineering Issues and Solutions*, 2025, 4(1), 187-198. doi:[10.3126/joeis.v4i1.81574](https://doi.org/10.3126/joeis.v4i1.81574). Target. Published online 21 July 2025. [wiki: doi-10.3126-joeis.v4i1.81574](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3126-joeis.v4i1.81574/article.md) [wiki: nepjol-81574-cnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/nepjol-81574-cnnlip/article.md)
2. <a id="ref-2"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; spatiotemporal CNN, bidirectional GRU and CTC on GRID; unseen-speaker split of speakers 1, 2, 20 and 22. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
3. <a id="ref-3"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Prior. GRID WER 5.059% unseen and 1.011% overlapped on LipNet's splits. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)
4. <a id="ref-4"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). GRID seen 0.79, unseen 6.23 on LipNet's division (columns labelled CER, text names WER). [concurrent] [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
5. <a id="ref-5"></a>Metipatil, P., SK, P. “Hybrid Attention Mechanisms in 3D CNN for Noise-Resilient Lip Reading in Complex Environments.” *Computer Science & Engineering: An International Journal (CSEIJ)*, 2025, 15(1), 83-93. doi:[10.5121/cseij.2025.15110](https://doi.org/10.5121/cseij.2025.15110). Three Conv3D layers, two BiLSTM layers and CTC on GRID. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hybrid-attention-mechanisms-in-3d-cnn-for-noise-resilient-lip-reading-in-complex-environments) [wiki: cseij-15110-hybatten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cseij-15110-hybatten/article.md)
6. <a id="ref-6"></a>Kumar, K., Gokul, C. P., Bharadwaj, N., Sharma, U., Tabassum, N. “Vision-Based Silent Speech Recognition Using Hybrid 3D-CNN and Bi-LSTM Architecture.” *IRE Journals*, 2025, 9(6). doi:[10.64388/IREV9I6-1713196](https://doi.org/10.64388/IREV9I6-1713196). Reports the same GRID WER 17.06% and CER 7.12% with a differently described network and split; does not cite the target. [concurrent] [wiki: irej-1713196-hybrid](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/irej-1713196-hybrid/article.md) [wiki: doi-10.64388-irev9i6-1713196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64388-irev9i6-1713196/article.md)
7. <a id="ref-7"></a>Margam, D. K., Aralikatti, R., Sharma, T., Thanda, A., A K, P., Roy, S., et al. “LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models.” *arXiv preprint*, 2019. arXiv:[1906.12170](https://arxiv.org/abs/1906.12170). Prior; GRID 1.3% seen and 8.6% unseen WER on LipNet's splits. [wiki: arxiv-1906.12170](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.12170/article.md)
8. <a id="ref-8"></a>Wu, L., Zhang, X., Zhang, Y., Zheng, C., Liu, T., Xie, L., et al. “Landmark-Guided Cross-Speaker Lip Reading with Mutual Information Regularization.” *arXiv preprint*, 2024. arXiv:[2403.16071](https://arxiv.org/abs/2403.16071). Prior; GRID LipNet unseen split 10.21% WER. [wiki: arxiv-2403.16071](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2403.16071/article.md)
9. <a id="ref-9"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). Prior; GRID unseen speakers 9.59% WER without adaptation data, four held-out test speakers. [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)
10. <a id="ref-10"></a>Kim, M., Kim, H., Ro, Y. M. “Prompt Tuning of Deep Neural Networks for Speaker-adaptive Visual Speech Recognition.” *arXiv preprint*, 2023. arXiv:[2302.08102](https://arxiv.org/abs/2302.08102). Prior; GRID LipNet unseen split, 4.17% mean WER with 5 minutes of labelled adaptation data per test speaker. [wiki: arxiv-2302.08102](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08102/article.md)
11. <a id="ref-11"></a>Zhang, X., Xu, Y., Abel, A. K., Smith, L. S., Watt, R., Hussain, A., et al. “Visual Speech Recognition with Lightweight Psychologically Motivated Gabor Features.” *Entropy*, 2020, 22(12), 1367. doi:[10.3390/e22121367](https://doi.org/10.3390/e22121367). Prior; six GRID training speakers, nine unseen test speakers: 82.82% to 50.32% recognition rate. [wiki: doi-10.3390-e22121367](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-e22121367/article.md)
12. <a id="ref-12"></a>Wand, M., Schmidhuber, J. “Improving Speaker-Independent Lipreading with Domain-Adversarial Training.” *Proc. Interspeech 2017*, 2017, 3662-3666. doi:[10.21437/Interspeech.2017-421](https://doi.org/10.21437/Interspeech.2017-421). arXiv:[1708.01565](https://arxiv.org/abs/1708.01565). Prior; cross-speaker GRID word lipreading with few training speakers and ten held-out evaluation speakers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-speaker-independent-lipreading-with-domain-adversarial-training) [wiki: arxiv-1708.01565](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01565/article.md) [wiki: isca-wand17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_interspeech/article.md) [wiki: isca-wand17-domainadv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17-domainadv/article.md) [wiki: isca-wand17_dalip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_dalip/article.md) [wiki: isca-wand17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wand17_lipread/article.md)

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
- [`components/M12/grid-sentence-lipreading-protocol.csv`](../../components/M12/grid-sentence-lipreading-protocol.csv): M12 topic "grid-sentence-lipreading-protocol", every candidate paper with its decision (6960 slot-filled, 93 pattern match, usual design in 54, 5 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Automatic lipreading using convolutional neural networks and orthogonal moments](../automatic-lipreading-using-convolutional-neural-networks-and-orthogonal-moments/) (2025). Its 98.65% AVLetters2 letter accuracy has no stated test split; the baselines it beats by 39 points are AVLetters results from a different corpus.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Hybrid Attention Mechanisms in 3D CNN for Noise-Resilient Lip Reading in Complex Environments

Prabhuraj Metipatil, Pranav SK. Computer Science & Engineering: An International Journal (CSEIJ) 15(1), 83-93, 2025. [doi:10.5121/cseij.2025.15110](https://doi.org/10.5121/cseij.2025.15110)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read GRID command sentences (34 speakers) | Read or broadcast sentences |  | ● Standard |
| M02 Teacher signal | GRID alignment transcripts, silence removed | Human transcripts |  | ● Standard |
| M03 Train / calibrate | Supervised training on GRID | Supervised training on the benchmark's training set |  | ● Standard |
| M04 Use-time act | Voiced speech video, clean recordings only | Voiced speech video |  | ● Standard (Noise resilience in the title is not tested; noisy video is future work (Sec. 5).) |
| M05 Sensing | Static mouth-region crop | Mouth-region crop video |  | ● Standard |
| M06 Decoding | Three Conv3D layers, two BiLSTM layers, character CTC; no attention module | No attention module in the visual front-end | 33 of 35 | ● Standard (The hybrid attention named in the title is absent from the method.) |
| M07 Runtime aids | Decoding and language model not stated | Beam search, often with a language model |  | ✕ Not reported |
| M08 Output | Characters | Text |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | GRID transcripts as reference | Corpus transcripts |  | ● Standard |
| M12 Evaluation | WER, CER, accuracy, precision, recall and F1 over training epochs; no test partition stated | Test partition or speaker condition stated | 30 of 33 | ▼ Behind (WER 0.0033 sits beside 88.7% accuracy.) |
| M13 Hardware & limits | Streamlit web application, about 20 M parameters | Offline evaluation; some systems add a demo application |  | ● Standard (A Flask deployment of the same design appeared in 2024 [@cherif2024flask].) |

</details>

## Verdict

The GRID result has no shared measure with earlier work: the paper reports a word error rate of 0.0033 and an accuracy of 88.7% with no test split [[1]](#ref-1), while the best earlier visual-only GRID word error rates on LipNet's splits were 1.011% on seen and 5.059% on unseen speakers, from Jeon et al., the paper's own reference 2 [[2]](#ref-2); today seen speakers stand at 0.79 ([concurrent], column labelled CER) [[3]](#ref-3) and 5.059% is still the lowest unseen figure. Read as a fraction, 0.0033 would be about three times lower than the best earlier seen-speaker figure (1.011%), and the paper's own 88.7% sequence accuracy contradicts it<!--calc-->. The changed component, the recognition network (M06), is standard: three Conv3D layers, two BiLSTM layers and character CTC follow LipNet's design [[4]](#ref-4), and the "hybrid attention mechanisms" of the title appear nowhere in the method (Sec. 3.2, Sec. 4.2), matching the 33 of 35 earlier GRID or CMLR decoders with no front-end attention (Appendix). Evaluation (M12) is behind: 30 of 33 earlier GRID decoders state how their test set was formed (Appendix), this paper does not, and Sec. 4.2 and Table 1 set its number beside word-classification accuracies from another benchmark.

## Against the field, component by component

### M06 Recognition network: 3D-CNN, BiLSTM and CTC, presented as hybrid attention

**Usual approach:** 33 of 35 earlier GRID or CMLR text decoders pass 3D-CNN or ResNet features to the sequence model with no attention module in the front-end (Appendix). The paper's network, three Conv3D layers, two bidirectional LSTM layers and a character softmax trained with CTC (Sec. 3.4, Sec. 4.2), is LipNet's 2016 design with LSTM in place of GRU [[4]](#ref-4). Earlier front-end attention on GRID, 3D-FPA's mask [[5]](#ref-5) and LipFormer's channel attention [[6]](#ref-6), is neither cited (References) nor matched.

**State of the art:** on LipNet's GRID splits, Jeon et al. (2022) reach 1.011% word error rate on seen and 5.059% on unseen speakers without attention, one report without repeated runs [[2]](#ref-2); Margam et al. (2019) report 1.3% and 8.6% [[7]](#ref-7). SIFLip (2025) lowers seen speakers to 0.79 but reaches 6.23 on unseen, in columns labelled CER ([concurrent]) [[3]](#ref-3).

Neither Sec. 3.2 nor the layer list in Sec. 4.2 computes an attention weight. The only departure from LipNet is the web front-end (M13), and a Flask application around the same model on GRID, dated November 2024 on its cover page and posted in April 2025, is [concurrent] [[8]](#ref-8). Verdict: standard; the architecture is the field's default for GRID and the claimed attention does not exist.

### M12 Evaluation: no test split, and incompatible metrics

**Usual approach:** 30 of 33 earlier GRID text decoders state how the test set was formed: held-out speakers, 255 random sentences per speaker, or a train/test ratio (Appendix). LipNet defines both splits [[4]](#ref-4). The paper states only that GRID has 34 speakers (Sec. 4.1) and that "the evaluation was conducted across multiple epochs" (Sec. 4.2).

**State of the art:** per split, as in M06: 1.011% and 5.059% (2022) [[2]](#ref-2).

The omission undoes the headline. Accuracy, precision, recall and F1 are all 0.887 and plotted over training epochs (Sec. 4.2, Fig. 3). A word error rate of 0.0033 is incompatible with 88.7% of sequences correct (Sec. 4.2), since one wrong word already makes a six-word GRID sentence wrong<!--calc-->; LipNet reached 95.2% word accuracy at 4.8% WER on overlapped speakers [[4]](#ref-4). Sec. 4.2 sets 87.65% against "3D-Conv + ResNet18 + KD" at 88.5% and 36.4 million parameters, which match LRW word-classification results [[9]](#ref-9), and Table 1 against MS-TCN rows at 87.2%, so the claim of "competitive performance" (Sec. 4.2) compares across benchmarks. Verdict: behind against the best comparable work, LipNet [[4]](#ref-4): like most earlier GRID decoders (Appendix) it states the split this paper omits, and without one neither the 0.0033 nor Table 1 can be placed.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read GRID command sentences (34 speakers) | Read or broadcast sentences | – | standard |
| M02 Training-only supervision | GRID alignment transcripts, silence removed | Human transcripts | – | standard |
| M03 Training and adaptation | Supervised training on GRID | Supervised training on the benchmark's training set | – | standard |
| M04 Use-time action | Voiced speech video, clean recordings only | Voiced speech video | – | standard |
| M05 Sensors | Static mouth-region crop | Mouth-region crop video | – | standard |
| M06 Processing and decoding | Three Conv3D layers, two BiLSTM layers, character CTC; no attention module | No attention module in the visual front-end (33) | GRID 1.011% WER seen and 5.059% unseen on LipNet's splits (2022) [[2]](#ref-2); seen 0.79 (column labelled CER) in 2025 [[3]](#ref-3); unseen best remains 5.059 | standard |
| M07 Lexicon and LM | Decoding and language model not stated | Beam search, often with a language model | – | not reported |
| M08 Output | Characters | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | GRID transcripts as reference | Corpus transcripts | – | standard |
| M12 Evaluation | WER, CER, accuracy, precision, recall and F1 over training epochs; no test partition stated | Test partition or speaker condition stated (30) | – | behind |
| M13 Device and cost | Streamlit web application, about 20 M parameters | Offline evaluation; some systems add a demo application | – | standard |

## Where the claims outrun the evidence

- **Noise resilience.** GRID is described as "clean audio-visual data that includes minimal background noise" (Sec. 4.1) and no degraded test exists; the authors themselves defer "videos with noisy backgrounds" to future work (Sec. 5).
- **Headline numbers.** Accuracy is 88.7% (Sec. 4.2), 87.65% (Table 1) and 87% (Sec. 5).
- **Related work.** Reference 2 is credited to "X. Zhao, S. Li, Y. Liu, and X. Zhu" in 2023 with 76.6% accuracy and 23.4% WER on GRID (Sec. 2); the paper with that title is by Jeon et al., whose network reaches 5.059% WER on unseen and 1.011% on overlapped speakers [[2]](#ref-2); neither 76.6% nor 23.4% appears in it.

## What the field needs next

- M12: GRID results on both LipNet splits, with test sizes, against Jeon et al. on the same partition.
- M06: if attention is meant, an ablation against 3D-FPA's mask and LipFormer's channel attention on one split.
- M04: a noisy or occluded GRID test, since the title claims noise resilience.

## Questions for the authors

- Which speakers and sentences form the test set, and how many utterances?
- Are 0.0033 and 0.0008 fractions or percentages, and on which data were they computed relative to the 88.7% accuracy?
- Where is the hybrid attention?
- Which decoding and language model, if any, were used?
- Which dataset do the Table 1 rows come from?

## Appendix: literature search

- **M06 grid-cmlr-lipreading-front-end-attention.** Inclusion rule: the topic's standing rule (GRID or CMLR text-output lip-reading decoders, classified by attention inside the visual front-end), re-dated so that prior means first public before 2024-08. Keyword matches: 104 unique studies (slot-filled 7,345). Prior decoders with source text: 35; no front-end attention 33 of 35, front-end attention 2 (3D-FPA [[5]](#ref-5); LipFormer [[6]](#ref-6)); 9 prior studies without source text. Tier: confirmed (design labels per study). Read in full: [[6]](#ref-6), [[5]](#ref-5), [[3]](#ref-3). Known-item recall: 1 of 1 for this review's seed (the cited GRID decoder [[2]](#ref-2)); 0.875 for the topic's earlier eight-seed set.
- **M12 grid-sentence-lipreading-protocol.** Inclusion rule: GRID text-output decoders taking lip or face video, first public 2016-01 to 2024-07, with source text, labelled by the passage describing the evaluation data; synthesis-only systems, studies that only mention GRID, the Lombard GRID corpus and pre-2016 HMM systems are excluded; concurrent work is listed but not counted. Keyword matches: 93 unique studies. Population: 33 decoders (four added by a GRID text scan of 2016-2024 studies); test partition or speaker condition stated 30 of 33; not stated 3. Tier: confirmed (design labels per study). Read in full: [[4]](#ref-4), [[2]](#ref-2), [[7]](#ref-7), [[6]](#ref-6), [[3]](#ref-3), [[8]](#ref-8); LRW comparison [[9]](#ref-9). Known-item recall: 1 of 1.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Metipatil, P., SK, P. “Hybrid Attention Mechanisms in 3D CNN for Noise-Resilient Lip Reading in Complex Environments.” *Computer Science & Engineering: An International Journal (CSEIJ)*, 2025, 15(1), 83-93. doi:[10.5121/cseij.2025.15110](https://doi.org/10.5121/cseij.2025.15110). Target. Vol 15, No 1, February 2025. [wiki: cseij-15110-hybatten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cseij-15110-hybatten/article.md)
2. <a id="ref-2"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Prior; the target's reference [2]. GRID WER 5.059% unseen and 1.011% overlapped on LipNet's splits. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)
3. <a id="ref-3"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). GRID seen 0.79, unseen 6.23 on LipNet's division (columns labelled CER, text names WER). [concurrent] [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
4. <a id="ref-4"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; 3D-CNN, bidirectional GRU and CTC on GRID with both splits defined. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
5. <a id="ref-5"></a>Xiao, J. “3D Feature Pyramid Attention Module for Robust Visual Speech Recognition.” *arXiv preprint*, 2018. arXiv:[1810.06178](https://arxiv.org/abs/1810.06178). Prior; pixel-level spatio-temporal attention mask in LipNet's front-end on GRID. [wiki: arxiv-1810.06178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1810.06178/article.md)
6. <a id="ref-6"></a>Xue, F., Li, Y., Liu, D., Xie, Y., Wu, L., Hong, R. “LipFormer: Learning to Lipread Unseen Speakers Based on Visual-Landmark Transformers.” *IEEE Transactions on Circuits and Systems for Video Technology*, 2023, 33(9), 4507-4517. doi:[10.1109/TCSVT.2023.3282224](https://doi.org/10.1109/TCSVT.2023.3282224). arXiv:[2302.02141](https://arxiv.org/abs/2302.02141). Prior; GRID 1.45% overlapped and 9.64% unseen WER; front-end channel attention. [wiki: arxiv-2302.02141](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.02141/article.md) [wiki: doi-10.1109-tcsvt.2023.3282224](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tcsvt.2023.3282224/article.md)
7. <a id="ref-7"></a>Margam, D. K., Aralikatti, R., Sharma, T., Thanda, A., A K, P., Roy, S., et al. “LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models.” *arXiv preprint*, 2019. arXiv:[1906.12170](https://arxiv.org/abs/1906.12170). Prior; GRID 1.3% seen and 8.6% unseen WER on LipNet's splits. [wiki: arxiv-1906.12170](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.12170/article.md)
8. <a id="ref-8"></a>Cherif, A. “Real-Time Lip Reading and Speech Synthesis Using CTC-CNN-BiLSTM Networks with Flask Deployment.” *OSF Preprints*, 2024. <https://osf.io/ncdtp_v1/> Cover page dated November 2024; OSF posting April 2025. 3D-CNN, BiLSTM and CTC on GRID with a Flask web application. [concurrent] [wiki: osf-ncdtp_v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/osf-ncdtp_v1/article.md)
9. <a id="ref-9"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *2021 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). Prior; LRW word classification 88.5% and 36.4 M-parameter ResNet-18 MS-TCN. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-practical-lipreading-with-distilled-and-efficient-models) [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)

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
- [`components/M06/grid-cmlr-lipreading-front-end-attention.csv`](../../components/M06/grid-cmlr-lipreading-front-end-attention.csv): M06 topic "grid-cmlr-lipreading-front-end-attention", every candidate paper with its decision (7345 slot-filled, 104 pattern match, usual design in 36, 7 read in full)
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

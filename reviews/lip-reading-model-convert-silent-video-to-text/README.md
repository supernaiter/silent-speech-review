# LIP READING MODEL – CONVERT SILENT VIDEO TO TEXT

Pradnya Kasture, Titiksha Chaudhari, Vishwa Patil, Snehal Chougule. International Research Journal of Modernization in Engineering Technology and Science 7(11), 7629-7633, 2025. [doi:10.56726/IRJMETS86256](https://doi.org/10.56726/IRJMETS86256)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read GRID command sentences (34 speakers) | Read or broadcast sentences |  | ● Standard |
| M02 Teacher signal | GRID transcripts as character targets | Human transcripts |  | ● Standard |
| M03 Train / calibrate | Supervised training on GRID; 100 epochs (Sec. II) or 30 epochs (Sec. IV) | Supervised training on the benchmark's training set |  | ● Standard (Two training set-ups are given.) |
| M04 Use-time act | Voiced speech video, visual stream only | Voiced speech video |  | ● Standard |
| M05 Sensing | Mouth crop (Dlib landmarks; the overview names MTCNN or MediaPipe), grayscale, 140 x 46 pixels | Mouth-region crop video |  | ● Standard |
| M06 Decoding | 3D-CNN with EfficientNetB0, BiLSTM, character CTC (LipSyncNet's design) | 3D-convolution front-end, bidirectional recurrent back-end, CTC | 15 of 36 | ● Standard (LipSyncNet's network under the same name.) |
| M07 Runtime aids | CTC decoding; beam search and language model not stated | Beam search, often with a language model |  | ✕ Not reported |
| M08 Output | Characters | Text |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | GRID transcripts as reference | Corpus transcripts |  | ● Standard |
| M12 Evaluation | WER 7.9% and 8.2% with no split or speaker condition; 8.2% coincides with the value listed for LipSyncNet; Table 1 scores five generic classifiers | Test partition or speaker condition stated | 32 of 36 | ▼ Behind (Claim to outperform LipNet and LCANet not supported.) |
| M13 Hardware & limits | Streamlit web demo via ngrok; parameter count not given | Offline evaluation; parameter count sometimes reported |  | ● Standard |

</details>

## Verdict

The paper's GRID word error rates, 7.9% and 8.2% [[1]](#ref-1), name no split, but under either split they trail the best earlier results, 1.011% on overlapped and 5.059% on unseen speakers [[2]](#ref-2); today the lowest overlapped-speaker figure is 0.79% ([concurrent]) [[3]](#ref-3), and 5.059% still leads on unseen speakers. The paper takes the name and design of LipSyncNet [[4]](#ref-4), with that article's running header left inside its fourth reference, and its 8.2% coincides with the value a [concurrent] comparison lists for LipSyncNet [[5]](#ref-5). The recognition network (M06) is therefore standard: 15 of 36 earlier GRID decoders with a stated network pair 3D convolution, a bidirectional recurrent layer and CTC (Appendix). Evaluation (M12) is behind: 32 of 36 earlier GRID decoders state how their test set was formed (Appendix), while this paper states none. Its claim to outperform LipNet and LCANet fails on overlapped speakers, where they report 4.8% (with a language model) and 2.9% [[6]](#ref-6) [[7]](#ref-7), and on unseen speakers LipSound2, its first reference, reports 7.3% [[8]](#ref-8).

## Against the field, component by component

### M06 Recognition network: LipSyncNet's 3D-CNN, EfficientNetB0, BiLSTM and CTC

**Usual approach:** 15 of 36 earlier GRID text decoders with a stated network pass 3D-convolution features to a bidirectional recurrent layer trained with CTC (Appendix), the design LipNet introduced in 2016 [[6]](#ref-6). Six use a BiLSTM, among them LipSyncNet (August 2024): 3D-CNN with EfficientNetB0, BLSTM and CTC [[5]](#ref-5). The paper adopts this design under the same name (Abstract); Sec. II even leaves the back-end open, "(Bi-LSTM) or Transformer network" and "(CTC) or Attention mechanisms".

**State of the art:** within this family, Jeon et al. (2022) reach 5.059% word error rate on unseen and 1.011% on overlapped speakers on LipNet's splits [[2]](#ref-2); today the lowest overlapped-speaker figure is 0.79% ([concurrent]; column labelled CER, text naming WER) [[3]](#ref-3). The paper's 7.9% is about 7.8 times the best overlapped and 1.6 times the best unseen figure<!--calc-->.

No ablation isolates EfficientNetB0, and the design had been published about 15 months earlier<!--calc-->. Verdict: standard.

### M12 Evaluation: no split, two figures and an unrelated comparison table

**Usual approach:** 32 of 36 earlier GRID decoders state the test partition or speaker condition (Appendix). LipNet holds out speakers 1, 2, 20 and 22 [[6]](#ref-6), LCANet tests 255 sentences per speaker [[7]](#ref-7), and LipSound2 reports both conditions [[8]](#ref-8). This paper names no partition, test speakers or test-set size (Sec. II, Sec. IV), and its only comparison table scores five generic classifiers at 82.3-89.4% accuracy, none identified as the proposed network or carrying the 96.7% of Sec. II (Table 1) [[1]](#ref-1).

**State of the art:** 1.011% overlapped and 5.059% unseen-speaker word error rate on LipNet's splits (2022) [[2]](#ref-2); today 0.79% on overlapped speakers ([concurrent]) [[3]](#ref-3), while 5.059% still leads on unseen speakers.

This undoes the conclusion of Sec. II, "outperforming earlier lip-reading systems such as LipNet and LCANet". On overlapped speakers LipNet's 4.8% (5.6% without a language model) and LCANet's 2.9% [[6]](#ref-6) [[7]](#ref-7) are below both of the paper's figures. On unseen speakers LipNet's 11.4% (13.6% without) is higher, but LipSound2 reported 7.3% without and 6.4% with a language model [[8]](#ref-8). The 8.2% coincides with the value LipSyncLite lists for LipSyncNet [[5]](#ref-5); Sec. II pairs it with 100 training epochs, while Sec. IV reports 7.9% after 30 epochs in PyTorch [[1]](#ref-1). Verdict: behind the best comparable work; LipNet, LCANet, LipSound2 and Jeon et al., all read, state their test condition.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read GRID command sentences (34 speakers) | Read or broadcast sentences | – | standard |
| M02 Training-only supervision | GRID transcripts as character targets | Human transcripts | – | standard |
| M03 Training and adaptation | Supervised training on GRID; 100 epochs (Sec. II) or 30 epochs (Sec. IV) | Supervised training on the benchmark's training set | – | standard |
| M04 Use-time action | Voiced speech video, visual stream only | Voiced speech video | – | standard |
| M05 Sensors | Mouth crop (Dlib landmarks; the overview names MTCNN or MediaPipe), grayscale, 140 x 46 pixels | Mouth-region crop video | – | standard |
| M06 Processing and decoding | 3D-CNN with EfficientNetB0, BiLSTM, character CTC (LipSyncNet's design) | 3D-convolution front-end, bidirectional recurrent back-end, CTC (15) | GRID 5.059% WER on unseen and 1.011% on overlapped speakers, LipNet's splits (2022) [[2]](#ref-2) | standard |
| M07 Lexicon and LM | CTC decoding; beam search and language model not stated | Beam search, often with a language model | – | not reported |
| M08 Output | Characters | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | GRID transcripts as reference | Corpus transcripts | – | standard |
| M12 Evaluation | WER 7.9% and 8.2% with no split or speaker condition; 8.2% coincides with the value listed for LipSyncNet; Table 1 scores five generic classifiers | Test partition or speaker condition stated (32) | GRID 1.011% WER overlapped and 5.059% unseen, LipNet's splits (2022) [[2]](#ref-2); 0.79% overlapped ([concurrent]) [[3]](#ref-3) | behind |
| M13 Device and cost | Streamlit web demo via ngrok; parameter count not given | Offline evaluation; parameter count sometimes reported | – | standard |

## Where the claims outrun the evidence

- **Untraced result.** Sec. II presents 8.2% word error rate and 96.7% accuracy as this model's result [[1]](#ref-1); the 8.2% coincides with the value a later comparison lists for LipSyncNet [[5]](#ref-5), and the paper ties it to no experiment of its own.
- **Lightweight.** Sec. II calls the architecture lightweight [[1]](#ref-1) but gives no parameter count; LipSyncNet is listed at 307,595,340 parameters [[5]](#ref-5).
- **Robustness and fusion.** The Abstract claims robustness to speaker and lighting variations and improved multimodal fusion [[1]](#ref-1); only video is used and nothing varies speaker or lighting (Sec. II, Sec. IV).
- **Internal consistency.** The Introduction's result sentence, "The model achieved a outperforming prior architectures", has lost its number (Sec. I), and face detection is MTCNN or MediaPipe in the overview but Dlib in the crop step (Sec. II) [[1]](#ref-1).

## What the field needs next

- M12: results on LipNet's overlapped and unseen-speaker splits, with LipNet, LCANet, LipSound2 and LipSyncNet in the same table, from a documented run.
- M06: an ablation of EfficientNetB0 against LipNet's plain 3D-convolution front-end on the same split.

## Questions for the authors

- Which speakers and how many utterances form the test set?
- Which run produced 7.9% and which 8.2%?
- Is CTC decoding greedy or beam search, and is a language model used?

## Appendix: literature search

- **M06 grid-sentence-lipreading-network-family.** Inclusion rule: GRID text-output lip-reading decoders first public 2016-01 to 2025-04 (prior to the target's 2025-11; [concurrent] 2025-05 to 2026-05), labelled by the method passage that defines the network: 3D-convolution front-end, bidirectional recurrent back-end (BiLSTM or BiGRU) and CTC, or another design; speech synthesis with no text output, enhancement, Lombard GRID, studies that only mention GRID and pre-2016 HMM systems excluded; synthesis-then-recognition systems with GRID word error rates included; versions merged. Keyword matches: 93 unique studies (slot-filled 7,345). Population: 37 prior decoders; 3D convolution, bidirectional recurrence and CTC 15 of 36 with a stated network (BiLSTM 6: Kandala et al. 2019, Margam et al. 2019, Lip2Text 2024, LipSyncNet 2024, Cherif 2024, Metipatil and SK 2025; BiGRU 9); other designs 21; network not stated 1. LipSyncNet has no source text in the collection and is labelled from its abstract and the description in [[5]](#ref-5). Works the target cites and excluded: two surveys and one review (its references 2, 3 and 10); Li et al. 2023 and Jeon and Kim 2022 (GRID not used); Sheng et al. 2022, Wang et al. 2022 and Miled et al. 2023 (word-level benchmarks); Haq et al. 2022 (Mandarin data); Ramadan 2021 (attack detection). Tier: confirmed (design labels per study). Read in full: [[6]](#ref-6), [[2]](#ref-2), [[8]](#ref-8), [[5]](#ref-5). Known-item recall: 3 of 3 (1.0; LipNet, LCANet and LipSound2, the GRID decoders the target names that are in the collection).
- **M12 grid-sentence-lipreading-protocol.** Inclusion rule: the M06 population, labelled by the passage that describes the evaluation data: test partition or speaker condition stated (held-out speakers, 255 sentences per speaker, or a stated train/test ratio) or none. Keyword matches: 93 unique studies (slot-filled 6,960). States the test condition: 32 of 36 with source text; none stated: 4 (arXiv 2003.03983, the 2021 ISPRS paper, Research Square rs-2932736, Metipatil and SK 2025); LipSyncNet unclassified. Tier: confirmed. Read in full: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[2]](#ref-2), [[9]](#ref-9), [[3]](#ref-3), [[5]](#ref-5). State of the art: 1.011% overlapped and 5.059% unseen [[2]](#ref-2); today 0.79% overlapped [[3]](#ref-3) and 0.99% with no split named ([concurrent]) [[9]](#ref-9); 5.059% still lowest on unseen speakers. Known-item recall: 3 of 3 (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kasture, P., Chaudhari, T., Patil, V., Chougule, S. “Lip Reading Model – Convert Silent Video to Text.” *International Research Journal of Modernization in Engineering Technology and Science (IRJMETS)*, 2025, 7(11), 7629-7633. doi:[10.56726/IRJMETS86256](https://doi.org/10.56726/IRJMETS86256). Target. Volume 07 Issue 11, November 2025. [wiki: irjmets-86256-lipmodel](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/irjmets-86256-lipmodel/article.md) [wiki: irjmets-86256-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/irjmets-86256-lipread/article.md)
2. <a id="ref-2"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Prior. GRID WER 5.059% unseen and 1.011% overlapped on LipNet's splits. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)
3. <a id="ref-3"></a>Li, Y., Xue, F., Li, S., Zhang, J., Yang, S., Guo, D., et al. “Learning Speaker-Invariant Visual Features for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.07572](https://arxiv.org/abs/2506.07572). GRID on LipNet's division: 0.79 seen and 6.23 unseen speakers (column labelled CER, text names WER). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-speaker-invariant-visual-features-for-lipreading) [wiki: arxiv-2506.07572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.07572/article.md)
4. <a id="ref-4"></a>Jeevakumari, S. A. A., Dey, K. “LipSyncNet: A Novel Deep Learning Approach for Visual Speech Recognition in Audio-Challenged Situations.” *IEEE Access*, 2024, 12, 110891-110904. doi:[10.1109/ACCESS.2024.3436931](https://doi.org/10.1109/ACCESS.2024.3436931). Not cited by the target; its running header appears inside the target's reference [4]. 3D-CNN with EfficientNetB0, BiLSTM and CTC on GRID.
5. <a id="ref-5"></a>Madhavi, G., Vamsi, D., Veeraiah, R. “LipSyncLite: An Efficient Lip-movement-based Visual Speech Recognition.” *International Journal of Engineering Research & Technology (IJERT)*, 2026, 15(4). doi:[10.5281/zenodo.19695886](https://doi.org/10.5281/zenodo.19695886). Table VI lists LipSyncNet at 0.082 WER, 307,595,340 parameters and 46.8 h of training. [concurrent] [wiki: zenodo-19695886-lipsynclite](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/zenodo-19695886-lipsynclite/article.md) [wiki: zenodo-19695887-lipsynclite](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/zenodo-19695887-lipsynclite/article.md)
6. <a id="ref-6"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; the target claims to outperform it. GRID WER 4.8% overlapped and 11.4% unseen (speakers 1, 2, 20, 22 held out). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
7. <a id="ref-7"></a>Xu, K., Li, D., Cassimatis, N., Wang, X. “LCANet: End-to-End Lipreading with Cascaded Attention-CTC.” *IEEE International Conference on Automatic Face and Gesture Recognition (FG)*, 2018, 548-555. arXiv:[1803.04988](https://arxiv.org/abs/1803.04988). Prior; the target claims to outperform it. GRID WER 2.9% with 255 test sentences per speaker. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lcanet-end-to-end-lipreading-with-cascaded-attention-ctc) [wiki: arxiv-1803.04988](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1803.04988/article.md)
8. <a id="ref-8"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35(2), 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). Prior; the target's reference [1]. GRID WER 1.9% speaker-dependent and 7.3% speaker-independent (1.5% and 6.4% with a language model). [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md) [wiki: doi-10.1109-tnnls.2022.3191677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnnls.2022.3191677/article.md)
9. <a id="ref-9"></a>Xue, F., Zhu, B., Jia, W., Li, S., Li, Y., Zhang, J., et al. “LinProVSR: Linguistics-Knowledge Guided Progressive Disambiguation Network for Visual Speech Recognition.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2026, 40(14), 11505-11513. doi:[10.1609/aaai.v40i14.38133](https://doi.org/10.1609/aaai.v40i14.38133). GRID WER 0.99%, visual only, split type not named. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/linprovsr-linguistics-knowledge-guided-progressive-disambiguation-network-for-visual-speech-recognition) [wiki: aaai-38133-linprovsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/aaai-38133-linprovsr/article.md)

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
- [`components/M06/grid-sentence-lipreading-network-family.csv`](../../components/M06/grid-sentence-lipreading-network-family.csv): M06 topic "grid-sentence-lipreading-network-family", every candidate paper with its decision (7345 slot-filled, 93 pattern match, usual design in 14, 7 read in full)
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

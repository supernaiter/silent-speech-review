# Vision-Based Silent Speech Recognition Using Hybrid 3D-CNN and Bi-LSTM Architecture

Kaushal Kumar, C P Gokul, Nakul Bharadwaj, Ujjval Sharma, Nazia Tabassum. IRE Journals 9(6), 2295-2303, 2025. [doi:10.64388/IREV9I6-1713196](https://doi.org/10.64388/IREV9I6-1713196)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read GRID command sentences (34 speakers) | Read or broadcast sentences |  | ● Standard |
| M02 Teacher signal | GRID transcripts as character targets | Human transcripts |  | ● Standard |
| M03 Train / calibrate | Supervised training on GRID, 70 epochs, no pre-training | Supervised training on the benchmark's training set |  | ● Standard |
| M04 Use-time act | Voiced speech video, frontal and clean | Voiced speech video |  | ● Standard |
| M05 Sensing | Mouth crop from face-mesh landmarks, 96 x 96 grayscale | Mouth-region crop video |  | ● Standard |
| M06 Decoding | Three 3D convolutional blocks, one BiLSTM layer, character CTC | 3D-convolution front-end, bidirectional recurrent back-end, CTC | 14 of 33 | ● Standard (LipNet's design with LSTM in place of GRU.) |
| M07 Runtime aids | Decoding not stated; language model listed as future work | Beam search, often with a language model |  | ✕ Not reported |
| M08 Output | Characters | Text |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | GRID transcripts as reference | Corpus transcripts |  | ● Standard |
| M12 Evaluation | 17.06% WER and 7.12% CER, a pair identical to an earlier paper's; test speakers not named; self-trained baselines only | Unseen-speaker test on four or more held-out speakers | 17 of 38 | ▼ Behind (The stated 44.3% gain over the HMM baseline is the ratio 17.06/38.5.) |
| M13 Hardware & limits | 8.2 M parameters; 12 frames per second on CPU, 40 on GPU | Offline evaluation; parameter count sometimes reported |  | ● Standard |

</details>

## Verdict

The headline pair, 17.06% WER and 7.12% CER on GRID [[1]](#ref-1), is identical to the pair Khatiwada et al. published in July 2025 ([concurrent]) for a different network trained with cross-entropy and tested on 50 videos of one held-out speaker [[2]](#ref-2); the paper does not cite that work, so its figures cannot be attributed to the CTC model and 80/10/10 split it describes, and the result has no shared measure with earlier work. Taken at face value, 17.06% is worse than LipNet's 11.4% (13.6% without a language model) [[3]](#ref-3) and than 5.059% [[4]](#ref-4), still the lowest unseen-speaker figure without data from the test speakers (Appendix). The recognition network (M06) is standard: 3D convolution, a bidirectional LSTM and CTC is LipNet's design with LSTM for GRU, shared by 14 of 33 earlier GRID decoders with a stated network (Appendix). Evaluation (M12) is behind: all 17 of the 38 earlier GRID decoders with an unseen-speaker result hold out four or more speakers, 13 of them LipNet's (Appendix), while this paper names none and compares only with models it trained itself (Table I). Its 10-12% "intrinsic visual ambiguity limit" (Sec. IV.F) sits above unseen-speaker results of 11.4%, 8.6% and 5.059% published before it [[3]](#ref-3) [[5]](#ref-5) [[4]](#ref-4).

## Against the field, component by component

### M06 Recognition network: 3D-CNN, BiLSTM and CTC

**Usual approach:** 14 of 33 earlier GRID text decoders with a stated network pass 3D-convolution features to a bidirectional recurrent layer trained with CTC (Appendix), the design LipNet introduced in 2016 [[3]](#ref-3) and that the paper credits to LipNet as "3D-CNNs followed by Bi-GRUs and CTC loss" (Sec. II.E). Five of the 14 use a BiLSTM, as here, among them Margam et al. [[5]](#ref-5), Cherif [[6]](#ref-6) and Metipatil and SK [[7]](#ref-7). The paper's three 3D convolutional blocks, one Bi-LSTM layer and character CTC differ from LipNet in the recurrent cell and the crop pipeline [[1]](#ref-1).

**State of the art:** within this family, Jeon et al. (2022) reach 5.059% WER on unseen and 1.011% on overlapped speakers on LipNet's split [[4]](#ref-4); with a BiLSTM, Margam et al. (2019) report 8.6% and 1.3% [[5]](#ref-5). At face value the paper's 17.06% is about 3.4 times the unseen figure<!--calc-->.

Its ablation (Table II) gives 21.40% WER with 2D convolution and 17.06% with 3D [[1]](#ref-1); LipNet's Baseline-2D answered the same question in 2016, 26.7% against 11.4% on unseen speakers [[3]](#ref-3). Every ablation row is anchored to the 17.06% that also appears in the [concurrent] work [[2]](#ref-2). Verdict: standard; the network is the most common GRID design before it (Appendix).

### M12 Evaluation: a result that does not trace to the described test

**Usual approach:** 17 of 38 earlier GRID decoders report an unseen-speaker result, all on four or more held-out speakers and 13 on LipNet's speakers 1, 2, 20 and 22 (Appendix); Margam et al. and Jeon et al. set LipNet's 11.4% beside their own [[5]](#ref-5) [[4]](#ref-4). The paper names no test speakers for its 80/10/10 "speaker-independent partitioning" [[1]](#ref-1).

**State of the art:** 5.059% unseen-speaker WER without test-speaker data (2022) [[4]](#ref-4); with five minutes of labelled data per test speaker, 3.59% (2023) [[8]](#ref-8).

The same 17.06% and 7.12% were published five months earlier for training on two speakers and testing on 50 videos of a third [[2]](#ref-2) ([concurrent]), so the test behind the "superior performance" of the Abstract cannot be identified [[1]](#ref-1). Even at face value the nearest published condition, LipNet without a language model at 13.6% WER and 6.7% CER [[3]](#ref-3), is 3.46 and 0.42 points lower<!--calc-->, and Table I sets no published figure beside the result [[1]](#ref-1). Verdict: behind; LipNet, Margam et al. and Jeon et al., all read, meet the condition the paper does not.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read GRID command sentences (34 speakers) | Read or broadcast sentences | – | standard |
| M02 Training-only supervision | GRID transcripts as character targets | Human transcripts | – | standard |
| M03 Training and adaptation | Supervised training on GRID, 70 epochs, no pre-training | Supervised training on the benchmark's training set | – | standard |
| M04 Use-time action | Voiced speech video, frontal and clean | Voiced speech video | – | standard |
| M05 Sensors | Mouth crop from face-mesh landmarks, 96 x 96 grayscale | Mouth-region crop video | – | standard |
| M06 Processing and decoding | Three 3D convolutional blocks, one BiLSTM layer, character CTC | 3D-convolution front-end, bidirectional recurrent back-end, CTC (14) | GRID 5.059% WER on unseen speakers without test-speaker data, LipNet's split (2022) [[4]](#ref-4) | standard |
| M07 Lexicon and LM | Decoding not stated; language model listed as future work | Beam search, often with a language model | – | not reported |
| M08 Output | Characters | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | GRID transcripts as reference | Corpus transcripts | – | standard |
| M12 Evaluation | 17.06% WER and 7.12% CER, a pair identical to an earlier paper's; test speakers not named; self-trained baselines only | Unseen-speaker test on four or more held-out speakers (17) | GRID 5.059% WER on unseen speakers without test-speaker data (2022) [[4]](#ref-4); 3.59% with 5 minutes of adaptation data (2023) [[8]](#ref-8) | behind |
| M13 Device and cost | 8.2 M parameters; 12 frames per second on CPU, 40 on GPU | Offline evaluation; parameter count sometimes reported | – | standard |

## Where the claims outrun the evidence

- **Provenance.** The reference list [[1]](#ref-1) omits Khatiwada et al., whose reported pair 0.1706 and 0.0712 [[2]](#ref-2) ([concurrent]) matches the paper's to four digits.
- **Ambiguity limit.** The 10-12% limit [[1]](#ref-1) is uncited and lies above published unseen-speaker results: 11.4% [[3]](#ref-3), 8.6% [[5]](#ref-5) and 5.059% [[4]](#ref-4).
- **Arithmetic.** The stated "44.3% relative WER reduction" over the HMM row of Table I (38.5%) is the ratio 17.06/38.5; the reduction is 55.7%, while the 20.3%, 11.1% and 28.3% figures match the table [[1]](#ref-1)<!--calc-->.

## What the field needs next

- M12: a result that traces to the described system: logs or code, test-speaker identities and utterance counts.
- M12: then results on LipNet's held-out speakers, with LipNet, Margam et al. and Jeon et al. in the same table.
- M07: decoding with and without a language model; LipNet's language model was worth 2.2 points on unseen speakers<!--calc-->.

## Questions for the authors

- Which experiment produced 17.06% and 7.12%, and why do they equal Khatiwada et al.'s figures?
- Which speakers form the test set, and how many utterances does it hold?
- Is decoding greedy or beam search?
- How was the HMM baseline built?
- Why is LipNet's published result, your reference 2, absent from Table I?

## Appendix: literature search

- **M06 grid-sentence-lipreading-network-family.** Inclusion rule: GRID text-output lip-reading decoders first public 2016-01 to 2025-05 (prior to the target's 2025-12; [concurrent] 2025-06 to 2026-06), labelled by the method passage that defines the network: 3D-convolution front-end, bidirectional recurrent back-end (BiLSTM or BiGRU) and CTC, or another design; synthesis, enhancement, Lombard GRID, studies that only mention GRID and pre-2016 HMM systems excluded; word-level GRID classifiers and audio-visual recognisers kept; versions merged. Keyword matches: 93 unique studies (slot-filled 7,345). Population: 34 prior decoders; 3D convolution, bidirectional recurrence and CTC 14 of 33 with a stated network (BiLSTM 5: Kandala et al. 2019, Margam et al. 2019, Lip2Text 2024, Cherif 2024, Metipatil and SK 2025; BiGRU 9); other designs 19; network not stated 1. Tier: confirmed (design labels per study). Read in full: [[3]](#ref-3), [[5]](#ref-5), [[4]](#ref-4), [[7]](#ref-7), [[6]](#ref-6), [[2]](#ref-2) ([concurrent]). Known-item recall: 1 of 1 (LipNet, the GRID decoder in the target's references).
- **M12 grid-sentence-lipreading-protocol.** Inclusion rule: the M06 population with source text plus four earlier unseen-speaker results listed under LipNet's split in read papers' tables, labelled by the passage that describes the evaluation split; synthesis excluded. Keyword matches: 93 unique studies (slot-filled 6,960). Population: 38 prior decoders; unseen-speaker result 17, all on four or more held-out speakers, 13 on speakers 1, 2, 20 and 22; no unseen-speaker test 21. Tier: confirmed (design labels per study). Read in full: [[3]](#ref-3), [[5]](#ref-5), [[4]](#ref-4), [[8]](#ref-8), [[2]](#ref-2) ([concurrent]). State of the art: 5.059% unseen-speaker WER without test-speaker data [[4]](#ref-4); 3.59% with adaptation data [[8]](#ref-8). Known-item recall: 1 of 1.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Kumar, K., Gokul, C. P., Bharadwaj, N., Sharma, U., Tabassum, N. “Vision-Based Silent Speech Recognition Using Hybrid 3D-CNN and Bi-LSTM Architecture.” *Iconic Research and Engineering Journals (IRE Journals)*, 2025, 9(6), 2295-2303. doi:[10.64388/IREV9I6-1713196](https://doi.org/10.64388/IREV9I6-1713196). Target. Volume 9 Issue 6, December 2025. [wiki: doi-10.64388-irev9i6-1713196](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.64388-irev9i6-1713196/article.md) [wiki: irej-1713196-hybrid](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/irej-1713196-hybrid/article.md)
2. <a id="ref-2"></a>Khatiwada, C., Pokharel, B., Rawal, M., Maharjan, R. “Lip Reading Using Convolutional Neural Networks.” *Journal of Engineering Issues and Solutions*, 2025, 4(1), 187-198. doi:[10.3126/joeis.v4i1.81574](https://doi.org/10.3126/joeis.v4i1.81574). GRID WER 0.1706 and CER 0.0712 on 50 videos of one held-out speaker after training on two; three Conv3D and two BiLSTM layers, cross-entropy, 50 epochs. Published online 21 July 2025. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-using-convolutional-neural-networks) [wiki: doi-10.3126-joeis.v4i1.81574](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3126-joeis.v4i1.81574/article.md) [wiki: nepjol-81574-cnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/nepjol-81574-cnnlip/article.md)
3. <a id="ref-3"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; the target's reference [2]. 3D convolution, BiGRU and CTC on GRID; unseen-speaker WER 11.4% (13.6% without language model), 2D-convolution ablation 26.7%. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
4. <a id="ref-4"></a>Jeon, S., Elsharkawy, A., Kim, M. S. “Lipreading Architecture Based on Multiple Convolutional Neural Networks for Sentence-Level Visual Speech Recognition.” *Sensors*, 2022, 22(1), 72. doi:[10.3390/s22010072](https://doi.org/10.3390/s22010072). Prior. GRID WER 5.059% unseen and 1.011% overlapped on LipNet's held-out speakers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-architecture-based-on-multiple-convolutional-neural-networks) [wiki: pmc-8747278-multicnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-multicnn/article.md) [wiki: pmc-8747278-mcnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-8747278-mcnnlip/article.md) [wiki: doi-10.3390-s22010072](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22010072/article.md)
5. <a id="ref-5"></a>Margam, D. K., Aralikatti, R., Sharma, T., Thanda, A., A K, P., Roy, S., et al. “LipReading with 3D-2D-CNN BLSTM-HMM and word-CTC models.” *arXiv preprint*, 2019. arXiv:[1906.12170](https://arxiv.org/abs/1906.12170). Prior; 3D-2D CNN, BLSTM and word CTC. GRID 1.3% seen and 8.6% unseen WER on LipNet's held-out speakers. [wiki: arxiv-1906.12170](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.12170/article.md)
6. <a id="ref-6"></a>Cherif, A. “Real-Time Lip Reading and Speech Synthesis Using CTC-CNN-BiLSTM Networks with Flask Deployment.” *OSF Preprints*, 2024. <https://osf.io/ncdtp_v1/> Prior. Cover page dated November 2024. 3D-CNN, BiLSTM and CTC on GRID. [wiki: osf-ncdtp_v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/osf-ncdtp_v1/article.md)
7. <a id="ref-7"></a>Metipatil, P., SK, P. “Hybrid Attention Mechanisms in 3D CNN for Noise-Resilient Lip Reading in Complex Environments.” *Computer Science & Engineering: An International Journal (CSEIJ)*, 2025, 15(1), 83-93. doi:[10.5121/cseij.2025.15110](https://doi.org/10.5121/cseij.2025.15110). Prior (February 2025). Three Conv3D layers, two BiLSTM layers and CTC on GRID. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hybrid-attention-mechanisms-in-3d-cnn-for-noise-resilient-lip-reading-in-complex-environments) [wiki: cseij-15110-hybatten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cseij-15110-hybatten/article.md)
8. <a id="ref-8"></a>Luo, S., Yang, S., Shan, S., Chen, X. “Learning Separable Hidden Unit Contributions for Speaker-Adaptive Lip-Reading.” *British Machine Vision Conference (BMVC 2023)*, 2023. arXiv:[2310.05058](https://arxiv.org/abs/2310.05058). Prior; GRID unseen speakers on LipNet's split, 9.59% WER without and 3.59% with 5 minutes of labelled data per test speaker. [wiki: bmvc23-separable-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/bmvc23-separable-vsr/article.md) [wiki: arxiv-2310.05058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2310.05058/article.md)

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


## More reviews in Brain signals (EEG, MEG, intracortical)

- [A Convolutional Framework for Mapping Imagined Auditory MEG into Listened Brain Responses](../a-convolutional-framework-for-mapping-imagined-auditory-meg-into-listened-brain-responses/) (2025). Mapping imagined onto listened MEG is ahead in design, but the subject-calibrated CNN gain is unproven: no ablation, a channel-shuffling null, and r 0.0113 against 0.0063.
- [A Multi-Stream Framework Utilizing 3D Human Reconstruction for Cued Speech Recognition](../a-multi-stream-framework-utilizing-3d-human-reconstruction-for-cued-speech-recognition/) (2025). New best on French cued speech (8.35% vs 22.5% phoneme error); British and Mandarin leads use splits not matched to earlier work, and its 'first' held-out-cuer result was not the first.
- [A Novel Machine Learning Model for Non-Invasive EEG-Based Inner-Speech Translation in ALS](../a-novel-machine-learning-model-for-non-invasive-eeg-based-inner-speech-translation-in-als/) (2025). No comparable earlier result on its imagined-speech EEG data; with no stated test split, BLEU unit or control scores, its 0.51 BLEU-1 does not show open-vocabulary decoding.
- [A streaming brain-to-voice neuroprosthesis to restore naturalistic communication](../a-streaming-brain-to-voice-neuroprosthesis-to-restore-naturalistic-communication/) (2025). Streaming synthesis starts a median 1.12 seconds after detected attempts on the general set. Early output still leaves listeners with substantial word errors.
- [Acoustic inspired brain-to-sentence decoder for logosyllabic language](../acoustic-inspired-brain-to-sentence-decoder-for-logosyllabic-language/) (2025). Mandarin sEEG sentence decoder: acoustic training targets, separate tone stream and pinyin LM are standard; test-time segmentation is not stated (evaluation, not reported).
- [Adapting Speech Foundation Models for Unified Multimodal Speech Recognition with Large Language Models](../adapting-speech-foundation-models-for-unified-multimodal-speech-recognition-with-large-language-mod/) (2025). Best one-model LRS3 system at its data scale when released (21.4% lip-reading WER vs 22.3%), now tied by USR 2.0; the lead rests on an added speech model and a 7B LLM.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

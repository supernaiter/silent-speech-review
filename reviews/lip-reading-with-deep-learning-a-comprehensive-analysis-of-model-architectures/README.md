# Lip Reading with Deep Learning: A Comprehensive Analysis of Model Architectures

Ahmed Cherif. Research Square preprint, 2025. [doi:10.21203/rs.3.rs-6502053/v1](https://doi.org/10.21203/rs.3.rs-6502053/v1)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Ten words, 546 clips; speakers, speech mode and availability not stated | Speakers and speech mode stated |  | ✕ Not reported |
| M02 Teacher signal | Word labels only | Word labels |  | ● Standard |
| M03 Train / calibrate | Supervised, from scratch | Supervised |  | ● Standard |
| M04 Use-time act | Speech mode not stated | Speech mode stated |  | ✕ Not reported |
| M05 Sensing | Mouth crop, 140 x 46 grayscale | Mouth-region crop video |  | ● Standard |
| M06 Decoding | CNN, Conv3D, attention, LSTM and batch normalization; four stacks compared | No attention module in the network | 6 of 9 | ● Standard |
| M07 Runtime aids | Ten-way softmax | Closed-set softmax |  | ● Standard |
| M08 Output | Word class | Word class |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Prompted word labels | Prompted word labels |  | ● Standard |
| M12 Evaluation | Random 20% split, also used for scheduling; no repeated runs reported | No test set kept apart from tuning, or not stated | 7 of 9 | ● Standard |
| M13 Hardware & limits | Offline | Offline evaluation |  | ● Standard |

</details>

## Verdict

The headline 98.18% has no shared measure: it is validation accuracy on a random 20% of 546 clips of ten words, from an unstated number of speakers and with no stated availability [[1]](#ref-1), while the best earlier self-recorded ten-word result, 95.42% on held-out test data from 8 speakers, comes from other data [[2]](#ref-2), and no later work reports on this corpus. The paper's own time-distributed CNN-LSTM reaches 95.45% on its split (Table IV). The changed component, the recognition network (M06), is standard: attention had already been added to CNN-LSTM word classifiers on self-recorded sets, by Lu and Li [[3]](#ref-3) and by Axyonov et al. [[4]](#ref-4), with gains in the same direction. Evaluation (M12) is also standard, since 7 of 9 earlier studies keep no test set apart from tuning or do not say (Appendix), but it undoes the central conclusion that attention and batch normalization are "pivotal" (Sec. IV.B): the margin over the next model is 3 of 110 clips, on the part that most likely also scheduled the learning rate<!--calc-->.

## Against the field, component by component

### M06 Recognition network: attention and batch normalization added to a CNN-LSTM

**Usual approach:** 6 of 9 earlier deep classifiers of self-recorded word or phrase sets use a per-frame or 3D CNN with a recurrent back-end and no attention module (Appendix); the paper's best stack adds additive attention and batch normalization (Table IV).

**State of the art:** the closest matched design is Lu and Li (2019): VGG19 per frame and an attention-based LSTM on ten self-recorded digits from six speakers, 88.2% against 84.9% without attention on a random 20% test split [[3]](#ref-3). Aripin and Setiawan (2024) reach 95.42% on held-out word test data with a time-distributed CNN-LSTM [[2]](#ref-2).

Axyonov et al. report 77.68% without and 83.46% with a BiLSTM and attention on driver commands [[4]](#ref-4). The comparison here does not isolate attention: the 98.18% model differs from the 95.45% model by Conv3D, attention and batch normalization at once, and from the 83.64% model also by training length, 50 against 100 epochs (Tables III-IV) [[1]](#ref-1). ResBlock3D + Conv3D at 13.64% (15 of 110, Wilson interval 8.4-21.3%, which contains the 10% chance level) with a loss of 18.3506, far above the ln 10 ≈ 2.30 of a uniform guess, points to a failed training run rather than evidence against residual 3D blocks<!--calc-->. Verdict: standard; the attention design existed in 3 of 9 earlier studies (Appendix), and the paper does not isolate its gain.

### M12 Evaluation: the reported part is the scheduling part

**Usual approach:** of the 9 earlier self-recorded word lip-reading classifiers, 5 do not state how data were divided, 2 report a training and validation division or a train/test split with no tuning set [[3]](#ref-3) [[5]](#ref-5), and 2 keep a test set apart from training and tuning data (Appendix) [[6]](#ref-6) [[2]](#ref-2).

**State of the art:** for protocol, a held-out test set beside a validation set, as in Aripin and Setiawan (2024), 80:10:10 [[2]](#ref-2).

Table II lists only a training and a testing part, so the "validation loss" that schedules the learning rate (Sec. III.D) and the "validation accuracy" in Table IV can only come from the 20% testing part; the Abstract's "peak validation accuracy" also suggests the best epoch on that part was reported [[1]](#ref-1). The four accuracies are 15, 92, 105 and 108 correct out of 110 clips, and the 95% Wilson intervals of the top two (93.6-99.5% and 89.8-98.0%) overlap<!--calc-->. No repeated runs are reported. Verdict: standard, since the design matches most earlier studies (Appendix); the weakness still undoes the paper's main conclusion.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Ten words, 546 clips; speakers, speech mode and availability not stated | Speakers and speech mode stated | – | not reported |
| M02 Training-only supervision | Word labels only | Word labels | – | standard |
| M03 Training and adaptation | Supervised, from scratch | Supervised | – | standard |
| M04 Use-time action | Speech mode not stated | Speech mode stated | – | not reported |
| M05 Sensors | Mouth crop, 140 x 46 grayscale | Mouth-region crop video | – | standard |
| M06 Processing and decoding | CNN, Conv3D, attention, LSTM and batch normalization; four stacks compared | No attention module in the network (6) | – | standard |
| M07 Lexicon and LM | Ten-way softmax | Closed-set softmax | – | standard |
| M08 Output | Word class | Word class | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompted word labels | Prompted word labels | – | standard |
| M12 Evaluation | Random 20% split, also used for scheduling; no repeated runs reported | No test set kept apart from tuning, or not stated (7) | – | standard |
| M13 Device and cost | Offline | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- **"Comprehensive analysis".** Four networks on one private corpus and one split, with no repeated runs reported, support no general statement about lip-reading architectures, yet Sec. V offers "valuable insights for model selection in lip reading tasks" [[1]](#ref-1).
- **Attention and batch normalization "pivotal".** No model has one without the other, so the attribution in Sec. IV.B and Sec. V is not separable from the Conv3D layer or the training length [[1]](#ref-1).
- **Internal inconsistencies.** Table I lists ten words, but the one-hot length is "(9 in this case)" (Sec. III.C); Sec. III.D announces five architectures, including TimeDistributed + LSTM, and Tables III and IV report four [[1]](#ref-1).
- **Related work.** LipNet is credited to "Chung and Zisserman" (Sec. II); its authors are Assael, Shillingford, Whiteson and de Freitas [[7]](#ref-7). The first reference gives Wand, Koutník and Schmidhuber's 2016 work as "Lip reading with CNNs" at ECCV; their 2016 lipreading paper is "Lipreading with Long Short-Term Memory" at ICASSP [[8]](#ref-8).

## What the field needs next

- M12: a speaker-disjoint test with a separate validation set, and several seeds per model before ranking architectures on a few hundred clips.
- M06: an ablation of attention and batch normalization at fixed epochs on one split, against Lu and Li's attention LSTM [[3]](#ref-3) and a time-distributed CNN-LSTM [[2]](#ref-2).
- M01: release DATA V1 with speaker identifiers and the speech mode, or report on the public ten-word MIRACL-VC1 set, which the paper cites at 71.15% (Sec. II).

## Questions for the authors

- How many speakers recorded DATA V1, and do test clips share speakers with training clips?
- Were the words spoken aloud, whispered or mouthed?
- Was any data held out from learning-rate scheduling, and which epoch is reported?
- Why is the one-hot length nine, and where are the TimeDistributed + LSTM results?

## Appendix: literature search

- **M12 self-recorded-word-lipreading-test-separation.** Inclusion rule: deep-network classifiers of closed word, phrase or digit sets from camera video recorded by the authors or their group (not public benchmarks such as LRW, GRID, OuluVS, AVLetters, CUAVE or MIRACL-VC1), first public 2016-01 to 2024-10; each labelled from the passage describing its data division: test set kept apart from training and tuning data; training and validation division only, or train/test with no tuning set; not stated. Boundary: sentence or character transcription, letters and isolated single sounds, few-shot enrolment on encoders pretrained on public corpora, non-camera sensors, dataset papers without a classifier of their own, and studies first public from 2024-10 on are excluded; versions merged. Keyword matches: 407 unique studies (slot-filled 6,960), each with an include or exclude decision and its reason; population: 9 prior studies. Labels: kept apart 2 of 9 (Aripin and Setiawan [[2]](#ref-2); Pourmousa and Özen [[6]](#ref-6)); training and validation or train/test only 2 of 9 (Lu and Li [[3]](#ref-3); Jeon and Kim [[5]](#ref-5)); not stated 5 of 9 (including Axyonov et al. [[4]](#ref-4)). Same-group prior with no source text in the collection, not labelled: Pourmousa and Özen 2022 [[9]](#ref-9). Excluded with specific reasons: Kanamaru et al. 2023 (isolated single sounds) and a 2021 alphabet-letter classifier. Tier: confirmed (design labels per study). Read in full: [[3]](#ref-3), [[2]](#ref-2), [[6]](#ref-6), [[4]](#ref-4). Known-item recall: 1 of 1 (Lu and Li [[3]](#ref-3)).
- **M06 self-recorded-word-lipreading-attention.** Inclusion rule: the M12 rule above, labelled from each method section by whether the network contains an attention module. Keyword matches: 407 unique studies (slot-filled 6,960). Same population of 9. Labels: attention module 3 of 9 (Lu and Li's temporal attention [[3]](#ref-3); spatial attention in a 3D-CNN front-end [[5]](#ref-5); BiLSTM with attention [[4]](#ref-4)); none 6 of 9. Tier: confirmed (design labels per study). Read in full: [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4). Known-item recall: 1 of 1 (Lu and Li [[3]](#ref-3)).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Cherif, A. “Lip Reading with Deep Learning: A Comprehensive Analysis of Model Architectures.” *Research Square preprint*, 2025. doi:[10.21203/rs.3.rs-6502053/v1](https://doi.org/10.21203/rs.3.rs-6502053/v1). Target. Version 1, posted 23 April 2025. [wiki: doi-10.21203-rs.3.rs-6502053.v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-6502053.v1/article.md)
2. <a id="ref-2"></a>Aripin, Setiawan, A. “Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network.” *Applied Computational Intelligence and Soft Computing*, 2024, 6479124. doi:[10.1155/2024/6479124](https://doi.org/10.1155/2024/6479124). Prior; self-recorded Indonesian words and phrases; time-distributed CNN with LSTM (LRCN); 80:10:10 train/validation/test; 95.42% on word test data. [wiki: acisc-6479124-inlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acisc-6479124-inlip/article.md)
3. <a id="ref-3"></a>Lu, Y., Li, H. “Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory.” *Applied Sciences*, 2019, 9(8), 1599. doi:[10.3390/app9081599](https://doi.org/10.3390/app9081599). Prior; VGG19 per frame with attention-based LSTM; self-recorded digits zero to nine, six speakers; random 80/20 split; 88.2% vs 84.9% without attention. [wiki: doi-10.3390-app9081599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app9081599/article.md)
4. <a id="ref-4"></a>Axyonov, A. A., Ryumina, E. V., Ryumin, D. A., Ivanko, D. V., Karpov, A. A. “Neural network-based method for visual recognition of driver's voice commands using attention mechanism.” *Scientific and Technical Journal of Information Technologies, Mechanics and Optics*, 2023, 23(4), 767-775. doi:[10.17586/2226-1494-2023-23-4-767-775](https://doi.org/10.17586/2226-1494-2023-23-4-767-775). Prior; driver commands on the group's own RUSAVIC corpus; 77.68% without and 83.46% with BiLSTM and attention. [wiki: w4386214025-ifmo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w4386214025-ifmo/article.md)
5. <a id="ref-5"></a>Jeon, S., Kim, M. S. “Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications.” *Sensors*, 2022, 22(20), 7738. doi:[10.3390/s22207738](https://doi.org/10.3390/s22207738). Prior; self-recorded word set; spatial attention in a 3D-CNN front-end; training and validation division 7:3. [wiki: doi-10.3390-s22207738](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22207738/article.md) [wiki: pmc-9609693-mavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9609693-mavsr/article.md)
6. <a id="ref-6"></a>Pourmousa, H., Özen, Ü. “Lip reading using deep learning in Turkish language.” *IAES International Journal of Artificial Intelligence*, 2024, 13(3), 3250-3261. doi:[10.11591/ijai.v13.i3.pp3250-3261](https://doi.org/10.11591/ijai.v13.i3.pp3250-3261). Prior; self-recorded Turkish words; test set disjoint from training and validation data. [wiki: w4400733400-turkish24](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w4400733400-turkish24/article.md)
7. <a id="ref-7"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; the LipNet the target credits to Chung and Zisserman. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
8. <a id="ref-8"></a>Wand, M., Koutník, J., Schmidhuber, J. “Lipreading with Long Short-Term Memory.” *2016 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016. doi:[10.1109/ICASSP.2016.7472852](https://doi.org/10.1109/ICASSP.2016.7472852). arXiv:[1601.08188](https://arxiv.org/abs/1601.08188). Prior; the Wand, Koutník and Schmidhuber 2016 paper, cited by the target as an ECCV paper titled 'Lip reading with CNNs'. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-with-long-short-term-memory) [wiki: arxiv-1601.08188](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.08188/article.md) [wiki: doi-10.1109-icassp.2016.7472852](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472852/article.md)
9. <a id="ref-9"></a>Pourmousa, H., Özen, Ü. “Lip Reading Using CNN for Turkish Numbers.” *Journal of Business in The Digital Age*, 2022. doi:[10.46238/jobda.1100903](https://doi.org/10.46238/jobda.1100903). Prior; same group's earlier self-recorded Turkish numbers CNN; no source text in the collection.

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
- [`components/M06/self-recorded-word-lipreading-attention.csv`](../../components/M06/self-recorded-word-lipreading-attention.csv): M06 topic "self-recorded-word-lipreading-attention", every candidate paper with its decision (6960 slot-filled, 407 pattern match, usual design in 6, 3 read in full)
- [`components/M12/self-recorded-word-lipreading-test-separation.csv`](../../components/M12/self-recorded-word-lipreading-test-separation.csv): M12 topic "self-recorded-word-lipreading-test-separation", every candidate paper with its decision (6960 slot-filled, 407 pattern match, usual design in 7, 4 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Automatic lipreading using convolutional neural networks and orthogonal moments](../automatic-lipreading-using-convolutional-neural-networks-and-orthogonal-moments/) (2025). Its 98.65% AVLetters2 letter accuracy has no stated test split; the baselines it beats by 39 points are AVLetters results from a different corpus.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

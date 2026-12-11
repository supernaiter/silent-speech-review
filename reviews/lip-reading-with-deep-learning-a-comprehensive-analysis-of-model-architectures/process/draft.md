# Lip Reading with Deep Learning: A Comprehensive Analysis of Model Architectures

Ahmed Cherif. Research Square preprint, 2025. [doi:10.21203/rs.3.rs-6502053/v1](https://doi.org/10.21203/rs.3.rs-6502053/v1)

## Verdict

The headline 98.18% has no shared measure: it is validation accuracy on a random 20% of 546 unreleased clips of ten words from an unstated number of speakers [[1]](#ref-1), while the nearest earlier result on a self-recorded ten-word set, 88.2% for a per-frame CNN with an attention-based LSTM over six speakers [[2]](#ref-2), comes from other data, and no later work reports on this corpus. The changed component, the recognition network (M06), is standard: Lu and Li had already added attention to a CNN-LSTM word classifier on a self-recorded ten-class set and found the same direction of gain [[2]](#ref-2). Evaluation (M12) is behind the best comparable work: 3 of 9 earlier self-recorded word lip-reading classifiers keep a test set apart from training and tuning data (Appendix), Kanamaru et al. with unseen test speakers [[3]](#ref-3), whereas this paper tunes the learning rate on the split it reports. That undoes the central conclusion that attention and batch normalization are "pivotal" (Sec. IV.B): the margin over the next model is three clips out of about 110<!--calc-->.

## Against the field, component by component

### M06 Recognition network: attention and batch normalization added to a CNN-LSTM

**Usual approach:** 7 of 9 earlier deep classifiers of self-recorded word or phrase sets use a per-frame or 3D CNN with a recurrent back-end and no attention module (Appendix); the paper's best stack departs from that default by adding additive attention and batch normalization (Table IV).

**State of the art:** no shared benchmark exists for these corpora. The closest matched design is Lu and Li (2019): VGG19 per frame and an attention-based LSTM on ten self-recorded digits from six speakers, 88.2% against 84.9% without attention on a random 20% test split [[2]](#ref-2); Aripin and Setiawan (2024) reach 95.42% on held-out Indonesian word test data with a time-distributed CNN-LSTM [[4]](#ref-4).

Lu and Li's design precedes this one by six years and is not cited<!--calc-->. The comparison also does not isolate attention: the 98.18% model differs from the 95.45% model by Conv3D, attention and batch normalization at once, and from the 83.64% model also by training length, 50 against 100 epochs (Tables III-IV) [[1]](#ref-1). ResBlock3D + Conv3D at 13.64% with a loss of 18.3506 sits near the 10% chance level, with a loss far above the ln 10 ≈ 2.30 of a uniform guess<!--calc-->; that is a failed training run, not evidence against residual 3D blocks. Verdict: standard.

### M12 Evaluation: the reported split is also the tuning split

**Usual approach:** of the 9 earlier self-recorded word lip-reading classifiers, 4 do not state how data were divided, 2 report a training and validation division or a train/test split with no tuning set, and 3 keep a test set apart from training and tuning data (Appendix): Kanamaru et al. test on five subjects held out from fifteen in 4-fold cross-validation [[3]](#ref-3); two others hold out a test set beside a validation set [[5]](#ref-5) [[4]](#ref-4).

**State of the art:** for protocol, speaker-disjoint cross-validation as in Kanamaru et al. (2023) [[3]](#ref-3); accuracies on these private corpora are not comparable.

The paper splits 546 clips at random, 80/20 (Sec. III.C), adjusts the learning rate on "validation loss" (Sec. III.D) and reports "validation accuracy" on that split (Table IV) [[1]](#ref-1). The split holds about 110 clips, so 98.18% and 95.45% are 108 and 105 correct, with overlapping 95% Wilson intervals of 93.6-99.5% and 89.8-98.0%<!--calc-->. Each model was trained once, so the ranking behind the main claim rests on three clips, selected on the data it is scored on. Verdict: behind against the best comparable work, Kanamaru et al., which tests on unseen speakers; 3 earlier studies meet the condition (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Ten words, 546 clips; speakers and speech mode not stated | Speakers and speech mode stated | – | not reported |
| M02 Training-only supervision | Word labels only | Word labels | – | standard |
| M03 Training and adaptation | Supervised, from scratch | Supervised | – | standard |
| M04 Use-time action | Speech mode not stated | Speech mode stated | – | not reported |
| M05 Sensors | Mouth crop, 140 x 46 grayscale | Mouth-region crop video | – | standard |
| M06 Processing and decoding | CNN, Conv3D, attention, LSTM and batch normalization; four stacks compared | No attention module in the network (7) | – | standard |
| M07 Lexicon and LM | Ten-way softmax | Closed-set softmax | – | standard |
| M08 Output | Word class | Word class | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompted word labels | Prompted word labels | – | standard |
| M12 Evaluation | Random 20% split, also used for tuning; one run per model | Train/test split not stated (4) | – | behind |
| M13 Device and cost | Offline | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- **"Comprehensive analysis".** Four networks on one private corpus, one split and one run each support no general statement about lip-reading architectures, yet Sec. V offers "valuable insights for model selection in lip reading tasks" [[1]](#ref-1).
- **Attention and batch normalization "pivotal".** No model has one without the other, so the attribution in Sec. IV.B and Sec. V is not separable from the Conv3D layer or the training length [[1]](#ref-1).
- **Internal inconsistencies.** Table I lists ten words, but the one-hot length is "(9 in this case)" (Sec. III.C); Sec. III.D announces five architectures, including TimeDistributed + LSTM, and Tables III and IV report four [[1]](#ref-1).
- **Related work.** LipNet is credited to "Chung and Zisserman" (Sec. II); its authors are Assael, Shillingford, Whiteson and de Freitas [[6]](#ref-6). The first reference gives Wand, Koutník and Schmidhuber's 2016 work as "Lip reading with CNNs" at ECCV; their 2016 lipreading paper is "Lipreading with Long Short-Term Memory" at ICASSP [[7]](#ref-7).

## What the field needs next

- M12: a speaker-disjoint test with a separate validation set, as in Kanamaru et al. [[3]](#ref-3), and several seeds per model before ranking architectures on a few hundred clips.
- M06: an ablation of attention and batch normalization at fixed epochs on one split, against Lu and Li's attention LSTM [[2]](#ref-2) and a time-distributed CNN-LSTM [[4]](#ref-4).
- M01: release DATA V1 with speaker identifiers and the speech mode, or report on the public ten-word MIRACL-VC1 set, which the paper cites at 71.15% (Sec. II).

## Questions for the authors

- How many speakers recorded DATA V1, and do test clips share speakers with training clips?
- Were the words spoken aloud, whispered or mouthed?
- How many clips form the 20% split, and was any data held out from learning-rate scheduling?
- Why is the one-hot length nine, and where are the TimeDistributed + LSTM results?

## Appendix: literature search

- **M12 self-recorded-word-lipreading-test-separation.** Inclusion rule: deep-network classifiers of closed word, phrase or digit sets from camera video recorded by the authors (not public benchmarks such as LRW, GRID, OuluVS, AVLetters, CUAVE or MIRACL-VC1), first public 2016-01 to 2024-10; each labelled from the passage describing its data division: test set kept apart from training and tuning data; training and validation division only, or train/test with no tuning set; not stated. Boundary: sentence or character transcription, few-shot enrolment on encoders pretrained on public corpora, non-camera sensors, dataset papers without a classifier of their own, and studies first public from 2024-10 on are excluded; versions merged. Keyword matches: 407 unique studies (slot-filled 6,960), every one given an include or exclude decision; population: 9 prior studies, versions merged. Labels: kept apart 3 of 9 (Kanamaru et al., speaker-disjoint [[3]](#ref-3); Aripin and Setiawan [[4]](#ref-4); Pourmousa and Özen [[5]](#ref-5)); training and validation or train/test only 2 of 9 (including Lu and Li [[2]](#ref-2)); not stated 4 of 9. Tier: confirmed (design labels per study). Read in full: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5). Known-item recall: 1 of 1 (Lu and Li [[2]](#ref-2)).
- **M06 self-recorded-word-lipreading-attention.** Inclusion rule: the M12 rule above, labelled from each method section by whether the network contains an attention module. Keyword matches: 407 unique studies (slot-filled 6,960). Same population of 9. Labels: attention module in the network 2 of 9 (Lu and Li's temporal attention [[2]](#ref-2); spatial attention in a 3D-CNN front-end, Sensors 2022); none 7 of 9. Tier: confirmed (design labels per study). Read in full: [[2]](#ref-2), [[4]](#ref-4). Bibliographic checks for the target's related work: [[6]](#ref-6), [[7]](#ref-7). Known-item recall: 1 of 1 (Lu and Li [[2]](#ref-2)).

## References

Numbered by first citation. BibTeX in the same order and keys: [lip-reading-with-deep-learning-a-comprehensive-analysis-of-model-architectures.bib](lip-reading-with-deep-learning-a-comprehensive-analysis-of-model-architectures.bib).

1. <a id="ref-1"></a>Cherif, A. “Lip Reading with Deep Learning: A Comprehensive Analysis of Model Architectures.” *Research Square preprint*, 2025. doi:[10.21203/rs.3.rs-6502053/v1](https://doi.org/10.21203/rs.3.rs-6502053/v1). Target. Version 1, posted 23 April 2025. [wiki: doi-10.21203-rs.3.rs-6502053.v1](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21203-rs.3.rs-6502053.v1/article.md)
2. <a id="ref-2"></a>Lu, Y., Li, H. “Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory.” *Applied Sciences*, 2019, 9(8), 1599. doi:[10.3390/app9081599](https://doi.org/10.3390/app9081599). Prior; VGG19 per frame with attention-based LSTM; self-recorded digits zero to nine, six speakers; random 80/20 split; 88.2% vs 84.9% without attention. [wiki: doi-10.3390-app9081599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app9081599/article.md)
3. <a id="ref-3"></a>Kanamaru, T., Arakane, T., Saitoh, T. “Isolated single sound lip-reading using a frame-based camera and event-based camera.” *Frontiers in Artificial Intelligence*, 2023, 5, 1070964. doi:[10.3389/frai.2022.1070964](https://doi.org/10.3389/frai.2022.1070964). Prior; self-recorded isolated sounds, 20 subjects, 4-fold cross-validation with test subjects disjoint from training subjects. [wiki: doi-10.3389-frai.2022.1070964](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-frai.2022.1070964/article.md)
4. <a id="ref-4"></a>Aripin, Setiawan, A. “Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network.” *Applied Computational Intelligence and Soft Computing*, 2024, 6479124. doi:[10.1155/2024/6479124](https://doi.org/10.1155/2024/6479124). Prior; self-recorded Indonesian words and phrases; time-distributed CNN with LSTM (LRCN); 80:10:10 train/validation/test; 95.42% on word test data. [wiki: acisc-6479124-inlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acisc-6479124-inlip/article.md)
5. <a id="ref-5"></a>Pourmousa, H., Özen, Ü. “Lip reading using deep learning in Turkish language.” *IAES International Journal of Artificial Intelligence*, 2024, 13(3), 3250-3261. doi:[10.11591/ijai.v13.i3.pp3250-3261](https://doi.org/10.11591/ijai.v13.i3.pp3250-3261). Prior; self-recorded Turkish words; test set disjoint from training and validation data. [wiki: w4400733400-turkish24](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w4400733400-turkish24/article.md)
6. <a id="ref-6"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Prior; the LipNet the target credits to Chung and Zisserman. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
7. <a id="ref-7"></a>Wand, M., Koutník, J., Schmidhuber, J. “Lipreading with Long Short-Term Memory.” *2016 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016. doi:[10.1109/ICASSP.2016.7472852](https://doi.org/10.1109/ICASSP.2016.7472852). arXiv:[1601.08188](https://arxiv.org/abs/1601.08188). Prior; the Wand, Koutník and Schmidhuber 2016 paper, cited by the target as an ECCV paper titled 'Lip reading with CNNs'. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-with-long-short-term-memory) [wiki: arxiv-1601.08188](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.08188/article.md) [wiki: doi-10.1109-icassp.2016.7472852](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472852/article.md)

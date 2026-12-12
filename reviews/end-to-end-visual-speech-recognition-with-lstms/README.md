# End-To-End Visual Speech Recognition With LSTMs

Petridis, S., Li, Z., Pantic, M. · ICASSP 2017 · 2017 · [DOI:10.1109/ICASSP.2017.7952625](https://doi.org/10.1109/ICASSP.2017.7952625) · [arXiv:1701.05847](https://arxiv.org/abs/1701.05847)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read phrases (OuluVS2) and digits (CUAVE), voiced | Read corpus speech |  | ● Standard (Corpora as released.) |
| M02 Teacher signal | Utterance class labels only, last-frame label | Utterance class labels |  | ● Standard (No audio or auxiliary targets.) |
| M03 Train / calibrate | Greedy RBM pre-training, then joint fine-tuning per corpus | Per-corpus supervised training |  | ● Standard (Pre-training recipe of the group's 2016 system [@petridis2016deep].) |
| M04 Use-time act | Pre-segmented utterance clips, video only at test | Pre-segmented clips |  | ● Standard (Audio unused.) |
| M05 Sensing | Mouth ROI, 26 x 44 (OuluVS2) or 30 x 50 (CUAVE) | Camera mouth region |  | ● Standard (Frontal view only.) |
| M06 Decoding | Pixel encoders + LSTM per stream (raw and difference images), BLSTM fusion, trained jointly | Prior lip-reading recognizers (143): hand-crafted features with HMM, SVM or template classifier | 127 of 143 | ▲ Ahead (Two-stream design ahead on the matched CUAVE split (78.6% vs 68.7%); joint training itself precedes it [@wand2016lipreading].) |
| M07 Runtime aids | None; closed set of 10 classes | No language model for isolated utterances |  | ● Standard (Closed set.) |
| M08 Output | 10 phrase or 10 digit classes | Utterance class |  | ● Standard (Softmax per frame, last frame taken.) |
| M09 Confirmation | Offline | Offline classification |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline classification |  | – Not applicable (Offline study.) |
| M11 Eval reference | Corpus utterance labels | Corpus labels |  | ● Standard (As released.) |
| M12 Evaluation | Held-out test speakers, validation speakers for early stopping; one run per cell | Speaker-independent splits |  | ● Standard (No spread; baselines on other protocols, as the authors note.) |
| M13 Hardware & limits | Offline laboratory study | Offline |  | – Not applicable (No device or cost claim.) |

</details>

## Verdict

On the standard CUAVE odd/even speaker split (18 test speakers), the paper's 78.6% [[1]](#ref-1) beat the best earlier result, Ngiam et al.'s 68.7% (±1.8) [[2]](#ref-2), by 9.9 points<!--calc-->, while cross-validation protocols that train on 30 or more speakers had reached 83.0% [[3]](#ref-3) and 85.0% (a 2013 multiple-kernel SVM listed by [[4]](#ref-4)). On OuluVS2 phrases its 84.5% was the first result on the 12-test-speaker split; the corpus authors' leave-one-speaker-out 74.8% is not comparable, and a [concurrent] CNN reached 85.6% on that split; today the group's revised model reaches 87.3% and 93.6% on the two splits, as means of ten runs [[4]](#ref-4). The one changed component, the processing chain, is ahead on result for the two-stream design as a whole: 127 of 143 earlier lip-reading recognizers used hand-crafted features with an HMM, SVM or template classifier, and the only earlier joint pixel-to-label system did not beat its corpus's best (Appendix) [[5]](#ref-5); the raw-pixel stream alone leads by 2.7 points, about 1.5 times the reported spread<!--calc-->. The claim to be the first such model at the state of the art holds against prior work; [concurrent] LipNet [[6]](#ref-6) reached that point on GRID. Unshown: what joint training adds over frozen pre-trained encoders, and a two-stream gain beyond one run per cell.

## Against the field, component by component

### M06 Processing and decoding: joint pixel-to-label training with raw and difference streams

**Usual approach:** Of 143 lip-reading recognizers first public before July 2016 (Appendix), 127 use hand-crafted features (DCT, PCA, appearance models, LBP) with an HMM, SVM or template classifier; 13 learn features and train a separate classifier on them, as the authors' own 2016 system did with bottleneck features and an LSTM [[7]](#ref-7); 2 put a deep network on hand-crafted features; 1 trains from mouth pixels to labels [[5]](#ref-5). The paper pre-trains each encoder as stacked RBMs, then trains encoders, LSTMs and the BLSTM jointly (Sec. 3).

**State of the art:** On the same OuluVS2 split with no external data, the group's [later] revision (2019) reaches 93.6% (s.d. 1.0, ten runs; maximum 95.6%) and 87.3% (s.d. 0.7) on the CUAVE split [[4]](#ref-4); the paper sits 9.1 and 8.7 points below<!--calc-->. With LRW pre-training, a [concurrent] CNN reached 94.1% on OuluVS2, as listed in Table 1 of [[4]](#ref-4).

Joint training from pixels is not new: Wand et al. trained LSTMs on raw mouth images, 79.6% on 51 GRID words, speaker-dependent [[5]](#ref-5); the authors credit this and note that it "failed to outperform the state-of-the-art results" (Sec. 1). What is new is the result with unseen speakers. On CUAVE with Ngiam et al.'s split [[2]](#ref-2), 78.6% compares with 68.7% (±1.8) for the video-only deep autoencoder and 69.0% for deep Boltzmann machines [[8]](#ref-8), as listed in Table 2; the 9.9-point lead over the first is more than five times its spread<!--calc-->. The data favour the comparators: Ngiam et al. learned features with unlabeled audio and video from further corpora [[2]](#ref-2); the paper uses the CUAVE training speakers only. The raw-image stream alone reaches 71.4%, 2.7 points above Ngiam et al.<!--calc-->, so the difference-image stream carries most of the margin. Verdict: ahead, for the two-stream design, on a matched-split result beyond the reported spread.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read phrases (OuluVS2) and digits (CUAVE), voiced | Read corpus speech | – | standard |
| M02 Training-only supervision | Utterance class labels only, last-frame label | Utterance class labels | – | standard |
| M03 Training and adaptation | Greedy RBM pre-training, then joint fine-tuning per corpus | Per-corpus supervised training | – | standard |
| M04 Use-time action | Pre-segmented utterance clips, video only at test | Pre-segmented clips | – | standard |
| M05 Sensors | Mouth ROI, 26 x 44 (OuluVS2) or 30 x 50 (CUAVE) | Camera mouth region | – | standard |
| M06 Processing and decoding | Pixel encoders + LSTM per stream (raw and difference images), BLSTM fusion, trained jointly | Prior lip-reading recognizers (143): hand-crafted features with HMM, SVM or template classifier (127) | OuluVS2 93.6%, CUAVE 87.3% (ten-run means) [[4]](#ref-4) | ahead |
| M07 Lexicon and LM | None; closed set of 10 classes | No language model for isolated utterances | – | standard |
| M08 Output | 10 phrase or 10 digit classes | Utterance class | – | standard |
| M09 Confirmation | Offline | Offline classification | – | not applicable |
| M10 Correction | Offline | Offline classification | – | not applicable |
| M11 Reference construction | Corpus utterance labels | Corpus labels | – | standard |
| M12 Evaluation | Held-out test speakers, validation speakers for early stopping; one run per cell | Speaker-independent splits | – | standard |
| M13 Device and cost | Offline laboratory study | Offline | – | not applicable |

## Where the claims outrun the evidence

- **Two-stream gain.** Tables 1-2 give one value per configuration and no run count (Secs. 4-5): 6.5 points on OuluVS2 and 7.2 on CUAVE<!--calc-->. Over ten runs the revised model gains 1.8 points on both, raw 91.8% (1.1) against 93.6% (1.0) and 85.5% (0.7) against 87.3% (0.7) [[4]](#ref-4)<!--calc-->; it also uses a BLSTM per stream and a majority vote over frame labels [[4]](#ref-4) instead of the last-frame label (Sec. 4.3), so the sign carries over, the size does not.
- **Joint training.** No run freezes the encoders after RBM pre-training (Secs. 3-5), and the authors' separately trained 2016 system [[7]](#ref-7) used OuluVS and AVLetters, so what joint training adds is unmeasured.
- **OuluVS2 margin.** The 9.7-point gain (Abstract) is over a baseline trained on 51 subjects and tested on one per fold; the authors say so and argue their 12-speaker test is harder (Sec. 5). The size is not a matched comparison.
- **CUAVE comparisons.** The 1.5-point gain (Abstract) is over patch-based features at 77.1% under another split. The text gives that split as 28 training and 10 test subjects (Sec. 5), the Table 2 note as 28 and 8; CUAVE has 36 subjects (Sec. 2), so the text cannot hold<!--calc-->. The statement that only the visemic system scores higher (Sec. 5) omits the 2013 result of 85.0% under 9-fold cross-validation.

## What the field needs next

- M06: the same network trained jointly and with frozen pre-trained encoders, on both splits, with repeated runs.
- M06: difference images against optical flow or 3D convolution at equal size on small corpora, where later CNN front ends trailed this design [[4]](#ref-4).
- M12: one fixed CUAVE speaker split with validation speakers and reported spread, since the authors find no standard protocol for it (Sec. 5).

## Questions for the authors

- How many runs stand behind each Table 1-2 value, and how was the reported one chosen?
- Was the random 30/10 division of the 40 OuluVS2 training speakers the same for all three configurations?
- Did the patch-based CUAVE comparison test 8 or 10 subjects?

## Appendix: literature search

- M06, lipreading-joint-pixel-to-label-training; inclusion rule: machine lip-reading recognizers (visual-only or audio-visual) that report a recognition result on lip or face video, merged by real title, plus every decoder the target cites, each labelled by how front end and classifier are trained (hand-crafted features with an HMM, SVM or template classifier; a deep network on hand-crafted features; learned features with a separate classifier; joint training from mouth pixels to labels); RBM pre-training followed by joint fine-tuning counts as joint; perception, synthesis, tracking, surveys and corpora without a recognizer excluded. Candidates: the 371 unique studies (pattern match) of the topic table word-lipreading-visual-front-end-pre-lrw, every one decided, plus 21 works cited by the target or listed in the OuluVS2, CUAVE, AVLetters and AVLetters2 comparison tables of [[4]](#ref-4); slot-filled 7,345. Dated against 2017-01: prior before 2016-07 (143: 119 in the collection with source text, 24 outside it, labelled from the target's account or the topic table), [concurrent] 21, [later] 7, date unresolved 1. Labels, prior (143): hand-crafted features with HMM, SVM or template classifier 127; learned features with a separate classifier 13 [[7]](#ref-7), [[2]](#ref-2), [[8]](#ref-8); deep network on hand-crafted features 2; joint pixel-to-label training 1 [[5]](#ref-5). Keyword scan of the main text of the 119 prior records with source text for end-to-end, joint training, raw pixels or images: 11 records matched, each read at the matching passage; 1 with joint pixel-to-label training [[5]](#ref-5). Known-item recall 1.0 (7 of 7 decoders cited by the target with a record in the collection). Read: [[5]](#ref-5), [[2]](#ref-2), [[7]](#ref-7); state of the art [[4]](#ref-4). Standing: CUAVE digits on the odd/even speaker split (18 test speakers) and OuluVS2 frontal phrases on the 40/12 speaker split, video only, no external data; [concurrent] OuluVS2 results from the ACCV 2016 workshop (Lee et al. 81.1%, Saitoh et al. 85.6%, 94.1% with LRW pre-training) are listed in Table 1 of [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Petridis, S., Li, Z., Pantic, M. “End-To-End Visual Speech Recognition With LSTMs.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 2592-2596. doi:[10.1109/ICASSP.2017.7952625](https://doi.org/10.1109/ICASSP.2017.7952625). arXiv:[1701.05847](https://arxiv.org/abs/1701.05847). Target. [wiki: arxiv-1701.05847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.05847/article.md)
2. <a id="ref-2"></a>Ngiam, J., Khosla, A., Kim, M., Nam, J., Lee, H., Ng, A. Y. “Multimodal Deep Learning.” *Proceedings of the 28th International Conference on Machine Learning (ICML)*, 2011, 689-696. <https://icml.cc/2011/papers/399_icmlpaper.pdf> Prior; deciding prior for M06 (CUAVE odd/even split, 68.7% video-only deep autoencoder). [wiki: w2076462394-ngiamavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2076462394-ngiamavsr/article.md)
3. <a id="ref-3"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423-435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). Prior; CUAVE 83.0% with visemic AAM features and an HMM under 6-fold cross-validation, as listed in target Table 2. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn) [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)
4. <a id="ref-4"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). State of the art on both splits: OuluVS2 93.6% and CUAVE 87.3%, means of ten runs (Tables 1-2). [later] [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
5. <a id="ref-5"></a>Wand, M., Koutnik, J., Schmidhuber, J. “Lipreading with Long Short-Term Memory.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 6115-6119. doi:[10.1109/ICASSP.2016.7472852](https://doi.org/10.1109/ICASSP.2016.7472852). arXiv:[1601.08188](https://arxiv.org/abs/1601.08188). Prior; deciding prior for M06 (joint training from raw mouth pixels, GRID, speaker-dependent). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-with-long-short-term-memory) [wiki: arxiv-1601.08188](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.08188/article.md) [wiki: doi-10.1109-icassp.2016.7472852](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472852/article.md)
6. <a id="ref-6"></a>Assael, Y. M., Shillingford, B., Whiteson, S., de Freitas, N. “LipNet: End-to-End Sentence-level Lipreading.” *arXiv preprint*, 2016. arXiv:[1611.01599](https://arxiv.org/abs/1611.01599). Concurrent; joint training from mouth pixels to sentences on GRID. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipnet-end-to-end-sentence-level-lipreading) [wiki: arxiv-1611.01599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.01599/article.md)
7. <a id="ref-7"></a>Petridis, S., Pantic, M. “Deep Complementary Bottleneck Features for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 2304-2308. doi:[10.1109/ICASSP.2016.7472088](https://doi.org/10.1109/ICASSP.2016.7472088). Prior, same group; deciding prior for M06 (pixel bottleneck features and a separately trained LSTM). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-complementary-bottleneck-features-for-visual-speech-recognition) [wiki: doi-10.1109-icassp.2016.7472088](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472088/article.md)
8. <a id="ref-8"></a>Srivastava, N., Salakhutdinov, R. “Multimodal Learning with Deep Boltzmann Machines.” *Journal of Machine Learning Research*, 2014, 15, 2949-2980. <https://jmlr.org/papers/v15/srivastava14b.html> Prior; CUAVE 69.0% on the odd/even speaker split, as listed in Table 2 of the target and of Petridis et al. 2019.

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
- [`components/M06/lipreading-joint-pixel-to-label-training.csv`](../../components/M06/lipreading-joint-pixel-to-label-training.csv): M06 topic "lipreading-joint-pixel-to-label-training", every candidate paper with its decision (7345 slot-filled, 371 pattern match, usual design in 127, 5 read in full)


## More reviews in Lip & face video

- [Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading](../automatic-viseme-vocabulary-construction-to-enhance-continuous-lip-reading/) (2017). No shared benchmark: 23% word recognition on its own Spanish split. Its automatic viseme vocabulary repeats a 2015 confusion-merging method, and the word scores have no stated lexicon.
- [Combining Multiple Views for Visual Speech Recognition](../combining-multiple-views-for-visual-speech-recognition/) (2017). Below the best when published: 83.3% of OuluVS2 phrases with fused camera views, against 86.4% from one view before and 96.8% today. Its word-level scores contradict their own definitions.
- [Combining Residual Networks with LSTMs for Lipreading](../combining-residual-networks-with-lstms-for-lipreading/) (2017). 3D-conv + ResNet + Bi-LSTM, which became the field default, and per-step training are standard only for lack of run counts; 83.0% trails audio-supervised 93.2% today.
- [Comparing Phonemes and Visemes with DNN-based Lipreading](../comparing-phonemes-and-visemes-with-dnn-based-lipreading/) (2017). Phoneme vs viseme units and DNN-HMM are standard: Howell 2016 had the same direction and rejected the homophone account used here; word scores rest on an unablated bigram.
- [Exploring ROI size in deep learning based lipreading](../exploring-roi-size-in-deep-learning-based-lipreading/) (2017). ROI coverage and resolution are standard: compared before, one corpus, no spread reported; the 27% gain mixes coverage with resolution; 5 of 7 within-row rank gaps are within test noise.
- [Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition](../feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition/) (2017). CNN image features are standard: new to ultrasound recognition but prior in lip and audio-visual work; the gain over PCA confounds supervision, and the joint CNN's edge is within the interval.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

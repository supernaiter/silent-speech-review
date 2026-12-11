# Lip Reading to Distinguish Phrases Using Squeezenet

A. A. Yasir. Mustansiriyah Journal of Pure and Applied Sciences 3(4), 53-65, 2025. [doi:10.47831/mjpas.v3i4.306](https://doi.org/10.47831/mjpas.v3i4.306)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Ten OuluVS2 phrases; recording source and speech mode not stated | Corpus recordings [@anina2015ouluvs2] |  | ✕ Not reported (Own cameras (Sec. 3) or ibug-avs.eu (Secs. 4-5).) |
| M02 Teacher signal | Phrase labels only | Utterance class labels |  | ● Standard (No auxiliary targets.) |
| M03 Train / calibrate | SqueezeNet in MATLAB; initialisation and settings not stated | Supervised training on the corpus |  | ✕ Not reported (No optimiser, epochs or pretraining stated.) |
| M04 Use-time act | Speech mode at test not stated | Video of voiced speech |  | ✕ Not reported (Source corpus has normal, whispered and silent modes [@petridis2018visual].) |
| M05 Sensing | RGB video, MTCNN face and mouth crop | Mouth crop from a face or landmark detector |  | ● Standard (MTCNN [@zhang2016joint] is a common detector.) |
| M06 Decoding | SqueezeNet classifies single mouth frames; no utterance-level step | Prior ten-phrase recognizers: sequence-level decision | 12 of 12 | ▼ Behind (0 of 12 classify frames without temporal context or a vote.) |
| M07 Runtime aids | Closed set of ten phrases | Segmented isolated utterances |  | ● Standard (No language model.) |
| M08 Output | Ten-way phrase class per frame | Ten-way phrase class per utterance |  | ● Standard (Unit of output is the frame.) |
| M09 Confirmation | Offline; real time claimed | Offline classification |  | – Not applicable (No live use reported.) |
| M10 Correction | Offline | Offline classification |  | – Not applicable (No correction step.) |
| M11 Eval reference | Phrase labels from the prompt list | Corpus labels |  | ● Standard (Labels follow the phrase list.) |
| M12 Evaluation | 80/20 division counted in frames; no speaker split, validation set or repeated runs | Prior ten-phrase recognizers: held-out test speakers stated | 8 of 12 | ▼ Behind (Undoes the cross-speaker conclusion of Sec. 6.) |
| M13 Hardware & limits | Laptop CPU named; no latency, size or speed figure | Not reported |  | ✕ Not reported (Real-time claim has no timing.) |

</details>

## Verdict

The headline 90% [[1]](#ref-1) shares no measure with earlier work: it is reported after an 80/20 division counted in frames (Sec. 5), with no per-utterance score and no stated speaker split, while the best earlier results on the same ten phrases score whole utterances of held-out speakers, 93.6% on the frontal OuluVS2 view (mean of ten runs, max 95.6%, 12 test subjects) [[2]](#ref-2) and 64.4-70.8% across matched speech modes with 11 held-out participants on the corpus the paper names as its source [[3]](#ref-3); on the frontal view no later study passes 93.6% (best 91.02% [[4]](#ref-4), Appendix), while combining views reaches 96.8% [[5]](#ref-5). The changed component, SqueezeNet applied to single mouth frames, is behind: all 12 earlier recognizers of these phrases decide with context from the whole frame sequence, and the paper describes no step that turns frame decisions into a phrase decision. Evaluation is behind: 8 of the 12 state held-out test speakers in their own text and two more use the speaker-independent challenge test set (Appendix), so the claim that the method copes with lip differences between individuals (Sec. 6) is untested.

## Against the field, component by component

### M06 Decoder: single-frame SqueezeNet classification

**Usual approach:** of 12 earlier recognizers that report their own accuracy on the ten OuluVS2 phrases, 9 run a temporal back end (LSTM, BLSTM or HMM) over the frame sequence and 3 feed several frames at once to a CNN (stacked frames, a concatenated frame image or 3D convolution); 0 classify frames without temporal context or an utterance-level vote (Appendix) [[6]](#ref-6) [[7]](#ref-7). The paper feeds lip-region frames to SqueezeNet (Abstract), describes classification as matching test frames with training frames (Sec. 3) and counts both sets in frames (Sec. 5).

**State of the art:** 93.6% (s.d. 1.0, ten runs; max 95.6%) for a two-stream encoder with BLSTMs on the frontal OuluVS2 view with 12 held-out test subjects (arXiv 2019) [[2]](#ref-2); on the iBUG normal, whispered and silent corpus, 69.7% for normal speech and 70.8% for whispered speech with 11 held-out participants, lower than on OuluVS2 because of automatic mouth crops and segmentation errors, as its authors note [[3]](#ref-3). Neither gap to the 90% is meaningful: unit and split differ.

The closest earlier 2D design tiles frames of each utterance into one concatenated frame image [[7]](#ref-7), and the Petridis-group recognizers label every frame only after a BLSTM has seen the sequence, then take the majority label per utterance [[2]](#ref-2) [[3]](#ref-3). A single mouth frame is shared by several phrases, so if the 90% is a per-frame score under a frame division, in our reading it reflects neighbouring frames of one clip in both sets, not phrase recognition; the paper gives no per-utterance score. Verdict: behind, against the best comparable work [[2]](#ref-2).

### M12 Evaluation: what is held out

**Usual approach:** all 12 earlier recognizers of these phrases state a separate test set and 8 hold out test speakers in their own text (Appendix): 40 subjects for training and validation and 12 for testing on OuluVS2 [[2]](#ref-2), and 20/8/11 participants on the iBUG phrase set [[3]](#ref-3). The paper gives an 80/20 frame division, no validation set and one accuracy (Sec. 5).

**State of the art:** held-out subjects, a validation split and the mean and s.d. of ten runs (arXiv 2019) [[2]](#ref-2).

The missing separation undoes the claim that the method "provided accurate classification, even considering the variations in the structure and shape of the lips among different individuals" (Sec. 6): the paper names no held-out individual (Sec. 5). Verdict: behind, against the best comparable work [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Ten OuluVS2 phrases; recording source and speech mode not stated | Corpus recordings [[8]](#ref-8) | – | not reported |
| M02 Training-only supervision | Phrase labels only | Utterance class labels | – | standard |
| M03 Training and adaptation | SqueezeNet in MATLAB; initialisation and settings not stated | Supervised training on the corpus | – | not reported |
| M04 Use-time action | Speech mode at test not stated | Video of voiced speech | – | not reported |
| M05 Sensors | RGB video, MTCNN face and mouth crop | Mouth crop from a face or landmark detector | – | standard |
| M06 Processing and decoding | SqueezeNet classifies single mouth frames; no utterance-level step | Prior ten-phrase recognizers: sequence-level decision (12) | 93.6% frontal OuluVS2, held-out subjects [[2]](#ref-2); 96.8% three views [[5]](#ref-5) | behind |
| M07 Lexicon and LM | Closed set of ten phrases | Segmented isolated utterances | – | standard |
| M08 Output | Ten-way phrase class per frame | Ten-way phrase class per utterance | – | standard |
| M09 Confirmation | Offline; real time claimed | Offline classification | – | not applicable |
| M10 Correction | Offline | Offline classification | – | not applicable |
| M11 Reference construction | Phrase labels from the prompt list | Corpus labels | – | standard |
| M12 Evaluation | 80/20 division counted in frames; no speaker split, validation set or repeated runs | Prior ten-phrase recognizers: held-out test speakers stated (8) | 12 held-out subjects, ten runs [[2]](#ref-2) | behind |
| M13 Device and cost | Laptop CPU named; no latency, size or speed figure | Not reported | – | not reported |

## Where the claims outrun the evidence

- Participants and metric: "10 participants 6 men and 4 women" (Sec. 4) against "A precision rate of 90% was achieved Utilizing 6 participants" (Sec. 5); the same 90% is an "accuracy" in the Abstract, and for ten classes the two differ.
- Frames: 18000 frames (Sec. 4) against 32400 (Sec. 5); the stated 24729 + 7680 frames make 32,409, and 24,729 is 76.3% of that, not 80%<!--calc-->.
- Source: Sec. 3 describes cameras placed in front of the participants, Secs. 4-5 name ibug-avs.eu, which distributes the corpus of [[3]](#ref-3) in normal, whispered and silent speech; the mode used is not stated, and there a normal-trained model loses 8.5 points on silent speech.
- "Real-time system" (Abstract): no latency, frame rate or timing is reported; only a laptop CPU is named (Sec. 5).

## What the field needs next

- M12: the published 20/8/11 subject-independent iBUG split [[3]](#ref-3) with per-utterance accuracy and ten runs.
- M06: an utterance-level decision (averaged posteriors, temporal back end) against the single-frame baseline.
- M04: results per speech mode, silent speech included.
- M13: model size and per-utterance latency for the real-time claim.

## Questions for the authors

- Were the 32,400 frames divided at random, by utterance or by speaker, and did frames of one clip fall in both sets?
- Is the 90% a per-frame or a per-utterance accuracy, and how are frame decisions combined?
- Which speech mode and which iBUG participants were used, and were any videos recorded by the author?

## Appendix: literature search

Population: every record in the collection whose main text names OuluVS2, ibug-avs or the normal, whispered and silent corpus (reference lists cut): 139 records, 90 candidate studies after merging versions, each decided at the matching passage; 12 included after merging versions by real title, all prior. Dated against 2025-09: prior before 2025-03, [concurrent] 2025-03 to 2026-03, [later] after; 0 [concurrent] and 0 [later] included.

- M06 and M12, ten-phrase-lipreading-temporal-model-and-test-split; inclusion rule: recognizers that report a visual-only accuracy of their own for the ten OuluVS2 phrases, in OuluVS2 or in the iBUG corpus that reuses them; digits, sentences, visemes, audio-visual recognition, speech synthesis, frontalization without a phrase accuracy, comparison-table mentions and surveys excluded. Topic table: keyword matches 90 unique studies (main text), slot-filled 7,345. Labels, prior (12): temporal back end 9 [[6]](#ref-6) [[3]](#ref-3) [[2]](#ref-2); multi-frame or concatenated-frame CNN input 3 [[7]](#ref-7) [[4]](#ref-4); single frames without temporal context or an utterance-level vote 0. Separate test set 12 of 12; test speakers held out in the study's own text 8 of 12, and the two PCANet studies use the speaker-independent challenge test set. Each paper is counted once; five come from one group that reuses an encoder-and-BLSTM visual stream, and the 0-of-12 single-frame count does not change if they are merged into one. Known-item recall 1.0 (1 of 1 OuluVS2 phrase recognizer listed in Table 1 of [[2]](#ref-2) and present in the collection). Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5). Frontal-view marks after [[2]](#ref-2) in the population: best 91.02% [[4]](#ref-4); multi-view 96.8% [[5]](#ref-5). Corpus: [[8]](#ref-8); face and mouth detector: [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yasir, A. A. “Lip Reading to Distinguish Phrases Using Squeezenet.” *Mustansiriyah Journal of Pure and Applied Sciences*, 2025, 3(4), 53-65. doi:[10.47831/mjpas.v3i4.306](https://doi.org/10.47831/mjpas.v3i4.306). Target. [wiki: doi-10.47831-mjpas.v3i4.306](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.47831-mjpas.v3i4.306/article.md) [wiki: mjpas-306-squeezenet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mjpas-306-squeezenet/article.md)
2. <a id="ref-2"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). 93.6% mean of ten runs (max 95.6%) on the ten OuluVS2 phrases, frontal view, 12 held-out test subjects, Table 1. [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
3. <a id="ref-3"></a>Petridis, S., Shen, J., Cetin, D., Pantic, M. “Visual-Only Recognition of Normal, Whispered and Silent Speech.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 6219-6223. doi:[10.1109/ICASSP.2018.8461596](https://doi.org/10.1109/ICASSP.2018.8461596). arXiv:[1802.06399](https://arxiv.org/abs/1802.06399). Corpus distributed at ibug-avs.eu with the ten OuluVS2 phrases in normal, whispered and silent speech; 69.7% for normal speech with 11 held-out participants, Table 2. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-only-recognition-of-normal-whispered-and-silent-speech) [wiki: arxiv-1802.06399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06399/article.md) [wiki: doi-10.1109-icassp.2018.8461596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2018.8461596/article.md)
4. <a id="ref-4"></a>Isobe, S., Tamura, S., Hayamizu, S., Gotoh, Y., Nose, M. “Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition.” *Future Internet*, 2021, 13(7), 182. doi:[10.3390/fi13070182](https://doi.org/10.3390/fi13070182). 91.02% frontal OuluVS2 phrases with 12 test speakers, Table 4. [wiki: mdpi-fi13070182](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-fi13070182/article.md)
5. <a id="ref-5"></a>Sepas-Moghaddam, A., Pereira, F., Correia, P. L., Etemad, A. “Multi-Perspective LSTM for Joint Visual Representation Learning.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2021, 16535-16543. doi:[10.1109/CVPR46437.2021.01627](https://doi.org/10.1109/CVPR46437.2021.01627). arXiv:[2105.02802](https://arxiv.org/abs/2105.02802). 96.8% on the ten OuluVS2 phrases with three combined views, speaker independent, Table 3. [wiki: arxiv-2105.02802](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.02802/article.md)
6. <a id="ref-6"></a>Petridis, S., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition with LSTMs.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 2592-2596. doi:[10.1109/ICASSP.2017.7952625](https://doi.org/10.1109/ICASSP.2017.7952625). arXiv:[1701.05847](https://arxiv.org/abs/1701.05847). Encoder and BLSTM on OuluVS2 phrases, subject independent. [wiki: arxiv-1701.05847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.05847/article.md)
7. <a id="ref-7"></a>Jang, D., Kim, H., Je, C., Park, R., Park, H. “Lip Reading Using Committee Networks With Two Different Types of Concatenated Frame Images.” *IEEE Access*, 2019, 7, 90125-90131. doi:[10.1109/ACCESS.2019.2927166](https://doi.org/10.1109/ACCESS.2019.2927166). Whole utterance tiled into one image for a 2D CNN; OuluVS2 phrases. [wiki: doi-10.1109-access.2019.2927166](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2019.2927166/article.md)
8. <a id="ref-8"></a>Anina, I., Zhou, Z., Zhao, G., Pietikainen, M. “OuluVS2: A multi-view audiovisual database for non-rigid mouth motion analysis.” *IEEE International Conference and Workshops on Automatic Face and Gesture Recognition (FG)*, 2015, 1-5. doi:[10.1109/FG.2015.7163155](https://doi.org/10.1109/FG.2015.7163155). Source of the ten phrases.
9. <a id="ref-9"></a>Zhang, K., Zhang, Z., Li, Z., Qiao, Y. “Joint Face Detection and Alignment Using Multitask Cascaded Convolutional Networks.” *IEEE Signal Processing Letters*, 2016, 23(10), 1499-1503. doi:[10.1109/LSP.2016.2603342](https://doi.org/10.1109/LSP.2016.2603342). MTCNN face detector and landmark locator.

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
- [`components/M06/ten-phrase-lipreading-temporal-model-and-test-split.csv`](../../components/M06/ten-phrase-lipreading-temporal-model-and-test-split.csv): M06 topic "ten-phrase-lipreading-temporal-model-and-test-split", every candidate paper with its decision (7345 slot-filled, 90 pattern match, usual design in 12, 4 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Automatic lipreading using convolutional neural networks and orthogonal moments](../automatic-lipreading-using-convolutional-neural-networks-and-orthogonal-moments/) (2025). Its 98.65% AVLetters2 letter accuracy has no stated test split; the baselines it beats by 39 points are AVLetters results from a different corpus.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

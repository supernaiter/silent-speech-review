# Lip Reading to Distinguish Phrases Using Squeezenet

A. A. Yasir. Mustansiriyah Journal of Pure and Applied Sciences 3(4), 53-65, 2025. [doi:10.47831/mjpas.v3i4.306](https://doi.org/10.47831/mjpas.v3i4.306)

## Verdict

The headline 90% [[1]](#ref-1) shares no measure with earlier work: it scores 7,680 test frames from an 80/20 division counted in frames, while the best earlier results on the same ten phrases score whole utterances of held-out speakers, 93.6% (mean of ten runs, frontal OuluVS2 view, 12 test subjects) [[2]](#ref-2) and 69.7% for normal speech with 11 held-out participants on the corpus the paper names as its source [[3]](#ref-3); no study since passes either mark (Appendix). The changed component, SqueezeNet applied to single mouth frames, is behind: all 12 earlier recognizers of these phrases decide from the whole frame sequence, and the paper describes no step that turns frame decisions into a phrase decision. Evaluation is behind: 8 of the 12 hold out test speakers (Appendix), so the claim that the method copes with lip differences between individuals (Sec. 6) is untested. Participant and frame counts disagree between sections.

## Against the field, component by component

### M06 Decoder: single-frame SqueezeNet classification

**Usual approach:** of 12 earlier recognizers that report their own accuracy on the ten OuluVS2 phrases, 9 run a temporal back end (LSTM, BLSTM or HMM) over the frame sequence and 3 feed several frames at once to a CNN (stacked frames, a concatenated frame image or 3D convolution); 0 classify frames one by one (Appendix) [[4]](#ref-4) [[5]](#ref-5). The paper feeds lip-region frames to SqueezeNet (Abstract), describes classification as matching test frames with training frames (Sec. 3) and counts both sets in frames (Sec. 5).

**State of the art:** 93.6% (s.d. 1.0, ten runs; max 95.6%) for a two-stream encoder with BLSTMs on the frontal OuluVS2 view with 12 held-out test subjects (2019) [[2]](#ref-2); on the iBUG normal, whispered and silent corpus, 69.7% for normal speech with 11 held-out participants [[3]](#ref-3). Among studies after 2019, the best with 12 test speakers reaches 91.02% frontal (2021) [[6]](#ref-6). The target's 90% sits 3.6 points under the OuluVS2 mean and 20.3 above the iBUG normal-speech mean<!--calc-->, but neither gap means anything because the unit and the split differ.

The closest earlier 2D design tiles a fixed number of frames of each utterance into one concatenated frame image, so the CNN sees the utterance at once [[5]](#ref-5), and the one prior that labels each frame passes the frames through a BLSTM and takes "the majority label over each utterance" (Sec. 3 of [[3]](#ref-3)). A single mouth frame is shared by several phrases, so in our reading a high per-frame score under a frame division reflects neighbouring frames of one clip in both sets, not phrase recognition; the paper gives no per-utterance score. Verdict: behind, against the best comparable work [[2]](#ref-2).

### M12 Evaluation: what is held out

**Usual approach:** all 12 earlier recognizers of these phrases state a separate test set and 8 hold out test speakers in their own text (Appendix): 40 subjects for training and validation and 12 for testing on OuluVS2 [[2]](#ref-2), 35/5/12 speakers in [[6]](#ref-6), and 20/8/11 participants on the iBUG phrase set [[3]](#ref-3). The paper gives an 80/20 frame division, no validation set and one accuracy (Sec. 5).

**State of the art:** held-out subjects, a validation split and the mean and s.d. of ten runs (2019) [[2]](#ref-2).

The missing separation undoes the claim that the method "provided accurate classification, even considering the variations in the structure and shape of the lips among different individuals" (Sec. 6): no individual is held out. Verdict: behind, against the best comparable work [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Ten OuluVS2 phrases; recording source and speech mode not stated | Corpus recordings [[7]](#ref-7) | – | not reported |
| M02 Training-only supervision | Phrase labels only | Utterance class labels | – | standard |
| M03 Training and adaptation | SqueezeNet in MATLAB; initialisation and settings not stated | Supervised training on the corpus | – | not reported |
| M04 Use-time action | Speech mode at test not stated | Video of voiced speech | – | not reported |
| M05 Sensors | RGB video, MTCNN face and mouth crop | Mouth crop from a face or landmark detector | – | standard |
| M06 Processing and decoding | SqueezeNet classifies single mouth frames; no utterance-level step | Prior ten-phrase recognizers (12): decision from the whole frame sequence (12) (12) | 93.6% OuluVS2 frontal, 12 held-out subjects [[2]](#ref-2); 69.7% on the iBUG phrases [[3]](#ref-3) | behind |
| M07 Lexicon and LM | Closed set of ten phrases | Segmented isolated utterances | – | standard |
| M08 Output | Ten-way phrase class per frame | Ten-way phrase class per utterance | – | standard |
| M09 Confirmation | Offline; real time claimed | Offline classification | – | not applicable |
| M10 Correction | Offline | Offline classification | – | not applicable |
| M11 Reference construction | Phrase labels from the prompt list | Corpus labels | – | standard |
| M12 Evaluation | 80/20 division counted in frames; no speaker split, validation set or repeated runs | Prior ten-phrase recognizers (12): test speakers held out (8) (8) | 12 held-out subjects, ten runs [[2]](#ref-2) | behind |
| M13 Device and cost | Laptop CPU named; no latency, size or speed figure | Not reported | – | not reported |

## Where the claims outrun the evidence

- Participants: "10 participants 6 men and 4 women" (Sec. 4) against 90% "Utilizing 6 participants, three males and three females" (Sec. 5).
- Frames: 18000 frames (Sec. 4) against 32400 (Sec. 5); the stated 24729 + 7680 frames make 32,409, and 24,729 is 76.3% of that, not 80%<!--calc-->.
- Source: Sec. 3 describes the author's cameras, Secs. 4-5 name ibug-avs.eu, which distributes the corpus of [[3]](#ref-3) in normal, whispered and silent speech; the mode used is not stated, and there a normal-trained model loses 8.5 points on silent speech.
- "Real-time system" (Abstract): no latency, frame rate or timing is reported; only a laptop CPU is named (Sec. 5).

## What the field needs next

- M12: the published 20/8/11 subject-independent iBUG split [[3]](#ref-3) with per-utterance accuracy and ten runs.
- M06: averaged frame posteriors, a temporal back end or a concatenated frame image [[5]](#ref-5) against the single-frame baseline, on that split.
- M04: results per speech mode, silent speech included.
- M13: model size and per-utterance latency on the named CPU to support the real-time claim.

## Questions for the authors

- Were the 32,400 frames divided at random, by utterance or by speaker, and did frames of one clip fall in both sets?
- Is the 90% a per-frame or a per-utterance accuracy, and how are frame decisions combined?
- Which speech mode and which iBUG participants were used, and were any videos recorded by the author?
- Was SqueezeNet initialised from ImageNet, and with what training settings?

## Appendix: literature search

Population: every record in the collection whose main text names OuluVS2, ibug-avs or the normal, whispered and silent corpus (reference lists cut): 139 records, 90 candidate studies after merging versions, each decided at the matching passage; 12 included after merging versions by real title, all prior. Dated against 2025-09: prior before 2025-03, [concurrent] 2025-03 to 2026-03, [later] after; 0 [concurrent] and 0 [later] included.

- M06 and M12, ten-phrase-lipreading-temporal-model-and-test-split; inclusion rule: recognizers that report a visual-only accuracy of their own for the ten OuluVS2 phrases, in OuluVS2 or in the iBUG corpus that reuses them; digits, sentences, visemes, audio-visual recognition, speech synthesis, frontalization without a phrase accuracy, comparison-table mentions and surveys excluded. Topic table: keyword matches 90 unique studies (main text), slot-filled 7,345. Labels, prior (12): temporal back end 9 [[4]](#ref-4) [[3]](#ref-3) [[2]](#ref-2); multi-frame or concatenated-frame CNN input 3 [[5]](#ref-5) [[6]](#ref-6); independent single frames 0. Separate test set 12 of 12; test speakers held out in the study's own text 8 of 12. Known-item recall 1.0 (1 of 1 OuluVS2 phrase recognizer listed in Table 1 of [[2]](#ref-2) and present in the collection). Read: [[2]](#ref-2), [[3]](#ref-3), [[6]](#ref-6). Corpus: [[7]](#ref-7); face and mouth detector: [[8]](#ref-8).

## References

Numbered by first citation. BibTeX in the same order and keys: [lip-reading-to-distinguish-phrases-using-squeezenet.bib](lip-reading-to-distinguish-phrases-using-squeezenet.bib).

1. <a id="ref-1"></a>Yasir, A. A. “Lip Reading to Distinguish Phrases Using Squeezenet.” *Mustansiriyah Journal of Pure and Applied Sciences*, 2025, 3(4), 53-65. doi:[10.47831/mjpas.v3i4.306](https://doi.org/10.47831/mjpas.v3i4.306). Target. [wiki: doi-10.47831-mjpas.v3i4.306](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.47831-mjpas.v3i4.306/article.md) [wiki: mjpas-306-squeezenet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mjpas-306-squeezenet/article.md)
2. <a id="ref-2"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). 93.6% mean of ten runs (max 95.6%) on the ten OuluVS2 phrases, frontal view, 12 held-out test subjects, Table 1. [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
3. <a id="ref-3"></a>Petridis, S., Shen, J., Cetin, D., Pantic, M. “Visual-Only Recognition of Normal, Whispered and Silent Speech.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 6219-6223. doi:[10.1109/ICASSP.2018.8461596](https://doi.org/10.1109/ICASSP.2018.8461596). arXiv:[1802.06399](https://arxiv.org/abs/1802.06399). Corpus distributed at ibug-avs.eu with the ten OuluVS2 phrases in normal, whispered and silent speech; 69.7% for normal speech with 11 held-out participants, Table 2. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-only-recognition-of-normal-whispered-and-silent-speech) [wiki: arxiv-1802.06399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06399/article.md) [wiki: doi-10.1109-icassp.2018.8461596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2018.8461596/article.md)
4. <a id="ref-4"></a>Petridis, S., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition with LSTMs.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 2592-2596. doi:[10.1109/ICASSP.2017.7952625](https://doi.org/10.1109/ICASSP.2017.7952625). arXiv:[1701.05847](https://arxiv.org/abs/1701.05847). Encoder and BLSTM on OuluVS2 phrases, subject independent. [wiki: arxiv-1701.05847](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.05847/article.md)
5. <a id="ref-5"></a>Jang, D., Kim, H., Je, C., Park, R., Park, H. “Lip Reading Using Committee Networks With Two Different Types of Concatenated Frame Images.” *IEEE Access*, 2019, 7, 90125-90131. doi:[10.1109/ACCESS.2019.2927166](https://doi.org/10.1109/ACCESS.2019.2927166). Whole utterance tiled into one image for a 2D CNN; OuluVS2 phrases. [wiki: doi-10.1109-access.2019.2927166](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-access.2019.2927166/article.md)
6. <a id="ref-6"></a>Isobe, S., Tamura, S., Hayamizu, S., Gotoh, Y., Nose, M. “Multi-Angle Lipreading with Angle Classification-Based Feature Extraction and Its Application to Audio-Visual Speech Recognition.” *Future Internet*, 2021, 13(7), 182. doi:[10.3390/fi13070182](https://doi.org/10.3390/fi13070182). 91.02% frontal OuluVS2 phrases with 12 test speakers, Table 4. [wiki: mdpi-fi13070182](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-fi13070182/article.md)
7. <a id="ref-7"></a>Anina, I., Zhou, Z., Zhao, G., Pietikainen, M. “OuluVS2: A multi-view audiovisual database for non-rigid mouth motion analysis.” *IEEE International Conference and Workshops on Automatic Face and Gesture Recognition (FG)*, 2015, 1-5. doi:[10.1109/FG.2015.7163155](https://doi.org/10.1109/FG.2015.7163155). Source of the ten phrases.
8. <a id="ref-8"></a>Zhang, K., Zhang, Z., Li, Z., Qiao, Y. “Joint Face Detection and Alignment Using Multitask Cascaded Convolutional Networks.” *IEEE Signal Processing Letters*, 2016, 23(10), 1499-1503. doi:[10.1109/LSP.2016.2603342](https://doi.org/10.1109/LSP.2016.2603342). MTCNN face detector and landmark locator.

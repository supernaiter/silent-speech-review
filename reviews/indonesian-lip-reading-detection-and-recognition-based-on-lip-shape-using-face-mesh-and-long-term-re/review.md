# Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network

Aripin and Abas Setiawan, Applied Computational Intelligence and Soft Computing, 2024, article 6479124. DOI: [10.1155/2024/6479124](https://doi.org/10.1155/2024/6479124)

## Verdict

On MIRACL-VC1 ten-word classification, the one shared benchmark, the paper's 90.67% [[1]](#ref-1) stood below the 98% Parekh and colleagues reported in 2018 under a speaker-dependent division [[2]](#ref-2), the highest of 11 earlier MIRACL-VC1 word results and still the highest today (Appendix); its 95.42% on its own Indonesian words has no earlier number to stand against. Both changed components are standard: the MediaPipe mouth crop (M05) was already used by 6 of 11 earlier visual speech decoders naming MediaPipe, and a convolutional network with an LSTM back-end (M06) is the design of 5 of 9 earlier classifiers of self-recorded word sets (Appendix). The authors concede that two models on a modified MIRACL-VC1 score higher (Sec. 4) and limit their claim to the original corpus, but even there it does not hold: Table 6 omits the earlier 98%, 93.4% and 91.13% figures, and the credit given to MediaPipe rests on no run of the same network with another detector. The released corpus and code are the lasting contribution.

## Against the field, component by component

### M05 Lip region extraction: MediaPipe Face Mesh crop

**Usual approach:** a mouth crop from facial landmarks; among 11 earlier visual speech decoders naming MediaPipe, 6 already crop the mouth with it, among them [[3]](#ref-3), [[4]](#ref-4) and [[5]](#ref-5) (Appendix).

**State of the art:** no matched ten-word result tests the crop; at scale, SyncVSR (2024) [[6]](#ref-6) [concurrent] reaches 93.2% on LRW with a MediaPipe crop, its gain coming from audio-token training targets.

The abstract attributes the MIRACL-VC1 success to MediaPipe Face Mesh detection (also Sec. 4), but no dlib, Haar or HOG+SVM crop goes through the same LRCN, so detector and network change together in every row of Table 6. An earlier direct comparison of dlib, MediaPipe Face Detection and RetinaFace kept dlib as the most accurate on event-camera images [[7]](#ref-7). Verdict: standard.

### M06 Recognition network: LRCN

**Usual approach:** a convolutional front-end followed by a recurrent layer is the design of 5 of 9 earlier classifiers of closed word sets recorded by their authors (Appendix); LRCN is this design with three small convolution blocks and one LSTM.

**State of the art:** no self-recorded corpus is shared; the closest matched case, Lu and Li (2019) [[8]](#ref-8), scored 84.9% with a CNN-LSTM and 88.2% with attention on ten English digits (six speakers, random 80/20 division).

The label-matched lead over Conv-LSTM is 12 word clips of 240<!--calc-->. Verdict: standard.

### M12 Evaluation: division and the cross-study comparison

**Usual approach:** 7 of 7 earlier self-recorded word classifiers with source text kept no test set apart from tuning data or did not state the division (Appendix). The paper keeps a 10% test portion apart, but every speaker appears in every portion (Sec. 3.2).

**State of the art:** on MIRACL-VC1 words, 98% speaker-dependent and 63.22% over 15 leave-one-speaker-out tests (2018) [[2]](#ref-2); the [later] SignKeyNet reports 85% [[9]](#ref-9).

The evaluation undoes two named conclusions. First, Table 6 leaves out Parekh and colleagues' 98%, the 93.4% of Rekik and colleagues (2016, image and depth data, cited by the target as ref. 31) [[10]](#ref-10), both speaker-dependent, and the 91.13% of Srilakshmi and K [[11]](#ref-11), and mixes divisions. If the IndoLR division was reused for MIRACL-VC1 (Sec. 4), it is speaker-dependent like the 98% result, which the paper's 90.67% trails by 7.33 points<!--calc-->. Second, the conclusion that adding convolutional layers improves performance (Sec. 5) rests on margins of one phrase clip of 160 and 6 word clips of 240, the latter about 1.2 to 1.8 standard errors depending on how the two runs are treated<!--calc-->; no repeated runs are reported (the public notebook fixes one seed). Verdict: standard; the held-out portion goes beyond the earlier self-recorded word classifiers, but a within-speaker three-way division was used on MIRACL-VC1 before [[2]](#ref-2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced Indonesian words (10) and phrases (4), 8 speakers, one per lip type; released | Voiced words or phrases recorded by the authors | – | standard |
| M02 Training-only supervision | Prompted word and phrase labels | Prompted class labels | – | standard |
| M03 Training and adaptation | Supervised training from scratch, Adam, 100 epochs | Supervised training on the authors' recordings | – | standard |
| M04 Use-time action | Voiced speech video, visual stream only | Voiced speech video | – | standard |
| M05 Sensors | MediaPipe Face Mesh lip crop, 80 x 80 | Landmark mouth crop; MediaPipe crop in 6 of 11 earlier decoders naming it (6) | – | standard |
| M06 Processing and decoding | LRCN: three time-distributed 2D convolution blocks and one LSTM | Convolutional front-end with an LSTM or GRU back-end (5) | – | standard |
| M07 Lexicon and LM | Closed set: 10 words or 4 phrases | Closed class set | – | standard |
| M08 Output | Word or phrase class | Word or phrase class | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Prompted label as reference | Prompted label | – | standard |
| M12 Evaluation | Within-speaker 10% test portion; MIRACL-VC1 division not stated separately; no repeated runs | No test set kept apart from tuning data, or division not stated (7) | 98% MIRACL-VC1 words, speaker-dependent [[2]](#ref-2) | standard |
| M13 Device and cost | Offline; consumer GPU; timings reported | Offline evaluation | – | standard |

## Where the claims outrun the evidence

- The claim that lip types are necessary (Sec. 5) is untested: each lip type is one speaker (Sec. 3.1), so type, identity and sex are confounded, and no table reports accuracy per type.
- Text and tables disagree: Sec. 4 gives 87% for MIRACL-VC1 where Table 6 gives 90.67%; Sec. 4 and 5 list the models' F1 scores in reverse order of Tables 4 and 5; Sec. 3.3 states a 16-cell LSTM and a three-unit word output where Table 2 lists LSTM (64) and ten classes; Sec. 3.2 describes 40 of 68 landmarks, a dlib count, not the Face Mesh.
- The public MIRACL-VC1 notebook (repository linked under Data Availability) uses 15 frames and dropout 0.3 in its active layers, where Sec. 4 and Sec. 3.3 state 12 frames and 0.25.
- The authors themselves call for more speakers, poses and lighting (Sec. 5).

## What the field needs next

- M12: a leave-one-speaker-out test on IndoLR and MIRACL-VC1 results under both standard divisions, with repeated seeds.
- M05: the same LRCN on dlib and MediaPipe crops of the same clips.
- M01: several speakers per lip type, to separate lip shape from identity.

## Questions for the authors

- Which division produced the MIRACL-VC1 figures, and were speakers kept apart?
- How many runs and seeds lie behind each Table 3 and Table 6 value?

## Appendix: literature search

**M05 visual-speech-roi-selection** (topic table; a key for this review appended). Inclusion rule: visual speech decoders (lip reading, VSR, AVSR, cued speech) whose main text names MediaPipe, first public before 2023-10, labelled from their own method by how the mouth is localised. Whole-collection keyword matches for MediaPipe: 63 entries (versions counted separately). Topic tally: 7,329 slot-filled unique studies, 1,108 pattern match; mouth or lip RoI named in 133 of 172 earlier decoders (pattern match). Of 11 earlier decoders: mouth or lip crop from MediaPipe 6 (5 lip readers, 1 cued-speech recogniser), MediaPipe landmark coordinates as input 2, dlib in their own pipeline 2 (one after comparing detectors [[7]](#ref-7)), named only 1. Read: [[7]](#ref-7), [[5]](#ref-5), [[3]](#ref-3), [[4]](#ref-4) at the matching passage; state of the art [[6]](#ref-6). Known-item recall of this scan: 1.0 (3 of 3 known MediaPipe-crop decoders).

**M06 self-recorded-word-lipreading-cnn-recurrent** (topic table; a key for this review appended). Inclusion rule: deep-network classifiers of closed word, phrase or digit sets from video recorded by the authors, first public 2016-01 to 2023-09; target first public 2024-04, [concurrent] 2023-10 to 2024-10. Topic tally 6,960 slot-filled unique studies, 407 pattern match. Earlier population 9 (7 with source text, 2 labelled from a description): convolutional front-end with recurrent back-end 5, convolutional network only 3, LSTM over lip coordinates 1. Every work the target cites has a decision; the same authors' 2023 preprint has no source text in the collection. State of the art read: [[8]](#ref-8). Known-item recall: 1.0 (2 of 2 self-recorded classifiers the target cites that are in the collection).

**M12 self-recorded-word-lipreading-test-separation** (topic table; a key for this review appended). Inclusion rule: the M06 population with source text, labelled by data division; and MIRACL-VC1 word classifiers found by a whole-collection keyword scan (24 entries), each decided. Topic tally 6,960 slot-filled unique studies, 407 pattern match. Earlier division labels: test set kept apart 0 of 7; training/validation or train/test only 2; not stated 5. In the collection: MIRACL-VC1 word classifiers 3 (prior [[2]](#ref-2), the target, [later] [[9]](#ref-9)); excluded 21 (authentication 2, surveys 4, citation only 6, not lip-reading decoders 9). Earlier MIRACL-VC1 word classifiers in all: 11, 1 with source text; the other 10 come from the target's Table 6 and references, from [[2]](#ref-2) ([[10]](#ref-10) and Garg and colleagues 2016) and from [[9]](#ref-9) ([[11]](#ref-11)). Division labels: speaker-dependent result given 2, speaker-independent only 2, not described 5, modified corpus 1, unclassified 1 (Rekik and colleagues 2014). Highest earlier: 98% [[2]](#ref-2). Read: [[2]](#ref-2), [[9]](#ref-9). Known-item recall of the MIRACL-VC1 scan: 1.0 (1 of 1).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Aripin, Setiawan, A. “Indonesian Lip-Reading Detection and Recognition Based on Lip Shape Using Face Mesh and Long-Term Recurrent Convolutional Network.” *Applied Computational Intelligence and Soft Computing*, 2024, 2024, 6479124. doi:[10.1155/2024/6479124](https://doi.org/10.1155/2024/6479124). Target. Received 2023-11-29, published 2024-04-18; code https://github.com/sukasenyumm/IndoLR. [wiki: acisc-6479124-inlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/acisc-6479124-inlip/article.md)
2. <a id="ref-2"></a>Parekh, D., Gupta, A., Chhatpar, S., Yash, A., Kulkarni, M. “Lip Reading Using Convolutional Auto Encoders as Feature Extractor.” *arXiv preprint*, 2018. arXiv:[1805.12371](https://arxiv.org/abs/1805.12371). Prior; MIRACL-VC1 words, 98% speaker-dependent, 63.22% leave-one-speaker-out. [wiki: arxiv-1805.12371](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1805.12371/article.md)
3. <a id="ref-3"></a>Chang, O., Liao, H., Serdyuk, D., Shah, A., Siohan, O. “Conformers are All You Need for Visual Speech Recognition.” *arXiv preprint*, 2023. arXiv:[2302.10915](https://arxiv.org/abs/2302.10915). Prior; MediaPipe face detector for 128x128 mouth tracks. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/conformers-are-all-you-need-for-visual-speech-recognition) [wiki: arxiv-2302.10915](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.10915/article.md)
4. <a id="ref-4"></a>Su, Z., Fang, S., Rekimoto, J. “LipLearner: Customizable Silent Speech Interactions on Mobile Devices.” *Proceedings of the 2023 CHI Conference on Human Factors in Computing Systems*, 2023, 1-21. doi:[10.1145/3544548.3581465](https://doi.org/10.1145/3544548.3581465). arXiv:[2302.05907](https://arxiv.org/abs/2302.05907). Prior; MediaPipe landmarks centre the mouth crop. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/liplearner-customizable-silent-speech-interactions-on-mobile-devices) [wiki: arxiv-2302-05907-liplearner](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302-05907-liplearner/article.md) [wiki: arxiv-2302.05907](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.05907/article.md)
5. <a id="ref-5"></a>Ryumin, D., Ivanko, D., Ryumina, E. “Audio-Visual Speech and Gesture Recognition by Sensors of Mobile Devices.” *Sensors*, 2023, 23(4), 2284. doi:[10.3390/s23042284](https://doi.org/10.3390/s23042284). Prior; lip region extracted with MediaPipe Face Mesh. [wiki: pmc-9967234-mobavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9967234-mobavsr/article.md) [wiki: pmc-9967234-mobileav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9967234-mobileav/article.md)
6. <a id="ref-6"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Concurrent; 128x128 MediaPipe crop, 93.2% LRW, three seeds. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: isca-ahn24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24-syncvsr/article.md)
7. <a id="ref-7"></a>Kanamaru, T., Arakane, T., Saitoh, T. “Isolated single sound lip-reading using a frame-based camera and event-based camera.” *Frontiers in Artificial Intelligence*, 2023, 5, 1070964. doi:[10.3389/frai.2022.1070964](https://doi.org/10.3389/frai.2022.1070964). Prior; compared dlib, MediaPipe Face Detection and RetinaFace, chose dlib. [wiki: pmc-9874941-eventcam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9874941-eventcam/article.md)
8. <a id="ref-8"></a>Lu, Y., Li, H. “Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory.” *Applied Sciences*, 2019, 9(8), 1599. doi:[10.3390/app9081599](https://doi.org/10.3390/app9081599). Prior; ten self-recorded English digits, CNN-LSTM 84.9%, 88.2% with attention. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho) [wiki: doi-10.3390-app9081599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app9081599/article.md)
9. <a id="ref-9"></a>Talaat, F. M., Hassan, B. M. “A multistream attention based neural network for visual speech recognition and sign language understanding.” *Scientific Reports*, 2025, 15, 44675. doi:[10.1038/s41598-025-26303-7](https://doi.org/10.1038/s41598-025-26303-7). Later; MIRACL-VC1, 85% accuracy. [later] [wiki: pmc-12749688-multistream](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12749688-multistream/article.md)
10. <a id="ref-10"></a>Rekik, A., Ben-Hamadou, A., Mahdi, W. “An adaptive approach for lip-reading using image and depth data.” *Multimedia Tools and Applications*, 2016, 75(14), 8609-8636. doi:[10.1007/s11042-015-2774-3](https://doi.org/10.1007/s11042-015-2774-3). Prior; cited by the target as ref. 31; 93.4% speaker-dependent and 62.1% speaker-independent on MIRACL-VC1 as reported by Parekh et al. 2018.
11. <a id="ref-11"></a>Srilakshmi, K., R, K. “A Novel Method for Lip Movement Detection using Deep Neural Network.” *Journal of Scientific and Industrial Research*, 2022, 81(06). doi:[10.56042/jsir.v81i06.53898](https://doi.org/10.56042/jsir.v81i06.53898). Prior; 91.13% on MIRACL-VC1 as reported by SignKeyNet 2025; division not described.

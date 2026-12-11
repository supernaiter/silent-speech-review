# Lip Reading in the Wild

Joon Son Chung, Andrew Zisserman. Asian Conference on Computer Vision (ACCV), 2016; Lecture Notes in Computer Science 10111, 2017. [doi:10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6)

## Verdict

On the 500-word broadcast test set it created, the multiple-tower network reached 61.1% top-1 [[1]](#ref-1), with no earlier system on the same task; within four months [concurrent] work reached 76.2% [[2]](#ref-2) and 83.0% [[3]](#ref-3), and the best today is 93.2% without word boundaries and 95.0% with them [[4]](#ref-4). The advance is the data, not the network: the benchmark (M11) and its subtitle-derived labels (M02) are ahead, as none of 120 earlier lip-reading recognizers used broadcast video or subtitle labels (Appendix). The classifier (M06) is standard: CNNs on mouth images existed [[5]](#ref-5), and the field moved to 3D-convolution stems with residual trunks [[3]](#ref-3). Speaker independence rests on a date split with overlap unreported (Table 3), and the OuluVS "new state-of-the-art" (Sec. 4.4) uses speaker-dependent and misattributed baselines.

## Against the field, component by component

### M11 Reference: a broadcast word benchmark

**Usual approach:** Laboratory, studio or in-car recordings, in all 120 earlier recognizers with source text (Appendix); the corpora the paper lists reach at most 100 subjects and 26 isolated classes (Table 1). The paper uses 500 words from over 1,000 BBC speakers.

**State of the art:** The benchmark is still the English word-level reference, named by 155 studies (Appendix); SyncVSR [[4]](#ref-4) [later] (2024) reaches 93.2% without word boundaries, 32.1 points above the paper<!--calc-->.

The closest earlier corpus, IBM ViaVoice [[6]](#ref-6), had 290 studio subjects and about 10,500 words (Table 2.1): more vocabulary, fewer speakers. Its 5-hour CNN and C-SPAN broadcast set got no visual features (Sec. 2.1). Uncited, it limits "word classification with large lexicons has not been attempted" (Sec. 1.1) to closed-set classification. Verdict: ahead by design; the 20 earlier mentions of broadcast, television or film concern noise, applications or frame rates (Appendix).

### M02 Supervision: labels from broadcast subtitles

**Usual approach:** Prompts or transcripts supplied with a recorded corpus, in all 120 earlier recognizers with source text (Appendix). Here OCR-read subtitles are force-aligned to the audio (Sec. 2, Stage 2); only the test set is checked manually (Sec. 2, Stage 5).

**State of the art:** Every later result on the benchmark, up to 93.2% (2024) [[4]](#ref-4) [later], trains on these labels.

The authors state that live subtitles are neither verbatim nor time-aligned (Sec. 2, Stage 2); no label error rate is given. Verdict: ahead by design (Appendix).

### M06 Processing: multiple-tower 2D CNN

**Usual approach:** Hand-crafted features with an HMM, SVM or template classifier, in 101 of 120 earlier recognizers (Appendix). Deep networks existed: a per-speaker CNN on mouth images [[5]](#ref-5), bottleneck features [[7]](#ref-7), an LSTM [[8]](#ref-8).

**State of the art:** 3D-convolution stems with residual trunks and temporal back ends, without word boundaries: 90.4% (2022) from scratch [[9]](#ref-9) [later], 90.67% (2025) [[10]](#ref-10) [later], 93.2% (2024) with audio-token targets [[4]](#ref-4) [later].

Multiple towers beat early fusion by 61.1% to 57.0% (Table 4), 4.1 points<!--calc--> from one run each. The 14% deficit of 3D variants (Sec. 4.1) holds for VGG-M without a temporal model; the [concurrent] 83.0% system starts with 64 3D kernels [[3]](#ref-3). Trained from scratch on OuluVS, the network underperforms (Sec. 4.4), placing the gain in the data. Verdict: standard.

### M12 Evaluation: the OuluVS comparison

**Usual approach:** Earlier OuluVS work states its split [[7]](#ref-7); the paper reserves "some of the subjects" unnamed (Sec. 4.4).

**State of the art:** On the paper's benchmark the released split is fixed; the best result (2024) averages three seeds [[4]](#ref-4) [later].

Table 4 sets 91.4% on OuluVS1 against the speaker-dependent 81.8% of [[7]](#ref-7); Table 1 labels as speaker-independent the speaker-dependent 79.6% on GRID of [[8]](#ref-8). The 73.5% OuluVS2 baseline is credited to a 2014 paper, a year before OuluVS2 appeared. What remains is 91.4% against 89.7% (Table 4), 1.7 points<!--calc--> under an unstated split, so the claimed new best on OuluVS is not shown. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Ordinary voiced speech; BBC broadcast video | Voiced speech recorded in a laboratory | – | standard |
| M02 Training-only supervision | Subtitles OCR-read and force-aligned to audio; Checked by a speech recognizer | Corpus prompts or manual transcripts (120) | – | ahead |
| M03 Training and adaptation | Trained from scratch on BBC; BBC pre-training, fully connected fine-tuning on OuluVS | Training on the target corpus | – | standard |
| M04 Use-time action | One-second clips centred on the word | Pre-segmented utterances | – | standard |
| M05 Sensors | Face crop, mouth centred, 112x112 grey | Mouth region from a camera | – | standard |
| M06 Processing and decoding | VGG-M towers per frame, fused after conv1; 2D beats 3D variants | Hand-crafted features with HMM or SVM (101) | 93.2% LRW top-1 without word boundaries, 95.0% with [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None | None for word classification | – | standard |
| M08 Output | One of 500 or 333 word classes | Word or phrase class | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | LRW: 500 words, 1,000+ speakers, BBC; Split by broadcast date; speaker overlap unstated | Laboratory corpora, dozens of speakers (120) | 93.2% LRW top-1 without word boundaries, 95.0% with [[4]](#ref-4) | ahead |
| M12 Evaluation | Top-1, top-10, edit distance; one run; OuluVS split unstated; mixed-protocol baselines | One value per system, protocol stated | – | not reported |
| M13 Device and cost | One Titan X GPU, MatConvNet | Compute rarely reported | – | standard |

## Where the claims outrun the evidence

- Speaker independence (Sec. 1): the split is by date with a one-week gap (Sec. 2, Stage 5) and presenters recur (Sec. 2, Stage 1), but no per-split speaker counts or overlap are given (Table 3).
- Lexicon "far beyond the current state of the art" (Sec. 1) ignores the 10,500-word IBM corpus [[6]](#ref-6).
- 65.4% on 333 classes "exceeds state-of-the-art" on AVICAR and AVLetters (Sec. 5), other corpora with other protocols; the set merges plurals and homophemes (Sec. 4.2).
- Test clips per class: at least 40 in the text (Sec. 2, Stage 5), 50 in Table 3.

## What the field needs next

- M11: a speaker-disjoint test split with per-split speaker counts.
- M02: the error rate of the subtitle-derived training labels on a hand-checked sample.
- M03: BBC-to-OuluVS transfer under the published OuluVS2 split.

## Questions for the authors

- How many test speakers also appear in training?
- Which OuluVS subjects were held out, and which paper reports 73.5% on OuluVS2?
- How were the 333-class test clips selected?

## Appendix: literature search

Population for all three topics: 371 candidate studies after merging versions by real title, each decided; 131 earlier (before May 2016) machine lip-reading recognizers included, 120 of them with source text; dates as in the audit cut-offs (first public November 2016). Papers read in full: [[6]](#ref-6), [[5]](#ref-5), [[7]](#ref-7), [[8]](#ref-8) (prior); [[3]](#ref-3), [[2]](#ref-2) ([concurrent]); [[4]](#ref-4), [[9]](#ref-9) ([later]).

- M11, lip-reading-corpus-source-and-scale. Inclusion rule: machine lip-reading recognizers (visual-only or audio-visual) with a recognition result, first public up to May 2017, plus every lip-reading corpus or decoder the target cites; perception, synthesis, enhancement, detection, tracking and survey papers excluded. Classified by the source and scale of the training and test video. Counts: 234 unique studies with this component recorded (slot-filled); 371 candidates (pattern match), 120 earlier with source text; usual design laboratory, studio or in-car recordings, 120 of 120 (pattern match); broadcast or web keyword matches 20, decoder data from broadcast or web video 0, broadcast set collected but unused 1. Known-item recall 1.0 (5 of 5 cited recognizers in the collection). Lineage: 155 studies name the benchmark.
- M02, subtitle-aligned-word-labels-for-lip-reading. Inclusion rule: same population, classified by the source of training labels (corpus prompts or transcripts versus subtitles aligned to audio). Counts: 31 unique studies with this component recorded (slot-filled); usual design corpus prompts or manual transcripts, 120 of 120 (pattern match); subtitle keyword matches 1, subtitle-derived labels 0.
- M06, word-lipreading-visual-front-end-pre-lrw. Inclusion rule: same population, classified by visual front end (hand-crafted features with HMM, SVM or template classifier versus deep networks on mouth pixels or features). Counts: 7,345 unique studies with this component recorded (slot-filled); usual design hand-crafted features, 101 of 120 (pattern match); deep-network keyword 19 of 120 (upper bound), including one CNN on mouth images.

## References

Numbered by first citation. BibTeX in the same order and keys: [lip-reading-in-the-wild.bib](lip-reading-in-the-wild.bib).

1. <a id="ref-1"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Computer Vision – ACCV 2016, Lecture Notes in Computer Science 10111*, 2016, 87-103. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). Target. [wiki: doi-10.1007-978-3-319-54184-6_6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-319-54184-6_6/article.md) [wiki: w2594690981-lrw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md)
2. <a id="ref-2"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444-3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Concurrent; LRW result of a sentence model fine-tuned on the 500 classes. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
3. <a id="ref-3"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017, 3652-3656. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Concurrent; 3D-convolution, ResNet and BLSTM on LRW. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: isca-stafylakis17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_lipread/article.md)
4. <a id="ref-4"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Later; best LRW result. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
5. <a id="ref-5"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Lipreading using Convolutional Neural Network.” *Proc. Interspeech 2014*, 2014, 1149-1153. doi:[10.21437/Interspeech.2014-293](https://doi.org/10.21437/Interspeech.2014-293). Prior; CNN on mouth images. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-convolutional-neural-network) [wiki: isca-noda14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14_interspeech/article.md) [wiki: isca-noda14-cnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14-cnnlip/article.md)
6. <a id="ref-6"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition (Workshop 2000 Final Report).” *IDIAP Research Report RR-00-35*, 2000. <https://publications.idiap.ch/attachments/reports/2000/rr00-35.pdf> Prior; largest earlier audio-visual corpus (IBM ViaVoice) and a broadcast-news set; not cited by the target. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
7. <a id="ref-7"></a>Petridis, S., Pantic, M. “Deep Complementary Bottleneck Features for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 2304-2308. doi:[10.1109/ICASSP.2016.7472088](https://doi.org/10.1109/ICASSP.2016.7472088). Prior; OuluVS1 number listed in the target Table 4. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-complementary-bottleneck-features-for-visual-speech-recognition) [wiki: doi-10.1109-icassp.2016.7472088](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472088/article.md)
8. <a id="ref-8"></a>Wand, M., Koutník, J., Schmidhuber, J. “Lipreading with Long Short-Term Memory.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 6115-6119. doi:[10.1109/ICASSP.2016.7472852](https://doi.org/10.1109/ICASSP.2016.7472852). arXiv:[1601.08188](https://arxiv.org/abs/1601.08188). Prior; GRID number listed in the target Table 1. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-with-long-short-term-memory) [wiki: arxiv-1601.08188](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.08188/article.md) [wiki: doi-10.1109-icassp.2016.7472852](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472852/article.md)
9. <a id="ref-9"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Later; LRW single model trained from scratch. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
10. <a id="ref-10"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *Neurocomputing*, 2025, 639, 130289. doi:[10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289). arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). Later; LRW without word boundaries. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer) [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)

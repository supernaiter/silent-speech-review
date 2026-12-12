# Lip Reading in the Wild

Joon Son Chung, Andrew Zisserman. Asian Conference on Computer Vision (ACCV), 2016; Lecture Notes in Computer Science 10111, 2017. [doi:10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Ordinary voiced speech BBC broadcast video | Voiced speech recorded in a laboratory |  | ● Standard (Voiced speech, as in the field; the broadcast source is credited under M11.) |
| M02 Teacher signal | Subtitles OCR-read and force-aligned to audio Checked by a speech recognizer | Corpus prompts or supplied transcripts | 131 of 131 | ▲ Ahead (All 131 earlier recognizers use corpus-supplied labels; subtitle supervision came from the same group's sign-language work (Appendix).) |
| M03 Train / calibrate | Trained from scratch on BBC BBC pre-training, fully connected fine-tuning on OuluVS | Training on the target corpus |  | ● Standard (Transfer by pre-training; credited here only as the source of the OuluVS gain.) |
| M04 Use-time act | One-second clips centred on the word | Pre-segmented utterances |  | ● Standard (Word position known from the alignment at test time.) |
| M05 Sensing | Face crop, mouth centred, 112x112 grey | Mouth region from a camera |  | ● Standard (Camera mouth region; no tight registration.) |
| M06 Decoding | VGG-M towers per frame, fused after conv1 2D beats 3D variants | Hand-crafted features with HMM or SVM | 101 of 120 | ● Standard (CNNs on mouth images existed; later work moved to 3D stems with ResNet and temporal models.) |
| M07 Runtime aids | None | None for word classification |  | ● Standard (Closed 500-word set, no language model.) |
| M08 Output | One of 500 or 333 word classes | Word or phrase class |  | ● Standard (Closed-set word class.) |
| M09 Confirmation | None | None in offline studies |  | – Not applicable (Offline benchmark study.) |
| M10 Correction | None | None in offline studies |  | – Not applicable (Offline benchmark study.) |
| M11 Eval reference | LRW: 500 words, 1,000+ speakers, BBC Split by broadcast date; speaker overlap unstated | Laboratory corpora, dozens of speakers | 130 of 131 | ▲ Ahead (Only earlier broadcast-video recognizer: 12 mouth shapes of 7 sign-language interpreters (Appendix).) |
| M12 Evaluation | Top-1, top-10, edit distance; one run OuluVS split unstated; mixed-protocol baselines | One value per system, protocol stated |  | ✕ Not reported (The OuluVS state-of-the-art claim compares against speaker-dependent and misattributed numbers.) |
| M13 Hardware & limits | One Titan X GPU, MatConvNet | Compute rarely reported |  | ● Standard (Hardware named; no timing.) |

</details>

## Verdict

On the 500-word broadcast test set it created, the multiple-tower network reached 61.1% top-1 [[1]](#ref-1), with no earlier system on the same task; within four months [concurrent] work reached 83.0% on the same training data [[2]](#ref-2) (76.2% after pre-training on a larger BBC corpus [[3]](#ref-3)), and the best today is 93.2% without word boundaries and 95.0% with them, using audio-token targets in training [[4]](#ref-4). The advance is the data, not the network: the benchmark (M11) and its subtitle-aligned word labels (M02) are ahead; the only earlier recognizer on broadcast video classified 12 mouth shapes of 7 sign-language interpreters [[5]](#ref-5) (Appendix). The classifier (M06) is standard: CNNs on mouth images existed [[6]](#ref-6). Speaker independence rests on a date split (Table 3), and the OuluVS "new state-of-the-art" (Sec. 4.4) uses speaker-dependent and misattributed baselines.

## Against the field, component by component

### M11 Reference: a broadcast word benchmark

**Usual approach:** Laboratory, studio or in-car recordings, in 130 of 131 earlier recognizers (Appendix); the corpora the paper lists reach at most 100 subjects and 26 isolated classes (Table 1). The exception used German TV weather broadcasts [[5]](#ref-5). The paper uses 500 words from over 1,000 BBC speakers.

**State of the art:** The benchmark is still the English word-level reference, named by 155 studies (Appendix); SyncVSR [[4]](#ref-4) [later] (2024) reaches 93.2% without word boundaries, with audio-token targets in training, 32.1 points above the paper<!--calc-->.

The closest earlier corpus, IBM ViaVoice [[7]](#ref-7), had 290 studio subjects and about 10,500 words (Sec. 2.1; Table 2.1): more vocabulary, fewer speakers. Uncited, it limits "word classification with large lexicons has not been attempted" (Sec. 1.1) to closed-set classification. Verdict: ahead by design, on speaker count, vocabulary and voiced speech (Appendix).

### M02 Supervision: labels from broadcast subtitles

**Usual approach:** Prompts or transcripts supplied with the corpus, in all 131 earlier recognizers (Appendix), including the weak transcript labels of [[5]](#ref-5). Here OCR-read subtitles are force-aligned to the audio (Sec. 2, Stage 2); only the test set is checked manually (Sec. 2, Stage 5).

**State of the art:** Every later result on the benchmark (best 93.2%, 2024 [[4]](#ref-4) [later]) trains on these labels.

Subtitles as weak supervision come from the same group's sign-language work on BBC TV [[8]](#ref-8); the new step is word labels force-aligned to the audio for a lip reader. Live subtitles are neither verbatim nor time-aligned (Sec. 2, Stage 2), and no label error rate is given. Verdict: ahead, as a first demonstration for lip reading (Appendix).

### M06 Processing: multiple-tower 2D CNN

**Usual approach:** Hand-crafted features with an HMM, SVM or template classifier, in 101 of 120 earlier recognizers (Appendix). Deep networks existed: CNNs on mouth images, per speaker [[6]](#ref-6) and across signers [[5]](#ref-5), bottleneck features [[9]](#ref-9), an LSTM [[10]](#ref-10).

**State of the art:** 3D-convolution stems with residual or Swin-transformer trunks and temporal back ends, without word boundaries: 90.67% (2025) [[11]](#ref-11) [later], 93.2% (2024) with audio-token targets [[4]](#ref-4) [later].

Multiple towers beat early fusion by 61.1% to 57.0% (Table 4), 4.1 points<!--calc--> from one run each. The 14% deficit of 3D variants (Sec. 4.1) holds for VGG-M without a temporal model; the [concurrent] 83.0% system starts with 64 3D kernels [[2]](#ref-2). Verdict: standard.

### M12 Evaluation: the OuluVS comparison

**Usual approach:** Earlier OuluVS work states its split [[9]](#ref-9); the paper reserves "some of the subjects" unnamed (Sec. 4.4).

**State of the art:** On the paper's benchmark the released split is fixed; the best result (2024) averages three seeds [[4]](#ref-4) [later].

Table 4 sets 91.4% on OuluVS1 against the speaker-dependent 81.8% of [[9]](#ref-9); Table 1 calls the speaker-dependent 79.6% of [[10]](#ref-10) speaker-independent. The 73.5% OuluVS2 baseline is credited to a 2014 paper, a year before OuluVS2 appeared. What remains is 91.4% against 89.7% (Table 4), 1.7 points<!--calc--> under an unstated split, so the claimed new best on OuluVS is not shown. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Ordinary voiced speech; BBC broadcast video | Voiced speech recorded in a laboratory | – | standard |
| M02 Training-only supervision | Subtitles OCR-read and force-aligned to audio; Checked by a speech recognizer | Corpus prompts or supplied transcripts (131) | – | ahead |
| M03 Training and adaptation | Trained from scratch on BBC; BBC pre-training, fully connected fine-tuning on OuluVS | Training on the target corpus | – | standard |
| M04 Use-time action | One-second clips centred on the word | Pre-segmented utterances | – | standard |
| M05 Sensors | Face crop, mouth centred, 112x112 grey | Mouth region from a camera | – | standard |
| M06 Processing and decoding | VGG-M towers per frame, fused after conv1; 2D beats 3D variants | Hand-crafted features with HMM or SVM (101) | 93.2% LRW top-1 without word boundaries, 95.0% with [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None | None for word classification | – | standard |
| M08 Output | One of 500 or 333 word classes | Word or phrase class | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | LRW: 500 words, 1,000+ speakers, BBC; Split by broadcast date; speaker overlap unstated | Laboratory corpora, dozens of speakers (130) | 93.2% LRW top-1 without word boundaries, 95.0% with [[4]](#ref-4) | ahead |
| M12 Evaluation | Top-1, top-10, edit distance; one run; OuluVS split unstated; mixed-protocol baselines | One value per system, protocol stated | – | not reported |
| M13 Device and cost | One Titan X GPU, MatConvNet | Compute rarely reported | – | standard |

## Where the claims outrun the evidence

- Speaker independence (Sec. 1): the split is by date with a one-week gap (Sec. 2, Stage 5) and presenters recur (Sec. 2, Stage 1), but no per-split speaker counts or overlap are given (Table 3).
- Lexicon "far beyond the current state of the art" (Sec. 1) ignores the 10,500-word IBM corpus [[7]](#ref-7).
- 65.4% on 333 classes "exceeds state-of-the-art" on AVICAR and AVLetters (Sec. 5), other corpora and protocols.

## What the field needs next

- M11: a speaker-disjoint test split with per-split speaker counts.
- M02: the error rate of the subtitle-derived labels on a checked sample.
- M03: BBC-to-OuluVS transfer under the published OuluVS2 split.

## Questions for the authors

- How many test speakers also appear in training?
- Which OuluVS subjects were held out, and which paper reports 73.5% on OuluVS2?
- How were the 333-class test clips selected, and do all 500 words have 50 test clips, given the stated minimum of 40 (Sec. 2, Stage 5)?

## Appendix: literature search

Population for all three topics: 371 candidate studies after merging versions by real title, each decided; 131 earlier (before May 2016) machine lip-reading recognizers included, 120 of them with source text and one more read from the author PDF [[5]](#ref-5); dates as in the audit cut-offs (first public November 2016). Papers read in full: [[7]](#ref-7), [[6]](#ref-6), [[9]](#ref-9), [[10]](#ref-10), [[5]](#ref-5), [[8]](#ref-8) (prior); [[2]](#ref-2), [[3]](#ref-3) ([concurrent]); [[4]](#ref-4), [[12]](#ref-12) ([later]).

- M11, lip-reading-corpus-source-and-scale. Inclusion rule: machine lip-reading recognizers (visual-only or audio-visual) with a recognition result, first public up to May 2017, plus every lip-reading corpus or decoder the target cites; perception, synthesis, enhancement, detection, tracking and survey papers excluded. Classified by the source and scale of the training and test video. Counts: 234 unique studies with this component recorded (slot-filled); 371 candidates (pattern match), 120 earlier with source text; usual design laboratory, studio or in-car recordings, 130 of 131 (pattern match); broadcast or web keyword matches 20 among the 120 with source text, none on broadcast video; broadcast decoder data 1 of 131 (sign-language mouth shapes); broadcast set collected but unused 1. Known-item recall 1.0 (5 of 5 cited recognizers in the collection). Lineage: 155 studies name the benchmark.
- M02, subtitle-aligned-word-labels-for-lip-reading. Inclusion rule: same population, classified by the source of training labels (corpus prompts or transcripts versus subtitles aligned to audio). Counts: 31 unique studies with this component recorded (slot-filled); usual design corpus prompts or supplied transcripts, 131 of 131 (pattern match); subtitle keyword matches 1, subtitle-derived labels 0; same-group subtitle supervision for sign language outside the population 2 (Pfister et al. 2013 and Buehler et al. 2009).
- M06, word-lipreading-visual-front-end-pre-lrw. Inclusion rule: same population, classified by visual front end (hand-crafted features with HMM, SVM or template classifier versus deep networks on mouth pixels or features). Counts: 7,345 unique studies with this component recorded (slot-filled); usual design hand-crafted features, 101 of 120 (pattern match; 120 minus 19 deep-network keyword matches, an upper bound that includes one CNN on mouth images).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Chung, J. S., Zisserman, A. “Lip Reading in the Wild.” *Computer Vision – ACCV 2016, Lecture Notes in Computer Science 10111*, 2016, 87-103. doi:[10.1007/978-3-319-54184-6_6](https://doi.org/10.1007/978-3-319-54184-6_6). Target. [wiki: doi-10.1007-978-3-319-54184-6_6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-978-3-319-54184-6_6/article.md) [wiki: w2594690981-lrw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2594690981-lrw/article.md)
2. <a id="ref-2"></a>Stafylakis, T., Tzimiropoulos, G. “Combining Residual Networks with LSTMs for Lipreading.” *Proc. Interspeech 2017*, 2017, 3652-3656. doi:[10.21437/Interspeech.2017-85](https://doi.org/10.21437/Interspeech.2017-85). arXiv:[1703.04105](https://arxiv.org/abs/1703.04105). Concurrent; 3D-convolution, ResNet and BLSTM on LRW. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/combining-residual-networks-with-lstms-for-lipreading) [wiki: arxiv-1703.04105](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1703.04105/article.md) [wiki: isca-stafylakis17-resnetlstm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17-resnetlstm/article.md) [wiki: isca-stafylakis17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-stafylakis17_lipread/article.md)
3. <a id="ref-3"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 3444-3453. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Concurrent; LRW result of a sentence model fine-tuned on the 500 classes. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md) [wiki: cvf-chung17-lipreadwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-chung17-lipreadwild/article.md)
4. <a id="ref-4"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Later; best LRW result. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md)
5. <a id="ref-5"></a>Koller, O., Ney, H., Bowden, R. “Deep Learning of Mouth Shapes for Sign Language.” *IEEE International Conference on Computer Vision Workshops (ICCVW)*, 2015, 477-483. doi:[10.1109/ICCVW.2015.69](https://doi.org/10.1109/ICCVW.2015.69). Prior; CNN mouth-shape classifier on broadcast video of sign-language interpreters, cited by the target.
6. <a id="ref-6"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Lipreading using Convolutional Neural Network.” *Proc. Interspeech 2014*, 2014, 1149-1153. doi:[10.21437/Interspeech.2014-293](https://doi.org/10.21437/Interspeech.2014-293). Prior; CNN on mouth images. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-convolutional-neural-network) [wiki: isca-noda14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14_interspeech/article.md) [wiki: isca-noda14-cnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14-cnnlip/article.md)
7. <a id="ref-7"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition (Workshop 2000 Final Report).” *IDIAP Research Report RR-00-35*, 2000. <https://publications.idiap.ch/attachments/reports/2000/rr00-35.pdf> Prior; largest earlier audio-visual corpus (IBM ViaVoice) and a broadcast-news set; not cited by the target. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
8. <a id="ref-8"></a>Pfister, T., Charles, J., Zisserman, A. “Large-scale Learning of Sign Language by Watching TV (Using Co-occurrences).” *British Machine Vision Conference (BMVC)*, 2013. doi:[10.5244/C.27.20](https://doi.org/10.5244/C.27.20). Prior, same group; BBC subtitles as weak supervision for sign language.
9. <a id="ref-9"></a>Petridis, S., Pantic, M. “Deep Complementary Bottleneck Features for Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 2304-2308. doi:[10.1109/ICASSP.2016.7472088](https://doi.org/10.1109/ICASSP.2016.7472088). Prior; OuluVS1 number listed in the target Table 4. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-complementary-bottleneck-features-for-visual-speech-recognition) [wiki: doi-10.1109-icassp.2016.7472088](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472088/article.md)
10. <a id="ref-10"></a>Wand, M., Koutník, J., Schmidhuber, J. “Lipreading with Long Short-Term Memory.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 6115-6119. doi:[10.1109/ICASSP.2016.7472852](https://doi.org/10.1109/ICASSP.2016.7472852). arXiv:[1601.08188](https://arxiv.org/abs/1601.08188). Prior; GRID number listed in the target Table 1. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-with-long-short-term-memory) [wiki: arxiv-1601.08188](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.08188/article.md) [wiki: doi-10.1109-icassp.2016.7472852](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472852/article.md)
11. <a id="ref-11"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *Neurocomputing*, 2025, 639, 130289. doi:[10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289). arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). Later; LRW without word boundaries. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer) [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)
12. <a id="ref-12"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Later; LRW single model trained from scratch. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)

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
- [`components/M02/subtitle-aligned-word-labels-for-lip-reading.csv`](../../components/M02/subtitle-aligned-word-labels-for-lip-reading.csv): M02 topic "subtitle-aligned-word-labels-for-lip-reading", every candidate paper with its decision (31 slot-filled, 371 pattern match, usual design in 131, 3 read in full)
- [`components/M06/word-lipreading-visual-front-end-pre-lrw.csv`](../../components/M06/word-lipreading-visual-front-end-pre-lrw.csv): M06 topic "word-lipreading-visual-front-end-pre-lrw", every candidate paper with its decision (7345 slot-filled, 371 pattern match, usual design in 101, 6 read in full)
- [`components/M11/lip-reading-corpus-source-and-scale.csv`](../../components/M11/lip-reading-corpus-source-and-scale.csv): M11 topic "lip-reading-corpus-source-and-scale", every candidate paper with its decision (234 slot-filled, 371 pattern match, usual design in 130, 3 read in full)


## More reviews in Lip & face video

- [A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis](../a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis/) (2016). MFA mapping and whispered direct-synthesis output are standard; tested only on overt speech of non-impaired speakers, one speaker for intelligibility.
- [A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms](../a-three-dimensional-approach-to-visual-speech-recognition-using-discrete-cosine-transforms/) (2016). Level with the best earlier VidTimit viseme result (39.4% vs about 37-38%); its claim that 3D features beat 2D rests on other papers' numbers from different test speakers.
- [An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging](../an-articulatory-based-singing-voice-synthesis-using-tongue-and-lips-imaging/) (2016). First singing synthesis driven by tongue and lip images (4.3 dB spectral distortion vs 5.2 dB for its PCA arm), but pitch comes from a throat sensor and the listening test reports no scores.
- [An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification](../an-optimal-set-of-flesh-points-on-tongue-and-lips-for-speech-movement-classification/) (2016). Best 25-word EMA classification of its time (96.88% vs 93.71% earlier) with four tongue and lip sensors, but subset tests existed since 2010 and its table does not show the set is minimal.
- [Deep Complementary Bottleneck Features for Visual Speech Recognition](../deep-complementary-bottleneck-features-for-visual-speech-recognition/) (2016). Pixel bottleneck features predate it (Takashima 2015); DCT injection is new, but its 2-3 point gain has no spread reported and a size tuned on test; 58.1% matches 2009 AVLetters work.
- [Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography](../direct-speech-generation-for-a-silent-speech-interface-based-on-permanent-magnet-articulography/) (2016). Magnet-sensor speech synthesis with no matched earlier score; the group's 2017 follow-up reached 92% intelligibility for one speaker. Its session-shift compensation is new but shown once.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

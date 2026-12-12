# Lipreading with Long Short-Term Memory

Wand, M., Koutník, J., Schmidhuber, J. · ICASSP 2016 · 2016 · [DOI:10.1109/ICASSP.2016.7472852](https://doi.org/10.1109/ICASSP.2016.7472852) · [arXiv:1601.08188](https://arxiv.org/abs/1601.08188)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | GRID read sentences | Corpus read speech |  | ● Standard (Six-slot GRID grammar.) |
| M02 Teacher signal | GRID word labels and alignments | Corpus labels |  | ● Standard (No extra training target.) |
| M03 Train / calibrate | Per-speaker training, speakers 1-9 for tuning | Per-speaker training |  | ● Standard (No seeds or repeats stated.) |
| M04 Use-time act | Word clips cut from corpus alignments | Pre-cut word clips |  | ● Standard (Boundaries given, not found.) |
| M05 Sensing | 40 x 40 gray mouth crop | Camera mouth region |  | ● Standard (Audio unused.) |
| M06 Decoding | Feed-forward + 2 LSTM layers, trained jointly on pixels | HMM-family decoder, mostly on hand-crafted features | 84 of 120 | ▲ Ahead (No earlier recurrent decoder on pixels.) |
| M07 Runtime aids | None; 51-way softmax per clip | No language model |  | ● Standard (Grammar use at test not stated.) |
| M08 Output | 51 word classes | Word classes |  | ● Standard (Word accuracy only.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | GRID labels | Corpus references |  | ● Standard (No sentence scoring.) |
| M12 Evaluation | Per-speaker split, 5 test clips per word, 10 evaluation speakers, SDs, t-test | Per-speaker splits |  | ● Standard (Held out from tuning only; no seeds.) |
| M13 Hardware & limits | Offline lab study | Offline |  | – Not applicable (No latency reported.) |

</details>

## Verdict

At publication the headline 79.6% word accuracy on pre-cut GRID word clips [[1]](#ref-1) (evaluation speakers 10–19, speaker-dependent) had no earlier result on the same task and split; the nearest earlier GRID video-only figure, 84.76% word accuracy from HMM sentence decoding on a 90/5/5 split [[2]](#ref-2), is not comparable, and today the same word protocol reaches 84.7% on development speakers 1–20 and 83.0% on evaluation speakers 22–34 [[3]](#ref-3), while sentence decoding under what Chung et al. call the standard protocol reaches 3.0% WER after pre-training on another corpus [[4]](#ref-4). The one changed component, a feed-forward layer and two LSTM layers trained jointly on mouth pixels, is ahead of its field even though pixel-input time-delay networks date from 1994 [[5]](#ref-5): none of the 120 earlier lip-reading decoders uses a gated recurrent network, none of the 119 with a stated front end trains a recurrent decoder jointly with pixels, and 84 are HMMs (Appendix). The gain, 79.6% against 71.3%, is over linear SVMs only, so it shows a working design, not a better decoder than the HMMs of its time. The abstract's "held-out evaluation speakers" overstates a speaker-dependent test that Sec. 3 describes correctly.

## Against the field, component by component

### M06 Decoding: recurrent network trained jointly on mouth pixels

**Usual approach:** Of 120 lip-reading decoders first public before 2015-07 (Appendix), 84 decode with HMM-family models, 82 of them over hand-crafted or shape features, as in the GRID system of [[2]](#ref-2) (DCT features, speaker-dependent word HMMs). A network learns from mouth pixels in only 5 of the 120, and only 2, both time-delay systems of one group, train it jointly with the recogniser.

**State of the art:** No [later] work reports the paper's evaluation speakers; the nearest are the same group's 2018 results on the same pre-cut words and per-speaker split, 84.7% on development speakers 1–20 and 83.0% on evaluation speakers 22–34 [[3]](#ref-3), and the 2016 figure of 3.0% sentence WER from a model pre-trained on LRS, with 255 test sentences per speaker under what Chung et al. call "the standard protocol" of this paper and LipNet, whose test sets hold 255 word clips per speaker (Sec. 3) [[4]](#ref-4).

The three earlier recurrent decoders model each word with a diffusion network over lip-contour PCA features [[6]](#ref-6), run a recurrent network over features extracted by image processing [[7]](#ref-7), or score 8 words from 5 persons with recurrent neural prediction models, front end not given in the abstract [[8]](#ref-8). Pixel-learned networks feed a separately trained classifier [[9]](#ref-9), [[10]](#ref-10) or are the MS-TDNN, trained by back-propagation on 384 gray-level pixel values per frame, with delays and DTW for time, on one speaker's spelled letters in an audio-visual system [[5]](#ref-5), which the paper does not cite, although "Manual feature extraction is no longer required" (Sec. 1) restates its capability. The [concurrent] LSTM of Petridis and Pantic is trained apart from its autoencoder [[11]](#ref-11). None of the 120 earlier decoders uses an LSTM or other gated recurrent network, and none of the 119 with a stated front end trains a recurrent decoder jointly with pixels (Appendix), and the result holds across 9 development and 10 evaluation speakers (Table 1). Verdict: ahead, by design.

The LSTM gains 8.3 points<!--calc--> over HOG + SVM; the reported 11.6% is relative (Sec. 5.2). Both baselines are linear SVMs on a six-frame vector (Sec. 5.1), not the HMM decoders that 84 of the 120 earlier systems use (Appendix); the authors' view that an HMM would not help is stated as a hypothesis (Sec. 5.1).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | GRID read sentences | Corpus read speech | – | standard |
| M02 Training-only supervision | GRID word labels and alignments | Corpus labels | – | standard |
| M03 Training and adaptation | Per-speaker training, speakers 1-9 for tuning | Per-speaker training | – | standard |
| M04 Use-time action | Word clips cut from corpus alignments | Pre-cut word clips | – | standard |
| M05 Sensors | 40 x 40 gray mouth crop | Camera mouth region | – | standard |
| M06 Processing and decoding | Feed-forward + 2 LSTM layers, trained jointly on pixels | HMM-family decoder, mostly on hand-crafted features (84) | – | ahead |
| M07 Lexicon and LM | None; 51-way softmax per clip | No language model | – | standard |
| M08 Output | 51 word classes | Word classes | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | GRID labels | Corpus references | – | standard |
| M12 Evaluation | Per-speaker split, 5 test clips per word, 10 evaluation speakers, SDs, t-test | Per-speaker splits | – | standard |
| M13 Device and cost | Offline lab study | Offline | – | not applicable |

## Where the claims outrun the evidence

- **Missing HMM baseline.** The nearest HMM figure on GRID video, 84.76% word accuracy [[2]](#ref-2), comes from speaker-dependent word HMMs decoding whole six-word sentences on a 90/5/5 split, a different task from pre-cut 51-way classification; neither number shows which decoder is better, and the paper runs no HMM on its own crops.
- **Speakers.** The abstract reports 79.6% "on held-out evaluation speakers", but Sec. 3 states that "All experiments are speaker-dependent": speakers 10–19 were held out from tuning only, test sets are five clips per word, no seeds are given, and speaker independence is left to future work (Sec. 3, Sec. 6).
- **Cross-task listing.** Chung et al. list the paper at 20.4% WER beside sentence-level WERs under "the standard protocol" [[4]](#ref-4); that figure is one minus word accuracy on pre-cut clips with given boundaries, so the listing mixes tasks<!--calc-->.
- **Significance.** The one-tailed t-test "with p = 0.05" (Sec. 5.2) names no sample unit, pairing or statistic.
- **Preprocessing.** Values "in the complete dataset were standardized" (Sec. 3), so pooled statistics reach the test clips, a small leak<!--calc-->.
- **CNN layers.** That convolutional layers did not help rests on experiments "not described in this paper" (Sec. 6).

## What the field needs next

- M06: an HMM and a time-delay network on the same crops, splits and speakers, to credit the gain to the recurrent decoder.
- M04: whole-sentence decoding on the same speakers without corpus alignments or external pre-training, comparable with HMM sentence results on GRID.

## Questions for the authors

- Did the LSTM and the two SVM systems use the same random splits, and how many training runs or seeds were averaged?
- Is the t-test computed over speakers or clips, is it paired, and is 0.05 the observed p-value or the threshold?
- At test time, is the prediction for a clip restricted to the word class of its sentence position?

## Appendix: literature search

**M06, lipreading-temporal-model-and-feature-learning.** Inclusion rule: automatic lip-reading, visual speech recognition or audio-visual speech recognition systems with camera input, first public before 2015-07 (six months before the target's arXiv v1, 2016-01). Candidates: every collection study whose record names camera input and lip reading or (audio-)visual speech recognition (975 unique studies; slot-filled M06: 7,345 unique studies), restricted to those dated up to 2015 or undated, 269 entries, merged by real title, plus every decoder the target cites. Each candidate has an include or exclude decision; 132 entries are excluded (human perception, behavioural and neuroimaging studies; synthesis and animation; corpus, tracking or software papers; speaker identification; enhancement without recognition; [concurrent] or [later] dates). Included: 120 prior studies (113 in the collection, one of them [[12]](#ref-12), held in the topic table outside the candidate filter; 5 cited by the target and absent from it, labelled from the target's own description where it gives one; 2 earlier recurrent lip readers absent from it, labelled from their abstracts [[7]](#ref-7), [[8]](#ref-8)). Design labels per study: HMM-family decoder 84, other classifier (SVM, template or DP matching, nearest neighbour, GMM, Bayes rule) 16, non-recurrent network 8, recurrent decoder 3 [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), decoder not stated 9. A network learns from mouth pixels in 5: jointly with the recogniser in 2 (MS-TDNN, [[5]](#ref-5) and the same group's 1997 system), separately in 3 [[9]](#ref-9), [[10]](#ref-10), [[12]](#ref-12). Recurrent decoder trained jointly with a pixel front end: 0 of 119 with a stated front end (front end of [[8]](#ref-8) not given in its abstract); gated recurrent decoder: 0 of 120. Usual design: HMM-family decoder, 84 of 120, 82 of them over hand-crafted or shape features (confirmed per study). Read in full or at the matching passage: [[5]](#ref-5), [[6]](#ref-6), [[13]](#ref-13), [[9]](#ref-9), [[10]](#ref-10), [[2]](#ref-2), [[11]](#ref-11); abstracts of [[7]](#ref-7), [[8]](#ref-8); later results [[3]](#ref-3), [[4]](#ref-4). Further reads held in the topic table: [[14]](#ref-14) (prior, hybrid ANN/HMM), [[15]](#ref-15) ([concurrent], DNN-HMM), [[16]](#ref-16) and [[17]](#ref-17) ([later], HMM and DNN-HMM). Known-item recall 1.0 (9 of 9: the decoders the target cites that the collection holds, and the deciding priors).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Wand, M., Koutník, J., Schmidhuber, J. “Lipreading with Long Short-Term Memory.” *2016 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 6115-6119. doi:[10.1109/ICASSP.2016.7472852](https://doi.org/10.1109/ICASSP.2016.7472852). arXiv:[1601.08188](https://arxiv.org/abs/1601.08188). Target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-with-long-short-term-memory) [wiki: doi-10.1109-icassp.2016.7472852](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472852/article.md) [wiki: arxiv-1601.08188](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1601.08188/article.md)
2. <a id="ref-2"></a>Abdelaziz, A. H., Kolossa, D. “Dynamic Stream Weight Estimation in Coupled-HMM-based Audio-visual Speech Recognition Using Multilayer Perceptrons.” *Interspeech 2014*, 2014, 1144-1148. doi:[10.21437/Interspeech.2014-292](https://doi.org/10.21437/Interspeech.2014-292). Prior; GRID video-only HMM result, sentence task. [wiki: isca-abdelaziz14-streamw](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz14-streamw/article.md) [wiki: isca-abdelaziz14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz14_interspeech/article.md)
3. <a id="ref-3"></a>Wand, M., Vu, N. T., Schmidhuber, J. “Investigations on End-to-End Audiovisual Fusion.” *2018 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018. doi:[10.1109/ICASSP.2018.8461900](https://doi.org/10.1109/ICASSP.2018.8461900). arXiv:[1804.11127](https://arxiv.org/abs/1804.11127). Later; same group, same per-speaker GRID word protocol. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/investigations-on-end-to-end-audiovisual-fusion) [wiki: arxiv-1804.11127](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1804.11127/article.md)
4. <a id="ref-4"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *2017 IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Later; GRID sentence WER under the protocol it attributes to the target and LipNet. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md)
5. <a id="ref-5"></a>Duchnowski, P., Meier, U., Waibel, A. “See Me, Hear Me: Integrating Automatic Speech Recognition and Lip-reading.” *Proc. 3rd International Conference on Spoken Language Processing (ICSLP 94)*, 1994. <https://www.isca-archive.org/icslp_1994/duchnowski94_icslp.html> Prior; MS-TDNN on gray-level lip pixels. [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
6. <a id="ref-6"></a>Movellan, J. R., Mineiro, P. “A Diffusion Network Approach to Visual Speech Recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 1999)*, 1999. <https://www.isca-archive.org/avsp_1999/movellan99_avsp.html> Prior; diffusion networks on lip-contour features. [wiki: isca-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-movellan99_avsp/article.md) [wiki: avsp99-movellan99_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp99-movellan99_avsp/article.md)
7. <a id="ref-7"></a>Rabi, G., Lu, S. W. “Visual speech recognition by recurrent neural networks.” *Journal of Electronic Imaging*, 1998, 7(1), 61-69. doi:[10.1117/1.482627](https://doi.org/10.1117/1.482627). Prior; recurrent network on extracted visual features.
8. <a id="ref-8"></a>Tsunekawa, T., Hotta, K., Takahashi, H. “Lipreading Using Recurrent Neural Prediction Model.” *Image Analysis and Recognition (ICIAR 2004), Lecture Notes in Computer Science*, 2004, 405-412. doi:[10.1007/978-3-540-30126-4_50](https://doi.org/10.1007/978-3-540-30126-4_50). Prior; recurrent neural prediction model per word.
9. <a id="ref-9"></a>Ngiam, J., Khosla, A., Kim, M., Nam, J., Lee, H., Ng, A. Y. “Multimodal Deep Learning.” *Proceedings of the 28th International Conference on Machine Learning (ICML 2011)*, 2011. <https://ai.stanford.edu/~ang/papers/icml11-MultimodalDeepLearning.pdf> Prior; autoencoder features with a linear SVM. [wiki: w2076462394-ngiamavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2076462394-ngiamavsr/article.md)
10. <a id="ref-10"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Lipreading using Convolutional Neural Network.” *Interspeech 2014*, 2014. doi:[10.21437/Interspeech.2014-293](https://doi.org/10.21437/Interspeech.2014-293). Prior; per-speaker CNN features with GMM-HMMs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-convolutional-neural-network) [wiki: isca-noda14-cnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14-cnnlip/article.md) [wiki: isca-noda14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14_interspeech/article.md)
11. <a id="ref-11"></a>Petridis, S., Pantic, M. “Deep Complementary Bottleneck Features for Visual Speech Recognition.” *2016 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2016, 2304-2308. doi:[10.1109/ICASSP.2016.7472088](https://doi.org/10.1109/ICASSP.2016.7472088). Concurrent; autoencoder bottleneck features with a separately trained LSTM. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-complementary-bottleneck-features-for-visual-speech-recognition) [wiki: doi-10.1109-icassp.2016.7472088](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2016.7472088/article.md)
12. <a id="ref-12"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Audio-visual speech recognition using deep learning.” *Applied Intelligence*, 2015, 42(4), 722-737. doi:[10.1007/s10489-014-0629-7](https://doi.org/10.1007/s10489-014-0629-7). Prior; CNN visual features with multi-stream HMMs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-using-deep-learning) [wiki: doi-10.1007-s10489-014-0629-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10489-014-0629-7/article.md)
13. <a id="ref-13"></a>Wojdeł, J. C. “Automatic Lipreading in the Dutch Language.” *PhD thesis, Technische Universiteit Delft*, 2003. <https://openalex.org/W1607796654> Prior; HMM word recognizer, Jordan and Elman networks for frame tasks. [wiki: oa-W1607796654](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W1607796654/article.md)
14. <a id="ref-14"></a>Heckmann, M., Berthommier, F., Kroschel, K. “A hybrid ANN/HMM audio-visual speech recognition system.” *Proc. Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/heckmann01_avsp.html> Prior; hybrid ANN/HMM on geometric lip features. [wiki: isca-heckmann01-annhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01-annhmm/article.md)
15. <a id="ref-15"></a>Thangthai, K., Harvey, R., Cox, S., Theobald, B. “Improving Lip-reading Performance for Robust Audiovisual Speech Recognition using DNNs.” *Proc. FAAVSP 2015*, 2015. <https://www.isca-archive.org/avsp_2015/thangthai15b_avsp.html> Concurrent; DNN-HMM lip reading. [concurrent] [wiki: isca-thangthai15b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai15b_avsp/article.md)
16. <a id="ref-16"></a>Abdelaziz, A. H. “NTCD-TIMIT: A New Database and Baseline for Noise-robust Audio-visual Speech Recognition.” *Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-860](https://doi.org/10.21437/Interspeech.2017-860). Later; HMM baseline on DCT and PCA features. [later] [wiki: isca-abdelaziz17b-ntcdtimit](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-abdelaziz17b-ntcdtimit/article.md)
17. <a id="ref-17"></a>Thangthai, K., Harvey, R. “Improving computer lipreading via DNN sequence discriminative training techniques.” *Interspeech 2017*, 2017. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Later; DNN-HMM with sequence discriminative training. [later] [wiki: isca-thangthai17-dnnsdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17-dnnsdt/article.md)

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
- [`components/M04/lipreading-word-segmentation-at-test.csv`](../../components/M04/lipreading-word-segmentation-at-test.csv): M04 topic "lipreading-word-segmentation-at-test", every candidate paper with its decision (5595 slot-filled, 975 pattern match, usual design in 65, 2 read in full)
- [`components/M06/lipreading-temporal-model-and-feature-learning.csv`](../../components/M06/lipreading-temporal-model-and-feature-learning.csv): M06 topic "lipreading-temporal-model-and-feature-learning", every candidate paper with its decision (7345 slot-filled, 975 pattern match, usual design in 113, 6 read in full)
- [`components/M12/lipreading-speaker-dependence-protocol.csv`](../../components/M12/lipreading-speaker-dependence-protocol.csv): M12 topic "lipreading-speaker-dependence-protocol", every candidate paper with its decision (6960 slot-filled, 975 pattern match, usual design in 52, 1 read in full)


## More reviews in Lip & face video

- [A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis](../a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis/) (2016). MFA mapping and whispered direct-synthesis output are standard; tested only on overt speech of non-impaired speakers, one speaker for intelligibility.
- [A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms](../a-three-dimensional-approach-to-visual-speech-recognition-using-discrete-cosine-transforms/) (2016). Level with the best earlier VidTimit viseme result (39.4% vs about 37-38%); its claim that 3D features beat 2D rests on other papers' numbers from different test speakers.
- [An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging](../an-articulatory-based-singing-voice-synthesis-using-tongue-and-lips-imaging/) (2016). First singing synthesis driven by tongue and lip images (4.3 dB spectral distortion vs 5.2 dB for its PCA arm), but pitch comes from a throat sensor and the listening test reports no scores.
- [An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification](../an-optimal-set-of-flesh-points-on-tongue-and-lips-for-speech-movement-classification/) (2016). Best 25-word EMA classification of its time (96.88% vs 93.71% earlier) with four tongue and lip sensors, but subset tests existed since 2010 and its table does not show the set is minimal.
- [Deep Complementary Bottleneck Features for Visual Speech Recognition](../deep-complementary-bottleneck-features-for-visual-speech-recognition/) (2016). Pixel bottleneck features predate it (Takashima 2015); DCT injection is new, but its 2-3 point gain has no spread reported and a size tuned on test; 58.1% matches 2009 AVLetters work.
- [Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography](../direct-speech-generation-for-a-silent-speech-interface-based-on-permanent-magnet-articulography/) (2016). Magnet-sensor speech synthesis with no matched earlier score; the group's 2017 follow-up reached 92% intelligibility for one speaker. Its session-shift compensation is new but shown once.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

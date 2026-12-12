# Voicing classification of visual speech using convolutional neural networks

Thomas Le Cornu, Ben Milner. FAAVSP 2015 (1st Joint Conference on Facial Analysis, Animation and Auditory-Visual Speech Processing), Vienna, 2015, pp. 103-108. [ISCA Archive](https://www.isca-archive.org/avsp_2015/cornu15_avsp.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced GRID sentences, read aloud | Voiced audio-visual recordings |  | ● Standard (–) |
| M02 Teacher signal | Frame labels from audio: word alignments and a pitch tracker thresholded at 0.5 | Labels derived from paired audio |  | ● Standard (–) |
| M03 Train / calibrate | Trained per speaker, or on 8 speakers for a held-out one | Trained per corpus |  | ● Standard (No adaptation to the held-out speaker.) |
| M04 Use-time act | Normal voiced speech, frontal camera | Voiced read speech |  | ● Standard (–) |
| M05 Sensing | GRID frontal video up-sampled to 100 Hz, 64x64 greyscale mouth crop | Frontal camera on the mouth region |  | ● Standard (–) |
| M06 Decoding | CNN on raw mouth pixels, one or three stacked frames | Of 31 prior: engineered visual features with a statistical, threshold, kernel or ensemble classifier | 28 of 31 | ● Standard (First convolutional detector for this task (Appendix); 1.2-point gain on one speaker, reversed on held-out speakers.) |
| M07 Runtime aids | None | None for frame classification |  | – Not applicable (Frame classification.) |
| M08 Output | Per-frame non-speech, unvoiced or voiced; speech/non-speech by merging | Frame speech/non-speech decisions |  | ● Standard (First three-class visual voicing output; shown on one speaker, not used downstream.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Voicing reference from an audio pitch tracker, median filtered; no manual check | Alignment-derived reference labels |  | ● Standard (Unvoiced includes speech frames with voicing probability below 0.5.) |
| M12 Evaluation | Frame accuracy; speaker 6 with an 80/20 split; 9 speakers held out one at a time | Frame accuracy against reference labels |  | ● Standard (No repeated runs or validation split; weak GMM baseline.) |
| M13 Hardware & limits | Offline; about 5 h GPU training per model | Mostly offline |  | ● Standard (–) |

</details>

## Verdict

On the one matched condition, speech/non-speech frame accuracy from lip video on GRID speaker 6 with an 80/20 split, the best system (a CNN over three stacked frames, 97.66%) [[1]](#ref-1) is level with the 96.7% Almajai and Milner had reported with 2-D DCT features and GMMs on the same speaker [[2]](#ref-2), and its three-class voicing accuracy (87.55% on that speaker, 63.13% on held-out speakers) has no earlier counterpart; no later study reports a matched value, and the best later GRID figure, 92.2% on two held-out speakers from a CNN with an LSTM, uses another split and more training speakers [[3]](#ref-3). The changed component, a convolutional front end on mouth pixels (M06), is standard: it is the first such detector for speech activity or voicing (Appendix), but convolutional lip features already existed for lipreading [[4]](#ref-4), and its gain is shown once. Its lead over a one-hidden-layer network on 2-D DCT features is 1.2 points of voicing accuracy on one speaker with no repeated runs, and on held-out speakers that network beats the CNN by 4.1 points in voicing and 4.0 in speech activity<!--calc-->. The GMM baseline is weak: 94.34% speech activity accuracy on speaker 6 against the 96.7% its source reported there, so the CNN's margin over that approach is 0.96 points, not 3.3<!--calc-->. On unseen speakers visual voicing is unreliable: for held-out speaker one, 43.98% of voiced frames are called unvoiced (Table 4), and the same group's later visual-to-speech system works without a visual voicing decision [[5]](#ref-5).

## Against the field, component by component

### M06 Processing: convolutional front end for visual speech activity and voicing

**Usual approach:** Of 31 earlier detectors of speech activity or voicing that use lip or face video (Appendix), 28 classify engineered features: 2-D DCT or PCA of the mouth region with GMMs [[2]](#ref-2), [[6]](#ref-6), lip shape, intensity or motion with thresholds or HMMs [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), or Gabor energies with an SVM [[11]](#ref-11); the one neural classifier is a small network on PCA codes of ultrasound and lip images [[12]](#ref-12). The paper learns features with two convolution and pooling stages on a 64x64 mouth crop (Secs. 3.1, 5.2), as Noda et al. had done for phoneme recognition [[4]](#ref-4), and adds an unvoiced class; 2 of the 31 make a voiced/unvoiced decision, both with a second stream [[12]](#ref-12), [[13]](#ref-13), and none outputs three classes (Appendix).

**State of the art:** No later study uses the paper's GRID protocol. The nearest later result, a CNN with a unidirectional LSTM (2019), reaches 96.5% on seen speakers and 92.2% on two held-out speakers with 27 training speakers and silence-filtered utterances [[3]](#ref-3) [later]; the paper's 78.69% comes from 8 training speakers with 100 utterances each, so the 13.5-point gap mixes architecture with training data<!--calc-->, and on seen speakers the later system does not exceed 97.66%. No later study in the topic population reports a voicing output from video (Appendix).

At the same conference Marcheret et al. trained deep networks for visual-only speech activity on DCT or scattering features [[14]](#ref-14) [concurrent]: depth on engineered input rather than convolution on pixels. Evidence that convolution helps is thin: a single-frame CNN (86.05%) ties the DCT network with deltas (86.35%) in voicing (Table 1), stacking frames adds 1.5 points<!--calc-->, which the authors call "not ideal" for temporal information (Sec. 6.1), and on held-out speakers both CNNs score 59.02% (Table 3), as the authors concede (Sec. 6.2). Standard: a new combination whose gain, shown on one speaker, reverses on held-out speakers.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced GRID sentences, read aloud | Voiced audio-visual recordings | – | standard |
| M02 Training-only supervision | Frame labels from audio: word alignments and a pitch tracker thresholded at 0.5 | Labels derived from paired audio | – | standard |
| M03 Training and adaptation | Trained per speaker, or on 8 speakers for a held-out one | Trained per corpus | – | standard |
| M04 Use-time action | Normal voiced speech, frontal camera | Voiced read speech | – | standard |
| M05 Sensors | GRID frontal video up-sampled to 100 Hz, 64x64 greyscale mouth crop | Frontal camera on the mouth region | – | standard |
| M06 Processing and decoding | CNN on raw mouth pixels, one or three stacked frames | Of 31 prior: engineered visual features with a statistical, threshold, kernel or ensemble classifier (28) | – | standard |
| M07 Lexicon and LM | None | None for frame classification | – | not applicable |
| M08 Output | Per-frame non-speech, unvoiced or voiced; speech/non-speech by merging | Frame speech/non-speech decisions | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Voicing reference from an audio pitch tracker, median filtered; no manual check | Alignment-derived reference labels | – | standard |
| M12 Evaluation | Frame accuracy; speaker 6 with an 80/20 split; 9 speakers held out one at a time | Frame accuracy against reference labels | – | standard |
| M13 Device and cost | Offline; about 5 h GPU training per model | Mostly offline | – | standard |

## Where the claims outrun the evidence

- "outperforms the baseline GMM and neural network systems for both voicing" (Sec. 7) rests on speaker 6; the GMM (94.34% speech activity, Table 1) is 2.4 points below the 96.7% Almajai and Milner reported for that speaker with 800 training and 200 test sentences (95.2% against 92.61% for static features) [[2]](#ref-2), and the lead over the DCT network is 0.86 points in speech activity<!--calc-->.
- Training stops "once validation scores converge" (Secs. 2.3, 3.1), but the 80/20 split names no validation partition (Sec. 5.1).
- Voicing references come from an audio pitch tracker thresholded at 0.5 (Sec. 5.3), so part of the 27.25% of unvoiced frames called voiced (Table 2) is likely label noise<!--calc-->; the authors blame voiced and unvoiced phonemes that look alike (Sec. 6.1).
- Sharma et al. swap the two earlier rows: their "CNN2015" figures (96.7%, 72%) are Almajai and Milner's and their "DCT2008" figures (97.66%, 74.68%) are this paper's, so their 20-point gain [[3]](#ref-3) is over the 2008 system and on another split.

## What the field needs next

- M06: compare convolutional and DCT front ends with the same temporal model and training speakers, over several runs.
- M12: report per-speaker held-out results with spread on a fixed public split [[3]](#ref-3).
- M11: check visual voicing against hand-checked or laryngograph labels before it drives excitation.

## Questions for the authors

- Which data served for early stopping and for choosing 16 GMM clusters (Sec. 4)?
- Why is the GMM baseline below the 2008 result for the same speaker?

## Appendix: literature search

Window: prior before 2015-03; [concurrent] 2015-03 to 2016-03; [later] after 2016-03 (first public 2015-09, FAAVSP 2015).

**M06 non-acoustic-speech-activity-detection.** Inclusion rule: systems that classify video frames as speech versus non-speech, or as non-speech, unvoiced or voiced, from lip or face video alone or with a second stream, where the visual branch takes part in the decision; boundary cases included: voicing from ultrasound plus lip images and from body-conducted murmur plus lip video; versions of one paper merged; works the target cites, and visual detectors cited by the concurrent Marcheret et al., included even when outside the collection. Excluded: acoustic-only detectors, non-video sensors alone, synchrony detection, recognisers without a speech activity or voicing decision (among them Noda et al. 2014), perception studies, overviews, corpora. Counts: 7,345 unique studies slot-filled at M06; keyword matches (main text) 119 unique studies (142 candidates), plus 9 records added (versions counted) from the title search, earlier screens of this topic and the same group's papers. Decisions on the 142 candidates (versions counted): 20 include, 5 concurrent, 32 later, 84 exclude, 1 target. Prior population: 31 unique studies, 19 in the collection and 12 outside it (Liu and Wang 2004, Almajai and Milner 2008, Aubrey et al. 2007 and 2010, Sodoyer et al. 2006, Libal et al. 2007, Iyengar and Neti 2001, Asano et al. 2004, de Cuetos et al. 2000, Navarathna et al. 2011, Petsatodis et al. 2009, Dov et al. 2015, the last counted as prior at the window edge). Engineered visual features with a statistical, threshold, kernel or ensemble classifier: 28 of 31; neural classifier on PCA image codes: 1 of 31; learned non-convolutional representation (diffusion maps): 1 of 31; feature type not described: 1 of 31; convolutional features learned from pixels: 0 of 31 (confirmed). Output: speech/non-speech 29 of 31; voiced/unvoiced 2 of 31; three classes 0 of 31. Main-text search of the whole collection for convolutional networks together with speech activity or voicing and lip, mouth or visual: 73 records, 3 dated up to 2015 (the target, a concurrent ultrasonic detector outside the population, and a 2000 report whose match is the broadcaster CNN); the other 70 are 2016 or later. Later candidates with a voicing output: 0 of 32. Concurrent: Tao et al. 2015, Ghaemmaghami et al. 2015, Marcheret et al. 2015. Read: [[2]](#ref-2), [[6]](#ref-6), [[11]](#ref-11), [[12]](#ref-12), [[4]](#ref-4), [[14]](#ref-14); state of the art [[3]](#ref-3); also read [[7]](#ref-7), [[8]](#ref-8), [[10]](#ref-10), [[9]](#ref-9). Known-item recall: 0.875 (14 of 16 visual speech activity or voicing studies up to 2015-03 found by a title search; missed Hueber et al. 2011 and Sodoyer et al. 2009, both added).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Le Cornu, T., Milner, B. “Voicing classification of visual speech using convolutional neural networks.” *Proc. 1st Joint Conference on Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015, 103-108. <https://www.isca-archive.org/avsp_2015/cornu15_avsp.html> Target. FAAVSP 2015, Vienna, 11-13 September 2015. [wiki: isca-cornu15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cornu15_avsp/article.md)
2. <a id="ref-2"></a>Almajai, I., Milner, B. “Using audio-visual features for robust voice activity detection in clean and noisy speech.” *Proc. 16th European Signal Processing Conference (EUSIPCO 2008)*, 2008. <https://openlibrary.eurasip.org/download/?l=2008_1569105306> Prior; same group; the target's GMM baseline (its ref. [5]); GRID speaker s6.
3. <a id="ref-3"></a>Sharma, T., Aralikatti, R., Margam, D. K., Thanda, A., Roy, S., Pujitha, A. K., et al. “Real Time Online Visual End Point Detection Using Unidirectional LSTM.” *Proc. Interspeech 2019*, 2019, 2000-2004. doi:[10.21437/Interspeech.2019-3253](https://doi.org/10.21437/Interspeech.2019-3253). Later; CNN plus unidirectional LSTM visual detector on GRID. [later] [wiki: isca-sharma19b_vvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharma19b_vvad/article.md) [wiki: isca-sharma19b-vepd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharma19b-vepd/article.md)
4. <a id="ref-4"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Lipreading using Convolutional Neural Network.” *Proc. Interspeech 2014*, 2014, 1149-1153. doi:[10.21437/Interspeech.2014-293](https://doi.org/10.21437/Interspeech.2014-293). Prior; CNN visual features from mouth images for phoneme recognition; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-convolutional-neural-network) [wiki: isca-noda14_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14_interspeech/article.md) [wiki: isca-noda14-cnnlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-noda14-cnnlip/article.md)
5. <a id="ref-5"></a>Le Cornu, T., Milner, B. “Generating Intelligible Audio Speech From Visual Speech.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(9), 1751-1761. doi:[10.1109/TASLP.2017.2716178](https://doi.org/10.1109/TASLP.2017.2716178). Later; same group; visual-to-speech without a visual voicing decision. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/generating-intelligible-audio-speech-from-visual-speech) [wiki: doi-10.1109-taslp.2017.2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2716178/article.md) [wiki: doi-10.1109-taslp-2017-2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2716178/article.md)
6. <a id="ref-6"></a>Navarathna, R., Dean, D., Lucey, P., Sridharan, S., Fookes, C. “Cascading Appearance-Based Features for Visual Voice Activity Detection.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/navarathna10_avsp.html> Prior; 2-D DCT plus LDA features with GMMs; not cited by the target. [wiki: isca-navarathna10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-navarathna10_avsp/article.md)
7. <a id="ref-7"></a>Siatras, S., Nikolaidis, N., Pitas, I. “Visual speech detection using mouth region intensities.” *Proc. European Signal Processing Conference (EUSIPCO 2006)*, 2006. doi:[10.5281/zenodo.40178](https://doi.org/10.5281/zenodo.40178). Prior; thresholded mouth-region intensity statistic; not cited by the target. [wiki: doi-10.5281-zenodo.40178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5281-zenodo.40178/article.md)
8. <a id="ref-8"></a>Rivet, B., Aubrey, A., Girin, L., Hicks, Y., Jutten, C., Chambers, J. “Development and comparison of two approaches for visual speech analysis with application to voice activity detection.” *Proc. Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/rivet07b_avsp.html> Prior; appearance-model and retinal-filter visual detectors. [wiki: isca-rivet07b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rivet07b_avsp/article.md) [wiki: isca-rivet07b-vvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rivet07b-vvad/article.md)
9. <a id="ref-9"></a>Takeuchi, S., Hashiba, T., Tamura, S., Hayamizu, S. “Voice activity detection based on fusion of audio and visual information.” *Proc. Auditory-Visual Speech Processing (AVSP 2009)*, 2009, 151-154. <https://www.isca-archive.org/avsp_2009/takeuchi09_avsp.html> Prior; lip optical flow fused with audio; not cited by the target. [wiki: isca-takeuchi09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-takeuchi09_avsp/article.md)
10. <a id="ref-10"></a>Lee, S., Park, J., Kim, E. “Preventing an external acoustic noise from being misrecognized as a speech recognition object by confirming the lip movement image signal.” *Proc. Interspeech 2007*, 2007, 718-721. doi:[10.21437/Interspeech.2007-298](https://doi.org/10.21437/Interspeech.2007-298). Prior; lip-movement check gating a live recogniser; not cited by the target. [wiki: isca-lee07b_lipvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee07b_lipvad/article.md) [wiki: isca-lee07b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee07b_interspeech/article.md)
11. <a id="ref-11"></a>Joosten, B., Postma, E., Krahmer, E. “Visual Voice Activity Detection at different Speeds.” *Proc. Auditory-Visual Speech Processing (AVSP 2013)*, 2013. <https://www.isca-archive.org/avsp_2013/joosten13_avsp.html> Prior; spatiotemporal Gabor features with an SVM; not cited by the target. [wiki: isca-joosten13_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-joosten13_avsp/article.md)
12. <a id="ref-12"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593-596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). Prior; voiced/unvoiced ANN on ultrasound and lip image codes; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int) [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md) [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md)
13. <a id="ref-13"></a>Tran, V., Bailly, G., Lœvenbruck, H., Jutten, C. “Improvement to a NAM captured whisper-to-speech system.” *Proc. Interspeech 2008*, 2008. doi:[10.21437/Interspeech.2008-422](https://doi.org/10.21437/Interspeech.2008-422). Prior; lip video added to murmur input for the voicing decision; not cited by the target. [wiki: isca-tran08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tran08_interspeech/article.md) [wiki: doi-10.1016-j.specom.2009.11.005](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.005/article.md)
14. <a id="ref-14"></a>Marcheret, E., Potamianos, G., Vopicka, J., Goel, V. “Scattering vs. Discrete Cosine Transform Features in Visual Speech Processing.” *Proc. 1st Joint Conference on Facial Analysis, Animation and Auditory-Visual Speech Processing (FAAVSP 2015)*, 2015. <https://www.isca-archive.org/avsp_2015/marcheret15_avsp.html> Concurrent; DNN visual-only speech activity detectors on scattering or DCT features, same conference. [concurrent] [wiki: isca-marcheret15_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-marcheret15_avsp/article.md)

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
- [`components/M06/non-acoustic-speech-activity-detection.csv`](../../components/M06/non-acoustic-speech-activity-detection.csv): M06 topic "non-acoustic-speech-activity-detection", every candidate paper with its decision (7345 slot-filled, 119 pattern match, usual design in 74, 4 read in full)


## More reviews in Lip & face video

- [Audio-visual speech recognition using deep learning](../audio-visual-speech-recognition-using-deep-learning/) (2015). Both front ends are new to their 2014 populations but transfer outside designs without repetition (decoding standard); stream weights and depth are tuned on the test words (evaluation behind).
- [Deep Multi-Modal Learning for Audio-Visual Speech Recognition](../deep-multimodal-learning-for-audio-visual-speech-recognition/) (2015). Bilinear softmax is new for AVSR (0 of 70 prior decoders) but loses alone; hidden-layer fusion repeats 1990s MLP work (decoding standard); no decoding, unlike earlier IBM work (evaluation behind).
- [Determining an Optimal Set of Flesh Points on Tongue, Lips, and Jaw for Continuous Silent Speech Recognition](../determining-an-optimal-set-of-flesh-points-on-tongue-lips-and-jaw-for-continuous-silent-speech-r/) (2015). EMA-only phoneme error on MOCHA-TIMIT (38.24% four coils, 35.20% five, female) is level with earlier results; coil gaps match the spread between the group's own reports, so "optimal" is unshown.
- [Integration of Deep Bottleneck Features for Audio-Visual Speech Recognition](../integration-of-deep-bottleneck-features-for-audio-visual-speech-recognition/) (2015). Per-stream bottleneck features in a multi-stream HMM follow Noda et al., beat a weak MFCC baseline and lack a hand-crafted multi-stream control; weights tuned on test (evaluation behind).
- [Listening With Your Eyes: Towards a Practical Visual Speech Recognition System Using Deep Boltzmann Machines](../listening-with-your-eyes-towards-a-practical-visual-speech-recognition-system-using-deep-boltzma/) (2015). Level with the authors' earlier 67.8% on AusTalk digits (69.1%, no fold spread, comparison protocol unstated); audio-trained visual features date from 2011, and no video-only control is given.
- [Reconstructing intelligible audio speech from visual speech features](../reconstructing-intelligible-audio-speech-from-visual-speech-features/) (2015). Visual-feature regression and noise excitation are standard; listener scores lack the spread 4 earlier tests report (evaluation, behind); audio-only peaks at 40.0% without oracle excitation.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

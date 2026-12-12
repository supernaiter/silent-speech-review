# An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging

Jaumard-Hakoun A, Xu K, Leboullenger C, Roussel-Ragot P, Denby B. Interspeech 2016, pp. 1467–1471, 2016. [doi:10.21437/Interspeech.2016-385](https://doi.org/10.21437/Interspeech.2016-385)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Corsican traditional songs sung aloud | Read or sung material recorded with the sensors |  | ● Standard (5 songs with repetitions, about 12 minutes.) |
| M02 Teacher signal | LSF from the synchronized audio | Parallel audio as the training target |  | ● Standard (Twelve LSF per 16.7 ms frame, as in the 2007 speech system.) |
| M03 Train / calibrate | Autoencoder on 35000 frames; MLP frames split 60/40 at random | Per-speaker training on one corpus |  | ● Standard (MLP hidden sizes chosen on validation error; RBM size chosen on spectral distortion.) |
| M04 Use-time act | Audible singing driven by measured tongue and lip images | Singing from a symbolic score, of 1 prior | 1 of 1 | ▲ Ahead (No earlier singing synthesis used measured articulation.) |
| M05 Sensing | Helmet ultrasound and lip camera, 60 Hz, 30x33 pixels | Ultrasound with lip video |  | ● Standard (Same group hardware lineage.) |
| M06 Decoding | Bimodal deep autoencoder, feature selection, one MLP per LSF | PCA EigenTongues as mapping input, of 10 prior | 7 of 10 | ● Standard (Tongue-lip shared layer new; an ultrasound-speech RBM bimodal autoencoder existed (2014).) |
| M07 Runtime aids | None | None |  | – Not applicable (Direct acoustic mapping.) |
| M08 Output | Glottal-flow model from the EGG of the same performance | Excitation not from the test utterance, of 7 prior | 3 of 7 | ● Standard (Pitch measured, not inferred; benefit not scored.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | LSF of the recorded audio | Acoustic features of parallel audio |  | ● Standard (Frame-level reference only.) |
| M12 Evaluation | Spectral distortion on 5000 test frames; listening test without scores | Spectral distance with listener ratings |  | ✕ Not reported (No listener scores; size chosen on the test measure.) |
| M13 Hardware & limits | Offline analysis | Offline |  | – Not applicable (No real-time use claimed.) |

</details>

## Verdict

At publication this was the first system to synthesize singing from tongue and lip images, at 4.3 dB spectral distortion of line spectral frequencies (LSF) against 5.2 dB for its own EigenTongue/EigenLip arm on the same 5000 test frames [[1]](#ref-1); a [later] same-group model on the same data also predicts from the images the pitch this paper reads from the electroglottograph (EGG), and reports lower distortion than an earlier MLP study on those data [[2]](#ref-2). One component is ahead, singing driven by measured articulation instead of a score [[3]](#ref-3); the deep autoencoder is standard, because an RBM bimodal autoencoder had already linked ultrasound and sound [[4]](#ref-4), and the new tongue-lip shared layer, absent from the 10 earlier ultrasound-to-acoustic studies (Appendix), is never ablated. The excitation is standard: pitch comes from the EGG of the same performance. The listening test overreaches: 84 listeners "confirm" the autoencoder (Sec. 5.2), yet no score is given and the samples were excited with the residual of the recorded audio. The 0.9 dB lead (17% relative) rests on one frame split, with the autoencoder size chosen on the test measure<!--calc-->.

## Against the field, component by component

### M04 Use-time action: singing driven by measured articulation

**Usual approach:** The one earlier singing synthesizer turned a musical score into articulatory gestures by rule [[3]](#ref-3); mapping from tongue and lip images to sound had targeted speech [[5]](#ref-5). This paper drives synthesis from images recorded while singing.

**State of the art:** The [later] same-group model (2021) predicts LSF, F0 and voicing from the same images and reports lower distortion than "an earlier study using handcrafted features and multilayer perceptrons on the same data set" [[2]](#ref-2), which fits this paper's PCA arm better than its autoencoder<!--calc-->.

Ahead as a first demonstration: the 1 earlier singing synthesizer in the population specifies song notes and their attributes as input (Sec. 3.1 of [[3]](#ref-3)), 0 of 1 uses measurement, and a search of all study texts finds none before 2016-03 (Appendix). Its reach is narrow: 5 songs, about 12 minutes, singer count unstated (Sec. 2.1).

### M06 Processing: a representation shared by tongue and lips

**Usual approach:** 7 of the 10 earlier ultrasound-to-acoustic studies used PCA EigenTongues and 2 tongue contours; the tenth had already trained an RBM bimodal deep autoencoder between ultrasound and speech and mapped ultrasound to sound with a denoising autoencoder [[4]](#ref-4), [[6]](#ref-6). None joined tongue and lip images in the shared layer (Appendix). The back end, one MLP per LSF, is the 2007 design [[5]](#ref-5); the ultrasound autoencoder continues the group's contour extraction [[7]](#ref-7), and the bimodal design comes from audio-video learning [[8]](#ref-8).

**State of the art:** The [later] model (2021) reports lower distortion than an earlier MLP study on the same data [[2]](#ref-2); a [concurrent] CNN fused tongue and lips for recognition [[9]](#ref-9).

Standard: a tongue-lip shared layer is a variant of the ultrasound-speech one, and its gain is not isolated: the PCA arm's component count and whether it passed the same feature selection and MLP sizing are not stated (Sec. 4.3), and no tongue-only, lips-only or concatenated arm tests the shared layer.

### M08 Output: excitation from the electroglottograph

**Usual approach:** Of the 7 earlier ultrasound-to-acoustic studies with source text, 3 used excitation not from the test utterance [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12) and 1 copied the test recording's [[13]](#ref-13); none used an EGG (Appendix). Here glottal-flow parameters come from the EGG of the same performance (Sec. 5.2).

**State of the art:** The [later] model (2021) predicts F0 and voicing from the images [[2]](#ref-2).

Standard. For singing an EGG is a defensible input, and the authors note raw EGG is "too indirect and noisy" (Sec. 5.2); but pitch is measured, not inferred, and the glottal model's advantage carries no score.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Corsican traditional songs sung aloud | Read or sung material recorded with the sensors | – | standard |
| M02 Training-only supervision | LSF from the synchronized audio | Parallel audio as the training target | – | standard |
| M03 Training and adaptation | Autoencoder on 35000 frames; MLP frames split 60/40 at random | Per-speaker training on one corpus | – | standard |
| M04 Use-time action | Audible singing driven by measured tongue and lip images | Singing from a symbolic score, of 1 prior (1) | – | ahead |
| M05 Sensors | Helmet ultrasound and lip camera, 60 Hz, 30x33 pixels | Ultrasound with lip video | – | standard |
| M06 Processing and decoding | Bimodal deep autoencoder, feature selection, one MLP per LSF | PCA EigenTongues as mapping input, of 10 prior (7) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Glottal-flow model from the EGG of the same performance | Excitation not from the test utterance, of 7 prior (3) | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | LSF of the recorded audio | Acoustic features of parallel audio | – | standard |
| M12 Evaluation | Spectral distortion on 5000 test frames; listening test without scores | Spectral distance with listener ratings | – | not reported |
| M13 Device and cost | Offline analysis | Offline | – | not applicable |

## Where the claims outrun the evidence

- **Listening test.** The 84-listener test (Sec. 5.2) gives no scale, scores or statistic, and its samples were "synthesized with residual source" from the recorded audio, so it tests neither the system as built nor the "satisfying quality" of Sec. 6.
- **Differential MOS** (-1.9, -2.3; Table 2) is computed from spectral distortion (Sec. 5.1), not rated.
- **Selection on the test measure.** RBM size was chosen on spectral distortion "(see section 5.1)", apparently on the test frames, since the best Table 1 value equals the Table 2 result (4.3 dB)<!--calc-->. The worst size (4.6 dB) still beats the PCA arm by 0.6 dB, so the ranking holds but 4.3 dB is optimistic<!--calc-->.
- **Split.** 35000 plus 5000 frames leaves 3,413 of 43,413 unaccounted for (Sec. 2.1)<!--calc-->.

## What the field needs next

- M04: score sung output on held-out songs and singers with listener ratings and pitch accuracy.
- M06: compare tongue-only, lips-only, concatenated and shared inputs against an equally tuned PCA arm.
- M08: compare EGG-derived with image-predicted F0 [[2]](#ref-2) in one listening test.

## Questions for the authors

- Which frames formed the test set, and were repetitions of test songs (Sec. 2.1) in training?
- Was Table 1 computed on the test set?
- How many EigenTongue and EigenLip components were kept?
- What scores and statistics did the listening test give, and which samples used the EGG source?
- Which criterion decides voiced frames (Fig. 8)?

## Appendix: literature search

**M04 articulatory-measurement-driven-singing-synthesis.** Inclusion rule: systems that synthesize singing, or decode sung output, from a model of articulation or from measured physiological signals; prior = first public before 2016-03, [concurrent] 2016-03 to 2017-03; compared design: singing driven by measured articulation versus a symbolic score; perception of music, singing analysis, audio separation, lip reading and speech-only systems excluded. Counts: use-time action slot-filled 5,595 unique studies; keyword matches on singing terms 83 unique studies, each given an include or exclude decision; 1 prior include (score-driven, [[3]](#ref-3)), 0 of 1 driven by measured articulation (confirmed); [later] includes 3. Main-text keyword search over all records with source text (at least 5 singing mentions plus a synthesis and an articulatory term): 44 matches, none before 2016-03 synthesizing singing from measured articulation. Read: [[3]](#ref-3) (Abstract; Sec. 3.1); [[2]](#ref-2) (Abstract). Parameter-controlled physical-model singing synthesizers outside the population are also driven without measured articulation. Known-item recall 1.0 (3 of 3).

**M06 learned-tongue-lip-features-for-acoustic-mapping.** Inclusion rule: studies that map ultrasound tongue images, with or without lip images, to acoustic features or a waveform with a trained model; prior = first public before 2016-03; population and include decisions from the ultrasound-to-speech topic tables plus works the target cites and works known from reference lists; recognition-only, contour tracking, inverse mapping, corpora, reviews and theses excluded; versions counted once. Counts: processing slot-filled 7,345 unique studies; keyword matches 51 unique studies, all given decisions; 10 prior studies (7 with source text, 3 known from citing papers or abstracts; Wei et al. 2014 and its 2016 journal extension counted once): PCA EigenTongues 7 of 10 (confirmed), tongue contours 2, RBM bimodal autoencoder between ultrasound and speech with a denoising mapping 1, representation shared by tongue and lip streams 0 of 10; [concurrent] 0. Cross-task check: the 10 tongue-plus-lip recognizers first public before 2016-03 in the recognition fusion topic table all combine per-stream PCA or DCT features. Main-text keyword search (autoencoder or Boltzmann with at least 3 ultrasound mentions): 807 records with the term, 26 left after removing records dated 2017 or later, none an ultrasound study before 2016-03. Read: [[5]](#ref-5) (Sec. 4), [[12]](#ref-12) (Sec. 3), [[4]](#ref-4) (Abstract). Same-group lineage, excluded as contour extraction: [[7]](#ref-7). Design origin: [[8]](#ref-8). Known-item recall 1.0 (5 of 5).

**M08 ultrasound-to-speech-excitation-source.** Inclusion rule: the topic rule (studies of the ultrasound-to-speech population that output audio, classified by where the excitation comes from), dated to the target: prior = first public before 2016-03. Counts: output slot-filled 3,268 unique studies; keyword matches 51 unique studies; at the target date 7 prior studies (confirmed; the 7 of the 10 studies of the M06 population that have source text, the 3 known only from citing papers excluded because their excitation is not described): excitation not taken from the test utterance 3 of 7, copied from the test recording 1, unit selection 2, no audio 1, EGG-derived 0. Read: [[10]](#ref-10) (Sec. 5.2), [[11]](#ref-11) (Sec. 5), [[13]](#ref-13) (Sec. 4), [[12]](#ref-12) (Sec. 4.1.3.2). Known-item recall of the topic table 0.6; for this review's seed (the one ultrasound-to-acoustic study in the collection that the target cites) 1.0 (1 of 1).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jaumard-Hakoun, A., Xu, K., Leboullenger, C., Roussel-Ragot, P., Denby, B. “An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging.” *Proc. Interspeech 2016*, 2016, 1467-1471. doi:[10.21437/Interspeech.2016-385](https://doi.org/10.21437/Interspeech.2016-385). Target. Proceedings paper. [wiki: isca-jaumardhakoun16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jaumardhakoun16_interspeech/article.md)
2. <a id="ref-2"></a>Zhang, J., Roussel, P., Denby, B. “Creating Song From Lip and Tongue Videos With a Convolutional Vocoder.” *IEEE Access*, 2021, 9, 13076-13082. doi:[10.1109/ACCESS.2021.3050843](https://doi.org/10.1109/ACCESS.2021.3050843). Later; same group and same singing data (M04, M06, M08). [later]
3. <a id="ref-3"></a>Birkholz, P. “Articulatory Synthesis of Singing.” *Proc. Interspeech 2007*, 2007, 4001-4004. doi:[10.21437/Interspeech.2007-743](https://doi.org/10.21437/Interspeech.2007-743). Prior; score-driven articulatory singing synthesis (M04). [wiki: isca-birkholz07b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-birkholz07b_interspeech/article.md)
4. <a id="ref-4"></a>Zheng, X., Wei, J., Lu, W., Fang, Q., Dang, J. “Mapping between ultrasound and vowel speech using DNN framework.” *Proc. 9th International Symposium on Chinese Spoken Language Processing (ISCSLP 2014)*, 2014. doi:[10.1109/ISCSLP.2014.6936700](https://doi.org/10.1109/ISCSLP.2014.6936700). Prior; RBM bimodal deep autoencoder between ultrasound and speech, denoising autoencoder mapping (M06).
5. <a id="ref-5"></a>Hueber, T., Aversano, G., Chollet, G., Denby, B., Dreyfus, G., Oussar, Y., et al. “Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface.” *Proc. IEEE ICASSP 2007*, 2007, I-1245-I-1248. doi:[10.1109/ICASSP.2007.366140](https://doi.org/10.1109/ICASSP.2007.366140). Prior; PCA EigenTongues and one MLP per LSF (M06); cited by the target as [4]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eigentongue-feature-extraction-for-an-ultrasound-based-silent-speech-interface) [wiki: icassp2007-hueber-eigentongue-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2007-hueber-eigentongue-ssi/article.md)
6. <a id="ref-6"></a>Wei, J., Fang, Q., Zheng, X., Lu, W., He, Y., Dang, J. “Mapping ultrasound-based articulatory images and vowel sounds with a deep neural network framework.” *Multimedia Tools and Applications*, 2016, 75(9), 5223-5245. doi:[10.1007/s11042-015-3038-y](https://doi.org/10.1007/s11042-015-3038-y). Prior; journal extension of the 2014 study: RBM bimodal autoencoder between ultrasound and speech, denoising autoencoder for the mapping (M06).
7. <a id="ref-7"></a>Jaumard-Hakoun, A., Xu, K., Roussel-Ragot, P., Dreyfus, G., Stone, M., Denby, B. “Tongue contour extraction from ultrasound images based on deep neural network.” *Proc. 18th International Congress of Phonetic Sciences (ICPhS 2015)*, 2015. <https://hal.science/hal-01366237> Prior, same group; deep autoencoder on ultrasound for contour extraction (M06 lineage).
8. <a id="ref-8"></a>Ngiam, J., Khosla, A., Kim, M., Nam, J., Lee, H., Ng, A. Y. “Multimodal Deep Learning.” *Proc. International Conference on Machine Learning (ICML 2011)*, 2011, 689-696. <https://icml.cc/2011/papers/399_icmlpaper.pdf> Prior; origin of the bimodal autoencoder design (M06); cited by the target as [2].
9. <a id="ref-9"></a>Tatulli, E., Hueber, T. “Feature extraction using multimodal convolutional neural networks for visual speech recognition.” *Proc. IEEE ICASSP 2017*, 2017, 2971-2975. doi:[10.1109/ICASSP.2017.7952701](https://doi.org/10.1109/ICASSP.2017.7952701). Concurrent; jointly learned tongue-lip fusion for recognition (M06). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition) [wiki: icassp2017-tatulli-multimodal-cnn-vsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2017-tatulli-multimodal-cnn-vsr/article.md)
10. <a id="ref-10"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Development of a silent speech interface driven by ultrasound and optical images of the tongue and lips.” *Speech Communication*, 2010, 52(4), 288-300. doi:[10.1016/j.specom.2009.11.004](https://doi.org/10.1016/j.specom.2009.11.004). Prior; pitch template from a training sentence (M08). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/development-of-a-silent-speech-interface-driven-by-ultrasound-and-optical-images-of-the-tongue-and-l) [wiki: doi-10.1016-j.specom.2009.11.004](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.11.004/article.md)
11. <a id="ref-11"></a>Hueber, T., Benaroya, E., Denby, B., Chollet, G. “Statistical Mapping between Articulatory and Acoustic Data for an Ultrasound-Based Silent Speech Interface.” *Proc. Interspeech 2011*, 2011, 593-596. doi:[10.21437/Interspeech.2011-239](https://doi.org/10.21437/Interspeech.2011-239). Prior; constant pitch with predicted voicing (M08). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-mapping-between-articulatory-and-acoustic-data-for-an-ultrasound-based-silent-speech-int) [wiki: doi-10.21437-interspeech.2011-239](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2011-239/article.md) [wiki: isca-hueber11-usmapping](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11-usmapping/article.md) [wiki: isca-hueber11_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber11_interspeech/article.md)
12. <a id="ref-12"></a>Hueber, T., Bailly, G. “Statistical Conversion of Silent Articulation into Audible Speech using Full-Covariance HMM.” *Computer Speech and Language*, 2016, 36, 274-293. doi:[10.1016/j.csl.2015.03.005](https://doi.org/10.1016/j.csl.2015.03.005). Prior; EigenTongue features, white-noise excitation (M06, M08). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/statistical-conversion-of-silent-articulation-into-audible-speech-using-full-covariance-hmm) [wiki: doi-10.1016-j.csl.2015.09.008](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.csl.2015.09.008/article.md)
13. <a id="ref-13"></a>Hueber, T., Bailly, G., Denby, B. “Continuous Articulatory-to-Acoustic Mapping using Phone-based Trajectory HMM for a Silent Speech Interface.” *Proc. Interspeech 2012*, 2012, 723-726. doi:[10.21437/Interspeech.2012-225](https://doi.org/10.21437/Interspeech.2012-225). Prior; excitation copied from the test recording for an XAB control (M08). [wiki: doi-10.21437-interspeech.2012-225](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2012-225/article.md) [wiki: isca-hueber12-trajhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber12-trajhmm/article.md)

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
- [`components/M04/articulatory-measurement-driven-singing-synthesis.csv`](../../components/M04/articulatory-measurement-driven-singing-synthesis.csv): M04 topic "articulatory-measurement-driven-singing-synthesis", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/learned-tongue-lip-features-for-acoustic-mapping.csv`](../../components/M06/learned-tongue-lip-features-for-acoustic-mapping.csv): M06 topic "learned-tongue-lip-features-for-acoustic-mapping", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M08/ultrasound-to-speech-excitation-source.csv`](../../components/M08/ultrasound-to-speech-excitation-source.csv): M08 topic "ultrasound-to-speech-excitation-source", every candidate paper with its decision (3268 slot-filled, 51 pattern match, usual design in 3, 9 read in full)


## More reviews in Lip & face video

- [A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis](../a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis/) (2016). MFA mapping and whispered direct-synthesis output are standard; tested only on overt speech of non-impaired speakers, one speaker for intelligibility.
- [A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms](../a-three-dimensional-approach-to-visual-speech-recognition-using-discrete-cosine-transforms/) (2016). Level with the best earlier VidTimit viseme result (39.4% vs about 37-38%); its claim that 3D features beat 2D rests on other papers' numbers from different test speakers.
- [An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification](../an-optimal-set-of-flesh-points-on-tongue-and-lips-for-speech-movement-classification/) (2016). Best 25-word EMA classification of its time (96.88% vs 93.71% earlier) with four tongue and lip sensors, but subset tests existed since 2010 and its table does not show the set is minimal.
- [Deep Complementary Bottleneck Features for Visual Speech Recognition](../deep-complementary-bottleneck-features-for-visual-speech-recognition/) (2016). Pixel bottleneck features predate it (Takashima 2015); DCT injection is new, but its 2-3 point gain has no spread reported and a size tuned on test; 58.1% matches 2009 AVLetters work.
- [Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography](../direct-speech-generation-for-a-silent-speech-interface-based-on-permanent-magnet-articulography/) (2016). Magnet-sensor speech synthesis with no matched earlier score; the group's 2017 follow-up reached 92% intelligibility for one speaker. Its session-shift compensation is new but shown once.
- [Dynamic Stream Weighting for Turbo-Decoding-Based Audiovisual ASR](../dynamic-stream-weighting-for-turbo-decoding-based-audiovisual-asr/) (2016). An oracle bound, not a recogniser: 96.06% average GRID accuracy with transcript-chosen weights, 1.83 points over an oracle-weighted coupled-HMM decoder; no blind estimator shown to approach it.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Combining Multiple Views for Visual Speech Recognition

Zimmermann, Mehdipour Ghazi, Ekenel, Thiran. Proc. 14th International Conference on Auditory-Visual Speech Processing (AVSP 2017), 2017, pp. 47-52. [doi:10.21437/AVSP.2017-10](https://doi.org/10.21437/AVSP.2017-10) · [arXiv:1710.07168](https://arxiv.org/abs/1710.07168)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced reading of ten phrases | Prompted phrases |  | ● Standard (Same corpus as the authors' earlier paper.) |
| M02 Teacher signal | Phoneme labels from audio alignment | Audio-aligned targets |  | ● Standard (Taken from the authors' earlier system.) |
| M03 Train / calibrate | Unsupervised PCA filters; supervised LSTM | Supervised training |  | ● Standard (Fusion weights from leave-one-out cross-validation on the training speakers.) |
| M04 Use-time act | Video of voiced phrases | Voiced speech video |  | ● Standard (Offline test on 12 speakers.) |
| M05 Sensing | All 26 combinations of two to five views | One view, of 35 | 27 of 35 | ● Standard (Fusion of three or more views existed before; the complete subset sweep is evaluation breadth on one corpus.) |
| M06 Decoding | Weighted rescoring of per-view top-5 paths | Feature concatenation or multi-stream HMM |  | ● Standard (Utterance-level decision fusion known from audio-visual recognition; front end unchanged from the earlier paper.) |
| M07 Runtime aids | Word HMMs; grammar not stated | Ten-phrase closed set |  | ✕ Not reported (Silence allowed as an output and removed for scoring.) |
| M08 Output | Word sequence | Phrase class |  | ● Standard (Sentence correctness compared with others' classification accuracy.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (No user in the loop.) |
| M10 Correction | Offline | Offline |  | – Not applicable (No user in the loop.) |
| M11 Eval reference | Corpus transcripts | Corpus labels |  | ● Standard (Fixed prompts.) |
| M12 Evaluation | 40/12 split; no repeated runs | Fixed split, one figure |  | ● Standard (Word accuracy exceeds word correctness in 31 of 62 table cells.) |
| M13 Hardware & limits | Not stated | Not reported |  | ✕ Not reported (Five cameras needed for the full sweep.) |

</details>

## Verdict

At publication its best figure, 83.3% of the ten OuluVS2 phrases correct on the 12 test speakers with four views fused (83.1% with three, the abstract's headline; Table 2) [[1]](#ref-1), was below the best earlier results on those speakers, 86.4% from one view at test without external data [[2]](#ref-2) and 94.1% with BBC pretraining [[3]](#ref-3), as tabulated in [[4]](#ref-4); those are ten-way classification accuracies, not the paper's sentence correctness (Sec. 4.2.2), but a 10.8-point gap to 94.1% exceeds that difference<!--calc-->. Today three fused views reach 96.8% [[5]](#ref-5) [later]. The changed sensor component is standard: fusing three or more views was already published, four car-cabin views [[6]](#ref-6) and all five OuluVS2 views [[2]](#ref-2) [[7]](#ref-7), and what is new, reporting every subset, is evaluation breadth on one corpus in one run (Appendix). The fusion rule, weighted rescoring of each view's top-5 hypotheses, is standard: utterance-level decision fusion from audio-visual recognition [[8]](#ref-8) moved to camera views. Its claimed advantage over feature fusion (Sec. 1) rests on four pairs and the five-view set from the earlier paper [[7]](#ref-7), and Table 2 cannot settle it at word level, since word accuracy exceeds word correctness in half the cells where both appear, which Eqs. 4-5 rule out<!--calc-->. Which views carry information is a finding about this front end; a [concurrent] system on the same speakers scored the profile view alone at 91.2% against 59.2% here [[4]](#ref-4).

## Against the field, component by component

### M05 Sensors: combinations of five simultaneous camera views

**Usual approach:** 27 of 35 earlier lip-reading decoders that address camera views decode one view at a time; five fuse two views and three fuse more: four car-cabin views in one multi-stream HMM [[6]](#ref-6), all five OuluVS2 views in one network [[2]](#ref-2), five combinations from the same group [[7]](#ref-7) (Appendix). The paper reports all 26 combinations of two to five views under two weightings (Table 2).

**State of the art:** 96.8% for the frontal, 45° and 90° views on the same 12 test speakers, one reported value (2021) [[5]](#ref-5) [later], 13.5 points above the paper's best<!--calc-->; a [concurrent] sweep over every combination reached 95.6% (s.d. 0.5) over ten runs for those views (2017) [[4]](#ref-4).

Lee et al. tested only the five-view set (Sec. 2 of [[4]](#ref-4)); the earlier paper paired the frontal view with each side view (Sec. 4 of [[7]](#ref-7)); silent-speech work fused frontal and profile lips [[9]](#ref-9) [[10]](#ref-10). None of the 35 earlier decoders reports every combination of three or more views (Appendix). Verdict: standard; fusion lifts the best single view from 75.6% to 83.3% (Table 2).

The view ranking does not travel: the paper finds 0° and 30° most useful (Sec. 1), the [concurrent] system frontal plus profile (Sec. 4.1.2 of [[4]](#ref-4)), and a study the target cites found 30° above frontal [[11]](#ref-11) (Sec. 2). With a profile view 32 points below the [concurrent] system's, the sweep ranks this front end's failures<!--calc-->.

### M06 Processing: decision fusion of per-view hypotheses

**Usual approach:** of the eight earlier decoders that fuse views, four concatenate features, two use multi-stream HMMs with stream weights, two rebuild 3D lip shape from two cameras and one trains a joint network (one decoder [[10]](#ref-10) uses two); none rescores per-view hypotheses (Appendix). Audio-visual recognition explored utterance-level rescoring of N-best hypotheses with stream exponents by 2000 [[8]](#ref-8); the paper applies it to views (Sec. 3).

**State of the art:** fusion learned inside the network: 95.6% mean with a BLSTM over view streams (2017) [[4]](#ref-4) [concurrent], 96.8% with a multi-perspective LSTM (2021) [[5]](#ref-5) [later].

Against feature fusion, decision fusion gains 2.5 to 6.7 points on sentences for the frontal view paired with 45°, 60° or 90° and 10.7 points for all five views (Table 2)<!--calc-->; on the best pair, frontal plus 30°, it is level on sentences (79.4% and 80.0% against 79.2%) and on word accuracy once the feature-fusion value is taken from the earlier paper (81% in [[7]](#ref-7)). Feature fusion was not run for three or four views and comes from the earlier paper (Table 2; Sec. 4.2.2). For all five views the grid weights are 0.9, 0.1 and zeros (Table 1), a two-view result, as the authors note (Sec. 4.2.1). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced reading of ten phrases | Prompted phrases | – | standard |
| M02 Training-only supervision | Phoneme labels from audio alignment | Audio-aligned targets | – | standard |
| M03 Training and adaptation | Unsupervised PCA filters; supervised LSTM | Supervised training | – | standard |
| M04 Use-time action | Video of voiced phrases | Voiced speech video | – | standard |
| M05 Sensors | All 26 combinations of two to five views | One view, of 35 (27) | 96.8%, three views, 12 test speakers [[5]](#ref-5) | standard |
| M06 Processing and decoding | Weighted rescoring of per-view top-5 paths | Feature concatenation or multi-stream HMM | 95.6% mean of ten runs, BLSTM fusion [[4]](#ref-4) | standard |
| M07 Lexicon and LM | Word HMMs; grammar not stated | Ten-phrase closed set | – | not reported |
| M08 Output | Word sequence | Phrase class | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus labels | – | standard |
| M12 Evaluation | 40/12 split; no repeated runs | Fixed split, one figure | Ten runs per combination [[4]](#ref-4) | standard |
| M13 Device and cost | Not stated | Not reported | – | not reported |

## Where the claims outrun the evidence

- **Word-level columns contradict their definitions.** Word accuracy, (H-I)/N, exceeds correctness, H/N, in 31 of 62 cells of Table 2 (Eqs. 4-5)<!--calc-->, every feature-fusion pair included; the earlier paper gives the frontal plus 30° pair 81% accuracy and 83% correctness (Sec. 4 of [[7]](#ref-7)), the reverse of 82.9 and 80.9 here.
- **"Significantly" without a test** (Sec. 5): no runs, spread or test. One utterance moves the mean over 12 speakers of 30 utterances by about 0.28 points<!--calc-->, so the "slightly better correctness" from adding 90° (Sec. 4.2.2), 83.3% against 83.1%, is under one utterance<!--calc-->.
- **Headline chosen on test speakers.** Fig. 1 reports the best test result per number of views; the two weightings give 82.0% and 83.1% on the headline views (Table 2) and nothing picks one on training speakers.

## What the field needs next

- M05: the view sweep with a front end near current single-view accuracy and several runs per combination.
- M06: decision and feature fusion on the same per-view models for every combination, word scores recomputed.

## Questions for the authors

- Are the word accuracy and word correctness columns of Table 2 exchanged in some rows?
- Were the feature-fusion numbers produced by the same PCA networks and LSTMs as the decision-fusion runs?
- Is the decoder restricted to the ten phrases?

## Appendix: literature search

Dates: first public 2017-08 (AVSP 2017); prior before 2017-02, [concurrent] 2017-02 to 2018-02, [later] after.

**M05, multi-view-camera-input** (topic table, appended). Inclusion rule for this review: machine lip-reading recognisers (visual-only or audio-visual, including silent-speech recognisers with a lip camera) that report a recognition result and whose main text names more than one camera view, non-frontal or profile poses, multiple cameras or OuluVS2, plus every decoder the target cites; versions merged by real title; each labelled by how many simultaneous views it fuses at test and at which level. Views decoded one at a time and pose normalisation to one view count as one view; synthesis, tracking-only, corpus-only, perception and non-camera studies are excluded; cited decoders with no source text are labelled from the target's description.

- Counts: topic table 7,329 unique studies slot-filled for this component and 787 unique studies with keyword matches (pattern match, all years); for this review a whole-collection keyword scan of main texts gave 330 unique studies, 118 first public before 2019, plus the target's citations.
- Population (confirmed design labels, unique studies): 35 prior decoders (12 with no source text: 11 cited by the target, one described in Sec. 2 of [[4]](#ref-4), [[12]](#ref-12)), 5 [concurrent], 22 [later] listed without labels, 56 excluded. One view per recognizer 27 of 35; two simultaneous views fused 5; three or more fused 3; every combination of three or more views 0. Fusion level among the 8 prior fusers (one counted twice): feature concatenation 4, multi-stream HMM 2, 3D reconstruction from two cameras 2, joint network 1, rescoring of per-view hypotheses 0. Most combinations reported by a prior decoder: 5 [[7]](#ref-7). [Concurrent]: one sweep of every combination [[4]](#ref-4); four decoders with one view each.
- Single-view pose work in the population: [[13]](#ref-13), [[14]](#ref-14), [[15]](#ref-15), [[16]](#ref-16); the four-view corpus [[17]](#ref-17) reports no recognition result and is excluded; [later] multi-view use of the same corpus for speech reconstruction [[18]](#ref-18).
- Known-item recall 1.0 (2 of 2 multi-view decoders cited by the target that are in the collection).
- Read at the deciding passages: [[7]](#ref-7), [[9]](#ref-9), [[10]](#ref-10), [[8]](#ref-8) (prior); [[4]](#ref-4) ([concurrent]); [[5]](#ref-5) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zimmermann, M., Mehdipour Ghazi, M., Ekenel, H. K., Thiran, J. “Combining Multiple Views for Visual Speech Recognition.” *Proc. 14th International Conference on Auditory-Visual Speech Processing (AVSP 2017)*, 2017, 47-52. doi:[10.21437/AVSP.2017-10](https://doi.org/10.21437/AVSP.2017-10). arXiv:[1710.07168](https://arxiv.org/abs/1710.07168). Target. [wiki: arxiv-1710.07168](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.07168/article.md) [wiki: isca-zimmermann17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-zimmermann17_avsp/article.md)
2. <a id="ref-2"></a>Lee, D., Lee, J., Kim, K. “Multi-view Automatic Lip-Reading Using Neural Network.” *Computer Vision – ACCV 2016 Workshops, Lecture Notes in Computer Science 10117*, 2017, 290-302. doi:[10.1007/978-3-319-54427-4_22](https://doi.org/10.1007/978-3-319-54427-4_22). CNN and LSTM on OuluVS2; one view after cross-view training, 86.4% at 90 degrees and 82.8% frontal, as tabulated in Table 3 of the BMVC 2017 paper; tested only the all-five-view combination.
3. <a id="ref-3"></a>Chung, J. S., Zisserman, A. “Out of Time: Automated Lip Sync in the Wild.” *Computer Vision – ACCV 2016 Workshops, Lecture Notes in Computer Science 10117*, 2017, 251-263. doi:[10.1007/978-3-319-54427-4_19](https://doi.org/10.1007/978-3-319-54427-4_19). BBC-pretrained network with augmentation and LSTM: 94.1% on frontal OuluVS2 phrases, as tabulated in Table 3 of the BMVC 2017 paper; cited by the target [13].
4. <a id="ref-4"></a>Petridis, S., Wang, Y., Li, Z., Pantic, M. “End-to-End Multi-View Lipreading.” *Proceedings of the British Machine Vision Conference (BMVC)*, 2017. doi:[10.5244/C.31.161](https://doi.org/10.5244/C.31.161). arXiv:[1709.00443](https://arxiv.org/abs/1709.00443). End-to-end multi-view lipreading on OuluVS2, all combinations of two to five views, ten runs each; 95.6% mean for frontal, 45 and 90 degrees (Table 6); Table 3 tabulates earlier single-view results under the 40/12 protocol. [concurrent] [wiki: arxiv-1709.00443](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.00443/article.md)
5. <a id="ref-5"></a>Sepas-Moghaddam, A., Pereira, F., Correia, P. L., Etemad, A. “Multi-Perspective LSTM for Joint Visual Representation Learning.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2021, 16535-16543. doi:[10.1109/CVPR46437.2021.01627](https://doi.org/10.1109/CVPR46437.2021.01627). arXiv:[2105.02802](https://arxiv.org/abs/2105.02802). 96.8% on the ten OuluVS2 phrases with frontal, 45 and 90 degree views, 12 test speakers, one reported value (Table 3). [later] [wiki: arxiv-2105.02802](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2105.02802/article.md)
6. <a id="ref-6"></a>Navarathna, R., Dean, D., Sridharan, S., Lucey, P. “Multiple cameras for audio-visual speech recognition in an automotive environment.” *Computer Speech & Language*, 2013, 27(4), 911-927. doi:[10.1016/j.csl.2012.07.005](https://doi.org/10.1016/j.csl.2012.07.005). Four car-cabin views in a synchronous multi-stream HMM; target ref. [29].
7. <a id="ref-7"></a>Zimmermann, M., Mehdipour Ghazi, M., Ekenel, H. K., Thiran, J. “Visual Speech Recognition Using PCA Networks and LSTMs in a Tandem GMM-HMM System.” *Computer Vision – ACCV 2016 Workshops, Lecture Notes in Computer Science 10117*, 2017, 264-276. doi:[10.1007/978-3-319-54427-4_20](https://doi.org/10.1007/978-3-319-54427-4_20). arXiv:[1710.07161](https://arxiv.org/abs/1710.07161). Same group; the front end reused by the target; frontal view paired with each side view and all five views by feature concatenation; target ref. [15]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-using-pca-networks-and-lstms-in-a-tandem-gmm-hmm-system) [wiki: arxiv-1710.07161](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.07161/article.md)
8. <a id="ref-8"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition (Final Workshop 2000 Report).” *IDIAP Research Report RR-00-35 (JHU CLSP summer workshop 2000)*, 2000. <https://publications.idiap.ch/attachments/reports/2000/rr00-35.pdf> Audio-visual decision fusion at state, phone and utterance level, including rescoring of N-best hypotheses with stream exponents. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
9. <a id="ref-9"></a>Hueber, T., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface.” *Proc. Interspeech 2008*, 2008, 2032-2035. doi:[10.21437/Interspeech.2008-528](https://doi.org/10.21437/Interspeech.2008-528). Frontal and profile lip features concatenated with tongue features. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/phone-recognition-from-ultrasound-and-optical-video-sequences-for-a-silent-speech-interface) [wiki: isca-hueber08b_phonerec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08b_phonerec/article.md) [wiki: isca-hueber08b-usphone](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber08b-usphone/article.md)
10. <a id="ref-10"></a>Hueber, T., Benaroya, E., Chollet, G., Denby, B., Dreyfus, G., Stone, M. “Visuo-Phonetic Decoding using Multi-Stream and Context-Dependent Models for an Ultrasound-based Silent Speech Interface.” *Proc. Interspeech 2009*, 2009, 640-643. doi:[10.21437/Interspeech.2009-226](https://doi.org/10.21437/Interspeech.2009-226). Two cameras (frontal and profile lips) and ultrasound; feature fusion compared with multi-stream HMMs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visuo-phonetic-decoding-using-multi-stream-and-context-dependent-models-for-an-ultrasound-based-sile) [wiki: isca-hueber09_cdms](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_cdms/article.md) [wiki: isca-hueber09_mshmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09_mshmm/article.md) [wiki: isca-hueber09-visuophon](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hueber09-visuophon/article.md)
11. <a id="ref-11"></a>Lan, Y., Theobald, B., Harvey, R. “View Independent Computer Lip-Reading.” *IEEE International Conference on Multimedia and Expo (ICME)*, 2012, 432-437. doi:[10.1109/ICME.2012.192](https://doi.org/10.1109/ICME.2012.192). Five view angles, one view per test; target ref. [28].
12. <a id="ref-12"></a>Lucey, P., Potamianos, G. “Lipreading Using Profile Versus Frontal Views.” *IEEE Workshop on Multimedia Signal Processing (MMSP)*, 2006, 24-28. doi:[10.1109/MMSP.2006.285261](https://doi.org/10.1109/MMSP.2006.285261). DCT features of frontal and profile views concatenated in one HMM, as described in Sec. 2 of the BMVC 2017 paper.
13. <a id="ref-13"></a>Lucey, P., Potamianos, G., Sridharan, S. “An Extended Pose-Invariant Lipreading System.” *Proc. Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/lucey07_avsp.html> Frontal, left and right profile, one pose per test utterance; cited by the target [5]. [wiki: isca-lucey07-pose](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07-pose/article.md) [wiki: isca-lucey07-poseinv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07-poseinv/article.md) [wiki: isca-lucey07-poselip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07-poselip/article.md)
14. <a id="ref-14"></a>Lucey, P., Potamianos, G., Sridharan, S. “A Unified Approach to Multi-Pose Audio-Visual ASR.” *Proc. Interspeech 2007*, 2007, 650-653. doi:[10.21437/Interspeech.2007-281](https://doi.org/10.21437/Interspeech.2007-281). Frontal or profile video normalised to one view by linear regression. [wiki: isca-lucey07-multipose](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07-multipose/article.md) [wiki: isca-lucey07_poseinv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07_poseinv/article.md)
15. <a id="ref-15"></a>Lucey, P., Sridharan, S., Dean, D. “Continuous Pose-Invariant Lipreading.” *Proc. Interspeech 2008*, 2008, 2679-2682. doi:[10.21437/Interspeech.2008-664](https://doi.org/10.21437/Interspeech.2008-664). Pose estimator selecting one view model. [wiki: isca-lucey08-poseinv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08-poseinv/article.md) [wiki: isca-lucey08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_interspeech/article.md) [wiki: isca-lucey08_poselip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_poselip/article.md)
16. <a id="ref-16"></a>Lucey, P., Potamianos, G., Sridharan, S. “Patch-Based Analysis of Visual Speech from Multiple Views.” *Proc. Auditory-Visual Speech Processing (AVSP 2008)*, 2008. <https://www.isca-archive.org/avsp_2008/lucey08_avsp.html> Patch features analysed separately for frontal and profile views. [wiki: isca-lucey08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_avsp/article.md)
17. <a id="ref-17"></a>Lin, X., Yao, H., Hong, X., Wang, Q. “HIT-AVDB-II: A New Multi-view and Extreme Feature Cases Contained Audio-Visual Database for Biometrics.” *Proc. 11th Joint Conference on Information Sciences (JCIS 2008)*, 2008. doi:[10.2991/jcis.2008.61](https://doi.org/10.2991/jcis.2008.61). Four simultaneous views at 0, 30, 60 and 90 degrees, 30 speakers, no recognition result. [wiki: doi-10.2991-jcis.2008.61](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.2991-jcis.2008.61/article.md)
18. <a id="ref-18"></a>Kumar, Y., Aggarwal, M., Nawal, P., Satoh, S., Shah, R. R., Zimmermann, R. “Harnessing AI for Speech Reconstruction using Multi-view Silent Video Feed.” *Proceedings of the 26th ACM International Conference on Multimedia (MM '18)*, 2018, 1976-1983. doi:[10.1145/3240508.3241911](https://doi.org/10.1145/3240508.3241911). arXiv:[1807.00619](https://arxiv.org/abs/1807.00619). Multi-view speech reconstruction from OuluVS2 views. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/harnessing-ai-for-speech-reconstruction-using-multi-view-silent-video-feed) [wiki: arxiv-1807.00619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.00619/article.md)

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
- [`components/M05/multi-view-camera-input.csv`](../../components/M05/multi-view-camera-input.csv): M05 topic "multi-view-camera-input", every candidate paper with its decision (7329 slot-filled, 787 pattern match, usual design in 693, 4 read in full)


## More reviews in Lip & face video

- [Automatic Viseme Vocabulary Construction to Enhance Continuous Lip-reading](../automatic-viseme-vocabulary-construction-to-enhance-continuous-lip-reading/) (2017). No shared benchmark: 23% word recognition on its own Spanish split. Its automatic viseme vocabulary repeats a 2015 confusion-merging method, and the word scores have no stated lexicon.
- [Combining Residual Networks with LSTMs for Lipreading](../combining-residual-networks-with-lstms-for-lipreading/) (2017). 3D-conv + ResNet + Bi-LSTM, which became the field default, and per-step training are standard only for lack of run counts; 83.0% trails audio-supervised 93.2% today.
- [Comparing Phonemes and Visemes with DNN-based Lipreading](../comparing-phonemes-and-visemes-with-dnn-based-lipreading/) (2017). Phoneme vs viseme units and DNN-HMM are standard: Howell 2016 had the same direction and rejected the homophone account used here; word scores rest on an unablated bigram.
- [End-To-End Visual Speech Recognition With LSTMs](../end-to-end-visual-speech-recognition-with-lstms/) (2017). Top result on the standard CUAVE speaker split (78.6% vs 68.7%) and first on the OuluVS2 12-speaker split; the large gain from its difference-image stream rests on one run per setting.
- [Exploring ROI size in deep learning based lipreading](../exploring-roi-size-in-deep-learning-based-lipreading/) (2017). ROI coverage and resolution are standard: compared before, one corpus, no spread reported; the 27% gain mixes coverage with resolution; 5 of 7 within-row rank gaps are within test noise.
- [Feature Extraction Using Multimodal Convolutional Neural Networks for Visual Speech Recognition](../feature-extraction-using-multimodal-convolutional-neural-networks-for-visual-speech-recognition/) (2017). CNN image features are standard: new to ultrasound recognition but prior in lip and audio-visual work; the gain over PCA confounds supervision, and the joint CNN's edge is within the interval.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

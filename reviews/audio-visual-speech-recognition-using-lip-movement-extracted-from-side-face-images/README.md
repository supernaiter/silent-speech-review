# Audio-Visual Speech Recognition Using Lip Movement Extracted from Side-Face Images

Tomoaki Yoshinaga, Satoshi Tamura, Koji Iwano, Sadaoki Furui. AVSP 2003, St Jorioz, France, pp. 117-120, 2003. [isca-archive.org/avsp_2003/yoshinaga03_avsp.html](https://www.isca-archive.org/avsp_2003/yoshinaga03_avsp.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Japanese four-digit strings, spoken aloud | Voiced speech of a recorded corpus |  | ● Standard |
| M02 Teacher signal | Visual-model phoneme labels from audio forced alignment | Labels taken from the audio stream |  | ● Standard |
| M03 Train / calibrate | Audio and visual HMMs trained on clean data, then tied; 37 training speakers per fold | Separately trained stream models |  | ● Standard |
| M04 Use-time act | Voiced speech; white noise on test audio, 5 to 20 dB | Voiced speech, additive noise on test audio |  | ● Standard |
| M05 Sensing | DV camera about 10 cm from the right cheek (side view), 15 frames/s | Frontal face or mouth-region camera, all of the classified earlier decoders | 49 of 49 | ▲ Ahead |
| M06 Decoding | Two optical-flow variances per frame plus 38 acoustic features; multi-stream triphone HMMs | Multi-stream HMM with stream weights |  | ● Standard |
| M07 Runtime aids | Digit-string grammar not stated | Digit grammar or word loop |  | ✕ Not reported |
| M08 Output | Digit strings | Word or digit strings |  | ● Standard |
| M09 Confirmation | None | None (offline study) |  | – Not applicable |
| M10 Correction | None | None (offline study) |  | – Not applicable |
| M11 Eval reference | None | None |  | – Not applicable |
| M12 Evaluation | 19 speaker-independent folds, 38 male speakers; audio weight chosen per test condition | Speaker-independent test; stream weights often tuned per SNR |  | ● Standard |
| M13 Hardware & limits | Fixed DV camera rig; no handset built | Studio cameras |  | – Not applicable |

</details>

## Verdict

This was the first reported recognition result from a side view of the lips, with no shared measure to rank it: on the authors' own Japanese digit corpus it raised speaker-independent accuracy at 5 dB white noise from 26.4% (audio only) to 32.3% [[1]](#ref-1), while all 49 earlier recognisers with a known camera view decoded a frontal view (Appendix); the best result on that corpus today is the authors' [later] 2007 extension, 39.3% at 5 dB against a 28.4% audio baseline, with lip-contour features added [[2]](#ref-2). The one changed component, a camera about 10 cm from the right cheek standing in for a handset camera (M05), is ahead as a first demonstration: a 1998 IBM headset design already imaged the lip profile for recognition but reported no recognition result [[3]](#ref-3). Front end and recogniser are the group's earlier frontal optical-flow system [[2]](#ref-2), so the paper tests a camera position, not a method. The strongest overreach is the handset case (Abstract): no frontal camera on the same speakers, no hand-held recording, no SNR at the handset (§4.1-4.2), and later work finds the side view weaker than the frontal one [[2]](#ref-2), [[4]](#ref-4). With weights picked per test condition (§4.3), only the clean-speech gain of 0.1 point falls to that selection; Fig. 4 shows the 5 to 20 dB gains over a broad weight range<!--calc-->.

## Against the field, component by component

### M05 Sensors: side-face camera position

**Usual approach:** all 49 classified recognisers first public before 2003-03 decode a frontal face or mouth region (55 earlier decoders, 6 whose view is unknown; Appendix), as in the stream-weighted recognisers of the time [[5]](#ref-5), [[6]](#ref-6). The paper moves the camera about 10 cm from the right cheek (§4.1), as a phone held to the ear would see the lips (Abstract).

**State of the art:** the authors' [later] 2007 extension on the same corpus reaches 39.3% at 5 dB against 28.4% audio only, a 10.9-point gain with lip-contour plus motion features and weights optimised a posteriori [[2]](#ref-2). Its authors judge side-face motion features weaker than frontal ones, as does a 2007 room-camera study with another front end: profile 37.60% against frontal 31.42% visual-only word error [[4]](#ref-4) [later].

Matthews et al. recorded "full face, mouth only and a side view" but decoded only the full face [[7]](#ref-7); Duchnowski et al. name head-mounted cameras as an early simplification [[8]](#ref-8). An IBM patent filed in 1998 puts a headset camera beside the mouth to measure lip shape for speech recognition, with no recognition accuracy [[3]](#ref-3). None of the 352 papers first public before 2005 describes an earlier side-view decoder (Appendix). The [concurrent] IBM infrared headset puts its camera in front of the mouth [[9]](#ref-9).

Verdict: ahead as a first demonstration of side-view recognition (Appendix), the patent being the closest prior design.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Japanese four-digit strings, spoken aloud | Voiced speech of a recorded corpus | – | standard |
| M02 Training-only supervision | Visual-model phoneme labels from audio forced alignment | Labels taken from the audio stream | – | standard |
| M03 Training and adaptation | Audio and visual HMMs trained on clean data, then tied; 37 training speakers per fold | Separately trained stream models | – | standard |
| M04 Use-time action | Voiced speech; white noise on test audio, 5 to 20 dB | Voiced speech, additive noise on test audio | – | standard |
| M05 Sensors | DV camera about 10 cm from the right cheek (side view), 15 frames/s | Frontal face or mouth-region camera, all of the classified earlier decoders (49) | – | ahead |
| M06 Processing and decoding | Two optical-flow variances per frame plus 38 acoustic features; multi-stream triphone HMMs | Multi-stream HMM with stream weights | – | standard |
| M07 Lexicon and LM | Digit-string grammar not stated | Digit grammar or word loop | – | not reported |
| M08 Output | Digit strings | Word or digit strings | – | standard |
| M09 Confirmation | None | None (offline study) | – | not applicable |
| M10 Correction | None | None (offline study) | – | not applicable |
| M11 Reference construction | None | None | – | not applicable |
| M12 Evaluation | 19 speaker-independent folds, 38 male speakers; audio weight chosen per test condition | Speaker-independent test; stream weights often tuned per SNR | – | standard |
| M13 Device and cost | Fixed DV camera rig; no handset built | Studio cameras | – | not applicable |

## Where the claims outrun the evidence

- **"Improved in all SNR conditions" holds except in clean speech.** The weights "were optimized at each condition" (§4.3, Table 1), and with the visual weight at zero the model falls back to the audio models it was tied to (§3.2), so the reported values are best cases that cannot lose to audio alone<!--calc-->. Fig. 4 shows gains over a broad weight range at 20, 15, 10 and 5 dB, so those stand; the clean gain (99.3% to 99.4%, Table 1), with no Fig. 4 panel and no spread, does not<!--calc-->.
- **The visual feature mainly signals that the mouth moves.** Two flow variances per frame, which the authors say "indicate whether the speaker's mouth is moving or not" (§3.1), show a speech-activity cue from the side, not the lip-shape information of a frontal view.
- **The onset analysis does not explain the gain.** The 17% lower onset error at 10 and 5 dB (Table 2) is measured against the models' segmentation of the clean utterance (§4.3), not hand-marked boundaries, and the attribution of the gain to "precise boundary detection" (§4.3) is untested, for example by decoding with given boundaries.
- **The handset scenario is assumed.** A DV camera, not a handset (§4.1), 38 male speakers (§4.1) and noise added digitally at equal SNR (§4.2) leave the claimed input-SNR gain (Abstract) outside every result.

## What the field needs next

- M05: record frontal and side views at once on the same speakers and decode both with one front end; the authors' 2007 comparison used different speaker sets [[2]](#ref-2) and the room-camera one no handset distance [[4]](#ref-4) [later].
- M12: fix the stream weight on held-out speakers or from an SNR estimate, and report the gain with its spread over the test speakers.
- M04: record with a hand-held phone, with real motion and noise at its microphone, to test the input-SNR argument.
- M06: report visual-only accuracy of side and frontal features side by side; the 2007 extension gives 24.0% to 26.0% visual-only digit accuracy with no frontal counterpart [[2]](#ref-2).

## Questions for the authors


- What digit accuracy does the audio-visual system reach at each SNR with one weight chosen on held-out speakers?
- What grammar or digit-string constraint did the decoder use?
- How were the 19 test speakers chosen from the 38?

## Appendix: literature search

**M05, multi-view camera input (topic table appended for this review).** Inclusion rule: speech recognisers (visual-only lip reading or audio-visual recognition) that decode video of the lips and report a recognition result, first public before 2004-04, merged by title from the decided prior populations of two topic tables (pose-robust visual features; audio-visual stream fusion and weighting), widened by a title scan of every pre-2004 visual or audio-visual paper in the collection and by every decoder the target cites; each labelled by the camera view it decodes; a view recorded but not decoded does not count; perception, synthesis, tracking-only, corpus-only and speaker-identification papers excluded; versions counted once; dated against 2003-09 (prior before 2003-03, [concurrent] 2003-03 to 2004-03).
Topic table counts: slot-filled 7329 unique studies; keyword matches in 787 unique studies (main text), with one camera view as the usual design in 693.
Design counts, this review: 55 prior decoders; 49 classified, all decoding a frontal face or frontal mouth region; side or profile view decoded: 0; side view recorded but not decoded: 1 [[7]](#ref-7); 6 cited by the target without source text, view unclassified. [concurrent] 8, one with a head-worn boom camera in front of the mouth [[9]](#ref-9), none with a side view. Title-scan papers excluded: 20.
Keyword check (main text, reference lists removed): side, profile, lateral and head-mounted camera terms over 352 papers first public before 2005; 22 with hits, of which the decoders are the target, [[7]](#ref-7), [[8]](#ref-8), and the [concurrent] [[9]](#ref-9) and a robot-mounted camera study.
Usual design: frontal view, 49 of 49 classified prior decoders (confirmed, unique studies).
State of the art: [[2]](#ref-2) [later], same side-face corpus, 39.3% vs 28.4% audio-only digit accuracy at 5 dB (weights optimised a posteriori); nearest independent side-view measure [[4]](#ref-4) [later], profile 37.60% vs frontal 31.42% visual-only WER.
Closest prior design outside the decoder population: [[3]](#ref-3), a headset camera imaging the lip profile, no recognition result.
Read in full for this review: [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9), [[4]](#ref-4), [[2]](#ref-2), [[3]](#ref-3). Earlier reads of this topic table cited, all [later]: [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13), [[14]](#ref-14), [[15]](#ref-15).
Known-item recall (decoders the target cites that are in the collection, its references 3, 4 and 8): 3 of 3, recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Yoshinaga, T., Tamura, S., Iwano, K., Furui, S. “Audio-Visual Speech Recognition Using Lip Movement Extracted from Side-Face Images.” *Auditory-Visual Speech Processing (AVSP 2003)*, 2003, 117-120. <https://www.isca-archive.org/avsp_2003/yoshinaga03_avsp.html> Target; AVSP 2003, St Jorioz, France. [wiki: isca-yoshinaga03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yoshinaga03_avsp/article.md)
2. <a id="ref-2"></a>Iwano, K., Yoshinaga, T., Tamura, S., Furui, S. “Audio-Visual Speech Recognition Using Lip Information Extracted from Side-Face Images.” *EURASIP Journal on Audio, Speech, and Music Processing*, 2007, 2007, 64506. doi:[10.1155/2007/64506](https://doi.org/10.1155/2007/64506). Later; same group and side-face corpus, lip-contour plus motion features. [later]
3. <a id="ref-3"></a>Chen, C. J., Wu, F. Y., Yeh, J. T. “Speech Recognition Aided by Lateral Profile Image.” *US Patent 6,185,529 B1 (filed 1998-09-14)*, 2001. <https://patents.google.com/patent/US6185529B1> Prior; headset camera imaging the lip profile, no recognition result.
4. <a id="ref-4"></a>Lucey, P., Potamianos, G., Sridharan, S. “A Unified Approach to Multi-Pose Audio-Visual ASR.” *Interspeech 2007*, 2007, 650-653. doi:[10.21437/Interspeech.2007-281](https://doi.org/10.21437/Interspeech.2007-281). Later; frontal vs profile visual-only WER, IBM smart-room digits (Table 1). [later] [wiki: isca-lucey07-multipose](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07-multipose/article.md)
5. <a id="ref-5"></a>Potamianos, G., Neti, C. “Stream Confidence Estimation for Audio-Visual Speech Recognition.” *International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 746-749. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; frontal-view stream-weighted AVSR. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
6. <a id="ref-6"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-Visual Speech Recognition Using MCE-Based HMMs and Model-Dependent Stream Weights.” *International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 1023-1026. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Prior; frontal-view multi-stream HMM AVSR, target ref. 8. [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
7. <a id="ref-7"></a>Matthews, I., Bangham, J. A., Cox, S. “Audiovisual Speech Recognition Using Multiscale Nonlinear Image Decomposition.” *International Conference on Spoken Language Processing (ICSLP 1996)*, 1996, 38-41. doi:[10.21437/ICSLP.1996-10](https://doi.org/10.21437/ICSLP.1996-10). Prior; side view recorded, full face decoded (Sec. 4). [wiki: isca-matthews96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews96_icslp/article.md)
8. <a id="ref-8"></a>Duchnowski, P., Meier, U., Waibel, A. “See Me, Hear Me: Integrating Automatic Speech Recognition and Lip-Reading.” *International Conference on Spoken Language Processing (ICSLP 1994)*, 1994, 547-550. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; names head-mounted cameras as earlier practice (Sec. 1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
9. <a id="ref-9"></a>Huang, J., Potamianos, G., Neti, C. “Improving Audio-Visual Speech Recognition with an Infrared Headset.” *Auditory-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/huang03_avsp.html> Concurrent; head-worn boom camera in front of the mouth. [concurrent] [wiki: isca-huang03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-huang03_avsp/article.md)
10. <a id="ref-10"></a>Lucey, P., Potamianos, G., Sridharan, S. “An Extended Pose-Invariant Lipreading System.” *Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/lucey07_avsp.html> Later; frontal, left and right profile views. [later] [wiki: isca-lucey07-pose](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07-pose/article.md)
11. <a id="ref-11"></a>Lucey, P., Sridharan, S., Dean, D. “Continuous Pose-Invariant Lipreading.” *Interspeech 2008*, 2008, 2679-2682. doi:[10.21437/Interspeech.2008-664](https://doi.org/10.21437/Interspeech.2008-664). Later; pose estimator in the visual front end. [later] [wiki: isca-lucey08-poseinv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08-poseinv/article.md)
12. <a id="ref-12"></a>Lucey, P., Potamianos, G., Sridharan, S. “Patch-Based Analysis of Visual Speech from Multiple Views.” *Auditory-Visual Speech Processing (AVSP 2008)*, 2008. <https://www.isca-archive.org/avsp_2008/lucey08_avsp.html> Later; profile views. [later] [wiki: isca-lucey08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_avsp/article.md)
13. <a id="ref-13"></a>Lin, X., Yao, H., Hong, X., Wang, Q. “HIT-AVDB-II: A New Multi-view and Extreme Feature Cases Contained Audio-Visual Database for Biometrics.” *Joint Conference on Information Sciences (JCIS 2008)*, 2008. doi:[10.2991/jcis.2008.61](https://doi.org/10.2991/jcis.2008.61). Later; four-angle corpus, no recognition result. [later] [wiki: doi-10.2991-jcis.2008.61](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.2991-jcis.2008.61/article.md)
14. <a id="ref-14"></a>Petridis, S., Wang, Y., Li, Z., Pantic, M. “End-to-End Multi-View Lipreading.” *British Machine Vision Conference (BMVC 2017)*, 2017. arXiv:[1709.00443](https://arxiv.org/abs/1709.00443). Later; OuluVS2 frontal plus profile. [later] [wiki: arxiv-1709.00443](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.00443/article.md)
15. <a id="ref-15"></a>Kumar, Y., Aggarwal, M., Nawal, P., Satoh, S., Shah, R. R., Zimmermann, R. “Harnessing AI for Speech Reconstruction using Multi-view Silent Video Feed.” *ACM Multimedia 2018*, 2018. arXiv:[1807.00619](https://arxiv.org/abs/1807.00619). Later; multi-view video-to-speech on OuluVS2. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/harnessing-ai-for-speech-reconstruction-using-multi-view-silent-video-feed) [wiki: arxiv-1807.00619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.00619/article.md)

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

- [Audio-Visual Speech Recognition in Challenging Environments](../audio-visual-speech-recognition-in-challenging-environments/) (2003). First audio-visual recognizer tested on office-webcam and moving-car video: vision cut babble-noise error in both, but on real car audio its gain was small and inconsistent.
- [Improving Audio-Visual Speech Recognition with an Infrared Headset](../improving-audio-visual-speech-recognition-with-an-infrared-headset/) (2003). A worn infrared mouth camera cut lip-reading digit error from 31.68% to 22.08% against studio video, but speakers, light and resolution changed too; the authors' later study found it only comparable.
- [Automatic Lips Reading for Audio-Visual Speech Processing and Recognition](../automatic-lips-reading-for-audio-visual-speech-processing-and-recognition/) (2004). No shared measure: 53.8% on its own 10 words with 5 unseen speakers, below 74.5% for an earlier 10-digit lip reader on unseen speakers; its four lip height and width features explain much of the gap.
- [Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition](../efficient-likelihood-computation-in-multi-stream-hmm-based-audio-visual-speech-recognition/) (2004). First audio-visual recognizer to pick visual Gaussians from another stream: 45 instead of 853 per frame at equal WER. Works only when that stream already holds the video features; speed never timed.
- [Mutual Information Based Visual Feature Selection for Lipreading](../mutual-information-based-visual-feature-selection-for-lipreading/) (2004). Level with the best on the IBM studio digit test set (28.88% vs 29.46% WER); ranking DCT coefficients by mutual information helps only for tiny feature sets, where LDA was already preferred.
- [Audio-Visual Continuous Speech Recognition Using a Coupled Hidden Markov Model](../audio-visual-continuous-speech-recognition-using-a-coupled-hidden-markov-model/) (2002). First on its XM2VTS digit split (24.6% error at 0 dB); a 2007 system reached about 5% on the same split and noise. Coupled audio-visual HMMs predate it and are never tested against simpler fusion.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

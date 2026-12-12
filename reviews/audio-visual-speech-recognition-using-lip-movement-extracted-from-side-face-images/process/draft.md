# Audio-Visual Speech Recognition Using Lip Movement Extracted from Side-Face Images

Tomoaki Yoshinaga, Satoshi Tamura, Koji Iwano, Sadaoki Furui. AVSP 2003, St Jorioz, France, pp. 117-120, 2003. [isca-archive.org/avsp_2003/yoshinaga03_avsp.html](https://www.isca-archive.org/avsp_2003/yoshinaga03_avsp.html)

## Verdict

This was the first audio-visual recogniser to decode a side view of the lips, with no shared measure to rank it: on its own Japanese digit corpus it raised speaker-independent accuracy at 5 dB white noise from 26.4% (audio only) to 32.3% [[1]](#ref-1), while all 49 earlier recognisers with a known camera view decoded a frontal view (Appendix); no later work uses this corpus, and the nearest later side-view result, profile lip reading of IBM smart-room digits, trails the frontal view of the same speakers, 37.60% against 31.42% visual-only word error [[2]](#ref-2). The one changed component, a camera about 10 cm from the right cheek standing in for a handset camera (M05), is ahead by design. Front end and recogniser come from the group's earlier frontal system (§1): the paper tests a camera position, not a method. The strongest overreach is "in all the SNR conditions" (§4.3): the audio weight was picked per test condition, and the clean and 20 dB gains of 0.1 and 0.9 points are what such a choice yields on its own<!--calc-->. The handset argument (Abstract) is not measured: no frontal camera on the same speakers, no hand-held recording, no SNR at the handset (§4.1-4.2).

## Against the field, component by component

### M05 Sensors: side-face camera position

**Usual approach:** all 49 classified recognisers first public before 2003-03 decode a frontal face or mouth region (55 earlier decoders, 6 known only by citation; Appendix), as in the stream-weighted recognisers of the time [[3]](#ref-3), [[4]](#ref-4). The paper moves the camera about 10 cm from the right cheek (§4.1), as a phone held to the ear would see the lips (Abstract).

**State of the art:** no later work reports a handset-distance side camera or this corpus; the nearest later measure, from 2007 on IBM smart-room digits, puts profile lip reading at 37.60% visual-only word error against 31.42% frontal for the same speakers [[2]](#ref-2) [later], a 6-point cost of the side view that the target does not measure<!--calc-->.

Matthews et al. recorded "full face, mouth only and a side view" but decoded only the full face [[5]](#ref-5); Duchnowski et al. name head-mounted cameras as an early simplification [[6]](#ref-6). A keyword check of 352 papers first public before 2005 found no earlier side-view decoder (Appendix). The [concurrent] IBM infrared headset also puts the camera on a worn device, but in front of the mouth [[7]](#ref-7).

Verdict: ahead by design. Side views returned from 2007 as profile and multi-view lip reading [later] [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), later as a second view adding 3 points over frontal OuluVS2 lip reading [[12]](#ref-12) or feeding video-to-speech [[13]](#ref-13).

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
| M12 Evaluation | 19 speaker-independent folds, 38 male speakers; audio weight chosen per test condition | Speaker-independent test, fixed or held-out weights | – | standard |
| M13 Device and cost | Fixed DV camera rig; no handset built | Studio cameras | – | not applicable |

## Where the claims outrun the evidence

- **"Improved in all SNR conditions" rests on test-set weights.** The weights "were optimized at each condition" (§4.3, Table 1). With the visual weight at zero the model falls back to the audio models it was tied to (§3.2), so a per-condition best weight cannot lose to audio alone<!--calc-->. The authors' Fig. 4 shows gains "over a wide range of stream weight" (§4.3), which supports the 10 and 5 dB gains; the clean (99.3% to 99.4%) and 20 dB (89.6% to 90.5%) gains are within what the selection alone yields, with no spread reported (Table 1)<!--calc-->.
- **The visual feature mainly signals that the mouth moves.** Two flow variances per frame (§3.1), which the authors say "indicate whether the speaker's mouth is moving or not" (§3.1), show that a side camera gives a speech-activity cue, not that it carries the lip-shape information of a frontal view; the [later] profile cost above [[2]](#ref-2) says it carries less.
- **The onset analysis does not explain the gain.** The 17% lower onset error at 10 and 5 dB (Table 2) is measured against each model's own alignment of the clean utterance, not hand-marked boundaries, and the attribution of the recognition gain to "precise boundary detection" (§4.3) is not tested, for example by decoding with given boundaries.
- **The handset scenario is assumed.** A DV camera at 10 cm (§4.1), 38 male speakers (§4.1) and noise added digitally at equal SNR for both systems (§4.2) leave the claimed input-SNR gain of the handset pose (Abstract) outside every result.

## What the field needs next

- M05: record frontal and side views at once on the same speakers and decode both with one front end, so the cost of the handset view is a number; this exists only for room cameras [[2]](#ref-2) [later].
- M12: fix the stream weight on held-out speakers or from an SNR estimate, and report the gain with its spread over the 19 test speakers.
- M04: record with a hand-held phone, with real motion and ambient noise at the device microphone, to test the input-SNR argument.
- M06: give the side view lip-shape features (contour or appearance) instead of two motion variances, and test them visual-only.

## Questions for the authors

- What digit accuracy does the audio-visual system reach at each SNR with one weight chosen on held-out speakers?
- What grammar or digit-string constraint did the decoder use?
- How were the 19 test speakers chosen from the 38?
- How far could the camera move before the optical-flow features failed?

## Appendix: literature search

**M05, multi-view camera input (topic table appended for this review).** Inclusion rule: speech recognisers (visual-only lip reading or audio-visual recognition) that decode video of the lips and report a recognition result, first public before 2004-04, merged by title from the decided prior populations of two topic tables (pose-robust visual features; audio-visual stream fusion and weighting), widened by a title scan of every pre-2004 visual or audio-visual paper in the collection and by every decoder the target cites; each labelled by the camera view it decodes; a view recorded but not decoded does not count; perception, synthesis, tracking-only, corpus-only and speaker-identification papers excluded; versions counted once; dated against 2003-09 (prior before 2003-03, [concurrent] 2003-03 to 2004-03).
Topic table counts: slot-filled 7329 unique studies; keyword matches in 787 unique studies (main text), with one camera view as the usual design in 693.
Design counts, this review: 55 prior decoders; 49 classified, all decoding a frontal face or frontal mouth region; side or profile view decoded: 0; side view recorded but not decoded: 1 [[5]](#ref-5); 6 cited by the target without source text, view unclassified. [concurrent] 8, one with a head-worn boom camera in front of the mouth [[7]](#ref-7), none with a side view. Title-scan papers excluded: 20.
Keyword check (main text, reference lists removed): side, profile, lateral and head-mounted camera terms over 352 papers first public before 2005; 22 with hits, of which the decoders are the target, [[5]](#ref-5), [[6]](#ref-6), and the [concurrent] [[7]](#ref-7) and a robot-mounted camera study.
Usual design: frontal view, 49 of 49 classified prior decoders (confirmed, unique studies).
State of the art: [[2]](#ref-2) [later], profile 37.60% vs frontal 31.42% visual-only WER.
Read in full for this review: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2). Earlier reads of this topic table cited: [[8]](#ref-8), [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13).
Known-item recall (decoders the target cites that are in the collection, its references 3, 4 and 8): 3 of 3, recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [audio-visual-speech-recognition-using-lip-movement-extracted-from-side-face-images.bib](audio-visual-speech-recognition-using-lip-movement-extracted-from-side-face-images.bib).

1. <a id="ref-1"></a>Yoshinaga, T., Tamura, S., Iwano, K., Furui, S. “Audio-Visual Speech Recognition Using Lip Movement Extracted from Side-Face Images.” *Auditory-Visual Speech Processing (AVSP 2003)*, 2003, 117-120. <https://www.isca-archive.org/avsp_2003/yoshinaga03_avsp.html> Target; AVSP 2003, St Jorioz, France. [wiki: isca-yoshinaga03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-yoshinaga03_avsp/article.md)
2. <a id="ref-2"></a>Lucey, P., Potamianos, G., Sridharan, S. “A Unified Approach to Multi-Pose Audio-Visual ASR.” *Interspeech 2007*, 2007, 650-653. doi:[10.21437/Interspeech.2007-281](https://doi.org/10.21437/Interspeech.2007-281). Later; frontal vs profile visual-only WER, IBM smart-room digits (Table 1). [later] [wiki: isca-lucey07-multipose](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07-multipose/article.md)
3. <a id="ref-3"></a>Potamianos, G., Neti, C. “Stream Confidence Estimation for Audio-Visual Speech Recognition.” *International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 746-749. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; frontal-view stream-weighted AVSR. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
4. <a id="ref-4"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-Visual Speech Recognition Using MCE-Based HMMs and Model-Dependent Stream Weights.” *International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 1023-1026. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Prior; frontal-view multi-stream HMM AVSR, target ref. 8. [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
5. <a id="ref-5"></a>Matthews, I., Bangham, J. A., Cox, S. “Audiovisual Speech Recognition Using Multiscale Nonlinear Image Decomposition.” *International Conference on Spoken Language Processing (ICSLP 1996)*, 1996, 38-41. doi:[10.21437/ICSLP.1996-10](https://doi.org/10.21437/ICSLP.1996-10). Prior; side view recorded, full face decoded (Sec. 4). [wiki: isca-matthews96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews96_icslp/article.md)
6. <a id="ref-6"></a>Duchnowski, P., Meier, U., Waibel, A. “See Me, Hear Me: Integrating Automatic Speech Recognition and Lip-Reading.” *International Conference on Spoken Language Processing (ICSLP 1994)*, 1994, 547-550. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; names head-mounted cameras as earlier practice (Sec. 1). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
7. <a id="ref-7"></a>Huang, J., Potamianos, G., Neti, C. “Improving Audio-Visual Speech Recognition with an Infrared Headset.” *Auditory-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/huang03_avsp.html> Concurrent; head-worn boom camera in front of the mouth. [concurrent] [wiki: isca-huang03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-huang03_avsp/article.md)
8. <a id="ref-8"></a>Lucey, P., Potamianos, G., Sridharan, S. “An Extended Pose-Invariant Lipreading System.” *Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/lucey07_avsp.html> Later; frontal, left and right profile views. [later] [wiki: isca-lucey07-pose](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07-pose/article.md)
9. <a id="ref-9"></a>Lucey, P., Sridharan, S., Dean, D. “Continuous Pose-Invariant Lipreading.” *Interspeech 2008*, 2008, 2679-2682. doi:[10.21437/Interspeech.2008-664](https://doi.org/10.21437/Interspeech.2008-664). Later; pose estimator in the visual front end. [later] [wiki: isca-lucey08-poseinv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08-poseinv/article.md)
10. <a id="ref-10"></a>Lucey, P., Potamianos, G., Sridharan, S. “Patch-Based Analysis of Visual Speech from Multiple Views.” *Auditory-Visual Speech Processing (AVSP 2008)*, 2008. <https://www.isca-archive.org/avsp_2008/lucey08_avsp.html> Later; profile views. [later] [wiki: isca-lucey08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_avsp/article.md)
11. <a id="ref-11"></a>Lin, X., Yao, H., Hong, X., Wang, Q. “HIT-AVDB-II: A New Multi-view and Extreme Feature Cases Contained Audio-Visual Database for Biometrics.” *Joint Conference on Information Sciences (JCIS 2008)*, 2008. doi:[10.2991/jcis.2008.61](https://doi.org/10.2991/jcis.2008.61). Later; four-angle corpus, no recognition result. [later] [wiki: doi-10.2991-jcis.2008.61](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.2991-jcis.2008.61/article.md)
12. <a id="ref-12"></a>Petridis, S., Wang, Y., Li, Z., Pantic, M. “End-to-End Multi-View Lipreading.” *British Machine Vision Conference (BMVC 2017)*, 2017. arXiv:[1709.00443](https://arxiv.org/abs/1709.00443). Later; OuluVS2 frontal plus profile. [later] [wiki: arxiv-1709.00443](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.00443/article.md)
13. <a id="ref-13"></a>Kumar, Y., Aggarwal, M., Nawal, P., Satoh, S., Shah, R. R., Zimmermann, R. “Harnessing AI for Speech Reconstruction using Multi-view Silent Video Feed.” *ACM Multimedia 2018*, 2018. arXiv:[1807.00619](https://arxiv.org/abs/1807.00619). Later; multi-view video-to-speech on OuluVS2. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/harnessing-ai-for-speech-reconstruction-using-multi-view-silent-video-feed) [wiki: arxiv-1807.00619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.00619/article.md)

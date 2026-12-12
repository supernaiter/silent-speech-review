# An Investigation Into Features For Multi-View Lipreading

Adrian Pass, Jianguo Zhang, Darryl Stewart. 2010 17th IEEE International Conference on Image Processing (ICIP), 2010, pp. 2417-2420. [doi:10.1109/ICIP.2010.5650963](https://doi.org/10.1109/ICIP.2010.5650963)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read digit strings aloud, two speakers | Read speech |  | ● Standard (Voiced speech; audio recorded by the camera microphones.) |
| M02 Teacher signal | Digit labels; boundaries from audio forced alignment | Class labels |  | ● Standard (Audio HMMs trained on TIDIGITS give the segment boundaries.) |
| M03 Train / calibrate | Per-speaker HMMs, frontal data only | Training on the test view |  | ● Standard (No training data from non-frontal angles.) |
| M04 Use-time act | Offline isolated digits, audio-derived boundaries | Offline recognition |  | ● Standard (Visual-only test segmented with the acoustic channel.) |
| M05 Sensing | Two cameras; ten angles, 0-90 degrees in 10-degree steps | One frontal view, of 76 | 65 of 76 | ▲ Ahead (No earlier decoder reported more than three poses; an earlier four-view corpus gave no result; two speakers.) |
| M06 Decoding | 16x16 DCT with Tri, Even or cross-pose mask; word HMMs | No pose handling, of 76 | 62 of 76 | ▲ Ahead (First cross-pose coefficient criterion; compared at four angles, best only at 60 and 90 degrees; mask shape guided by the test speakers' 0 and 90 degree data.) |
| M07 Runtime aids | Ten-digit closed vocabulary, no language model | Closed vocabulary |  | ● Standard (Isolated digits.) |
| M08 Output | One of ten digit words | Word labels |  | ● Standard (No sub-word units.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted digit strings | Prompted transcripts |  | ● Standard (Two fixed digit strings per recording.) |
| M12 Evaluation | Speaker dependent, two speakers averaged; WER only | Fixed partition, one figure per system |  | ● Standard (No per-speaker results or spread; mask size picked per curve on test results.) |
| M13 Hardware & limits | Not reported | Not reported |  | ✕ Not reported (No hardware or cost figures.) |

</details>

## Verdict

The profile result has no shared measure, then or now: frontal-trained, speaker-dependent digit models reached 22.78% WER at 90° with the cross-pose mask against 45.56% with energy-based selection on the authors' own two-speaker corpus [[1]](#ref-1), while the closest earlier frontal-trained profile test (38 subjects, multi-speaker connected digits) went from 81.65% to 51.09% WER with a learned projection [[2]](#ref-2), and the nearest later one gives 58.3% word accuracy at 90° on 20 other speakers [[3]](#ref-3) [later]. What was first is the test grid: an error curve over ten head-pose angles, where no earlier decoder had reported more than three poses (Appendix). The coefficient-selection rule, used by none of 76 earlier decoders (Appendix), is also ahead, but it was compared at only four angles and wins only at 60° and 90° (Sec. 4.2). Its mask shape was chosen from a variance map computed on the same 0° and 90° recordings that later form the profile test (Sec. 2; Sec. 3.4), so the 50% profile gain is not an independent check<!--calc-->; the 60° win is the cleaner evidence. With two speakers and no per-speaker figures (Sec. 3.4), the effect on an unseen speaker is untested.

## Against the field, component by component

### M05 Sensors: number of camera views tested

**Usual approach:** 65 of 76 earlier lip-reading decoders tested one frontal view; the other 11 tested a profile or 45° view, and none more than three poses (Appendix). The paper records two speakers at ten angles from 0° to 90° in 10° steps, every pair of angles captured simultaneously (Sec. 3.1).

**State of the art:** Before the paper, three views were tested in 2007 with the left profile a mirror of the right [[4]](#ref-4), and three real poses on CUAVE in 2008 [[5]](#ref-5); the same group planned ±30°, ±60° and ±90° as future work (Sec. 5 of [[2]](#ref-2)). An earlier corpus already held four simultaneous views at 0°, 30°, 60° and 90° from 30 speakers (2008) [[6]](#ref-6), cited by the paper (Sec. 3), but reported no recognition result. Later corpora are larger but coarser: 20 speakers at three lateral angles (2011) [[3]](#ref-3) [later], then OuluVS2, five views and 52 speakers (2017) [[7]](#ref-7) [later], used by later multi-view work [[8]](#ref-8) [later].

The authors' claim to the first closely spaced sweep (Abstract) holds for reported error curves: none of the 76 earlier decoders tested four or more angles (Appendix); the curve covers the energy-based mask only (Fig. 6). The corpus is small, two speakers and 3600 digits (Sec. 3.1), distributed on request (Sec. 3). Verdict: ahead, by design, repeated over two speakers only.

### M06 Processing: pose-robust DCT coefficient selection

**Usual approach:** 62 of 76 earlier decoders used frontal-view features with no head-pose handling; the other 14 used per-view systems or pose estimation (6), cross-view projection (3), profile-only features (2), stereo 3D lip shape (2) or an even-column DCT mask (1) (Appendix). The paper keeps the DCT coefficients whose frontal-minus-profile difference varies least, approximated by the first two even columns (Sec. 2; Sec. 3.3).

**State of the art:** The best earlier frontal-trained profile test reached 51.09% WER with a projection that needs the pose to pick the transform (2007) [[2]](#ref-2); the best later one reaches 58.3% word accuracy at 90°, 20.0% without projection, on 20 speakers (2011) [[3]](#ref-3) [later]. Neither uses the paper's speaker-dependent isolated-digit protocol, so 22.78% is not ranked against them.

None of the 76 earlier decoders selects coefficients by a cross-pose criterion (Appendix). The closest, the even-column mask [[9]](#ref-9), targets small tracking errors; the paper finds it best at 0° and shows where it fails: at 90°, one extra horizontal coefficient raises WER from 33.06% to 40.56% (Sec. 4.2). The 50% figure compares the best size of each mask, but MCPVa lies below Tri at every size at 90° (Fig. 7), so size selection does not create the gain; with 360 test digits per angle, an unpaired binomial approximation puts the standard error of the 22.78-point difference near 3.4 points<!--calc-->. It avoids a pose estimate only as a fixed profile mask: Even is better at 0° and at most sizes at 30° (Fig. 7), and dynamic selection, the authors' remedy (Sec. 4.2), would need pose again<!--calc-->. Verdict: ahead, by design; the authors themselves conclude that no single mask suits all angles (Sec. 4.2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read digit strings aloud, two speakers | Read speech | – | standard |
| M02 Training-only supervision | Digit labels; boundaries from audio forced alignment | Class labels | – | standard |
| M03 Training and adaptation | Per-speaker HMMs, frontal data only | Training on the test view | – | standard |
| M04 Use-time action | Offline isolated digits, audio-derived boundaries | Offline recognition | – | standard |
| M05 Sensors | Two cameras; ten angles, 0-90 degrees in 10-degree steps | One frontal view, of 76 (65) | – | ahead |
| M06 Processing and decoding | 16x16 DCT with Tri, Even or cross-pose mask; word HMMs | No pose handling, of 76 (62) | – | ahead |
| M07 Lexicon and LM | Ten-digit closed vocabulary, no language model | Closed vocabulary | – | standard |
| M08 Output | One of ten digit words | Word labels | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted digit strings | Prompted transcripts | – | standard |
| M12 Evaluation | Speaker dependent, two speakers averaged; WER only | Fixed partition, one figure per system | – | standard |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- **The profile test guided the mask.** The variance map was computed on the 0° and 90° recordings (Sec. 2, Fig. 1), and all 90° data then form the profile test (Sec. 3.4). The tested mask is a coarse two-column approximation (Sec. 3.3) and no labels enter it, but the headline 50% (Abstract) is not an independent check; the 60° result (Fig. 7) is, and gets no number in the text.
- **A profile mask, not a pose-invariant one.** The Even mask is best at 0°; as the authors concede, no selection suits all angles (Sec. 4.2).
- **Visual-only test segmented by audio.** Digit boundaries come from audio forced alignment and are applied to the video (Sec. 3.2).

## What the field needs next

- M06: fit the cross-pose mask on some speakers or angles and test on others, for example fit on 0° and 60° and test at 90°.
- M05: the ten-angle sweep with tens of speakers and speaker-independent splits; OuluVS2 later supplied five angles [[7]](#ref-7) [later].

## Questions for the authors

- What are the per-speaker WERs for each mask at 60° and 90°?
- Was the variance map of Fig. 1 computed from both speakers, including the frames later used for the 90° test?

## Appendix: literature search

**M06, pose-robust-visual-features.** Inclusion rule: machine lip-reading recognisers (visual-only or audio-visual) that report a recognition result, first public before 2010-03, from one filtered population (title-merged candidates whose record names a camera modality and lip reading, speechreading, visual or audio-visual speech recognition, visemes or a lip-reading corpus; recognisers found by a whole-collection head-pose keyword scan; every decoder the target cites), each labelled by how its features or models handle head pose. Perception, synthesis, tracking-only, corpus-only and survey papers are excluded; decoders the target cites with no source text are labelled from the target's description (Sec. 1).

- Counts: 7,345 unique studies slot-filled for this component; 358 title-merged candidates matching the lip-reading population pattern (keyword matches, unique studies), plus 2 recognisers from the head-pose keyword scan and 10 decoders cited by the target with no source text; 76 prior, 11 [concurrent], 56 [later] decoders, 226 excluded (non-decoders and corpus papers with no recognition result), dated against 2010-09 (prior before 2010-03, [concurrent] 2010-03 to 2011-03).
- Design labels over the 76 prior decoders (confirmed, unique studies): no pose handling 62; separate per-view systems or a pose-estimating front end 6; cross-view feature projection 3; profile-only features 2; stereo 3D lip shape 2; even-column DCT mask 1; coefficient selection by a cross-pose criterion 0.
- Head-pose keyword scan over pre-2011 studies with a lip-reading term: 54 keyword matches, each read at the matching passage; 2 recognisers added, 0 with a cross-pose selection criterion. Known-item recall 1.0 (2 of 2 cited works present in the collection).
- Read at the deciding passages: [[9]](#ref-9), [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[10]](#ref-10) (prior); [[3]](#ref-3) ([later]).

**M05, multi-view-camera-input.** Inclusion rule of the topic table: decoders of talking-face video (lip reading, visual speech recognition, video-to-speech) counted by multi-view input, non-frontal poses or OuluVS2 use; 787 unique studies with keyword matches over all years, of which 693 name no multi-view input (mention count, upper bound). For this review the same 76 prior decoders as above are labelled by the views they test (confirmed, unique studies): one frontal view 65; profile only 2; two views 7; three views 2; four or more angles 0; the four-view corpus [[6]](#ref-6) reports no recognition result and is excluded. Known-item recall 1.0. Read at the deciding passages: [[4]](#ref-4), [[2]](#ref-2), [[5]](#ref-5), [[10]](#ref-10), [[6]](#ref-6) (prior); [[3]](#ref-3), [[7]](#ref-7), [[8]](#ref-8) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Pass, A., Zhang, J., Stewart, D. “An Investigation Into Features For Multi-View Lipreading.” *2010 17th IEEE International Conference on Image Processing (ICIP)*, 2010, 2417-2420. doi:[10.1109/ICIP.2010.5650963](https://doi.org/10.1109/ICIP.2010.5650963). Target. [wiki: doi-10.1109-icip.2010.5650963](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icip.2010.5650963/article.md)
2. <a id="ref-2"></a>Lucey, P., Potamianos, G., Sridharan, S. “A Unified Approach to Multi-Pose Audio-Visual ASR.” *Proc. Interspeech 2007*, 2007, 650-653. doi:[10.21437/Interspeech.2007-281](https://doi.org/10.21437/Interspeech.2007-281). Prior; frontal-trained models tested on profile views with and without a linear-regression projection, IBM smart room, 38 subjects. [wiki: isca-lucey07-multipose](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07-multipose/article.md) [wiki: isca-lucey07_poseinv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07_poseinv/article.md)
3. <a id="ref-3"></a>Estellers, V., Thiran, J. “Multipose Audio-Visual Speech Recognition.” *Proc. 19th European Signal Processing Conference (EUSIPCO 2011)*, 2011, 1065-1069. doi:[10.5281/zenodo.42298](https://doi.org/10.5281/zenodo.42298). Later; frontal camera plus a second camera at 30, 60 and 90 degrees, 20 speakers. [later] [wiki: doi-10.5281-zenodo.42298](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5281-zenodo.42298/article.md)
4. <a id="ref-4"></a>Lucey, P., Potamianos, G., Sridharan, S. “An Extended Pose-Invariant Lipreading System.” *Proc. Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/lucey07_avsp.html> Prior; frontal, left- and right-profile views. [wiki: isca-lucey07-pose](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07-pose/article.md) [wiki: isca-lucey07-poseinv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07-poseinv/article.md) [wiki: isca-lucey07-poselip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07-poselip/article.md)
5. <a id="ref-5"></a>Lucey, P., Sridharan, S., Dean, D. “Continuous Pose-Invariant Lipreading.” *Proc. Interspeech 2008*, 2008, 2679-2682. doi:[10.21437/Interspeech.2008-664](https://doi.org/10.21437/Interspeech.2008-664). Prior; pose estimator in the visual front end, CUAVE. [wiki: isca-lucey08-poseinv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08-poseinv/article.md) [wiki: isca-lucey08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_interspeech/article.md) [wiki: isca-lucey08_poselip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_poselip/article.md)
6. <a id="ref-6"></a>Lin, X., Yao, H., Hong, X., Wang, Q. “HIT-AVDB-II: A New Multi-view and Extreme Feature Cases Contained Audio-Visual Database for Biometrics.” *Proc. 11th Joint Conference on Information Sciences (JCIS 2008)*, 2008. doi:[10.2991/jcis.2008.61](https://doi.org/10.2991/jcis.2008.61). Prior; four simultaneous views at 0, 30, 60 and 90 degrees, 30 speakers, no recognition result. [wiki: doi-10.2991-jcis.2008.61](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.2991-jcis.2008.61/article.md)
7. <a id="ref-7"></a>Petridis, S., Wang, Y., Li, Z., Pantic, M. “End-to-End Multi-View Lipreading.” *Proceedings of the British Machine Vision Conference (BMVC)*, 2017. doi:[10.5244/C.31.161](https://doi.org/10.5244/C.31.161). arXiv:[1709.00443](https://arxiv.org/abs/1709.00443). Later; OuluVS2, five views between 0 and 90 degrees. [later] [wiki: arxiv-1709.00443](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.00443/article.md)
8. <a id="ref-8"></a>Kumar, Y., Aggarwal, M., Nawal, P., Satoh, S., Shah, R. R., Zimmermann, R. “Harnessing AI for Speech Reconstruction using Multi-view Silent Video Feed.” *Proceedings of the 26th ACM International Conference on Multimedia (MM '18)*, 2018, 1976-1983. doi:[10.1145/3240508.3241911](https://doi.org/10.1145/3240508.3241911). arXiv:[1807.00619](https://arxiv.org/abs/1807.00619). Later; multi-view speech reconstruction on OuluVS2. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/harnessing-ai-for-speech-reconstruction-using-multi-view-silent-video-feed) [wiki: arxiv-1807.00619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.00619/article.md)
9. <a id="ref-9"></a>Potamianos, G., Scanlon, P. “Exploiting lower face symmetry in appearance-based automatic speechreading.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005, 79-84. <https://www.isca-archive.org/avsp_2005/potamianos05_avsp.html> Prior; even-column DCT selection forcing lateral symmetry. [wiki: isca-potamianos05-sym](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos05-sym/article.md) [wiki: isca-potamianos05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos05_avsp/article.md)
10. <a id="ref-10"></a>Lucey, P., Potamianos, G., Sridharan, S. “Patch-Based Analysis of Visual Speech from Multiple Views.” *Proc. Auditory-Visual Speech Processing (AVSP 2008)*, 2008. <https://www.isca-archive.org/avsp_2008/lucey08_avsp.html> Prior; frontal and profile views. [wiki: isca-lucey08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_avsp/article.md)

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
- [`components/M06/pose-robust-visual-features.csv`](../../components/M06/pose-robust-visual-features.csv): M06 topic "pose-robust-visual-features", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Study of Influence of Word Lip Reading by Change of Frame Rate](../a-study-of-influence-of-word-lip-reading-by-change-of-frame-rate/) (2010). No shared measure: 94.6% on its own 25-word Japanese corpus with 60 fps video, 90% or more at matched rates down to 10 fps; its claim that test frame rate matters more may stem from the matcher.
- [Evaluation of a Silent Speech Interface Based on Magnetic Sensing](../evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing/) (2010). PMA sensing and velocity-only HMM features are standard; one speaker spoke aloud, pooled sessions were re-split at random, and endpoints came from audio.
- [Improving Visual Features for Lip-reading](../improving-visual-features-for-lip-reading/) (2010). No earlier result on its 12-speaker corpus to compare with: 0.44 speaker-independent viseme accuracy against 0.78 for audio. Its feature steps follow earlier IBM work; AAM over DCT is contested.
- [Investigating the role of the Lombard reflex in visual and audiovisual speech recognition](../investigating-the-role-of-the-lombard-reflex-in-visual-and-audiovisual-speech-recognition/) (2010). No shared measure: a two-speaker study finding that Lombard speech hurts lip reading, after a 2001 Lombard test and not borne out on 54 speakers; its fusion loses to audio on clean speech.
- [Real-time audio-visual voice activity detection for speech recognition in noisy environments](../real-time-audio-visual-voice-activity-detection-for-speech-recognition-in-noisy-environments/) (2010). No shared measure: a live lip-motion gate for speech recognition that matched its audio-only detector in mall noise and lost 8 points in office noise; the detector itself is never scored.
- [Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition](../adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn/) (2009). Uncertainty-compensated fusion is standard: the authors' own 2006 design, after confidence-driven local weights; over per-SNR tuned weights it adds 2.3 or 0.6 WACC points.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

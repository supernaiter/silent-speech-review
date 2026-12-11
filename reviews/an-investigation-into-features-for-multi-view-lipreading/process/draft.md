# An Investigation Into Features For Multi-View Lipreading

Adrian Pass, Jianguo Zhang, Darryl Stewart. 2010 17th IEEE International Conference on Image Processing (ICIP), 2010, pp. 2417-2420. [doi:10.1109/ICIP.2010.5650963](https://doi.org/10.1109/ICIP.2010.5650963)

## Verdict

At publication this was the first lip-reading error curve over ten head-pose angles (Appendix): frontal-trained, speaker-dependent digit models reached 22.78% WER on profile video with the cross-pose mask against 45.56% with energy-based selection [[1]](#ref-1), while the closest earlier frontal-trained profile test (38 subjects, multi-speaker connected digits) needed a learned cross-view projection to go from 81.65% to 51.09% WER [[2]](#ref-2). No later work reports on this corpus; the nearest later test, on 20 other speakers, gives 58.3% word accuracy at 90° after projection [[3]](#ref-3) [later], so there is no shared measure today. Two components are ahead: the ten-angle sweep (no earlier decoder tested more than three views) and the coefficient-selection rule, used by none of 86 earlier decoders and free of a pose estimate at test (Appendix; Sec. 1). The profile gain holds at every mask size in Fig. 7, but the mask was fitted to the 0° and 90° recordings of the two speakers who also supply the 90° test (Sec. 2), so the 50% figure is in-sample and the 60° win is the cleaner evidence. With two speakers and no per-speaker figures (Sec. 3.4), the effect on an unseen speaker is untested.

## Against the field, component by component

### M05 Sensors: number of camera views tested

**Usual approach:** 75 of 86 earlier lip-reading decoders tested one frontal view; the other 11 tested a profile or 45° view, and none more than three views (frontal, left and right profile) [[4]](#ref-4) (Appendix). The paper records two speakers at ten angles from 0° to 90° in 10° steps, every pair of angles captured simultaneously (Sec. 3.1).

**State of the art:** Before the paper, the widest pose test was three views (2007) [[4]](#ref-4), whose authors named ±30° and ±60° as the next step (Sec. 5). Later corpora are larger but coarser: 20 speakers at 30°, 60° and 90° (2011) [[3]](#ref-3) [later], then OuluVS2 with five views and 52 speakers (2017) [[5]](#ref-5) [later], the public basis of later multi-view work [[6]](#ref-6) [later].

The authors' claim to the first closely spaced sweep (Abstract) holds: none of the 86 earlier decoders tested four or more angles (Appendix). The finer grid shows where energy-based features break: from 30° to 70° the smallest feature vector wins (Sec. 4.1). The corpus is small, two speakers and 3600 digits (Sec. 3.1), distributed on request (Sec. 3). Verdict: ahead, by design, repeated over two speakers only.

### M06 Processing: pose-robust DCT coefficient selection

**Usual approach:** 72 of 86 earlier decoders used frontal-view features with no head-pose handling; the other 14 used per-view systems or pose estimation (6), cross-view projection (3), profile-only features (2), stereo 3D lip shape (2) or an even-column DCT mask (1) (Appendix). The paper keeps the DCT coefficients whose frontal-minus-profile difference varies least (Sec. 2), approximated by the first two even columns (Sec. 3.3).

**State of the art:** The best earlier frontal-trained profile test reached 51.09% WER with a projection that needs the pose to pick the transform (2007) [[2]](#ref-2); the best later one reaches 58.3% word accuracy at 90°, 20.0% without projection, on 20 speakers (2011) [[3]](#ref-3) [later]. Neither uses the paper's speaker-dependent isolated-digit protocol, so 22.78% is not ranked against them.

None of the 86 earlier decoders selects coefficients by a cross-pose criterion (Appendix). The closest, the even-column mask [[7]](#ref-7), targets small tracking errors; the paper finds it best at 0° and shows where it fails: at 90°, one extra horizontal coefficient raises WER from 33.06% to 40.56% (Sec. 4.2). The 50% figure compares the best size of each mask, but MCPVa lies below Tri at every size at 90° (Fig. 7), so size selection does not create the gain; with 360 test digits per angle, the standard error of the 22.78-point difference is about 3.4 points<!--calc-->. Verdict: ahead, by design; the authors themselves conclude that no single mask suits all angles (Sec. 4.2).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read digit strings aloud, two speakers | Read speech | – | standard |
| M02 Training-only supervision | Digit labels; boundaries from audio forced alignment | Class labels | – | standard |
| M03 Training and adaptation | Per-speaker HMMs, frontal data only | Training on the test view | – | standard |
| M04 Use-time action | Offline isolated digits, audio-derived boundaries | Offline recognition | – | standard |
| M05 Sensors | Two cameras; ten angles, 0-90 degrees in 10-degree steps | One frontal view, of 86 (75) | – | ahead |
| M06 Processing and decoding | 16x16 DCT with Tri, Even or cross-pose mask; word HMMs | No pose handling, of 86 (72) | – | ahead |
| M07 Lexicon and LM | Ten-digit closed vocabulary, no language model | Closed vocabulary | – | standard |
| M08 Output | One of ten digit words | Word labels | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted digit strings | Prompted transcripts | – | standard |
| M12 Evaluation | Speaker dependent, two speakers averaged; WER only | Fixed partition, one figure per system | – | standard |
| M13 Device and cost | Not reported | Not reported | – | not reported |

## Where the claims outrun the evidence

- **The profile test shaped the mask.** The cross-pose variance was computed on the 0° and 90° recordings (Sec. 2, Fig. 1), and all 90° data then form the profile test (Sec. 3.4). No labels enter the mask, but the headline 50% (Abstract) is measured where the mask was fitted; the 60° result (Fig. 7) is the out-of-sample check and gets no number in the text.
- **A profile mask, not a pose-invariant one.** The Even mask is best at 0°; as the authors concede, no selection suits all angles (Sec. 4.2).
- **Two speakers, averaged.** Results are averaged over two speaker-dependent models (Sec. 3.4) with no per-speaker WER; the abstract states the 50% gain without that condition.
- **Visual-only test segmented by audio.** Digit boundaries come from audio forced alignment and are applied to the video (Sec. 3.2).

## What the field needs next

- M06: fit the cross-pose mask on some speakers or angles and test on others, for example fit on 0° and 60° and test at 90°.
- M05: the ten-angle sweep with tens of speakers and speaker-independent splits; OuluVS2 later supplied five angles [[5]](#ref-5) [later].
- M06: the fixed mask against a cross-view projection [[2]](#ref-2) on one frontal-trained protocol, with estimated rather than known pose.

## Questions for the authors

- What are the per-speaker WERs for each mask at 60° and 90°?
- Was the variance map of Fig. 1 computed from both speakers, including the frames later used for the 90° test?
- On which data were the 4-state, 2-mixture HMMs chosen as "optimal during preliminary testing" (Sec. 3.4)?

## Appendix: literature search

**M06, pose-robust-visual-features.** Inclusion rule: machine lip-reading recognisers (visual-only or audio-visual) that report a recognition result, first public before 2010-03, from one filtered population (title-merged candidates whose record names a camera modality and lip reading, speechreading, visual or audio-visual speech recognition, visemes or a lip-reading corpus; recognisers found by a whole-collection head-pose keyword scan; every decoder the target cites), each labelled by how its features or models handle head pose. Perception, synthesis, tracking-only, corpus-only and survey papers are excluded; decoders the target cites with no source text are labelled from the target's description (Sec. 1).

- Counts: 7,345 unique studies slot-filled for this component; 358 title-merged candidates matching the lip-reading population pattern (keyword matches, unique studies), plus 2 recognisers from the head-pose keyword scan and 10 decoders cited by the target with no source text; 86 prior, 11 [concurrent], 56 [later] decoders, 216 excluded, dated against 2010-09 (prior before 2010-03, [concurrent] 2010-03 to 2011-03).
- Design labels over the 86 prior decoders (confirmed, unique studies): no pose handling 72; separate per-view systems or a pose-estimating front end 6; cross-view feature projection 3; profile-only features 2; stereo 3D lip shape 2; even-column DCT mask 1; coefficient selection by a cross-pose criterion 0.
- Head-pose keyword scan over pre-2011 studies with a lip-reading term: 54 keyword matches, each read at the matching passage; 2 recognisers added, 0 with a cross-pose selection criterion. Known-item recall 1.0 (2 of 2 cited works present in the collection).
- Read at the deciding passages: [[7]](#ref-7), [[2]](#ref-2), [[4]](#ref-4), [[8]](#ref-8), [[9]](#ref-9) (prior); [[3]](#ref-3) ([later]).

**M05, multi-view-camera-input.** Inclusion rule of the topic table: decoders of talking-face video (lip reading, visual speech recognition, video-to-speech) counted by multi-view input, non-frontal poses or OuluVS2 use; 787 unique studies with keyword matches over all years, of which 693 name no multi-view input (mention count, upper bound). For this review the same 86 prior decoders as above are labelled by the views they test (confirmed, unique studies): one frontal view 75; profile only 2; two views 7; three views 2; four or more angles 0. Known-item recall 1.0. Read at the deciding passages: [[4]](#ref-4), [[2]](#ref-2), [[8]](#ref-8), [[9]](#ref-9) (prior); [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [an-investigation-into-features-for-multi-view-lipreading.bib](an-investigation-into-features-for-multi-view-lipreading.bib).

1. <a id="ref-1"></a>Pass, A., Zhang, J., Stewart, D. “An Investigation Into Features For Multi-View Lipreading.” *2010 17th IEEE International Conference on Image Processing (ICIP)*, 2010, 2417-2420. doi:[10.1109/ICIP.2010.5650963](https://doi.org/10.1109/ICIP.2010.5650963). Target. [wiki: doi-10.1109-icip.2010.5650963](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icip.2010.5650963/article.md)
2. <a id="ref-2"></a>Lucey, P., Potamianos, G., Sridharan, S. “A Unified Approach to Multi-Pose Audio-Visual ASR.” *Proc. Interspeech 2007*, 2007, 650-653. doi:[10.21437/Interspeech.2007-281](https://doi.org/10.21437/Interspeech.2007-281). Prior; frontal-trained models tested on profile views with and without a linear-regression projection, IBM smart room, 38 subjects. [wiki: isca-lucey07-multipose](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07-multipose/article.md) [wiki: isca-lucey07_poseinv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07_poseinv/article.md)
3. <a id="ref-3"></a>Estellers, V., Thiran, J. “Multipose Audio-Visual Speech Recognition.” *Proc. 19th European Signal Processing Conference (EUSIPCO 2011)*, 2011, 1065-1069. doi:[10.5281/zenodo.42298](https://doi.org/10.5281/zenodo.42298). Later; frontal camera plus a second camera at 30, 60 and 90 degrees, 20 speakers. [later] [wiki: doi-10.5281-zenodo.42298](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5281-zenodo.42298/article.md)
4. <a id="ref-4"></a>Lucey, P., Potamianos, G., Sridharan, S. “An Extended Pose-Invariant Lipreading System.” *Proc. Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/lucey07_avsp.html> Prior; frontal, left- and right-profile views. [wiki: isca-lucey07-pose](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07-pose/article.md) [wiki: isca-lucey07-poseinv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07-poseinv/article.md) [wiki: isca-lucey07-poselip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey07-poselip/article.md)
5. <a id="ref-5"></a>Petridis, S., Wang, Y., Li, Z., Pantic, M. “End-to-End Multi-View Lipreading.” *Proceedings of the British Machine Vision Conference (BMVC)*, 2017. doi:[10.5244/C.31.161](https://doi.org/10.5244/C.31.161). arXiv:[1709.00443](https://arxiv.org/abs/1709.00443). Later; OuluVS2, five views between 0 and 90 degrees. [later] [wiki: arxiv-1709.00443](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.00443/article.md)
6. <a id="ref-6"></a>Kumar, Y., Aggarwal, M., Nawal, P., Satoh, S., Shah, R. R., Zimmermann, R. “Harnessing AI for Speech Reconstruction using Multi-view Silent Video Feed.” *Proceedings of the 26th ACM International Conference on Multimedia (MM '18)*, 2018, 1976-1983. doi:[10.1145/3240508.3241911](https://doi.org/10.1145/3240508.3241911). arXiv:[1807.00619](https://arxiv.org/abs/1807.00619). Later; multi-view speech reconstruction on OuluVS2. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/harnessing-ai-for-speech-reconstruction-using-multi-view-silent-video-feed) [wiki: arxiv-1807.00619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1807.00619/article.md)
7. <a id="ref-7"></a>Potamianos, G., Scanlon, P. “Exploiting lower face symmetry in appearance-based automatic speechreading.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005, 79-84. <https://www.isca-archive.org/avsp_2005/potamianos05_avsp.html> Prior; even-column DCT selection forcing lateral symmetry. [wiki: isca-potamianos05-sym](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos05-sym/article.md) [wiki: isca-potamianos05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos05_avsp/article.md)
8. <a id="ref-8"></a>Lucey, P., Sridharan, S., Dean, D. “Continuous Pose-Invariant Lipreading.” *Proc. Interspeech 2008*, 2008, 2679-2682. doi:[10.21437/Interspeech.2008-664](https://doi.org/10.21437/Interspeech.2008-664). Prior; pose estimator in the visual front end, CUAVE. [wiki: isca-lucey08-poseinv](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08-poseinv/article.md) [wiki: isca-lucey08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_interspeech/article.md) [wiki: isca-lucey08_poselip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_poselip/article.md)
9. <a id="ref-9"></a>Lucey, P., Potamianos, G., Sridharan, S. “Patch-Based Analysis of Visual Speech from Multiple Views.” *Proc. Auditory-Visual Speech Processing (AVSP 2008)*, 2008. <https://www.isca-archive.org/avsp_2008/lucey08_avsp.html> Prior; frontal and profile views. [wiki: isca-lucey08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey08_avsp/article.md)

# Real-time audio-visual voice activity detection for speech recognition in noisy environments

Carlos T. Ishi, Miki Sato, Norihiro Hagita, Shihong Lao. AVSP 2010 (International Conference on Auditory-Visual Speech Processing), Hakone, 2010, paper P5. [ISCA Archive](https://www.isca-archive.org/avsp_2010/ishi10_avsp.html)

## Verdict

There is no shared measure to rank this system on: its keyword accuracy, around 75% with the audio-visual detector at 65 dBA, level with its own audio-only detector, and around 82% against 90% at 50 dBA [[1]](#ref-1), has no earlier counterpart, since the closest earlier live system reported only 95% lip-movement detection and 99.3% interworking success [[2]](#ref-2); today the best visual detector reaches 92.2% frame accuracy on held-out GRID speakers [[3]](#ref-3) [later], a measure this paper does not report (Sec. 3.2). Its one changed component, a thresholded lip-height derivative gating the acoustic detector of a live recogniser (M06), is standard: Lee et al. built the same kind of gate in 2007 [[2]](#ref-2). The evaluation (M12) is behind: four of seven earlier detectors with a labelled evaluation were scored against reference speech labels (Appendix), the best over 11 speakers held out in turn in clean speech and four noise conditions [[4]](#ref-4), while this paper scores only downstream keyword accuracy for four speakers. That gap undoes the paper's two readings of its figure (Sec. 3.2), that the 50 dBA loss comes from utterances with little lip motion and that the audio-visual detector does better at 65 dBA. The authors themselves conclude that the data show no clear improvement and expect the gain in speech-like noise (Sec. 4), the motivating condition (Sec. 1), which is not tested.

## Against the field, component by component

### M06 Processing: visual gate on the acoustic speech detector

**Usual approach:** Of 11 earlier visual or audio-visual speech activity detectors, 8 with a labelled design (Appendix), 4 fuse audio and visual features or decisions offline [[4]](#ref-4); 2 are visual-only [[5]](#ref-5), [[6]](#ref-6); 1 drives source separation; and 1, Lee et al., lets a lip-movement check decide whether a running recogniser's detector passes audio on [[2]](#ref-2). This paper takes Lee et al.'s route without citing it (its references 5 to 9).

**State of the art:** The best visual detector (2019), a CNN with a unidirectional LSTM, reaches 92.2% frame accuracy on GRID with 2 held-out test speakers [[3]](#ref-3) [later]; with no detector accuracy reported here (Secs. 3.1-3.2), the gap is open, then and now.

Over Lee et al. it adds a landmark lip-height measure, a stated latency (around 700 ms visual; Sec. 2) and a test in played mall noise. Its fixed threshold of 0.004 is the simplest decision of its time; Rivet et al. threshold a lip-motion measure on a corpus recorded for lip motion during silence and report 90% correct silence detection at 5% false detection [[5]](#ref-5). The authors concede both failure modes: utterances with little lip motion are missed (/izakayasaN/, Fig. 6b) and tracker jumps fire the detector in silence (Sec. 3.2). The result credits no gain to the gate: level at 65 dBA, 8 points lost at 50 dBA, about 9% relative<!--calc-->. Standard.

### M12 Evaluation: how the detector is scored

**Usual approach:** Four of seven earlier detectors with a labelled evaluation score the detector against reference labels (Appendix): manually marked frames [[6]](#ref-6), ROC curves of correct against false silence detection [[5]](#ref-5), frame false acceptance and rejection [[4]](#ref-4). Three judge it only downstream or by functional success rates, as Lee et al. did [[2]](#ref-2). This paper is in the second group, with "around" values read from Fig. 7.

**State of the art:** At the time (2009), Takeuchi et al. tested each of 11 speakers held out in turn, with mean false acceptance and rejection of 4.7% clean, 19.4% in white noise and 20.5% in music at 0 dB (Table 3) [[4]](#ref-4); today held-out-speaker frame scoring gives 92.2% [[3]](#ref-3) [later].

The yardstick is the best comparable work, Takeuchi et al.; three read priors score against labels [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4). It matters because the conclusions concern the detector: "This is due to misdetection of utterances where the lips don't move significantly" (Sec. 3.2) rests on a count the paper does not make, and "better results are observed for AV-VAD" (Sec. 3.2) on two averages both around 75% from four speakers. Behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech; pretrained acoustic models | Voiced audio-visual recordings | – | standard |
| M02 Training-only supervision | None | Speech labels for trained detectors | – | not applicable |
| M03 Training and adaptation | Fixed threshold 0.004; pretrained GMMs and HMMs | Trained per corpus | – | standard |
| M04 Use-time action | Voiced keywords and sentences read from slides | Voiced read speech | – | standard |
| M05 Sensors | Web camera about 26 fps; directional microphone at 1 m | Frontal camera plus microphone | – | standard |
| M06 Processing and decoding | Thresholded lip-height derivative gating an acoustic GMM detector | Of 8 labelled prior: audio-visual fusion detector (4) | – | standard |
| M07 Lexicon and LM | Finite-state grammar, about 1000 keywords | Small grammar | – | standard |
| M08 Output | Recognised words | Recognised words or speech/non-speech decisions | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted keywords; no speech intervals | Prompted text for recognition; hand-marked frames for detectors | – | standard |
| M12 Evaluation | Whole-chain keyword accuracy, 4 speakers | Of 7 labelled prior: detector scored against speech labels (4) | – | behind |
| M13 Device and cost | Live, about 700 ms visual latency | Offline; one earlier live gate | – | standard |

## Where the claims outrun the evidence

- Sec. 3.2 reads the 65 dBA result as showing effectiveness; Sec. 4 says the data did not show clear improvements. The numbers are honest; the Sec. 3.2 wording overstates them.
- The motivation is speech-like noise (Sec. 1); the test uses office noise and a played mall background (Sec. 3.1). Tamura et al. [[7]](#ref-7) [concurrent] bound a perfect detector's gain with manual speech labels (19.6% and 10.8% expected improvements); this paper has no such bound.
- The two detectors run on separate microphone and PC chains (Sec. 3.1, Fig. 5), so microphone placement enters the 50 dBA gap.

## What the field needs next

- M12: score detectors against hand-marked speech intervals per utterance beside keyword accuracy [[4]](#ref-4), with a manual-interval upper bound [[7]](#ref-7).
- M06: test the gate with a competing talker, against Lee et al.'s gate on the same recordings [[2]](#ref-2).
- M13: report per-utterance latency distributions on one shared microphone.

## Questions for the authors

- How many utterances per speaker and condition entered Fig. 7, and what are the exact accuracies?
- Were the four test subjects among the "several speakers" used to set the threshold (Secs. 2, 3.2)?
- How many utterances did the visual detector miss, and how many false intervals did it open?
- Where were the two microphones placed, and how often did 2-4 s latencies occur?

## Appendix: literature search

Window: prior before 2010-03; [concurrent] 2010-03 to 2011-03; [later] after 2011-03 (first public 2010-09, AVSP 2010). One population serves both topics.

**M06 non-acoustic-speech-activity-detection.** Inclusion rule: systems that detect speech versus non-speech from lip or face video, alone or fused with audio, where the visual branch takes part in the decision; versions of one paper merged; works the target cites included even when outside the collection. Excluded: acoustic-only detectors, other sensors, synchrony detection, audio-visual recognisers without a speech activity detector, perception studies, corpora. Counts: 7,345 unique studies slot-filled at M06; the topic table's keyword matches (main text) cover 119 unique studies (142 candidates), and 7 candidates were added from the target's reference list and a title search. Decisions: 18 include (versions counted), 44 later, 86 exclude. Prior population: 11 unique studies, 8 in the collection and 3 cited by the target outside it (Liu and Wang 2004, Sodoyer et al. 2006, Almajai and Milner 2008; design not labelled). Usual design among the 8 labelled (confirmed): audio-visual fusion detector scored offline, 4 of 8; visual-only detector, 2 of 8; visual gate on the acoustic detector of a live recogniser, 1 of 8 [[2]](#ref-2); detector driving source separation, 1 of 8. Thresholded visual mouth measure: 2 of 8. Concurrent: 5 unique studies. Read: [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4); state of the art [[3]](#ref-3). Known-item recall: 1.0 (9 of 9 visual or audio-visual speech activity studies up to 2011-03 found by a title search).

**M12 non-acoustic-speech-activity-evaluation-protocol.** Inclusion rule: same population and window; design compared is whether the detector output is scored against reference speech/non-speech labels or judged only through a downstream task or functional success rates. Counts: 6,960 unique studies slot-filled at M12; keyword matches (main text) 119 unique studies. Of the 11 prior studies, 7 have a labelled evaluation (the 3 outside the collection and one known from its abstract only are unlabelled): scored against reference labels, 4 of 7 (confirmed); downstream task or functional success only, 3 of 7. Read with the condition: [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4); also [[2]](#ref-2) and, at the cited passage, [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [real-time-audio-visual-voice-activity-detection-for-speech-recognition-in-noisy-environments.bib](real-time-audio-visual-voice-activity-detection-for-speech-recognition-in-noisy-environments.bib).

1. <a id="ref-1"></a>Ishi, C. T., Sato, M., Hagita, N., Lao, S. “Real-time audio-visual voice activity detection for speech recognition in noisy environments.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010, paper P5. <https://www.isca-archive.org/avsp_2010/ishi10_avsp.html> Target. AVSP 2010, Hakone, Japan. [wiki: isca-ishi10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ishi10_avsp/article.md)
2. <a id="ref-2"></a>Lee, S., Park, J., Kim, E. “Preventing an external acoustic noise from being misrecognized as a speech recognition object by confirming the lip movement image signal.” *Proc. Interspeech 2007*, 2007, 718-721. doi:[10.21437/Interspeech.2007-298](https://doi.org/10.21437/Interspeech.2007-298). Prior; lip-movement check gating the speech activity detector of a live recogniser; not cited by the target. [wiki: isca-lee07b_lipvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee07b_lipvad/article.md) [wiki: isca-lee07b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee07b_interspeech/article.md)
3. <a id="ref-3"></a>Sharma, T., Aralikatti, R., Margam, D. K., Thanda, A., Roy, S., Kandala, P. A., et al. “Real time online visual end point detection using unidirectional LSTM.” *Proc. Interspeech 2019*, 2019, 2000-2004. doi:[10.21437/Interspeech.2019-3253](https://doi.org/10.21437/Interspeech.2019-3253). Later; best visual detector on GRID with held-out speakers. [later] [wiki: isca-sharma19b_vvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharma19b_vvad/article.md) [wiki: isca-sharma19b-vepd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharma19b-vepd/article.md)
4. <a id="ref-4"></a>Takeuchi, S., Hashiba, T., Tamura, S., Hayamizu, S. “Voice activity detection based on fusion of audio and visual information.” *Proc. Auditory-Visual Speech Processing (AVSP 2009)*, 2009, 151-154. <https://www.isca-archive.org/avsp_2009/takeuchi09_avsp.html> Prior; cited by the target as [9]. [wiki: isca-takeuchi09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-takeuchi09_avsp/article.md)
5. <a id="ref-5"></a>Rivet, B., Aubrey, A., Girin, L., Hicks, Y., Jutten, C., Chambers, J. “Development and comparison of two approaches for visual speech analysis with application to voice activity detection.” *Proc. Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/rivet07b_avsp.html> Prior; two visual-only detectors scored by ROC against frame labels. [wiki: isca-rivet07b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rivet07b_avsp/article.md) [wiki: isca-rivet07b-vvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rivet07b-vvad/article.md)
6. <a id="ref-6"></a>Siatras, S., Nikolaidis, N., Pitas, I. “Visual speech detection using mouth region intensities.” *Proc. European Signal Processing Conference (EUSIPCO 2006)*, 2006. doi:[10.5281/zenodo.40178](https://doi.org/10.5281/zenodo.40178). Prior; visual-only detector scored against manually marked frames. [wiki: doi-10.5281-zenodo.40178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5281-zenodo.40178/article.md)
7. <a id="ref-7"></a>Tamura, S., Ishikawa, M., Hashiba, T., Takeuchi, S., Hayamizu, S. “A robust audio-visual speech recognition using audio-visual voice activity detection.” *Proc. Interspeech 2010*, 2010, 2694-2697. doi:[10.21437/Interspeech.2010-714](https://doi.org/10.21437/Interspeech.2010-714). Concurrent; audio-visual detector in front of audio-visual recognition, with a manual-label upper bound. [concurrent] [wiki: isca-tamura10c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tamura10c_interspeech/article.md) [wiki: isca-tamura10c](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tamura10c/article.md)

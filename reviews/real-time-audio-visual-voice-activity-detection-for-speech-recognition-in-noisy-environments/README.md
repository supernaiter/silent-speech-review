# Real-time audio-visual voice activity detection for speech recognition in noisy environments

Carlos T. Ishi, Miki Sato, Norihiro Hagita, Shihong Lao. AVSP 2010 (International Conference on Auditory-Visual Speech Processing), Hakone, 2010, paper P5. [ISCA Archive](https://www.isca-archive.org/avsp_2010/ishi10_avsp.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech; pretrained acoustic models | Voiced audio-visual recordings |  | ● Standard (No visual training.) |
| M02 Teacher signal | None | Speech labels for trained detectors |  | – Not applicable (Threshold detector.) |
| M03 Train / calibrate | Fixed threshold 0.004; pretrained GMMs and HMMs | Trained per corpus |  | ● Standard (Tuning speakers vs test speakers not stated.) |
| M04 Use-time act | Voiced keywords and sentences read from slides | Voiced read speech |  | ● Standard (As in tuning.) |
| M05 Sensing | Web camera about 26 fps; directional microphone at 1 m | Frontal camera plus microphone |  | ● Standard (One microphone per chain.) |
| M06 Decoding | Thresholded lip-height derivative gating an acoustic GMM detector | Of 13 prior: audio-visual fusion or visual-only detector | 5 of 13 | ● Standard (Same kind of gate as Lee et al. 2007.) |
| M07 Runtime aids | Finite-state grammar, about 1000 keywords | Small grammar |  | ● Standard (Mall guidance task.) |
| M08 Output | Recognised words | Recognised words or speech/non-speech decisions |  | ● Standard (Detector output unscored.) |
| M09 Confirmation | None | None |  | – Not applicable (No dialogue turn.) |
| M10 Correction | None | None |  | – Not applicable (No correction.) |
| M11 Eval reference | Prompted keywords; no speech intervals | Prompted text for recognition; hand-marked frames for detectors |  | ● Standard (Detector reference missing; see M12.) |
| M12 Evaluation | Whole-chain keyword accuracy, 4 speakers | Of 7 labelled prior: detector scored against speech labels | 4 of 7 | ▼ Behind (Best comparable: Takeuchi et al. 2009.) |
| M13 Hardware & limits | Live, about 700 ms visual latency | Mostly offline; earlier live gates |  | ● Standard (Lee et al. 2007 and Iyengar and Neti 2001 also live.) |

</details>

## Verdict

There is no shared measure to rank this system on: its keyword accuracy, around 75% with the audio-visual detector at 65 dBA, level with its own audio-only detector, and around 82% against 90% for the audio-only detector at 50 dBA, 8 points worse [[1]](#ref-1), has no earlier counterpart, since the closest earlier live system reported only 95% lip-movement detection and 99.3% interworking success [[2]](#ref-2); no later study reports keyword accuracy behind a visual gate either, as later visual detectors are scored frame by frame, for example 92.2% on two held-out GRID speakers [[3]](#ref-3) [later]. Its one changed component, a thresholded lip-height derivative gating the acoustic detector of a live recogniser (M06), is standard: Lee et al. built the same kind of gate in 2007 [[2]](#ref-2). The evaluation (M12) is behind: four of seven earlier detectors with a labelled evaluation were scored against reference speech labels (Appendix), the best over 11 speakers held out in turn in clean speech and four noise conditions [[4]](#ref-4), while this paper scores only downstream keyword accuracy for four speakers. That gap undoes the paper's explanation of the 50 dBA loss, that it comes from utterances with little lip motion (Sec. 3.2), which rests on no count of missed utterances; its 65 dBA reading, "better results are observed for AV-VAD", is contradicted by its own "around 75% ... for both", as the authors concede (Sec. 4). The authors expect the gain where speech-like noise is close to the microphone (Secs. 2, 4); no competing talker was tested.

## Against the field, component by component

### M06 Processing: visual gate on the acoustic speech detector

**Usual approach:** Of 13 earlier visual or audio-visual speech activity detectors (Appendix), 5 fuse audio and visual features or decisions [[4]](#ref-4) and 5 are visual-only [[5]](#ref-5), [[6]](#ref-6); 1 drives source separation; and 2 gate a live recogniser, Lee et al. with a lip-movement check on its speech detector [[2]](#ref-2) and Iyengar and Neti with a visual microphone switch [[7]](#ref-7). This paper takes that route, citing neither (its references 5 to 9).

**State of the art:** No later work reports this measure; later visual detectors are scored against frame labels, e.g. 92.2% frame accuracy on 2 held-out GRID speakers in 2019 [[3]](#ref-3) [later].

Over Lee et al. it adds a landmark lip-height measure, a stated latency (around 700 ms; Sec. 2) and a noise test. Its fixed threshold of 0.004 follows the thresholded mouth measures of 2 of 8 earlier detectors in the collection (Appendix); Rivet et al. report 90% correct silence detection at 5% false detection, on a single speaker [[5]](#ref-5). The authors concede both failure modes: still lips are missed (Fig. 6b) and tracker jumps fire the detector in silence (Sec. 3.2). The result credits no gain to the gate: level at 65 dBA, 8 points lost at 50 dBA, about 9% relative<!--calc-->. Standard.

### M12 Evaluation: how the detector is scored

**Usual approach:** Four of seven earlier detectors with a labelled evaluation score the detector against reference labels (Appendix): manually marked frames [[6]](#ref-6), ROC curves of correct against false silence detection [[5]](#ref-5), frame false acceptance and rejection [[4]](#ref-4). Three judge it only downstream or by functional success rates, as Lee et al. did [[2]](#ref-2). This paper is in the second group, with only the rounded "around" values of Sec. 3.2 and per-speaker bars in Fig. 7.

**State of the art:** At the time (2009), Takeuchi et al. tested each of 11 speakers held out in turn, with mean false acceptance and rejection of 4.7% clean, 19.4% in white noise and 20.5% in music at 0 dB (Table 3) [[4]](#ref-4). No later work scores this system's measure; later frame scoring gives, e.g., 92.2% [[3]](#ref-3) [later].

The yardstick is the best comparable work, Takeuchi et al.; three read priors score against labels [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4). It matters because "This is due to misdetection of utterances where the lips don't move significantly" (Sec. 3.2) explains the 50 dBA loss with a count the paper does not make. Behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech; pretrained acoustic models | Voiced audio-visual recordings | – | standard |
| M02 Training-only supervision | None | Speech labels for trained detectors | – | not applicable |
| M03 Training and adaptation | Fixed threshold 0.004; pretrained GMMs and HMMs | Trained per corpus | – | standard |
| M04 Use-time action | Voiced keywords and sentences read from slides | Voiced read speech | – | standard |
| M05 Sensors | Web camera about 26 fps; directional microphone at 1 m | Frontal camera plus microphone | – | standard |
| M06 Processing and decoding | Thresholded lip-height derivative gating an acoustic GMM detector | Of 13 prior: audio-visual fusion or visual-only detector (5) | – | standard |
| M07 Lexicon and LM | Finite-state grammar, about 1000 keywords | Small grammar | – | standard |
| M08 Output | Recognised words | Recognised words or speech/non-speech decisions | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted keywords; no speech intervals | Prompted text for recognition; hand-marked frames for detectors | – | standard |
| M12 Evaluation | Whole-chain keyword accuracy, 4 speakers | Of 7 labelled prior: detector scored against speech labels (4) | – | behind |
| M13 Device and cost | Live, about 700 ms visual latency | Mostly offline; earlier live gates | – | standard |

## Where the claims outrun the evidence

- Sec. 3.2 reads the 65 dBA result as showing effectiveness; Sec. 4 says the data did not show clear improvements. The abstract and Sec. 4 report only the mall condition as "comparable with audio-only VAD"; the 8-point loss at 50 dBA (Sec. 3.2) appears in neither.
- The audio detector's named failure is speech-like noise close to the microphone (Sec. 2); no competing talker is tested, and the mall recording is not characterised (Sec. 3.1). Tamura et al. [[8]](#ref-8) [concurrent] bound a perfect detector's gain with manual speech labels (19.6% and 10.8% expected improvements); this paper has no such bound.
- The two detectors run on separate microphone and PC chains (Sec. 3.1, Fig. 5), so microphone placement enters the 50 dBA gap.

## What the field needs next

- M12: score detectors against hand-marked speech intervals per utterance beside keyword accuracy [[4]](#ref-4), with a manual-interval upper bound [[8]](#ref-8).
- M06: test the gate with a competing talker, against Lee et al.'s gate on the same recordings [[2]](#ref-2).

## Questions for the authors

- How many utterances per speaker and condition entered Fig. 7, and what are the exact accuracies?
- Were the four test subjects among the "several speakers" used to set the threshold (Secs. 2, 3.2)?
- Where were the two microphones placed, and how often did 2-4 s latencies occur?

## Appendix: literature search

Window: prior before 2010-03; [concurrent] 2010-03 to 2011-03; [later] after 2011-03 (first public 2010-09, AVSP 2010). One population serves both topics.

**M06 non-acoustic-speech-activity-detection.** Inclusion rule: systems that detect speech versus non-speech from lip or face video, alone or fused with audio, where the visual branch takes part in the decision; versions of one paper merged; works the target cites included even when outside the collection. Excluded: acoustic-only detectors, other sensors, synchrony detection, audio-visual recognisers without a speech activity detector, perception studies, corpora. Counts: 7,345 unique studies slot-filled at M06; the topic table's keyword matches (main text) cover 119 unique studies (142 candidates), and 7 candidates were added from the target's reference list and a title search. Decisions: 18 include (versions counted), 44 later, 86 exclude. Prior population: 13 unique studies, 8 in the collection and 5 outside it: Liu and Wang 2004, Sodoyer et al. 2006 (lip width and height) and Almajai and Milner 2008, cited by the target, and Iyengar and Neti 2001 [[7]](#ref-7) and Libal et al. 2007 [[9]](#ref-9), not cited. Design labels (confirmed): 6 of the 8 in the collection checked in the paper text, 2 (Almajai and Milner 2009, AVSP; Rivet et al. 2007, separation) from their recorded descriptions, the 5 outside from descriptions in Rivet et al. 2007, Navarathna et al. 2010 and Sharma et al. 2019. Audio-visual fusion, 5 of 13; visual-only, 5 of 13; visual gate on a live recogniser, 2 of 13; detector driving source separation, 1 of 13. Live real-time runs: 3 of 13 (Lee et al., Iyengar and Neti, Libal et al.). Thresholded visual mouth measure: 2 of the 8 in the collection. Concurrent: 5 unique studies. Read: [[2]](#ref-2), [[5]](#ref-5), [[4]](#ref-4); later frame scoring [[3]](#ref-3). Known-item recall: 1.0 (9 of 9 visual or audio-visual speech activity studies up to 2011-03 found by a title search).

**M12 non-acoustic-speech-activity-evaluation-protocol.** Inclusion rule: same population and window; design compared is whether the detector output is scored against reference speech/non-speech labels or judged only through a downstream task or functional success rates. Counts: 6,960 unique studies slot-filled at M12; keyword matches (main text) 119 unique studies. Of the 13 prior studies, 7 have a labelled evaluation; the 5 outside the collection, whose own scoring protocol the citing works do not describe, and Schacht et al. 2007 (abstract only) are unlabelled. Scored against reference labels, 4 of 7 (confirmed; 3 checked in the paper text, Almajai and Milner 2009 AVSP from its recorded description); downstream task or functional success only, 3 of 7. Read with the condition: [[6]](#ref-6), [[5]](#ref-5), [[4]](#ref-4); also [[2]](#ref-2) and, at the cited passage, [[8]](#ref-8).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ishi, C. T., Sato, M., Hagita, N., Lao, S. “Real-time audio-visual voice activity detection for speech recognition in noisy environments.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010, paper P5. <https://www.isca-archive.org/avsp_2010/ishi10_avsp.html> Target. AVSP 2010, Hakone, Japan. [wiki: isca-ishi10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ishi10_avsp/article.md)
2. <a id="ref-2"></a>Lee, S., Park, J., Kim, E. “Preventing an external acoustic noise from being misrecognized as a speech recognition object by confirming the lip movement image signal.” *Proc. Interspeech 2007*, 2007, 718-721. doi:[10.21437/Interspeech.2007-298](https://doi.org/10.21437/Interspeech.2007-298). Prior; lip-movement check gating the speech activity detector of a live recogniser; not cited by the target. [wiki: isca-lee07b_lipvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee07b_lipvad/article.md) [wiki: isca-lee07b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee07b_interspeech/article.md)
3. <a id="ref-3"></a>Sharma, T., Aralikatti, R., Margam, D. K., Thanda, A., Roy, S., Kandala, P. A., et al. “Real time online visual end point detection using unidirectional LSTM.” *Proc. Interspeech 2019*, 2019, 2000-2004. doi:[10.21437/Interspeech.2019-3253](https://doi.org/10.21437/Interspeech.2019-3253). Later; best visual detector on GRID with held-out speakers. [later] [wiki: isca-sharma19b_vvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharma19b_vvad/article.md) [wiki: isca-sharma19b-vepd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sharma19b-vepd/article.md)
4. <a id="ref-4"></a>Takeuchi, S., Hashiba, T., Tamura, S., Hayamizu, S. “Voice activity detection based on fusion of audio and visual information.” *Proc. Auditory-Visual Speech Processing (AVSP 2009)*, 2009, 151-154. <https://www.isca-archive.org/avsp_2009/takeuchi09_avsp.html> Prior; cited by the target as [9]. [wiki: isca-takeuchi09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-takeuchi09_avsp/article.md)
5. <a id="ref-5"></a>Rivet, B., Aubrey, A., Girin, L., Hicks, Y., Jutten, C., Chambers, J. “Development and comparison of two approaches for visual speech analysis with application to voice activity detection.” *Proc. Auditory-Visual Speech Processing (AVSP 2007)*, 2007. <https://www.isca-archive.org/avsp_2007/rivet07b_avsp.html> Prior; two visual-only detectors scored by ROC against frame labels. [wiki: isca-rivet07b_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rivet07b_avsp/article.md) [wiki: isca-rivet07b-vvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rivet07b-vvad/article.md)
6. <a id="ref-6"></a>Siatras, S., Nikolaidis, N., Pitas, I. “Visual speech detection using mouth region intensities.” *Proc. European Signal Processing Conference (EUSIPCO 2006)*, 2006. doi:[10.5281/zenodo.40178](https://doi.org/10.5281/zenodo.40178). Prior; visual-only detector scored against manually marked frames. [wiki: doi-10.5281-zenodo.40178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5281-zenodo.40178/article.md)
7. <a id="ref-7"></a>Iyengar, G., Neti, C. “A vision-based microphone switch for speech intent detection.” *Proc. IEEE ICCV Workshop on Recognition, Analysis, and Tracking of Faces and Gestures in Real-Time Systems*, 2001, 101-105. doi:[10.1109/RATFG.2001.938917](https://doi.org/10.1109/RATFG.2001.938917). Prior; live visual switch for a recogniser's microphone; not cited by the target.
8. <a id="ref-8"></a>Tamura, S., Ishikawa, M., Hashiba, T., Takeuchi, S., Hayamizu, S. “A robust audio-visual speech recognition using audio-visual voice activity detection.” *Proc. Interspeech 2010*, 2010, 2694-2697. doi:[10.21437/Interspeech.2010-714](https://doi.org/10.21437/Interspeech.2010-714). Concurrent; audio-visual detector in front of audio-visual recognition, with a manual-label upper bound. [concurrent] [wiki: isca-tamura10c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tamura10c_interspeech/article.md) [wiki: isca-tamura10c](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tamura10c/article.md)
9. <a id="ref-9"></a>Libal, V., Connell, J., Potamianos, G., Marcheret, E. “An embedded system for in-vehicle visual speech activity detection.” *Proc. IEEE 9th Workshop on Multimedia Signal Processing (MMSP 2007)*, 2007, 255-258. doi:[10.1109/MMSP.2007.4412866](https://doi.org/10.1109/MMSP.2007.4412866). Prior; real-time embedded visual speech activity detection.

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
- [`components/M12/non-acoustic-speech-activity-evaluation-protocol.csv`](../../components/M12/non-acoustic-speech-activity-evaluation-protocol.csv): M12 topic "non-acoustic-speech-activity-evaluation-protocol", every candidate paper with its decision (6960 slot-filled, 119 pattern match, usual design in 46, 5 read in full)


## More reviews in Lip & face video

- [A Study of Influence of Word Lip Reading by Change of Frame Rate](../a-study-of-influence-of-word-lip-reading-by-change-of-frame-rate/) (2010). No shared measure: 94.6% on its own 25-word Japanese corpus with 60 fps video, 90% or more at matched rates down to 10 fps; its claim that test frame rate matters more may stem from the matcher.
- [An Investigation Into Features For Multi-View Lipreading](../an-investigation-into-features-for-multi-view-lipreading/) (2010). No shared measure: on two speakers a new DCT mask cut frontal-trained profile WER from 45.56% to 22.78%; first error curve over ten head angles. The mask was chosen using the profile test data.
- [Evaluation of a Silent Speech Interface Based on Magnetic Sensing](../evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing/) (2010). PMA sensing and velocity-only HMM features are standard; one speaker spoke aloud, pooled sessions were re-split at random, and endpoints came from audio.
- [Improving Visual Features for Lip-reading](../improving-visual-features-for-lip-reading/) (2010). No earlier result on its 12-speaker corpus to compare with: 0.44 speaker-independent viseme accuracy against 0.78 for audio. Its feature steps follow earlier IBM work; AAM over DCT is contested.
- [Investigating the role of the Lombard reflex in visual and audiovisual speech recognition](../investigating-the-role-of-the-lombard-reflex-in-visual-and-audiovisual-speech-recognition/) (2010). No shared measure: a two-speaker study finding that Lombard speech hurts lip reading, after a 2001 Lombard test and not borne out on 54 speakers; its fusion loses to audio on clean speech.
- [Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition](../adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn/) (2009). Uncertainty-compensated fusion is standard: the authors' own 2006 design, after confidence-driven local weights; over per-SNR tuned weights it adds 2.3 or 0.6 WACC points.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect

Georgios Galatas, Gerasimos Potamianos, Fillia Makedon. EUSIPCO 2012, Bucharest, pp. 2714-2717. [doi:10.5281/zenodo.43183](https://doi.org/10.5281/zenodo.43183)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced English connected digits, 11 words, 14 speakers | Voiced speech of a small audio-visual corpus |  | ● Standard |
| M02 Teacher signal | Digit-string transcripts for triphone HMMs | Word or phone transcripts |  | ● Standard |
| M03 Train / calibrate | HTK training on clean audio, multi-speaker | HMMs trained on clean data |  | ● Standard |
| M04 Use-time act | Voiced, offline; babble noise on test audio | Voiced speech, offline; audio noise only |  | ● Standard |
| M05 Sensing | Structured-light Kinect depth beside Kinect colour video and a microphone | Depth reconstructed from a stereo pair, fused with audio, 3 of 3 prior | 3 of 3 | ▲ Ahead (No earlier depth recogniser used an active sensor) |
| M06 Decoding | DCT and two-stage LDA on depth mouth images, as for video; three-stream HMM | Hand-crafted depth features with a statistical recogniser, 3 of 3 prior | 3 of 3 | ● Standard (An earlier stereo system also applied its video features to depth) |
| M07 Runtime aids | Free digit grammar, no language model | Closed small vocabulary |  | ● Standard |
| M08 Output | Digit word sequence | Word sequence |  | ● Standard |
| M09 Confirmation | None (offline) | – |  | – Not applicable |
| M10 Correction | None (offline) | – |  | – Not applicable |
| M11 Eval reference | Corpus prompts of the authors' corpus | Corpus transcripts |  | ● Standard |
| M12 Evaluation | One random 2/3-1/3 split, seen speakers; no significance test | Held-out data at stated SNRs |  | ✕ Not reported (Depth gain over video inside one standard error; exponent selection not given) |
| M13 Hardware & limits | Offline laboratory study | – |  | – Not applicable |

</details>

## Verdict

This is the first audio-visual recogniser fed by an active depth sensor, beside the same group's [concurrent] paper [[1]](#ref-1), with no earlier number to rank: on its own 11-word English connected digits, depth alone reaches 20.72% word accuracy and adding it to video moves accuracy from 43.60% to 44.39% [[2]](#ref-2); later results on this corpus come only from the same group [[3]](#ref-3), and the nearest other optical-plus-depth digit result, 40.73%, is on another corpus with weights tuned on each test speaker [[4]](#ref-4). The sensor is ahead: none of the 3 earlier depth-input recognisers took depth from an active sensor, all used stereo (Appendix). The depth representation is standard: it applies the video pipeline to depth images, as an earlier stereo system had [[5]](#ref-5). The claim to be the first audio-video-depth recogniser (§1) does not hold: audio, intensity and stereo-depth lip features were fused for digit recognition four years earlier [[5]](#ref-5). That depth improves on audio-visual recognition rests on a gain under one point on one random split and is not established.

## Against the field, component by component

### M05 Sensors: an active depth sensor beside the colour camera

**Usual approach:** all 3 earlier recognisers that took depth or 3D lip data reconstructed it from a calibrated stereo pair and fused it with audio [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5) (Appendix). The paper uses a structured-light Kinect, locating the mouth via the colour tracker (§3.1).

**State of the art:** fused depth is still a minor addition: in 2023, adding Azure Kinect depth to audio and RGB moved Mandarin sentence character error from 8.96% to 8.78% [[8]](#ref-8), 2% relative<!--calc-->; in 2024, depth alone read silent sentences at 8.06% WER within user [[9]](#ref-9). Neither matches this task.

None of the 3 earlier depth-input recognisers used an active sensor (Appendix), and the authors' corpus paper states that no structured-light AVASR database existed [[10]](#ref-10); stereo 3D lip tracking had lost to the best 2D tracker on average, 30.00% against 18.33% WER [[7]](#ref-7). That paper recognised from colour video only. Later work adopted active sensors [[11]](#ref-11), [[4]](#ref-4), [[12]](#ref-12), [[8]](#ref-8), [[9]](#ref-9) beside stereo [[13]](#ref-13); depth alone was the weakest of four silent-speech inputs, 70.6% error [[11]](#ref-11). Verdict: ahead by design, across 14 speakers; the size of the benefit is a separate matter (below).

### M06 Representation: the video pipeline applied to depth images

**Usual approach:** all 3 earlier systems used hand-crafted depth or 3D lip features with a statistical recogniser (Appendix), one applying its intensity-image features to depth images [[5]](#ref-5). The paper does the same with its DCT and two-stage LDA (§3.2).

**State of the art:** learned features followed: in 2017, deep bottleneck features on Kinect v2 optical and depth images raised digit lipreading from 24.42% to 40.73% [[4]](#ref-4); in 2024, point-set models read sentences from depth alone [[9]](#ref-9). Neither matches this task.

Depth alone reaches 20.72% against 43.60% for video (Table 1), less than half<!--calc-->. The authors themselves expect the benefit to grow "by improving feature extraction in the depth data stream" (§5). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced English connected digits, 11 words, 14 speakers | Voiced speech of a small audio-visual corpus | – | standard |
| M02 Training-only supervision | Digit-string transcripts for triphone HMMs | Word or phone transcripts | – | standard |
| M03 Training and adaptation | HTK training on clean audio, multi-speaker | HMMs trained on clean data | – | standard |
| M04 Use-time action | Voiced, offline; babble noise on test audio | Voiced speech, offline; audio noise only | – | standard |
| M05 Sensors | Structured-light Kinect depth beside Kinect colour video and a microphone | Depth reconstructed from a stereo pair, fused with audio, 3 of 3 prior (3) | – | ahead |
| M06 Processing and decoding | DCT and two-stage LDA on depth mouth images, as for video; three-stream HMM | Hand-crafted depth features with a statistical recogniser, 3 of 3 prior (3) | – | standard |
| M07 Lexicon and LM | Free digit grammar, no language model | Closed small vocabulary | – | standard |
| M08 Output | Digit word sequence | Word sequence | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | Corpus prompts of the authors' corpus | Corpus transcripts | – | standard |
| M12 Evaluation | One random 2/3-1/3 split, seen speakers; no significance test | Held-out data at stated SNRs | – | not reported |
| M13 Device and cost | Offline laboratory study | – | – | not applicable |

## Where the claims outrun the evidence

- **"First such effort" (§1).** The paper cites AVOZES only as a corpus, but recognisers on it had already fused audio with stereo 3D lip data [[6]](#ref-6) and with intensity and depth lip-motion features for isolated, manually segmented digits, 75-95% per digit against 69-90% for audio alone, with fusion below audio for three digits (Table 1) [[5]](#ref-5).
- **"Depth information does improve accuracy" (§4) and "improved ASR performance over ... traditional audio-visual systems" (§5).** Video plus depth gains 0.79 points over video alone (44.39% against 43.60%, Table 1), 1.8% relative<!--calc-->. The gain, on one random split of seen speakers (§4), is smaller than the binomial standard error of one accuracy, about 1.3 points for roughly 1,400 test digits (about 4.5k English digits, 14 of 15 speakers, one third tested)<!--calc-->; a paired test over the same digits is needed. In Fig. 3 the three-stream system sits about 1 point above audio-visual fusion at -5 and -10 dB, about 1 point below it at 5 dB, and level at 10 dB. Stream exponents and per-stream LDA sizes have no stated selection data (§3.2-3.3).
- **"Improves significantly" (§4).** No test is run; the 3.1-point lead of the two-stream over the single-stream HMM<!--calc--> is larger, but comes mostly because feature fusion falls below video alone (41.29% against 43.60%), and three-stream feature fusion lies about 10 points below audio alone at 10 dB (Fig. 3).
- **Speaker count.** The corpus has 15 English speakers (§2); 14 are used (§4) without a reason.

## What the field needs next

- M12: re-run the depth contrast with speaker-held-out folds and a significance test over test digits, with stream exponents fitted on held-out data.
- M05: test depth under illumination change and head rotation, with its own mouth registration.
- M06: represent depth as lip-surface geometry, not as an image transformed like video.

## Questions for the authors

- How were the stream exponents and the depth LDA sizes (d = 15, j = 6) chosen, and on which data?
- Why is one of the 15 English speakers left out?

## Appendix: literature search

- Dating: target first public 2012-08 (EUSIPCO 2012, Bucharest); prior before 2012-02, [concurrent] 2012-02 to 2013-02, [later] after 2013-02.
- M05, depth-sensing-speech-recognition (topic table extended). Inclusion rule: automatic recognisers of speech content whose input includes per-frame depth or 3D facial surface data, from an active depth sensor or from stereo reconstruction; corpora whose recognisers do not take depth, tracking-only uses, speaker or emotion recognition, synthesis, neural studies and surveys excluded; versions count once; classified by how depth is obtained and which streams it is fused with. Counts: 7,329 unique studies slot filled for M05; 43 unique studies pattern match; every candidate of the topic table re-decided against this target. Population: 3 prior, none [concurrent] in the collection, 9 [later]. Design labels, 3 prior: depth from stereo reconstruction 3 of 3; from an active sensor 0 of 3; fused with audio 3 of 3; audio, intensity and depth fused together 1 of 3 [[5]](#ref-5). Target references 3-6 decided: AVOZES, WAPUSK20 and AV@CAR are stereo or multi-camera corpora (the last two not in the collection, excluded from the count); the same-group corpus paper [[10]](#ref-10) recognises from colour video only. Outside the collection, excluded from the count: the same group's [concurrent] PETRA 2012 paper [[1]](#ref-1) and [later] HCI International 2013 paper [[3]](#ref-3). Known-item recall 1.0 (4 seeds). Read: [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5), [[10]](#ref-10), [[4]](#ref-4), [[8]](#ref-8), [[9]](#ref-9).
- M06, depth-speech-representation (topic table extended). Inclusion rule: the same population, classified by depth representation (3D lip-contour parameters, features computed on depth images, learned features, point-set networks). Counts: 7,345 unique studies slot filled for M06; 43 unique studies pattern match. Design labels, 3 prior: hand-crafted features with a statistical recogniser 3 of 3 (3D lip-contour parameters 2, video features applied to depth images 1); learned depth features 0. Known-item recall 1.0. Read: as for M05, plus [[11]](#ref-11), [[13]](#ref-13), [[12]](#ref-12).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Galatas, G., Potamianos, G., Makedon, F. “Audio-visual speech recognition using depth information from the Kinect in noisy video conditions.” *Proceedings of the 5th International Conference on PErvasive Technologies Related to Assistive Environments (PETRA 2012)*, 2012. doi:[10.1145/2413097.2413100](https://doi.org/10.1145/2413097.2413100). Concurrent; same group.
2. <a id="ref-2"></a>Galatas, G., Potamianos, G., Makedon, F. “Audio-Visual Speech Recognition Incorporating Facial Depth Information Captured by the Kinect.” *20th European Signal Processing Conference (EUSIPCO 2012)*, 2012, 2714-2717. doi:[10.5281/zenodo.43183](https://doi.org/10.5281/zenodo.43183). Target; EUSIPCO 2012, Bucharest. [concurrent] [wiki: doi-10.5281-zenodo.43183](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5281-zenodo.43183/article.md)
3. <a id="ref-3"></a>Galatas, G., Potamianos, G., Makedon, F. “Robust Multi-Modal Speech Recognition in Two Languages Utilizing Video and Distance Information from the Kinect.” *Human-Computer Interaction. Interaction Modalities and Techniques (HCI International 2013), LNCS 8007*, 2013, 43-48. doi:[10.1007/978-3-642-39330-3_5](https://doi.org/10.1007/978-3-642-39330-3_5). Later; same group. [later]
4. <a id="ref-4"></a>Tamura, S., Miyazaki, K., Hayamizu, S. “Lipreading using deep bottleneck features for optical and depth images.” *Auditory-Visual Speech Processing (AVSP 2017)*, 2017. <https://www.isca-archive.org/avsp_2017/tamura17_avsp.html> Later. [later] [wiki: isca-tamura17_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tamura17_avsp/article.md)
5. <a id="ref-5"></a>Chetty, G., Wagner, M. “Audio-Visual Multilevel Fusion for Speech and Speaker Recognition.” *Interspeech 2008*, 2008, 379-382. doi:[10.21437/Interspeech.2008-153](https://doi.org/10.21437/Interspeech.2008-153). Prior; AVOZES stereo depth. [wiki: isca-chetty08_avfusion](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chetty08_avfusion/article.md)
6. <a id="ref-6"></a>Goecke, R. “3D Lip Tracking and Co-inertia Analysis for Improved Robustness of Audio-Video Automatic Speech Recognition.” *Auditory-Visual Speech Processing (AVSP 2005)*, 2005, 109-114. <https://www.isca-archive.org/avsp_2005/goecke05_avsp.html> Prior. [wiki: isca-goecke05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-goecke05_avsp/article.md)
7. <a id="ref-7"></a>Göcke, R., Asthana, A. “A Comparative Study of 2D and 3D Lip Tracking Methods for AV ASR.” *Auditory-Visual Speech Processing (AVSP 2008)*, 2008, 235-240. <https://www.isca-archive.org/avsp_2008/gocke08_avsp.html> Prior. [wiki: isca-gocke08_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-gocke08_avsp/article.md)
8. <a id="ref-8"></a>Wang, J., Huo, Y., Liu, L., Xu, T., Li, Q., Li, S. “MAVD: The First Open Large-Scale Mandarin Audio-Visual Dataset with Depth Information.” *Interspeech 2023*, 2023, 2113-2117. doi:[10.21437/Interspeech.2023-823](https://doi.org/10.21437/Interspeech.2023-823). arXiv:[2306.02263](https://arxiv.org/abs/2306.02263). Later. [later] [wiki: isca-wang23o_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang23o_interspeech/article.md) [wiki: arxiv-2306.02263](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.02263/article.md) [wiki: isca-wang23o-mavd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang23o-mavd/article.md)
9. <a id="ref-9"></a>Wang, X., Su, Z., Rekimoto, J., Zhang, Y. “Watch Your Mouth: Silent Speech Recognition with Depth Sensing.” *Proceedings of the CHI Conference on Human Factors in Computing Systems (CHI 2024)*, 2024, 1-15. doi:[10.1145/3613904.3642092](https://doi.org/10.1145/3613904.3642092). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-your-mouth-silent-speech-recognition-with-depth-sensing) [wiki: doi-10.1145-3613904.3642092](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3613904.3642092/article.md)
10. <a id="ref-10"></a>Galatas, G., Potamianos, G., Kosmopoulos, D., McMurrough, C., Makedon, F. “Bilingual Corpus for AVASR using Multiple Sensors and Depth Information.” *Auditory-Visual Speech Processing (AVSP 2011)*, 2011, 103-106. <https://www.isca-archive.org/avsp_2011/galatas11_avsp.html> Prior; same group, corpus. [wiki: isca-galatas11_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-galatas11_avsp/article.md)
11. <a id="ref-11"></a>Freitas, J., Ferreira, A., Figueiredo, M., Teixeira, A., Dias, M. S. “Enhancing Multimodal Silent Speech Interfaces with Feature Selection.” *Interspeech 2014*, 2014. doi:[10.21437/Interspeech.2014-297](https://doi.org/10.21437/Interspeech.2014-297). Later. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/enhancing-multimodal-silent-speech-interfaces-with-feature-selection) [wiki: isca-freitas14-featselect](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-freitas14-featselect/article.md)
12. <a id="ref-12"></a>Hsieh, H., Zheng, W., Chen, K., Lai, Y. “Consonant Classification in Mandarin Based on the Depth Image Feature: A Pilot Study.” *Interspeech 2019*, 2019, 2300-2304. doi:[10.21437/Interspeech.2019-1893](https://doi.org/10.21437/Interspeech.2019-1893). Later. [later] [wiki: isca-hsieh19_depthcons](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-hsieh19_depthcons/article.md)
13. <a id="ref-13"></a>Sui, C., Togneri, R., Bennamoun, M. “A Cascade Gray-Stereo Visual Feature Extraction Method for Visual and Audio-Visual Speech Recognition.” *Speech Communication*, 2017, 90, 26-38. doi:[10.1016/j.specom.2017.01.005](https://doi.org/10.1016/j.specom.2017.01.005). Later. [later] [wiki: doi-10.1016-j.specom.2017.01.005](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2017.01.005/article.md)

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
- [`components/M05/depth-sensing-speech-recognition.csv`](../../components/M05/depth-sensing-speech-recognition.csv): M05 topic "depth-sensing-speech-recognition", every candidate paper with its decision (7329 slot-filled, 43 pattern match, usual design in 8, 7 read in full)
- [`components/M06/depth-speech-representation.csv`](../../components/M06/depth-speech-representation.csv): M06 topic "depth-speech-representation", every candidate paper with its decision (7345 slot-filled, 43 pattern match, usual design in 6, 7 read in full)


## More reviews in Lip & face video

- [Phoneme-to-Viseme Mapping for Visual Speech Recognition](../phoneme-to-viseme-mapping-for-visual-speech-recognition/) (2012). Five viseme maps as HMM units: standard; one corpus, one split, no spread, repeating the authors' 2011 four-map ranking. Jeffers leads on class count, as the authors note.
- [Articulatory Synthesis of French Connected Speech from EMA Data](../articulatory-synthesis-of-french-connected-speech-from-ema-data/) (2013). No shared measure at publication: listeners rated its physics-based resynthesis of 10 French sentences 2.58 of 5 for intelligibility, with no baseline and timing taken from transcripts and audio.
- [Speech Synthesis Parameter Generation for the Assistive Silent Speech Interface MVOCA](../speech-synthesis-parameter-generation-for-the-assistive-silent-speech-interface-mvoca/) (2011). No shared parameter set: linear prediction of two formants from magnet sensors, r 0.56 and 0.71 for one speaker, no audio; earlier work mostly used non-linear mappings and output speech.
- [Lipreading Approach for Isolated Digits Recognition under Whisper and Neutral Speech](../lipreading-approach-for-isolated-digits-recognition-under-whisper-and-neutral-speech/) (2014). Whisper-test lipreading, MLLR+MAP adaptation and lip features are standard; speaker-independent whisper cost is 1.47 points, speaker gap 27.85.
- [Lipreading using Convolutional Neural Network](../lipreading-using-convolutional-neural-network/) (2014). New 2-D CNN front end (0 of 110 prior decoders) but an unrepeated gain (decoding standard); test-word frames trained the CNN, inflating its PCA comparison (evaluation behind).
- [Preliminary Test of a Real-Time, Interactive Silent Speech Interface Based on Electromagnetic Articulograph](../preliminary-test-of-a-real-time-interactive-silent-speech-interface-based-on-electromagnetic-articul/) (2014). Level with the best live result: 96.67-100% on 60 trained silent phrases vs 95-100% from ultrasound in 2011; first with an articulograph, but no trial count and speaker-confounded feature claims.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

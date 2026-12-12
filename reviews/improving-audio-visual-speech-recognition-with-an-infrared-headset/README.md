# Improving Audio-Visual Speech Recognition with an Infrared Headset

Jing Huang, Gerasimos Potamianos, Chalapathy Neti. Proc. ISCA Workshop on Audio-Visual Speech Processing (AVSP 2003), St. Jorioz, pp. 175-178. 2003. [ISCA Archive](https://www.isca-archive.org/avsp_2003/huang03_avsp.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read connected-digit strings, ordinary voiced speech | Voiced speech corpora |  | ● Standard (–) |
| M02 Teacher signal | Word transcripts | Transcripts |  | ● Standard (–) |
| M03 Train / calibrate | Maximum-likelihood HMMs per corpus, multi-speaker; studio and office sets cut to headset size | Supervised training per corpus |  | ● Standard (Same subjects in training and test.) |
| M04 Use-time act | Overt speech, offline | Overt speech, offline |  | ● Standard (–) |
| M05 Sensing | Worn infrared headset camera on the mouth, wireless, no lip make-up; compared with studio and office full-face video | No worn device named in the main text, of 56 earlier recognizers | 42 of 56 | ● Standard (Worn mouth cameras existed earlier; the authors' extended study finds headset video comparable to studio video.) |
| M06 Decoding | Fixed crop of the mouth region, DCT, LDA/MLLT; feature fusion | Tracked mouth region; feature or decision fusion |  | ● Standard (Front end and fusion taken from the group's system.) |
| M07 Runtime aids | 11-word digit vocabulary, stack decoder | Closed vocabulary with grammar |  | ● Standard (–) |
| M08 Output | Digit word strings | Words |  | ● Standard (–) |
| M09 Confirmation | None | None |  | – Not applicable (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | Prompted digit transcripts | Prompted transcripts |  | ● Standard (–) |
| M12 Evaluation | WER per set on one split; added babble at about 7 dB; no significance tests | WER per condition, additive noise |  | ● Standard (Close-up and wide-view audio-only WER differ by 66% relative on the same speakers.) |
| M13 Hardware & limits | Wireless headset; computation and speed savings claimed but not measured | No cost figures |  | ✕ Not reported (–) |

</details>

## Verdict

No shared measure places this result: on its own size-matched sets the headset close-up gives 22.08% visual-only digit WER against 31.68% for studio full-face video (Table 2) [[1]](#ref-1), but the authors' extended study of the same headset concludes only that its video holds "comparable speech information" to studio full-face video [[2]](#ref-2). The worn mouth camera is standard, not a first: head-mounted cameras appear in earlier audio-visual work [[3]](#ref-3), [[4]](#ref-4), and IBM had patented an infrared headset camera for the mouth [[5]](#ref-5). The headset gain holds in babble noise, where the four audio-only baselines lie within three points of each other and audio-visual WER falls by 54% relative on the headset against 34% in the studio<!--calc-->. The design does not identify the cause: subjects, sessions, light, compression, pixels on the mouth and tracking all change together. The "dramatic" visual-only improvement, the claimed computing savings and the close-up preference are not supported.

## Against the field, component by component

### M05 Sensors: worn infrared mouth camera

**Usual approach:** of 56 earlier audio-visual or visual-only recognizers, 42 name no worn device in the main text, one restrained the head with a helmet while a separate camera filmed the face [[6]](#ref-6), one platform used a head-mounted camera, and 12 are undetermined (Appendix). Moving speakers were handled by face tracking [[7]](#ref-7) or natural-image models without make-up or a head camera [[8]](#ref-8). The paper replaces tracking with an infrared-lit boom camera and a fixed mouth crop (Sec. 1-2).

**State of the art:** the authors' 2004 extended study of the same headset finds its video "comparable" to studio full-face video across small- and large-vocabulary tasks [[2]](#ref-2); the 2009 headset study is speaker-independent (87/20 speakers), with 34.1% visual-only WER [[9]](#ref-9). Neither reproduces this paper's sets.

In 1994 Duchnowski et al. wrote that earlier audio-visual experiments "relied on such simplifications as head-mounted cameras" [[3]](#ref-3), and the authors credit the larger device of [[4]](#ref-4) (Sec. 1). That platform's head-mounted microcamera needed lips "made-up in blue"; its isolated-word recognizer (54 nonsense words) is reported without naming the recording device or speaker count [[4]](#ref-4). An IBM patent filed in 1998 already put an infrared light and camera on a headset [[5]](#ref-5). What the paper adds is a multi-speaker recognition benchmark of such a camera without make-up, against full-face video at matched training size (1,518 against 1,540 training utterances, Table 1). With the early head-mounted recognizers undetermined and the extended study reporting comparable, not superior, visual information, the verdict is **standard**; the result repeats across both headset views (22.08% and 25.44% against 31.68%).

The comparison does not isolate why the headset wins: the sets differ in subjects (50, 109 and 55; Sec. 3), compression, light (visible against infrared), tracking against a fixed crop, and pixels on the mouth, since the headset frame holds only the mouth region and the authors themselves point to its "high-resolution ROI images" (Sec. 5). Training size seems to explain little: the concurrent same-group studio run gives 29.46% visual-only WER [[10]](#ref-10), about 2 points from the 31.68% here against a 9.6-point headset gain<!--calc-->, though it also uses a different test set (623 against 395 utterances).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read connected-digit strings, ordinary voiced speech | Voiced speech corpora | – | standard |
| M02 Training-only supervision | Word transcripts | Transcripts | – | standard |
| M03 Training and adaptation | Maximum-likelihood HMMs per corpus, multi-speaker; studio and office sets cut to headset size | Supervised training per corpus | – | standard |
| M04 Use-time action | Overt speech, offline | Overt speech, offline | – | standard |
| M05 Sensors | Worn infrared headset camera on the mouth, wireless, no lip make-up; compared with studio and office full-face video | No worn device named in the main text, of 56 earlier recognizers (42) | – | standard |
| M06 Processing and decoding | Fixed crop of the mouth region, DCT, LDA/MLLT; feature fusion | Tracked mouth region; feature or decision fusion | – | standard |
| M07 Lexicon and LM | 11-word digit vocabulary, stack decoder | Closed vocabulary with grammar | – | standard |
| M08 Output | Digit word strings | Words | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted digit transcripts | Prompted transcripts | – | standard |
| M12 Evaluation | WER per set on one split; added babble at about 7 dB; no significance tests | WER per condition, additive noise | – | standard |
| M13 Device and cost | Wireless headset; computation and speed savings claimed but not measured | No cost figures | – | not reported |

## Where the claims outrun the evidence

- "The infrared headset dramatically improves visual-only ASR and boosts the contribution of the visual modality to audio-visual recognition" (Sec. 5). The authors' extended study calls the headset video comparable, not superior [[2]](#ref-2). In clean audio the headset microphone is the weak link: the headset audio-visual result, 2.50%, stays above studio audio alone, 1.19% (Table 2). The authors themselves blame bootstrapping, wireless transmission and breathing noise (Sec. 4). In babble, with comparable audio-only baselines, the visual contribution does rise.
- "Including more of the facial area is not beneficial for such data" (Sec. 4) rests on 22.08% against 25.44% visual-only WER. The same 55 speakers with the same headset give 3.36% and 2.02% audio-only WER in the two recordings, a 66% relative difference<!--calc-->; session or boom placement may explain it, and variation of that size matches the view effect. In babble the wide view gives the better audio-visual WER, 10.11% against 11.06%.
- "Reducing computation and increasing the speed in AV-ASR implementations" (Sec. 5) is asserted without a timing, cost or tracking-failure figure.
- No significance tests, word counts or repeated splits are given; each test set holds 381 to 439 utterances (Table 1).

## What the field needs next

- M05: film the same speakers with a worn and a fixed camera at once, at matched mouth resolution, and compare visible and infrared light.
- M13: measure face-tracking cost and failure rate against the fixed crop.
- M06: test the planned mouth-opening and tongue features (Sec. 5) with the group's decision fusion [[10]](#ref-10).

## Questions for the authors

- How many digits does each test set contain, and how many errors separate audio-only and audio-visual results in clean audio?
- Do any subjects appear in more than one corpus?
- Were the close-up and wide-view sets recorded in one session with the microphone in the same place?

## Appendix: literature search

Target first public 2003-09 (AVSP 2003, St. Jorioz, 4-7 September 2003). Prior before 2003-03; [concurrent] 2003-03 to 2004-03; [later] after.

- M05, topic av-recognition-recording-environment, extended with camera-mounting labels. Inclusion rule: automatic speech recognizers that take video of the speaker's face or mouth (audio-visual or visual-only), output speech units and report a recognition result, first public up to 2004 and dated against the target, plus every recognizer the target cites and the early recognizers that Duchnowski et al. 1994 cite for head-mounted cameras; one label per study for how the camera is held: worn camera on the mouth; fixed camera with the head restrained; no worn device named in the main text; not determined. A helmet that only restrains the head while a separate camera films the face counts as head restrained. Population: slot-filled 7,329 unique studies; keyword matches 212 candidate studies after merging versions, every one decided; 49 prior recognizers, plus Adjoudani et al. 1997 from the target reference list and six works cited by Duchnowski et al. (Petajan 1984, Yuhas et al. 1989, Mase and Pentland 1991, Stork et al. 1992, Silsbee and Bovik 1993, Goldschen 1993): 56 prior, 12 without source text. Per-study labels, prior: no worn device named in the main text 42 of 56 (pattern match tier; the label rests on the absence of worn-device terms); head restrained by a helmet 1 [[6]](#ref-6); head-mounted camera on the mouth 1 [[4]](#ref-4); not determined 12 (the six early works above, whose camera mounting is not stated in the material at hand, and six later records without source text, among them Heckmann et al. 2002, which may share the helmet recordings). Usual design: no worn device named, 42 of 56. Worn-device keyword step (head-mounted, helmet, headcam, headset, head-worn) over the main text of every record up to 2004: 22 records hit, each decided at the matching passage; none besides the target evaluates a recognizer on worn-camera video; [[3]](#ref-3) and [[8]](#ref-8) name head cameras only as used by others or avoided; worn cameras outside recognition: Gagne et al. 1998 (headset camera for human lipreading), Elisei et al. 2001 and Odisio and Bailly 2003 (face tracking), and the IBM infrared profile headset patent [[5]](#ref-5). Target references: 8, all decided (6 included, 2 excluded). [concurrent]: [[10]](#ref-10). [later]: [[2]](#ref-2), [[9]](#ref-9). Read: [[4]](#ref-4), [[3]](#ref-3), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[10]](#ref-10), [[9]](#ref-9); abstract of [[2]](#ref-2); claims of [[5]](#ref-5). Known-item recall 0.67 (2 of 3 recognizers cited by the target and held in the collection found by the record search; Dupont and Luettin 2000 taken from the reference list).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Huang, J., Potamianos, G., Neti, C. “Improving Audio-Visual Speech Recognition with an Infrared Headset.” *Proc. ISCA Tutorial and Research Workshop on Audio-Visual Speech Processing (AVSP 2003)*, 2003, 175-178. <https://www.isca-archive.org/avsp_2003/huang03_avsp.html> Target. [wiki: isca-huang03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-huang03_avsp/article.md)
2. <a id="ref-2"></a>Huang, J., Potamianos, G., Connell, J., Neti, C. “Audio-Visual Speech Recognition Using an Infrared Headset.” *Speech Communication*, 2004, 44, 83-96. doi:[10.1016/j.specom.2004.10.007](https://doi.org/10.1016/j.specom.2004.10.007). Later; extended study of the same headset, small and large vocabulary, varied lighting. [later]
3. <a id="ref-3"></a>Duchnowski, P., Meier, U., Waibel, A. “See Me, Hear Me: Integrating Automatic Speech Recognition and Lip-Reading.” *Proc. 3rd International Conference on Spoken Language Processing (ICSLP 1994)*, 1994, 547-550. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; describes earlier work relying on head-mounted cameras. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
4. <a id="ref-4"></a>Adjoudani, A., Guiard-Marigny, T., Le Goff, B., Reveret, L., Benoit, C. “A Multimedia Platform for Audio-Visual Speech Processing.” *Proc. 5th European Conference on Speech Communication and Technology (Eurospeech 1997)*, 1997, 1671-1674. doi:[10.21437/Eurospeech.1997-476](https://doi.org/10.21437/Eurospeech.1997-476). Prior; head-mounted microcamera on blue-painted lips, isolated-word audio-visual recognition.
5. <a id="ref-5"></a>Chen, C. J., Wu, F. Y., Yeh, J. T. “Speech Recognition Aided by Lateral Profile Image.” *US Patent 6,185,529 B1 (International Business Machines Corp.), filed 14 September 1998*, 2001. <https://patents.google.com/patent/US6185529B1/en> Prior; headset with infrared light source and camera imaging the mouth profile, no recognition results.
6. <a id="ref-6"></a>Heckmann, M., Kroschel, K., Savariaux, C., Berthommier, F. “DCT-Based Video Features for Audio-Visual Speech Recognition.” *Proc. 7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002, 1925-1928. doi:[10.21437/ICSLP.2002-434](https://doi.org/10.21437/ICSLP.2002-434). Prior; head restrained by a helmet, separate camera, face markers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/dct-based-video-features-for-audio-visual-speech-recognition) [wiki: isca-heckmann02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann02_icslp/article.md)
7. <a id="ref-7"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of Visual Speech under Real World Conditions.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> Prior; face tracking for free movement in a room. [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)
8. <a id="ref-8"></a>Daubias, P., Deléglise, P. “Lip-reading Based on a Fully Automatic Statistical Model.” *Proc. 7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002. doi:[10.21437/ICSLP.2002-122](https://doi.org/10.21437/ICSLP.2002-122). Prior; natural images without make-up, markers or head camera. [wiki: isca-daubias02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-daubias02_icslp/article.md)
9. <a id="ref-9"></a>Huang, J., Visweswariah, K. “Combined Discriminative Training for Multi-Stream HMM-based Audio-Visual Speech Recognition.” *Proc. Interspeech 2009*, 2009, 1379-1382. doi:[10.21437/Interspeech.2009-426](https://doi.org/10.21437/Interspeech.2009-426). Later; same infrared headset, speaker-independent 87/20 split. [later] [wiki: isca-huang09b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-huang09b_interspeech/article.md) [wiki: isca-huang09b-cdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-huang09b-cdt/article.md) [wiki: isca-huang09b_combineddt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-huang09b_combineddt/article.md) [wiki: isca-huang09b_msavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-huang09b_msavsr/article.md)
10. <a id="ref-10"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *Proc. 8th European Conference on Speech Communication and Technology (Eurospeech 2003)*, 2003, 1293-1296. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Concurrent; same group, studio and office sets with full training data. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-in-challenging-environments) [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)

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
- [`components/M05/av-recognition-recording-environment.csv`](../../components/M05/av-recognition-recording-environment.csv): M05 topic "av-recognition-recording-environment", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [Audio-Visual Speech Recognition in Challenging Environments](../audio-visual-speech-recognition-in-challenging-environments/) (2003). First audio-visual recognizer tested on office-webcam and moving-car video: vision cut babble-noise error in both, but on real car audio its gain was small and inconsistent.
- [Audio-Visual Speech Recognition Using Lip Movement Extracted from Side-Face Images](../audio-visual-speech-recognition-using-lip-movement-extracted-from-side-face-images/) (2003). First reported speech recognition from a side camera on the lips, as a phone would see them; it beat audio alone in noise, but no frontal camera or hand-held phone was ever tested.
- [Automatic Lips Reading for Audio-Visual Speech Processing and Recognition](../automatic-lips-reading-for-audio-visual-speech-processing-and-recognition/) (2004). No shared measure: 53.8% on its own 10 words with 5 unseen speakers, below 74.5% for an earlier 10-digit lip reader on unseen speakers; its four lip height and width features explain much of the gap.
- [Efficient Likelihood Computation in Multi-Stream HMM based Audio-Visual Speech Recognition](../efficient-likelihood-computation-in-multi-stream-hmm-based-audio-visual-speech-recognition/) (2004). First audio-visual recognizer to pick visual Gaussians from another stream: 45 instead of 853 per frame at equal WER. Works only when that stream already holds the video features; speed never timed.
- [Mutual Information Based Visual Feature Selection for Lipreading](../mutual-information-based-visual-feature-selection-for-lipreading/) (2004). Level with the best on the IBM studio digit test set (28.88% vs 29.46% WER); ranking DCT coefficients by mutual information helps only for tiny feature sets, where LDA was already preferred.
- [Audio-Visual Continuous Speech Recognition Using a Coupled Hidden Markov Model](../audio-visual-continuous-speech-recognition-using-a-coupled-hidden-markov-model/) (2002). First on its XM2VTS digit split (24.6% error at 0 dB); a 2007 system reached about 5% on the same split and noise. Coupled audio-visual HMMs predate it and are never tested against simpler fusion.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

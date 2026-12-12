# Evaluation of Real-time Audio-Visual Speech Recognition

Peng Shen, Satoshi Tamura, Satoru Hayamizu. AVSP 2010 (International Conference on Auditory-Visual Speech Processing), Hakone, 2010. [ISCA Archive](https://www.isca-archive.org/avsp_2010/shen10_avsp.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced speech | Voiced audio-visual recordings |  | ● Standard (Training corpus of the same group.) |
| M02 Teacher signal | Transcripts only | Transcripts |  | ● Standard (No extra supervision.) |
| M03 Train / calibrate | Multi-stream triphone HMMs, 11 male training speakers; audio weight per SNR from a sweep | Multi-stream HMMs with tuned stream weights |  | ● Standard (Sweep data and run-time weight choice not stated.) |
| M04 Use-time act | Voiced connected digits, noise added at 10 dB | Voiced digits or words with added noise |  | ● Standard (Car and TV noise recorded separately and added.) |
| M05 Sensing | Web camera 15 fps, 160x120; microphone at about 1 m | Frontal camera plus microphone |  | ● Standard (Low frame rate and resolution.) |
| M06 Decoding | Power detector; optical-flow variances concatenated with MFCCs | Appearance or shape features with stream fusion |  | ● Standard (Optical flow from the same group's 2004 work.) |
| M07 Runtime aids | Connected-digit task | Small vocabulary |  | ● Standard (Grammar not described.) |
| M08 Output | Recognised digit string | Recognised words |  | ● Standard (Shown on screen.) |
| M09 Confirmation | None | None |  | – Not applicable (No dialogue turn.) |
| M10 Correction | None | None |  | – Not applicable (No correction.) |
| M11 Eval reference | Prompted digit strings | Prompted text |  | ● Standard (As usual.) |
| M12 Evaluation | Accuracy per noise condition; scored set not stated | Accuracy per noise condition on a fixed test set |  | ● Standard (Values consistent with 86 scored items; no significance test.) |
| M13 Hardware & limits | Whole audio-visual chain built to run live; scored on recorded files; no latency reported | Of 8 prior: live visual front end, recognition afterwards | 3 of 8 | ● Standard (Paper's design: 1 of 8 (Connell et al. 2003).) |

</details>

## Verdict

There is no shared measure to rank this system on: its audio-visual accuracy of 75.58% against 72.09% audio-only on Japanese connected digits with 10 dB white noise (Table 4) [[1]](#ref-1) comes from the authors' own four-speaker recordings, although the group's concurrent CENSREC-1-AV benchmark offered a shared test for the same task [[2]](#ref-2); the only matched comparison is the paper's offline chain, against which the online system is "only 6.68% lower" (Sec. 3.2.2). Its one changed component, a whole audio-visual chain built to run live (M13), is standard: Connell et al. ran a real-time audio-visual connected-digit prototype with a PC camera in 2003 and, like this paper, scored it on stored videos against offline experiments [[3]](#ref-3), uncited here. Its accuracies are not live either: they come from recorded video files read through the online path, with noise added to the audio beforehand (Secs. 3.1, 3.2.2). The conclusion that vision improves recognition in noise (Sec. 4) is not supported: every accuracy in Tables 4-7 equals a whole number divided by 86, consistent with about 86 scored items, which would make the audio-visual gains 0 to 3 items per condition, with no test of significance<!--calc-->. Today the streaming-versus-offline gap is small and favours vision in noise on a shared benchmark: Ma et al. report 2.6% word error for a streaming audio-visual model on LRS3, 0.6 points above its offline version, and 14.9% against 23.6% for streaming audio-only at 2.5 dB [[4]](#ref-4).

## Against the field, component by component

### M13 Device and operation: a live audio-visual recognition chain

**Usual approach:** Of 8 earlier studies with a determinable design that take a camera stream into speech recognition and address live operation (Appendix), 3 run only the visual front end live and recognise afterwards on recordings [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7); 2 use a live visual gate in front of an audio-only recogniser [[8]](#ref-8), [[9]](#ref-9); 2 cut computation toward real time and evaluate offline [[10]](#ref-10), [[11]](#ref-11); 1, Connell et al., runs the whole audio-visual chain live with feature fusion [[3]](#ref-3). This paper has Connell et al.'s design, with a 15 fps, 160x120 web camera (Sec. 2.3).

**State of the art:** No later work reports this task. On LRS3, Ma et al. (2023) put a streaming audio-visual model 0.6 points of word error behind its offline version (2.6%), slightly worse than streaming audio-only in clean speech but well ahead of it in pink noise (14.9% against 23.6% at 2.5 dB, Table 2) [[4]](#ref-4). On English sentences read to a robot, audio-visual was worse than audio-only both streaming and offline [[12]](#ref-12).

Connell et al. reported real-time operation "for small-vocabulary tasks, such as connected-digit recognition" and benchmarked "on stored videos against prior research experiments" [[3]](#ref-3), so the design and its evaluation by replayed recordings were in place seven years earlier (Appendix). What this paper adds is one number for the online path against its offline chain (Fig. 6), but the offline chain also had its lip tracking "checked and corrected" (Sec. 3.2.2), so the loss is not attributable to live operation alone (Sec. 3.2.2). No latency is reported (Secs. 2-3), and per-utterance normalisation of the visual features (Sec. 2.3) and decoding after the detector closes an utterance (Sec. 2.6) make it utterance-final, not streaming. Standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced speech | Voiced audio-visual recordings | – | standard |
| M02 Training-only supervision | Transcripts only | Transcripts | – | standard |
| M03 Training and adaptation | Multi-stream triphone HMMs, 11 male training speakers; audio weight per SNR from a sweep | Multi-stream HMMs with tuned stream weights | – | standard |
| M04 Use-time action | Voiced connected digits, noise added at 10 dB | Voiced digits or words with added noise | – | standard |
| M05 Sensors | Web camera 15 fps, 160x120; microphone at about 1 m | Frontal camera plus microphone | – | standard |
| M06 Processing and decoding | Power detector; optical-flow variances concatenated with MFCCs | Appearance or shape features with stream fusion | – | standard |
| M07 Lexicon and LM | Connected-digit task | Small vocabulary | – | standard |
| M08 Output | Recognised digit string | Recognised words | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted digit strings | Prompted text | – | standard |
| M12 Evaluation | Accuracy per noise condition; scored set not stated | Accuracy per noise condition on a fixed test set | – | standard |
| M13 Device and cost | Whole audio-visual chain built to run live; scored on recorded files; no latency reported | Of 8 prior: live visual front end, recognition afterwards (3) | – | standard |

## Where the claims outrun the evidence

- The title and abstract speak of real-time recognition of "live speech signals", but every reported accuracy comes from recorded video files read through the online path (Sec. 3.2.2), with noise added to the audio at 10 dB (Sec. 3.1); no accuracy from live capture is given.
- The visual gain behind the conclusion (Sec. 4) is consistent with 3, 0, 1, 2 and 2 of 86 scored items across the five noise conditions of Tables 4-7, while Sec. 3.1 describes 454 test utterances; neither the scored set nor a significance test is given<!--calc-->.
- The abstract's user "in a running car with window open" is simulated: car, television and music noises were recorded separately and added (Sec. 3.1). The competing-talker failure is the authors' own finding (Sec. 3.3).
- The "6.68% lower" figure (Sec. 3.2.2) mixes two changes, the online detector and uncorrected lip tracking; whether it is relative or absolute, and which of the white-noise conditions in Fig. 6 it summarises, is not stated.
- The audio stream weights per noise level (Table 3) come from a sweep run on the system itself (Sec. 3.2.1); how the live system picks a weight without knowing the noise level is not stated.

## What the field needs next

- M13: score the chain from live capture, report latency per stage, and split the online loss by swapping one stage at a time; Ma et al. show the gap can be under one point [[4]](#ref-4).
- M12: score the online chain on CENSREC-1-AV [[2]](#ref-2), state the scored items, and test the audio-visual gain for significance.
- M06: the authors' next step is a better speech detector (Sec. 4); the same group's audio-visual detector [[13]](#ref-13) should be put into the online chain and tested with a competing talker.

## Questions for the authors

- Over how many items are Tables 4-7 scored, and how do they relate to the 454 test utterances?
- Is the 6.68% figure relative or absolute, and over which of the Fig. 6 conditions?
- What is the delay between the end of an utterance and the displayed result?

## Appendix: literature search

Window: prior before 2010-03; [concurrent] 2010-03 to 2011-03; [later] after 2011-03 (first public 2010-09, AVSP 2010). The same system's earlier report at the ASJ spring meeting of 2010-03 (target reference 5) is a separate, shorter paper on the same design; it is listed as concurrent and adds no separate design.

**M13 live-audio-visual-speech-recognition-system.** Inclusion rule: speech recognition systems (acoustic, audio-visual or visual-only) that take a camera stream, alone or with a microphone, into the recognition chain (features, fusion or gating) and whose paper addresses live or real-time operation of any part of that chain; versions of one paper merged; works the target cites included even when outside the collection. Excluded: trackers or speech activity detectors with no recogniser, perception studies, assistive listening devices, synthesis and translation systems, offline recognisers whose paper does not address live operation. Counts: 6,075 unique studies slot-filled at M13; keyword matches over the recorded study descriptions (real-time, live, online or on-line, streaming, prototype, with a recognition term and a camera) cover 86 unique studies (98 candidates); 11 candidates were added from the target's reference list, the M06 topic table, a citation in Lee et al. 2007 and a same-group search. Decisions on all 109 candidates (97 unique): 9 include, 4 concurrent (the ASJ report, Ishi et al. 2010, Kolossa et al. 2010 and Tamura et al. 2010 [[13]](#ref-13)), 78 later or not live recognition systems, 18 other excludes. Prior population: 9 unique studies, 6 in the collection and 3 outside it (Connell et al. 2003 [[3]](#ref-3), Iyengar and Neti 2001 [[9]](#ref-9), Chan et al. 1998). Design labels: the 6 in the collection checked in the paper text and Connell et al. from its abstract (confirmed); Iyengar and Neti from its title; Chan et al. unlabelled. Live visual front end with recognition afterwards, 3 of 8; live visual gate on an audio-only recogniser, 2 of 8; cost reduced toward real time with offline evaluation, 2 of 8; whole audio-visual chain live with feature fusion, 1 of 8. Earlier papers by the same group with a live chain: 0. Read: [[3]](#ref-3) (abstract), [[8]](#ref-8), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[10]](#ref-10), [[11]](#ref-11); later [[4]](#ref-4), [[12]](#ref-12). Known-item recall: 0.83 (5 of 6 earlier in-collection studies found by the keyword run; Lee et al. 2007 added from the M06 topic table).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Shen, P., Tamura, S., Hayamizu, S. “Evaluation of real-time audio-visual speech recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/shen10_avsp.html> Target. AVSP 2010, Hakone, Japan. [wiki: isca-shen10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shen10_avsp/article.md)
2. <a id="ref-2"></a>Tamura, S., Miyajima, C., Kitaoka, N., Yamada, T., Tsuge, S., Takiguchi, T., et al. “CENSREC-1-AV: an audio-visual corpus for noisy bimodal speech recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/tamura10_avsp.html> Concurrent; same group; shared Japanese connected-digit audio-visual benchmark with noisy test sets. [concurrent] [wiki: isca-tamura10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tamura10_avsp/article.md)
3. <a id="ref-3"></a>Connell, J. H., Haas, N., Marcheret, E., Neti, C., Potamianos, G., Velipasalar, S. “A real-time prototype for small-vocabulary audio-visual ASR.” *Proc. IEEE International Conference on Multimedia and Expo (ICME 2003)*, 2003, II-469-472. doi:[10.1109/ICME.2003.1221655](https://doi.org/10.1109/ICME.2003.1221655). Prior; live audio-visual connected-digit prototype scored on stored videos; not cited by the target.
4. <a id="ref-4"></a>Ma, P., Moritz, N., Petridis, S., Fuegen, C., Pantic, M. “Streaming audio-visual speech recognition with alignment regularization.” *Proc. Interspeech 2023*, 2023, 1598-1602. doi:[10.21437/Interspeech.2023-487](https://doi.org/10.21437/Interspeech.2023-487). arXiv:[2211.02133](https://arxiv.org/abs/2211.02133). Later; streaming against non-streaming audio-visual recognition on LRS3, clean and pink noise. [later] [wiki: isca-ma23-streamingav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma23-streamingav/article.md) [wiki: isca-ma23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma23_interspeech/article.md) [wiki: arxiv-2211.02133](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2211.02133/article.md)
5. <a id="ref-5"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of visual speech under real world conditions.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> Prior; live face and lip tracking, recognition afterwards. [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)
6. <a id="ref-6"></a>Heckmann, M., Berthommier, F., Kroschel, K. “A hybrid ANN/HMM audio-visual speech recognition system.” *Proc. Auditory-Visual Speech Processing (AVSP 2001)*, 2001. <https://www.isca-archive.org/avsp_2001/heckmann01_avsp.html> Prior; lip parameters extracted in real time, recognition afterwards. [wiki: isca-heckmann01-annhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01-annhmm/article.md)
7. <a id="ref-7"></a>Goecke, R. “3D lip tracking and co-inertia analysis for improved robustness of audio-video automatic speech recognition.” *Proc. Auditory-Visual Speech Processing (AVSP 2005)*, 2005. <https://www.isca-archive.org/avsp_2005/goecke05_avsp.html> Prior; real-time stereo lip tracker, recognition on a recorded corpus. [wiki: isca-goecke05_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-goecke05_avsp/article.md)
8. <a id="ref-8"></a>Lee, S., Park, J., Kim, E. “Preventing an external acoustic noise from being misrecognized as a speech recognition object by confirming the lip movement image signal.” *Proc. Interspeech 2007*, 2007, 718-721. doi:[10.21437/Interspeech.2007-298](https://doi.org/10.21437/Interspeech.2007-298). Prior; lip-movement check gating a live recogniser; not cited by the target. [wiki: isca-lee07b_lipvad](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee07b_lipvad/article.md) [wiki: isca-lee07b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee07b_interspeech/article.md)
9. <a id="ref-9"></a>Iyengar, G., Neti, C. “A vision-based microphone switch for speech intent detection.” *Proc. IEEE ICCV Workshop on Recognition, Analysis, and Tracking of Faces and Gestures in Real-Time Systems*, 2001, 101-105. doi:[10.1109/RATFG.2001.938917](https://doi.org/10.1109/RATFG.2001.938917). Prior; live visual switch for a recogniser's microphone; not cited by the target.
10. <a id="ref-10"></a>Lee, J., Kim, J. “An efficient lipreading method using the symmetry of lip.” *Proc. Eurospeech 2001*, 2001, 1019-1022. doi:[10.21437/Eurospeech.2001-292](https://doi.org/10.21437/Eurospeech.2001-292). Prior; feature reduction for real-time lipreading, offline evaluation. [wiki: isca-lee01b_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee01b_eurospeech/article.md)
11. <a id="ref-11"></a>Marcheret, E., Chu, S. M., Goel, V., Potamianos, G. “Efficient likelihood computation in multi-stream HMM based audio-visual speech recognition.” *Proc. Interspeech 2004 (ICSLP)*, 2004, 2297-2300. doi:[10.21437/Interspeech.2004-680](https://doi.org/10.21437/Interspeech.2004-680). Prior; decoding cost reduced toward real time, offline evaluation. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/efficient-likelihood-computation-in-multi-stream-hmm-based-audio-visual-speech-recognition) [wiki: isca-marcheret04-interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-marcheret04-interspeech/article.md) [wiki: isca-marcheret04_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-marcheret04_interspeech/article.md)
12. <a id="ref-12"></a>Goetzee, S., Li, Y., Hindriks, K. “Can real-time lipreading improve speech recognition? A systematic exploration using human-robot interaction data.” *Proc. IEEE/RSJ International Conference on Intelligent Robots and Systems (IROS 2025)*, 2025, 20608-20615. doi:[10.1109/IROS60139.2025.11246474](https://doi.org/10.1109/IROS60139.2025.11246474). Later; streaming and offline audio-visual models on English read sentences to a robot, no added noise. [later] [wiki: iros-11246474-lipreadhri](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/iros-11246474-lipreadhri/article.md)
13. <a id="ref-13"></a>Tamura, S., Ishikawa, M., Hashiba, T., Takeuchi, S., Hayamizu, S. “A robust audio-visual speech recognition using audio-visual voice activity detection.” *Proc. Interspeech 2010*, 2010, 2694-2697. doi:[10.21437/Interspeech.2010-714](https://doi.org/10.21437/Interspeech.2010-714). Concurrent; same group; audio-visual detector ahead of audio-visual recognition. [concurrent] [wiki: isca-tamura10c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tamura10c_interspeech/article.md)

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
- [`components/M13/live-audio-visual-speech-recognition-system.csv`](../../components/M13/live-audio-visual-speech-recognition-system.csv): M13 topic "live-audio-visual-speech-recognition-system", every candidate paper with its decision (6075 slot-filled, 86 pattern match, usual design in 3, 9 read in full)


## More reviews in Lip & face video

- [A robust audio-visual speech recognition using audio-visual voice activity detection](../a-robust-audio-visual-speech-recognition-using-audio-visual-voice-activity-detection/) (2010). No shared measure: an audio-visual speech detector before audio-visual digit recognition adds 3.3 and 1.4 points at 5 dB, but the pairing existed in 2009 and the gains carry no spread or test.
- [A Study of Influence of Word Lip Reading by Change of Frame Rate](../a-study-of-influence-of-word-lip-reading-by-change-of-frame-rate/) (2010). No shared measure: 94.6% on its own 25-word Japanese corpus with 60 fps video, 90% or more at matched rates down to 10 fps; its claim that test frame rate matters more may stem from the matcher.
- [An Investigation Into Features For Multi-View Lipreading](../an-investigation-into-features-for-multi-view-lipreading/) (2010). No shared measure: on two speakers a new DCT mask cut frontal-trained profile WER from 45.56% to 22.78%; first error curve over ten head angles. The mask was chosen using the profile test data.
- [Evaluation of a Silent Speech Interface Based on Magnetic Sensing](../evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing/) (2010). PMA sensing and velocity-only HMM features are standard; one speaker spoke aloud, pooled sessions were re-split at random, and endpoints came from audio.
- [Improving Visual Features for Lip-reading](../improving-visual-features-for-lip-reading/) (2010). No earlier result on its 12-speaker corpus to compare with: 0.44 speaker-independent viseme accuracy against 0.78 for audio. Its feature steps follow earlier IBM work; AAM over DCT is contested.
- [Investigating the role of the Lombard reflex in visual and audiovisual speech recognition](../investigating-the-role-of-the-lombard-reflex-in-visual-and-audiovisual-speech-recognition/) (2010). No shared measure: a two-speaker study finding that Lombard speech hurts lip reading, after a 2001 Lombard test and not borne out on 54 speakers; its fusion loses to audio on clean speech.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

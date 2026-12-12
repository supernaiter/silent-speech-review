# Comparing Audio- and A-Posteriori-Probability-Based Stream Confidence Measures for Audio-Visual Speech Recognition

Martin Heckmann, Thorsten Wild, Frédéric Berthommier, Kristian Kroschel. Eurospeech 2001, Aalborg, 2001. [doi:10.21437/Eurospeech.2001-293](https://doi.org/10.21437/Eurospeech.2001-293)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | One speaker reading number strings aloud | Recorded voiced speech |  | ● Standard (–) |
| M02 Teacher signal | Forced-alignment phoneme labels, copied to video | Frame or phoneme labels |  | ● Standard (Labelling procedure from the group's 2000 paper.) |
| M03 Train / calibrate | Entropy, top-3 dispersion and voicing index compared; one weight per test from a fitted sigmoid | One reliability measure, or trained weights, with no comparison, of 12 automatic | 10 of 12 | ● Standard (Measures compared earlier in noise (Meier et al. 1996); the group re-ran the comparison in 2002 and kept entropy in 2003; values in-sample (Sec. 4).) |
| M04 Use-time act | Voiced speech, audio and video | Voiced speech |  | ● Standard (–) |
| M05 Sensing | Microphone audio with added noise; six geometric lip features from chroma key | Microphone plus mouth-region video |  | ● Standard (–) |
| M06 Decoding | Hybrid MLP/HMM per stream; posteriors fused by geometric weighting | Generative HMM or Gaussian-mixture scoring |  | ● Standard (The group's recognizer, unchanged here.) |
| M07 Runtime aids | Continuous number strings | Closed vocabulary |  | ● Standard (–) |
| M08 Output | Word sequence | Word sequence |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | Single-speaker corpus of 1712 utterances; split not stated | Small one-speaker or few-speaker corpora |  | ● Standard (–) |
| M12 Evaluation | Mean relative WER above the hand-set optimum, 5 noises x 12 SNRs | WER over SNR with added noise |  | ● Standard (Entropy-voicing gap not established: no paired comparison; no held-out noise.) |
| M13 Hardware & limits | Cost not given | Not reported in this era |  | ✕ Not reported (–) |

</details>

## Verdict

No earlier result shares the headline measure: over 60 noise and SNR conditions, the weight set from posterior entropy lands 4.45% (relative) above the hand-set optimum of each condition, against 4.81% for the voicing index and 5.91% for dispersion [[1]](#ref-1), while the closest earlier comparison, entropy against SNR weights in three noises, reported only "roughly the same performance" [[2]](#ref-2); today the anchor is the group's own [later] journal re-run of the criteria comparison on this system [[3]](#ref-3), after which they kept entropy alone [[4]](#ref-4) (Appendix). The one changed component, the reliability measure that sets the audio-video weight (M03), is standard: 2 of the 12 earlier recognizers that set weights automatically already compared measures, one a posterior-based against a signal-based one in noise [[2]](#ref-2), and voicing-driven weights had been tested a year earlier [[5]](#ref-5) (Appendix). What the paper adds is breadth: five noises at 12 SNR levels each, where Meier et al. tested seven conditions. Its ranking of entropy above the voicing index is not established: a 0.36-point gap against spreads of 5 to 7 points across conditions<!--calc-->, with no paired comparison or test, and all three values are in-sample, each sigmoid fitted and scored on the same 60 conditions (Sec. 4). The results section's "perform very similar" (Sec. 5) is what the data show.

## Against the field, component by component

### M03 Calibration: which reliability measure sets the audio-video weight

**Usual approach:** Of the 28 earlier audio-visual recognizers, 18 state a weight rule and 12 of these set weights automatically: 5 from a posterior or likelihood confidence such as entropy [[6]](#ref-6), 2 from SNR or voicing [[5]](#ref-5), 2 from both, 3 by training; 10 of the 12 use one measure, or none, without comparing alternatives (Appendix). The paper runs entropy, dispersion and a voicing index on one recognizer, each mapped to one weight per test by a sigmoid (Secs. 2-4).

**State of the art:** On this system the group's [later] journal paper again compares "different criteria to estimate the reliability of the audio stream" and derives the mapping from them [[3]](#ref-3); by 2003 the mapping is built from entropy alone over the same 60 noise scenarios [[4]](#ref-4). In the field, work moved to frame-dependent reliability indicators [[7]](#ref-7) and in 2022 to a [later] fusion network fed with several reliability measures that "even outperforms oracle dynamic stream-weighting", 51% relative WER reduction against audio-only on LRS2 and LRS3 [[8]](#ref-8).

The comparison was not new. Meier et al. set entropy weights, whose bias was tuned to each tested noise (Sec. 3.1 there), against SNR weights "determined automatically" in white, music and motor noise on one speaker's 30 test sequences [[2]](#ref-2). Potamianos and Neti compared three likelihood measures on clean audio: dispersion best (55.19% phone accuracy), entropy 54.44% [[9]](#ref-9). Voicing had already set utterance-level exponents in babble, 35.27% WER against 36.61% with global exponents [[5]](#ref-5); the [concurrent] paper the target cites tests it again [[10]](#ref-10). Relative to the group's 2000 system, which needed a known SNR [[11]](#ref-11), the step is one sigmoid per measure fitted across five noises and 12 SNRs; the [concurrent] companion paper uses the entropy mapping, 21.4% WER at -6 dB babble against 20.9% hand-set [[12]](#ref-12).

The authors explain why their ranking differs from Potamianos and Neti's: that comparison was "on clean speech with intent to perform a frame dependent fusion" (Sec. 6); dispersion here also covers 3 phoneme posteriors (Sec. 3.1), there N-best log-likelihoods, so the results do not conflict. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | One speaker reading number strings aloud | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Forced-alignment phoneme labels, copied to video | Frame or phoneme labels | – | standard |
| M03 Training and adaptation | Entropy, top-3 dispersion and voicing index compared; one weight per test from a fitted sigmoid | One reliability measure, or trained weights, with no comparison, of 12 automatic (10) | – | standard |
| M04 Use-time action | Voiced speech, audio and video | Voiced speech | – | standard |
| M05 Sensors | Microphone audio with added noise; six geometric lip features from chroma key | Microphone plus mouth-region video | – | standard |
| M06 Processing and decoding | Hybrid MLP/HMM per stream; posteriors fused by geometric weighting | Generative HMM or Gaussian-mixture scoring | – | standard |
| M07 Lexicon and LM | Continuous number strings | Closed vocabulary | – | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Single-speaker corpus of 1712 utterances; split not stated | Small one-speaker or few-speaker corpora | – | standard |
| M12 Evaluation | Mean relative WER above the hand-set optimum, 5 noises x 12 SNRs | WER over SNR with added noise | – | standard |
| M13 Device and cost | Cost not given | Not reported in this era | – | not reported |

## Where the claims outrun the evidence

- "The entropy criterion slightly is better than the Voicing Index" (Sec. 7). The variances of Table 1 (0.0028, 0.0048, 0.0038) give standard deviations of about 5.3, 6.9 and 6.2 points across conditions<!--calc-->. These are spreads over a fixed set of conditions scored by all three measures, so the deciding quantity is the paired per-condition difference, which the paper does not report; without it the 0.36-point entropy-voicing gap is not shown to exceed that variation.
- Each sigmoid minimizes the error over "all noise types and all SNR values (altogether 60 values)" (Sec. 4), and Table 1 averages over the same 60: it measures curve fit, not transfer to a new noise. The optimum was set "manually" (Sec. 4) on unnamed data.
- The authors concede that the voicing index used speech segments detected "externally on clean speech" (Sec. 6). That favours the voicing index, so it does not explain its second place.
- The voicing mapping was built from 288 database sentences with white noise at 0 dB (Sec. 3.2), yet white noise is one of the two noises where the voicing index errs (Sec. 5); overlap with the test sentences is not stated.

## What the field needs next

- M03: fit each sigmoid on four noises and score on the fifth, with optimal weights chosen on training data.
- M12: paired per-condition differences between measures, with a test.

## Questions for the authors

- On which data were the optimal weights and the sigmoids obtained, and what are the fitted parameters?
- Does the ranking hold under the fitted criterion, the mean squared relative error (Eq. 6)?

## Appendix: literature search

- M03, avsr-stream-weight-setting. Inclusion rule: audio-visual recognizers (audio plus mouth video in, words or speech units out; perception, synthesis, enhancement, tracking-only and corpus-only studies and single-modality recognizers excluded; versions merged by title; every recognizer the target cites added), dated against 2001-09: prior before 2001-03, [concurrent] 2001-03 to 2002-03, later work excluded; each labelled for how stream weights are set and, when set automatically, for the reliability measure used and whether two or more measures are compared. Counts: keyword population 1011 unique studies of all years (pattern match), 7345 with the processing slot filled (slot-filled); every candidate given an include or exclude decision. Prior population 28: 21 classified (per-study labels: automatic or trained 12, manually per condition 4, none or fixed 2, not stated 3; 18 state a rule), 7 unclassified (6 cited works whose rule is not described in the citing text, 1 with no source text). Of the 12 automatic: posterior or likelihood confidence 5, signal-based 2, both 2, trained with no measure 3; comparing two or more measures 2 ([[2]](#ref-2), [[9]](#ref-9)); Adjoudani and Benoît 1996 is labelled from the target's description (Sec. 3.1), which leaves open whether it compared entropy with dispersion (if so, 3). Meier et al. 1996 is labelled here from its own text; the review of [[12]](#ref-12) left it unclassified, hence its 11 of 17 against 12 of 18 here. [concurrent] included 9, among them [[12]](#ref-12) and [[10]](#ref-10). Deciding priors read: [[2]](#ref-2), [[9]](#ref-9), [[5]](#ref-5), [[11]](#ref-11), [[6]](#ref-6); later work read for the state of the art: [[8]](#ref-8), [[4]](#ref-4); also cited: [[3]](#ref-3), [[7]](#ref-7). Known-item recall 1.0 (2 of 2 cited recognizers in the collection).
- Corpus check for the standing: keyword matches for the corpus name over all main texts find only the group's own papers (2000, 2001, 2002); the 2003 paper uses the same single-speaker database [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Heckmann, M., Wild, T., Berthommier, F., Kroschel, K. “Comparing audio- and a-posteriori-probability-based stream confidence measures for audio-visual speech recognition.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001, 1023–1026. doi:[10.21437/Eurospeech.2001-293](https://doi.org/10.21437/Eurospeech.2001-293). Target. [wiki: isca-heckmann01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01_eurospeech/article.md)
2. <a id="ref-2"></a>Meier, U., Hürst, W., Duchnowski, P. “Adaptive bimodal sensor fusion for automatic speechreading.” *IEEE International Conference on Acoustics, Speech, and Signal Processing (ICASSP 1996)*, 1996, 833–836. doi:[10.1109/ICASSP.1996.543250](https://doi.org/10.1109/ICASSP.1996.543250). Prior; entropy weights against SNR weights in white, music and motor noise.
3. <a id="ref-3"></a>Heckmann, M., Berthommier, F., Kroschel, K. “Noise adaptive stream weighting in audio-visual speech recognition.” *EURASIP Journal on Applied Signal Processing*, 2002, 2002(11). doi:[10.1155/S1110865702206150](https://doi.org/10.1155/S1110865702206150). Later; same group and system; compares reliability criteria and derives the mapping. [later]
4. <a id="ref-4"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Effects of image distortions on audio-visual speech recognition.” *Auditory-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/heckmann03_avsp.html> Later; same group and database; entropy-only mapping over 60 noise scenarios. [later] [wiki: isca-heckmann03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann03_avsp/article.md)
5. <a id="ref-5"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-visual speech recognition (Workshop 2000 final report).” *IDIAP Research Report RR-00-35*, 2000. <https://publications.idiap.ch/attachments/reports/2000/rr00-35.pdf> Prior; voicing-based utterance stream exponents in babble noise. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
6. <a id="ref-6"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *3rd International Conference on Spoken Language Processing (ICSLP 94)*, 1994. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; entropy weights computed during recognition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
7. <a id="ref-7"></a>Garg, A., Potamianos, G., Neti, C., Huang, T. S. “Frame-dependent multi-stream reliability indicators for audio-visual speech recognition.” *IEEE International Conference on Acoustics, Speech, and Signal Processing (ICASSP 2003)*, 2003, I-24–I-27. doi:[10.1109/ICASSP.2003.1198707](https://doi.org/10.1109/ICASSP.2003.1198707). Later; frame-dependent reliability indicators. [later]
8. <a id="ref-8"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22, 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; decision fusion net over hybrid posteriors with reliability inputs. [later] [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md) [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
9. <a id="ref-9"></a>Potamianos, G., Neti, C. “Stream confidence estimation for audio-visual speech recognition.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; three posterior or likelihood confidence measures compared on clean audio; cited by the target. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
10. <a id="ref-10"></a>Glotin, H., Vergyri, D., Neti, C., Potamianos, G., Luettin, J. “Weighting schemes for audio-visual fusion in speech recognition.” *IEEE International Conference on Acoustics, Speech, and Signal Processing (ICASSP 2001)*, 2001, 173–176. doi:[10.1109/ICASSP.2001.940795](https://doi.org/10.1109/ICASSP.2001.940795). Concurrent; target ref. 8; voicing-index weights. [concurrent]
11. <a id="ref-11"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-739](https://doi.org/10.21437/ICSLP.2000-739). Prior; same group, system and corpus, hand-set weight. [wiki: isca-heckmann00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann00_icslp/article.md)
12. <a id="ref-12"></a>Heckmann, M., Berthommier, F., Kroschel, K. “A hybrid ANN/HMM audio-visual speech recognition system.” *International Conference on Auditory-Visual Speech Processing (AVSP 2001)*, 2001, 189–194. <https://www.isca-archive.org/avsp_2001/heckmann01_avsp.html> Concurrent; same group, system and corpus; entropy-driven automatic weight. [concurrent] [wiki: isca-heckmann01-annhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01-annhmm/article.md) [wiki: isca-heckmann01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01_avsp/article.md)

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
- [`components/M03/avsr-stream-weight-setting.csv`](../../components/M03/avsr-stream-weight-setting.csv): M03 topic "avsr-stream-weight-setting", every candidate paper with its decision (7345 slot-filled, 1011 pattern match, usual design in 15, 7 read in full)


## More reviews in Lip & face video

- [A hybrid ANN/HMM audio-visual speech recognition system](../a-hybrid-ann-hmm-audio-visual-speech-recognition-system/) (2001). Babble-noise results on a one-speaker number corpus (21.4% error at -6 dB against 22.1% video-only); the automatic audio-video weight is fitted and tested on the same noises.
- [Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans](../large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans/) (2001). Best result of its time on IBM's large-vocabulary audio-visual corpus (25.6% vs 35.21% WER in babble), but its machine-vs-human comparison uses different speakers, utterances and training conditions.
- [DCT-based video features for audio-visual speech recognition](../dct-based-video-features-for-audio-visual-speech-recognition/) (2002). First video-only result on its one-speaker number corpus (28% WER); its finding that DCT beats geometric lip features rests on two different speakers and corpora.
- [Audio-Visual Speech Modeling for Continuous Speech Recognition](../audio-visual-speech-modeling-for-continuous-speech-recognition/) (2000). Best result of its time on continuous M2VTS digits (1.2% clean error vs 2.6% before), but the margin comes from a stronger acoustic model, not from fusion or the asynchrony modelling of the title.
- [Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system](../labeling-audio-visual-speech-corpora-and-training-an-ann-hmm-audio-visual-speech-recognition-system/) (2000). First results on a new one-speaker number corpus (4.0% audio, 35.1% video-only error); the automatic labelling was not new and is judged only by downstream error rates.
- [Stream weight optimization of speech and lip image sequence for audio-visual speech recognition](../stream-weight-optimization-of-speech-and-lip-image-sequence-for-audio-visual-speech-recognition/) (2000). One speaker's Japanese words: 55 to 56 points over audio-only in heavy noise, all from the video stream; no gain in clean speech, and the weight estimator is never compared with other methods.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

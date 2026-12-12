# A hybrid ANN/HMM audio-visual speech recognition system

Martin Heckmann, Frédéric Berthommier, Kristian Kroschel. AVSP 2001, Aalborg. [isca-archive.org/avsp_2001/heckmann01_avsp](https://www.isca-archive.org/avsp_2001/heckmann01_avsp.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | One male speaker reading NUMBERS95 number strings aloud | Recorded voiced speech |  | ● Standard (–) |
| M02 Teacher signal | Forced-alignment phoneme labels, copied to video | Frame or phoneme labels |  | ● Standard (Labelling procedure from the group's 2000 paper (Sec. 3.2).) |
| M03 Train / calibrate | One weight per test set from averaged posterior entropy | Automatic or trained weights, of 17 stating a rule | 11 of 17 | ● Standard (No earlier test in noise of local against global weights; fitting data not stated (Secs. 4.3, 5).) |
| M04 Use-time act | Voiced speech, audio and video | Voiced speech |  | ● Standard (–) |
| M05 Sensing | 8 kHz audio plus noise; six chroma-key lip parameters, 25 frames/s | Microphone plus mouth-region video |  | ● Standard (Lip ink and chroma key limit use to the laboratory (Sec. 2).) |
| M06 Decoding | Hybrid MLP/HMM per stream; posteriors fused by geometric weighting | Generative HMM or Gaussian-mixture scoring, of 27 | 18 of 27 | ● Standard (The group's 2000 recognizer; geometric weighting from its [concurrent] ICASSP paper.) |
| M07 Runtime aids | 30-number dictionary, continuous number strings | Closed vocabulary |  | ● Standard (–) |
| M08 Output | Word sequence | Word sequence |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | AVNB95: one speaker, 1712 sentences split in two halves | Small one-speaker or few-speaker corpora |  | ● Standard (–) |
| M12 Evaluation | WER per SNR for babble and car noise, hand-set and automatic weights | WER over SNR with added noise |  | ● Standard (Both reported noises were used to fit the mapping (Secs. 4.3, 5).) |
| M13 Hardware & limits | Blue lip ink for chroma keying; cost not given | Not reported in this era |  | ✕ Not reported (Real-time lip extraction depends on lip colouring (Sec. 2).) |

</details>

## Verdict

No earlier result shares the headline's condition: with babble noise at -6 dB the entropy-driven fusion reaches 21.4% word error rate (WER) against 22.1% video-only and 97.9% audio-only on one male speaker's number strings [[1]](#ref-1), the group's earlier paper on these recordings gave only white-noise curves and 35.1% video-only WER [[2]](#ref-2), and no other group has used the corpus since (Appendix). The recognizer (M06) is standard: it is the group's 2000 hybrid [[2]](#ref-2). The changed component, an automatic fusion weight from posterior entropy (M03), is standard: 11 of the 17 earlier recognizers that state a rule set weights automatically (Appendix), and its trade, no per-condition or SNR-driven offset [[3]](#ref-3), [[4]](#ref-4) at the price of one weight per test set (Sec. 5), has no earlier test in noise to settle it. The stated aim that the mapping be "applicable to new, previously unseen noise conditions" (Sec. 7) is untested: both reported noises are among the five used to fit it (Sec. 4.3).

## Against the field, component by component

### M03 Calibration: setting the audio-video weight from posterior entropy

**Usual approach:** Of the 17 earlier audio-visual recognizers that state a weight rule (20 classified, Appendix), 11 set weights automatically, from posterior entropy [[3]](#ref-3), [[4]](#ref-4), local confidence fitted on held-out data [[5]](#ref-5) or discriminative training, although the two entropy schemes add an offset set per noise condition [[3]](#ref-3) or from the SNR [[4]](#ref-4); 4 set them manually per noise condition, among them the group's 2000 system, which assumed the SNR known [[2]](#ref-2). The paper maps the test-set average of the audio posterior entropy to one weight through a sigmoid fitted over five noises at 12 SNR values (Secs. 4.3, 5).

**State of the art:** In 2022 a [later] fusion network fed with per-stream hybrid posteriors and time-varying reliability measures outperforms oracle dynamic stream weighting on LRS2 and LRS3, 51% relative WER reduction over hybrid audio-only [[6]](#ref-6); with no later result on this corpus (Appendix), the gap is one of design.

At the five tabulated babble SNRs the automatic weight trails the hand-set one by at most 1.0 point (21.4% against 20.9% at -6 dB, 7.9% against 6.9% at 6 dB, about 14% relative<!--calc-->; Table 2); the authors concede it is "slightly worse than the results obtained form the video channel alone" at high WER (Sec. 6). Verdict: standard. Earlier entropy weights were frame-level, "computed dynamically during recognition" [[3]](#ref-3), but rested on that offset; the paper's mapping needs neither the noise condition nor the SNR. The only fully automatic local scheme, Potamianos and Neti's, gains a further 20% phone classification accuracy over global exponents on clean audio [[5]](#ref-5), so none of the 17 earlier recognizers stating a rule shows local weights beating a global one in noise (Appendix). One weight per test set (Sec. 5) leaves noise that changes within a session untracked.

### M06 Processing: hybrid MLP posteriors fused by geometric weighting

**Usual approach:** Of 27 classified earlier audio-visual recognizers, 18 score frames generatively and 9 with neural networks (Appendix), among them the group's hybrid on these recordings [[2]](#ref-2). Geometric weighting, one parameter from video only to audio only (Sec. 4.2), comes from the group's [concurrent] ICASSP paper on the same corpus [[7]](#ref-7).

**State of the art:** As for M03, the 2022 fusion network [[6]](#ref-6).

At 3 dB babble the hand-set fusion gives 11.3% against 54.1% audio-only and 22.1% video-only (Table 2), half the error of the better stream<!--calc-->, so the synergy claim (Sec. 6) holds. No gain over 2000 can be credited to the rule: the noise differs and the video stream itself fell from 35.1% [[2]](#ref-2) to 22.1% (Sec. 3.2). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | One male speaker reading NUMBERS95 number strings aloud | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Forced-alignment phoneme labels, copied to video | Frame or phoneme labels | – | standard |
| M03 Training and adaptation | One weight per test set from averaged posterior entropy | Automatic or trained weights, of 17 stating a rule (11) | – | standard |
| M04 Use-time action | Voiced speech, audio and video | Voiced speech | – | standard |
| M05 Sensors | 8 kHz audio plus noise; six chroma-key lip parameters, 25 frames/s | Microphone plus mouth-region video | – | standard |
| M06 Processing and decoding | Hybrid MLP/HMM per stream; posteriors fused by geometric weighting | Generative HMM or Gaussian-mixture scoring, of 27 (18) | – | standard |
| M07 Lexicon and LM | 30-number dictionary, continuous number strings | Closed vocabulary | – | standard |
| M08 Output | Word sequence | Word sequence | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | AVNB95: one speaker, 1712 sentences split in two halves | Small one-speaker or few-speaker corpora | – | standard |
| M12 Evaluation | WER per SNR for babble and car noise, hand-set and automatic weights | WER over SNR with added noise | – | standard |
| M13 Device and cost | Blue lip ink for chroma keying; cost not given | Not reported in this era | – | not reported |

## Where the claims outrun the evidence

- "During the development we considered a wide range of noise types and SNR values to make it also applicable to new, previously unseen noise conditions" (Sec. 7): the mapping was fitted on babble, factory1, factory2, white and car noise (Sec. 4.3), and results are shown only for babble and car (Figs. 2-3). The [concurrent] companion paper fits the same sigmoid on all 60 noise and SNR conditions, with optimal weights found "by adapting the fusion parameter manually" [[8]](#ref-8).
- "A small deterioration in comparison to the optimal scores" (Sec. 6): neither paper names the data on which the optimal weights and the mapping were obtained; if that was the test half, which neither paper excludes (Secs. 4.3, 5), both audio-visual curves are optimistic.
- The authors note that the result may change with "a transition to a multispeaker application" (Sec. 6).

## What the field needs next

- M03: fit the mapping on four noises and test on the fifth, with optimal weights chosen on the training half.
- M03: frame-level entropy weights against the test-set average on the same recordings.
- M11: a second speaker.

## Questions for the authors

- On which half of the corpus were the optimal fusion parameters and the sigmoid obtained?
- How many words does the test half hold, and how much does WER move between trainings?
- Which changes took video-only WER from 35.1% (2000) to 25.9% (Table 1)?
- Why is clean audio WER 0.6% in Sec. 3.2 but 0.8% in Table 2?

## Appendix: literature search

- M03, avsr-stream-weight-setting. Inclusion rule: audio-visual recognizers (audio plus mouth video in, words or speech units out; perception, synthesis, enhancement, tracking-only and corpus-only studies and single-modality recognizers excluded; versions merged by title; every recognizer the target cites added; target excluded), dated against 2001-09: prior before 2001-03, [concurrent] 2001-03 to 2002-03; each labelled for how stream weights are set. Counts: keyword population 1011 unique studies of all years (pattern match), 7345 with the processing slot filled (slot-filled); every candidate given an include or exclude decision, those first public after 2002-03 excluded as [later]. Prior population 28: 21 in the collection and 7 cited by the target and absent from it. Of the 20 classified (confirmed, per-study labels): automatic or trained 11, manually per condition 4, none or fixed 2, not stated 3; 11 of the 17 that state a rule; unclassified 8 (the 7 cited works, whose rule the target does not describe, and 1 with no source text). Earlier entropy or confidence weights read: [[3]](#ref-3) and [[4]](#ref-4) (frame-level, with a per-condition or SNR-driven offset), [[5]](#ref-5) (local, held-out estimation, clean audio only); same-group prior read: [[2]](#ref-2); [concurrent] included 8, among them [[8]](#ref-8) and the target's ref. 18 [[7]](#ref-7), same corpus, publisher abstract only. Later work read for the state of the art: [[6]](#ref-6). Known-item recall 1.0 (2 of 2 cited recognizers in the collection).
- M06, avsr-frame-classifier-hybrid. Inclusion rule: the same population, labelled for the frame or state scorer. Counts: keyword population 1011 unique studies (pattern match), 7345 slot-filled. Of the 27 classified priors (1 unclassified): generative HMM or Gaussian mixture 18, neural network 9 (6 in the collection, 3 cited by the target: Stork et al. 1992, Bregler et al. 1993, Meier et al. 1996, labelled from the target's Sec. 1). Read: [[2]](#ref-2), [[3]](#ref-3). Known-item recall 1.0.
- Corpus check for the standing: keyword matches for the corpus name (AVNB) over all main texts: only the group's 2000 paper, the target and the group's 2002 paper on a different speaker.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Heckmann, M., Berthommier, F., Kroschel, K. “A hybrid ANN/HMM audio-visual speech recognition system.” *International Conference on Auditory-Visual Speech Processing (AVSP 2001)*, 2001, 189–194. <https://www.isca-archive.org/avsp_2001/heckmann01_avsp.html> Target. [wiki: isca-heckmann01-annhmm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01-annhmm/article.md) [wiki: isca-heckmann01_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01_avsp/article.md)
2. <a id="ref-2"></a>Heckmann, M., Berthommier, F., Savariaux, C., Kroschel, K. “Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-739](https://doi.org/10.21437/ICSLP.2000-739). Prior; same group, system and corpus, hand-set weight. [wiki: isca-heckmann00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann00_icslp/article.md)
3. <a id="ref-3"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *3rd International Conference on Spoken Language Processing (ICSLP 94)*, 1994. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; entropy weights computed during recognition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
4. <a id="ref-4"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of visual speech under real world conditions.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> Prior; entropy weights from network activations. [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)
5. <a id="ref-5"></a>Potamianos, G., Neti, C. “Stream confidence estimation for audio-visual speech recognition.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000. doi:[10.21437/ICSLP.2000-643](https://doi.org/10.21437/ICSLP.2000-643). Prior; local confidence-dependent stream exponents estimated on held-out data; cited by the target. [wiki: isca-potamianos00c_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos00c_icslp/article.md)
6. <a id="ref-6"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22, 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; decision fusion net over hybrid posteriors with reliability inputs. [later] [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md) [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
7. <a id="ref-7"></a>Heckmann, M., Berthommier, F., Kroschel, K. “Optimal weighting of posteriors for audio-visual speech recognition.” *IEEE International Conference on Acoustics, Speech, and Signal Processing (ICASSP 2001)*, 2001. doi:[10.1109/ICASSP.2001.940792](https://doi.org/10.1109/ICASSP.2001.940792). Concurrent; same group and corpus; introduces geometric weighting; target ref. 18. [concurrent]
8. <a id="ref-8"></a>Heckmann, M., Wild, T., Berthommier, F., Kroschel, K. “Comparing audio- and a-posteriori-probability-based stream confidence measures for audio-visual speech recognition.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001. doi:[10.21437/Eurospeech.2001-293](https://doi.org/10.21437/Eurospeech.2001-293). Concurrent; same group, system and corpus. [concurrent] [wiki: isca-heckmann01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heckmann01_eurospeech/article.md)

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
- [`components/M06/avsr-frame-classifier-hybrid.csv`](../../components/M06/avsr-frame-classifier-hybrid.csv): M06 topic "avsr-frame-classifier-hybrid", every candidate paper with its decision (7345 slot-filled, 1011 pattern match, usual design in 29, 4 read in full)


## More reviews in Lip & face video

- [Comparing audio- and a-posteriori-probability-based stream confidence measures for audio-visual speech recognition](../comparing-audio-and-a-posteriori-probability-based-stream-confidence-measures-for-audio-visual-speec/) (2001). Entropy, voicing and dispersion weights land 4.45%, 4.81% and 5.91% above a hand-set optimum; no paired test establishes the order, and all values are fitted and scored on the same noises.
- [Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans](../large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans/) (2001). Best result of its time on IBM's large-vocabulary audio-visual corpus (25.6% vs 35.21% WER in babble), but its machine-vs-human comparison uses different speakers, utterances and training conditions.
- [DCT-based video features for audio-visual speech recognition](../dct-based-video-features-for-audio-visual-speech-recognition/) (2002). First video-only result on its one-speaker number corpus (28% WER); its finding that DCT beats geometric lip features rests on two different speakers and corpora.
- [Audio-Visual Speech Modeling for Continuous Speech Recognition](../audio-visual-speech-modeling-for-continuous-speech-recognition/) (2000). Best result of its time on continuous M2VTS digits (1.2% clean error vs 2.6% before), but the margin comes from a stronger acoustic model, not from fusion or the asynchrony modelling of the title.
- [Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system](../labeling-audio-visual-speech-corpora-and-training-an-ann-hmm-audio-visual-speech-recognition-system/) (2000). First results on a new one-speaker number corpus (4.0% audio, 35.1% video-only error); the automatic labelling was not new and is judged only by downstream error rates.
- [Stream weight optimization of speech and lip image sequence for audio-visual speech recognition](../stream-weight-optimization-of-speech-and-lip-image-sequence-for-audio-visual-speech-recognition/) (2000). One speaker's Japanese words: 55 to 56 points over audio-only in heavy noise, all from the video stream; no gain in clean speech, and the weight estimator is never compared with other methods.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Stream weight optimization of speech and lip image sequence for audio-visual speech recognition

Satoshi Nakamura, Hidetoshi Ito, Kiyohiro Shikano. ICSLP 2000, Beijing, vol. 3, pp. 20-23, 2000. doi:[10.21437/ICSLP.2000-468](https://doi.org/10.21437/ICSLP.2000-468)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | One female speaker reading Japanese words aloud | Recorded voiced speech |  | ● Standard (–) |
| M02 Teacher signal | Phoneme HMMs trained on clean speech | Phoneme or word labels for HMM training |  | ● Standard (–) |
| M03 Train / calibrate | One weight pair per noise condition from 15 adaptation words, likelihood-margin search | Automatic or trained weights, of 14 stating a rule | 9 of 14 | ● Standard (No comparison with maximum likelihood, discriminative or confidence-based weights; adaptation words drawn from the test environment (Sec. 4.4).) |
| M04 Use-time act | Voiced speech, audio and video | Voiced speech |  | ● Standard (–) |
| M05 Sensing | Microphone plus 160x120 colour face video, 30 frames/s | Microphone plus mouth-region video |  | ● Standard (–) |
| M06 Decoding | Weighted multi-stream HMM; 2-D FFT lip features | Weighted multi-stream HMM |  | ● Standard (Integration scheme taken from earlier work (Sec. 1).) |
| M07 Runtime aids | Isolated-word dictionary; test vocabulary size not given | Closed isolated-word vocabulary |  | ✕ Not reported (Estimation dictionary of 1000 words chosen from test accuracy (Fig. 6).) |
| M08 Output | Word | Word |  | ● Standard (–) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (–) |
| M10 Correction | None (offline) | None |  | – Not applicable (–) |
| M11 Eval reference | One-speaker ATR word corpus (5240 words) | Small one-speaker or few-speaker corpora |  | ● Standard (Same word list as the group's 1997 paper, different speaker.) |
| M12 Evaluation | Correct-word rate per SNR against audio-only and visual-only | Recognition rate over SNR with added noise |  | ● Standard (No fixed-weight or oracle-weight row; no gain in clean speech and a loss at 30 dB (Fig. 6); noise type and test-set size not stated.) |
| M13 Hardware & limits | Laboratory recording; cost not given | Not reported in this era |  | ✕ Not reported (–) |

</details>

## Verdict

No earlier result shares the headline's condition: on one female speaker's Japanese isolated words the estimated weights add 56.2 points at 10 dB, 55.2 at 0 dB and 15.2 at 20 dB over audio-only recognition (Fig. 6) [[1]](#ref-1), while the group's 1997 system on the same 5240-word list used a male speaker, white noise and 100- and 500-word tests with the weight swept per SNR [[2]](#ref-2). The headline gains are the visual stream's, not the estimator's: the same figure shows no gain over audio-only in clean speech, 0.4 points below it at 30 dB and 1.8 points above video-only at 0 dB<!--calc-->. The changed component, one audio-video weight pair per noise condition searched on 15 adaptation words with a normalized log-likelihood margin (M03), is standard: 9 of the 14 earlier recognizers that state a weight rule set weights automatically or by training (Appendix), and discriminative weight training predates it [[3]](#ref-3), [[4]](#ref-4). The distinguishing claim, that the method "can reduce a number of adaptation words" (Abstract), is unsupported: no other estimator is run at any adaptation size, and the authors leave "comparison with the GPD methods" to future work (Sec. 5).

## Against the field, component by component

### M03 Adaptation: one stream weight per noise condition from a likelihood margin

**Usual approach:** Of the 14 earlier audio-visual recognizers that state a weight rule (17 classified of 24, Appendix), 9 set weights automatically or by training: entropy or confidence measures [[5]](#ref-5), [[6]](#ref-6), word-dependent weights optimised "to minimise error rate on a learning set" [[3]](#ref-3), and exponents trained by generalized probabilistic descent (GPD) [[4]](#ref-4), which the target says needs "many adaptation data" (Sec. 1); 3 set them per condition, among them the group's own 1997 sweep [[2]](#ref-2), and 2 fix them. The paper's departure is small: one tied weight pair (Sec. 3.2) searched with a likelihood margin (Sec. 3.1), which the authors call "one kind of approximation of the minimum classification error" estimation (Sec. 3).

**State of the art:** A [later] 2022 fusion network with time-varying reliability inputs beats oracle dynamic stream weighting on LRS2 and LRS3, 51% relative WER reduction over hybrid audio-only [[7]](#ref-7); with no later result on this corpus the gap is one of design: frame-level reliability without adaptation words.

The criterion is the real step, since word accuracy on 15 words is too coarse to steer a search (Sec. 3.1), but it has precedents: Jourlin scored "the ratio of the corresponding model likelihood" against its competitors [[3]](#ref-3), and Cox et al. tried "the ratio of the highest likelihood to the" remaining ones as a confidence measure [[6]](#ref-6). Each noise condition must be known and sampled in advance (Sec. 3.2); so do the alternatives: the [concurrent] Nagoya system's GPD-trained weights assume "the SNR in test environment has been already measured" [[8]](#ref-8), and Cox et al.'s entropy weight, which needs no adaptation words and came "close to ideal", still "requires an estimation of the SNR" [[6]](#ref-6). Verdict: standard: the few-word bisection is new in detail but is never compared with any other estimator, and automatic or trained weights are the majority practice among the 14 earlier recognizers stating a rule (Appendix); the earlier weighting studies [[6]](#ref-6), [[3]](#ref-3) use other speakers and vocabularies.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | One female speaker reading Japanese words aloud | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Phoneme HMMs trained on clean speech | Phoneme or word labels for HMM training | – | standard |
| M03 Training and adaptation | One weight pair per noise condition from 15 adaptation words, likelihood-margin search | Automatic or trained weights, of 14 stating a rule (9) | – | standard |
| M04 Use-time action | Voiced speech, audio and video | Voiced speech | – | standard |
| M05 Sensors | Microphone plus 160x120 colour face video, 30 frames/s | Microphone plus mouth-region video | – | standard |
| M06 Processing and decoding | Weighted multi-stream HMM; 2-D FFT lip features | Weighted multi-stream HMM | – | standard |
| M07 Lexicon and LM | Isolated-word dictionary; test vocabulary size not given | Closed isolated-word vocabulary | – | not reported |
| M08 Output | Word | Word | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | One-speaker ATR word corpus (5240 words) | Small one-speaker or few-speaker corpora | – | standard |
| M12 Evaluation | Correct-word rate per SNR against audio-only and visual-only | Recognition rate over SNR with added noise | – | standard |
| M13 Device and cost | Laboratory recording; cost not given | Not reported in this era | – | not reported |

## Where the claims outrun the evidence

- "The proposed method outperforms each audio-only and visual-only speech recognition system, even in SNR 0dB and Clean conditions" (Sec. 4.4): with the 1000-word dictionary Fig. 6 gives 98.2% for both the proposal and audio-only in clean speech, 96.6% against 97.0% at 30 dB, and 56.6% against 54.8% video-only at 0 dB. It helps only at 10 and 20 dB. The authors do credit averaging over five sets of 15 adaptation words (Sec. 4.4).
- "The results also show the proposed method can reduce a number of adaptation words" (Abstract): Fig. 6 sweeps dictionary size, not adaptation-set size, and neither maximum likelihood nor GPD estimation (Sec. 1) is run.
- The 1000-word dictionary was chosen from accuracy "for the testing data" (Sec. 4.4), a protocol flaw of little numerical weight: the 500-word dictionary gives 56.9% at 0 dB and 71.3% at 10 dB (Fig. 6).
- Adaptation words are "chosen at random from testing" environments (Sec. 4.4); the paper states neither the number of test words nor whether the adaptation words are excluded from them (Secs. 4.3-4.4, Table 2). The noise is not named, and no fixed-weight or best-weight row is given, although the group's 1997 paper had produced the per-SNR sweep for this word list [[2]](#ref-2).

## What the field needs next

- M03: the margin search, GPD training [[4]](#ref-4) and an entropy confidence weight [[6]](#ref-6) on the same speaker and noises at several adaptation-set sizes, with disjoint adaptation words, each reported against the best fixed and the oracle weight per SNR.
- M11: more speakers and named noise types.

## Questions for the authors

- Are the 15 adaptation words excluded from the scored test words, and how many test words, from what vocabulary, are scored?
- Is the test set the 500-word test of the 1997 paper, recorded again by a female speaker?

## Appendix: literature search

- M03, avsr-stream-weight-setting. Inclusion rule: audio-visual recognizers (audio plus mouth video in, words or speech units out; perception, synthesis, enhancement, tracking-only and corpus-only studies and single-modality recognizers excluded; versions merged by title; every recognizer the target cites added; target excluded), dated against 2000-10: prior before 2000-04, [concurrent] 2000-04 to 2001-04, [later] after 2001-04; each labelled for how stream weights are set. Counts: keyword population 1011 unique studies of all years (pattern match), 7345 with the processing slot filled (slot-filled); every candidate given an include or exclude decision. Prior population 24: 16 in the collection (15 classified, 1 with no source text) and 8 outside it (the group's 1997 paper [[2]](#ref-2), classified from its own text; the target's ref. 5 [[4]](#ref-4), classified from the target's Sec. 1; 6 cited by other studies with no rule described, unclassified). Of the 17 classified (confirmed, per-study labels): automatic or trained 9, manually per condition 3, none or fixed 2, not stated 3; 9 of the 14 that state a rule. Adjoudani and Benoit 1996, the target's ref. 1, is labelled automatic from a citing description; the target's ref. 3 [[6]](#ref-6) is labelled automatic for its entropy-derived weight; its refs. 4 and 6 are audio-only and excluded. [concurrent] included 5, among them [[8]](#ref-8). Deciding priors read: [[6]](#ref-6), [[3]](#ref-3), [[2]](#ref-2); earlier entropy weights: [[5]](#ref-5); [concurrent] read: [[8]](#ref-8); later work read for the state of the art: [[7]](#ref-7). Known-item recall 1.0 (2 of 2 cited audio-visual recognizers in the collection).
- Same-group priors: the group's 1997 recognizer [[2]](#ref-2) is outside the collection and uncited by the target; its other earlier audio-visual papers in the collection are speech-to-lip synthesis studies, excluded as non-recognizers.
- Corpus check for the standing: keyword matches for the word-list size (5240) together with lip or visual terms over all main texts return no other audio-visual recognizer; outside the collection, the 1997 paper uses the same list with a different speaker.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Nakamura, S., Ito, H., Shikano, K. “Stream weight optimization of speech and lip image sequence for audio-visual speech recognition.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 3, 20–23. doi:[10.21437/ICSLP.2000-468](https://doi.org/10.21437/ICSLP.2000-468). Target. [wiki: doi-10.21437-icslp.2000-468](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-icslp.2000-468/article.md)
2. <a id="ref-2"></a>Nakamura, S., Nagai, R., Shikano, K. “Improved bimodal speech recognition using tied-mixture HMMs and 5000 word audio-visual synchronous database.” *5th European Conference on Speech Communication and Technology (Eurospeech 1997)*, 1997, 1623–1626. doi:[10.21437/Eurospeech.1997-464](https://doi.org/10.21437/Eurospeech.1997-464). Prior; same group and word list, one male speaker, weight swept per SNR.
3. <a id="ref-3"></a>Jourlin, P. “Word-dependent acoustic-labial weights in HMM-based speech recognition.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997, 69–72. <https://www.isca-archive.org/avsp_1997/jourlin97_avsp.html> Prior; word-dependent weights minimising error rate on a learning set. [wiki: isca-jourlin97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jourlin97_avsp/article.md)
4. <a id="ref-4"></a>Potamianos, G., Graf, H. P. “Discriminative training of HMM stream exponents for audio-visual speech recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 1998)*, 1998, 6, 3733–3736. doi:[10.1109/ICASSP.1998.679695](https://doi.org/10.1109/ICASSP.1998.679695). Prior; stream exponents trained by generalized probabilistic descent; target ref. 5.
5. <a id="ref-5"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *3rd International Conference on Spoken Language Processing (ICSLP 94)*, 1994, 547–550. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; entropy weights computed during recognition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
6. <a id="ref-6"></a>Cox, S., Matthews, I., Bangham, A. “Combining noise compensation with visual information in speech recognition.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997, 53–56. <https://www.isca-archive.org/avsp_1997/cox97_avsp.html> Prior; entropy-derived confidence weight per SNR; target ref. 3. [wiki: isca-cox97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox97_avsp/article.md)
7. <a id="ref-7"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22, 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; decision fusion net over hybrid posteriors with reliability inputs. [later] [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md) [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
8. <a id="ref-8"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 2, 1023–1026. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Concurrent; GPD-trained globally tied and model-dependent stream weights, SNR assumed known. [concurrent] [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)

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

- [Audio-Visual Speech Modeling for Continuous Speech Recognition](../audio-visual-speech-modeling-for-continuous-speech-recognition/) (2000). Best result of its time on continuous M2VTS digits (1.2% clean error vs 2.6% before), but the margin comes from a stronger acoustic model, not from fusion or the asynchrony modelling of the title.
- [Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system](../labeling-audio-visual-speech-corpora-and-training-an-ann-hmm-audio-visual-speech-recognition-system/) (2000). First results on a new one-speaker number corpus (4.0% audio, 35.1% video-only error); the automatic labelling was not new and is judged only by downstream error rates.
- [A hybrid ANN/HMM audio-visual speech recognition system](../a-hybrid-ann-hmm-audio-visual-speech-recognition-system/) (2001). Babble-noise results on a one-speaker number corpus (21.4% error at -6 dB against 22.1% video-only); the automatic audio-video weight is fitted and tested on the same noises.
- [Comparing audio- and a-posteriori-probability-based stream confidence measures for audio-visual speech recognition](../comparing-audio-and-a-posteriori-probability-based-stream-confidence-measures-for-audio-visual-speec/) (2001). Entropy, voicing and dispersion weights land 4.45%, 4.81% and 5.91% above a hand-set optimum; no paired test establishes the order, and all values are fitted and scored on the same noises.
- [Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans](../large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans/) (2001). Best result of its time on IBM's large-vocabulary audio-visual corpus (25.6% vs 35.21% WER in babble), but its machine-vs-human comparison uses different speakers, utterances and training conditions.
- [Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models](../estimation-of-speech-acoustics-from-visual-speech-features-a-comparison-of-linear-and-non-linear-mod/) (1999). No matched benchmark at the time (r = 0.55 to 0.64, one speaker); later linear results are level. First to compare static and velocity lip input; the network dates from 1989; split unclear.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Audio-Visual Speech Modeling for Continuous Speech Recognition

Stéphane Dupont, Juergen Luettin. IEEE Transactions on Multimedia 2(3), 141-151, 2000. [doi:10.1109/6046.865479](https://doi.org/10.1109/6046.865479)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced French digit strings, M2VTS, 37 speakers | Voiced speech |  | ● Standard |
| M02 Teacher signal | Transcripts; Polyphone-trained initial segmentation | Transcripts |  | ● Standard |
| M03 Train / calibrate | Viterbi training; weight by word-level classification error | Supervised training |  | ● Standard |
| M04 Use-time act | Voiced speech with added white or car noise | Voiced speech with noise |  | ● Standard |
| M05 Sensing | Microphone plus 25 Hz lip-model shape and intensity features | Microphone plus mouth video |  | ● Standard |
| M06 Decoding | Multistream MLP/HMM; in-step or word-level combination; pruned out-of-step states, duration models | In step, concatenated or combined after classification | 7 of 11 | ▲ Ahead (Margin over 1998 carried by the hybrid MLP/HMM acoustic model; fusion adds a non-significant 0.2 points clean; learned asynchrony no better than in step.) |
| M07 Runtime aids | Ten-digit lexicon, ten-digit hypotheses only | Small closed vocabulary |  | ● Standard |
| M08 Output | Digit strings | Word strings |  | ● Standard |
| M09 Confirmation | None (offline) | None |  | – Not applicable |
| M10 Correction | None (offline) | None |  | – Not applicable |
| M11 Eval reference | Fixed 0-9 transcripts | Corpus transcripts |  | ● Standard |
| M12 Evaluation | Five jack-knife cuts, mean and SD; weight tuned on same-noise development data | One held-out set |  | ● Standard (Headline weight tuned on same-noise development data.) |
| M13 Hardware & limits | Offline | Offline |  | – Not applicable |

</details>

## Verdict

On multispeaker continuous French digit strings from M2VTS with the digit count known, the paper's clean audio-visual error of 1.2% WER (Table I) [[1]](#ref-1) more than halves the 2.6% of the authors' own 1998 experiment [[2]](#ref-2), [[3]](#ref-3), the one earlier result on this task (Appendix), and still stands: the one later continuous M2VTS study gives no clean value (4.8% at 15 dB with the digit count free) [[4]](#ref-4). The changed component, the decoder with its stream integration (M06), is ahead on that result, but the margin over 1998 comes from the hybrid MLP/HMM acoustic model, not from fusion or from the asynchrony modelling of the title: audio alone fell from 3.4% to 1.4% between versions, and vision adds a non-significant 0.2 points on clean speech (§IV-C)<!--calc-->. Learned asynchrony is new, absent from all 11 earlier audio-visual recognizers (Appendix), but with noise-robust features the out-of-step variants are no better than in-step MODEL 1 (5.1% and 4.8% against 4.3% mean WER, not significantly different, Table II). The claim that earlier conditional-independence systems addressed isolated words does not hold: 6 of the 8 earlier recognizers that model the streams separately test connected or continuous strings, 5 of them from other groups (Appendix)<!--calc--> [[5]](#ref-5), [[6]](#ref-6).

## Against the field, component by component

### M06 Decoder and stream integration: hybrid multistream HMM with learned asynchrony

**Usual approach:** by design, 7 of 11 earlier audio-visual recognizers keep the streams in step, concatenate features or combine after classification (Appendix); 4 let the streams drift out of step within a unit [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[3]](#ref-3), and 3 set the stream weight from a noise or reliability estimate during recognition [[8]](#ref-8), [[9]](#ref-9), [[7]](#ref-7). None of the 11 learns which out-of-step states to keep or how long they last (Appendix); this paper prunes composite states by their prior, keeping 25 out-of-step states beside 52 in-step ones (§IV-D), and adds composite-state duration models.

**State of the art:** on continuous M2VTS digits with the digit count known, this paper's 1.2% clean WER (MODEL 1, Table I) against 2.6% for the 1998 word-asynchronous MODEL 2 with Gaussian mixtures [[3]](#ref-3). The [later] asynchronous HMM of Bengio reaches 4.8% at 15 dB Noisex noise without the digit-count constraint and reports no clean value [[4]](#ref-4); the other [concurrent] and [later] M2VTS studies use isolated digits [[10]](#ref-10), [[11]](#ref-11).

The margin over 1998 follows the audio side: audio alone improved by 2.0 points (3.4% to 1.4%)<!--calc-->, and adding vision on clean speech "does not yield significant performance improvement" (§IV-C). The change between versions is the hybrid MLP state estimator (§IV-A) in place of Gaussian mixtures [[3]](#ref-3), which the paper never compares on its cuts.

Fusion earns its keep under noise, in step. With J-RASTA-PLP features MODEL 1 cuts the mean white-noise error from 12.1% to 4.3%, 64% relative<!--calc-->; the asynchronous variants (5.1%, pruned 4.8%) are not significantly different, and with duration models the three sit at 4.2%, 4.6% and 4.5% (Table II). Pruning helps only with plain PLP (16.1% against 18.8% and 17.9%, §IV-D), and duration models erase even that (14.9% against 15.2% and 15.1%).

Verdict: ahead on result, with M06 taken as the whole decoder: 1.2% against 2.6% on the same task, data and jack-knife design, a gap of 1.4 points against a 0.3-point standard deviation over five cuts (the 1998 version gives no spread)<!--calc-->. The comparator is the authors' own earlier version [[3]](#ref-3), and the credit goes to the hybrid acoustic model, not to fusion or learned asynchrony.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced French digit strings, M2VTS, 37 speakers | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; Polyphone-trained initial segmentation | Transcripts | – | standard |
| M03 Training and adaptation | Viterbi training; weight by word-level classification error | Supervised training | – | standard |
| M04 Use-time action | Voiced speech with added white or car noise | Voiced speech with noise | – | standard |
| M05 Sensors | Microphone plus 25 Hz lip-model shape and intensity features | Microphone plus mouth video | – | standard |
| M06 Processing and decoding | Multistream MLP/HMM; in-step or word-level combination; pruned out-of-step states, duration models | In step, concatenated or combined after classification (7) | 1.2% clean WER, this paper; 2.6% before [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | Ten-digit lexicon, ten-digit hypotheses only | Small closed vocabulary | – | standard |
| M08 Output | Digit strings | Word strings | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Fixed 0-9 transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Five jack-knife cuts, mean and SD; weight tuned on same-noise development data | One held-out set | – | standard |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- **Abstract versus Table II.** The abstract claims multistream modelling captures temporal dependencies "more accurately than traditional approaches"; the best robust-feature system is the in-step MODEL 1, and the authors' own "remains less conclusive" (§V) is the accurate summary.
- **Unacknowledged reversal.** The 1998 version reported "a significant performance improvement with MODEL2" over MODEL 1 [[3]](#ref-3); here that improvement "is not significant" (§IV-C), and footnote 7 names only Tomlinson et al. as contradicted.
- **Oracle weights.** §III-B4 calls SNR-estimated weights the method "used for final experiments", yet Tables I-II and Fig. 9 use a weight tuned "on the development set which is subject to the same noise as the test set", so the 2.5% at 15 dB, against 7.2% for J-RASTA-PLP audio, assumes known noise. Only the car-noise test uses an estimated SNR (7.6 dB error): MODEL 1 reaches 3.7% against 10% for audio (Table III), still a large gain.
- **Task.** The digit sequence is fixed (0 to 9) and only ten-digit hypotheses are scored, as the authors state (§IV), so errors are substitutions in a fixed context.

## What the field needs next

- M06: learned asynchrony against in-step combination with robust features, on digit strings of free order and length.
- M06: the hybrid MLP against the 1998 Gaussian mixtures on the same cuts, to separate acoustic-model gain from fusion gain.
- M12: stream weights from an estimated SNR in every condition, as in Table III.

## Questions for the authors

- Which model is "our best audio-visual system" in Fig. 9, the source of the 2.5% at 15 dB?
- Were the noisy-condition models trained on clean speech, as in the 1998 version?
- Why does MODEL 2 lose its significant advantage over MODEL 1 between the versions?

## Appendix: literature search

- **M06 av-recognizer-stream-integration-and-asynchrony.** Inclusion rule: audio-visual speech recognizers (acoustic and lip or face video combined, with an error-rate or accuracy result) first public before 2000-03, each labelled from its main text by task (isolated vs connected or continuous), stream combination (concatenated features; separate models combined in step; separate models allowed out of step within a word or sub-word unit), learned asynchrony structure (pruned composite states or asynchrony duration models), and a stream weight following a noise or reliability estimate at test time; perception, visual-only, synthesis, coding, tracking and speaker-identification studies and frameworks with no recognition result are excluded; versions merged by real title; [concurrent] (2000-03 to 2001-03) and [later] works listed, not counted. Candidates: keyword matches in the records, 368 unique studies (slot-filled 7,345), plus a scan of every record before 2001 for audio-visual, lip-reading or speechreading terms. Population: 11 prior recognizers; in step, concatenated or combined after classification 7 of 11 (Duchnowski 1994, Meier 1997, Potamianos 1997, Krone 1997, Talle 1999, Matthews 1996, Vogt 1997); connected or continuous strings 7 of 11; separately modelled streams 8 of 11, of which 6 continuous (5 from other groups); out of step within a unit 4 of 11; learned asynchrony structure 0 of 11; noise-driven weights 3 of 11; no unclassified study. Decoders the target cites with no source text in the collection: Tomlinson et al. 1996 (its ref. 23, out-of-step composite models as the target describes them), Potamianos and Graf 1998 (ref. 39), Bregler and Omohundro 1995, Yuhas et al. 1990, Silsbee and Bovik 1996, Petajan 1985. The ECCV 1998 paper [[2]](#ref-2) and the ICSLP 1998 paper report the same experiment (43.9%, 3.4%, 2.6%) and are merged. [Later] continuous M2VTS work outside the population: [[4]](#ref-4). Tier: confirmed (design labels per study). Read: [[3]](#ref-3), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8); read at the matching passage: [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11). Known-item recall of the keyword matches: 0.73 (8 of 11 population members; the other 3 came from the pre-2001 scan). Of the 30 recall-sample studies, one is first public before 2000-03 and it is in the population.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Dupont, S., Luettin, J. “Audio-Visual Speech Modeling for Continuous Speech Recognition.” *IEEE Transactions on Multimedia*, 2000, 2(3), 141-151. doi:[10.1109/6046.865479](https://doi.org/10.1109/6046.865479). Target. Vol. 2, No. 3, September 2000.
2. <a id="ref-2"></a>Luettin, J., Dupont, S. “Continuous Audio-Visual Speech Recognition.” *Computer Vision - ECCV'98, Lecture Notes in Computer Science 1407*, 1998, 657-673. doi:[10.1007/BFb0054771](https://doi.org/10.1007/BFb0054771). Prior; same authors and same experiment as the ICSLP 1998 paper (IDIAP RR 98-02).
3. <a id="ref-3"></a>Dupont, S., Luettin, J. “Using the Multi-Stream Approach for Continuous Audio-Visual Speech Recognition: Experiments on the M2VTS Database.” *Proc. 5th International Conference on Spoken Language Processing (ICSLP 98), Sydney*, 1998. doi:[10.21437/ICSLP.1998-276](https://doi.org/10.21437/ICSLP.1998-276). Prior; same authors; clean M2VTS digits: video 43.9%, audio 3.4%, audio-visual (MODEL 2) 2.6% WER. [wiki: isca-dupont98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dupont98_icslp/article.md)
4. <a id="ref-4"></a>Bengio, S. “An Asynchronous Hidden Markov Model for Audio-Visual Speech Recognition.” *Advances in Neural Information Processing Systems 15*, 2002, 1237-1244. <https://proceedings.neurips.cc/paper_files/paper/2002/hash/2b45c629e577731c4df84fc34f936a89-Abstract.html> Later; continuous M2VTS digits, digit order not used, Noisex noise; AHMM 4.8% WER at 15 dB. [later]
5. <a id="ref-5"></a>Jourlin, P. “Word-Dependent Acoustic-Labial Weights in HMM-Based Speech Recognition.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 97), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/jourlin97_avsp.html> Prior; connected letters, synchronous and product (out-of-step) acoustic-labial models. [wiki: isca-jourlin97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jourlin97_avsp/article.md)
6. <a id="ref-6"></a>André-Obrecht, R., Jacob, B., Parlangeau, N. “Audio Visual Speech Recognition and Segmental Master Slave HMM.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 97), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/andreobrecht97_avsp.html> Prior; connected spelled French letters, master-slave HMMs. [wiki: isca-andreobrecht97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-andreobrecht97_avsp/article.md)
7. <a id="ref-7"></a>Rogozan, A., Deléglise, P., Alissali, M. “Adaptive Determination of Audio and Visual Weights for Automatic Speech Recognition.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 97), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/rogozan97_avsp.html> Prior; continuous spelling of French letters, SNR-adapted weights. [wiki: isca-rogozan97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rogozan97_avsp/article.md)
8. <a id="ref-8"></a>Duchnowski, P., Meier, U., Waibel, A. “See Me, Hear Me: Integrating Automatic Speech Recognition and Lip-Reading.” *Proc. 3rd International Conference on Spoken Language Processing (ICSLP 94), Yokohama*, 1994. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; continuous spelling, weights computed during recognition. [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
9. <a id="ref-9"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of Visual Speech under Real World Conditions.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 97), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> Prior; German continuous spelling with SNR-dependent weights. [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)
10. <a id="ref-10"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-Visual Speech Recognition Using MCE-Based HMMs and Model-Dependent Stream Weights.” *Proc. 6th International Conference on Spoken Language Processing (ICSLP 2000), Beijing*, 2000. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Concurrent; M2VTS isolated digits, speaker independent. [concurrent] [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
11. <a id="ref-11"></a>Lucey, S., Sridharan, S., Chandran, V. “A Link between Cepstral Shrinking and the Weighted Product Rule in Audio-Visual Speech Recognition.” *Proc. 7th International Conference on Spoken Language Processing (ICSLP 2002), Denver*, 2002. doi:[10.21437/ICSLP.2002-443](https://doi.org/10.21437/ICSLP.2002-443). Later; M2VTS isolated digits, shots 1-3 train, shot 4 test. [later] [wiki: isca-lucey02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey02_icslp/article.md)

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
- [`components/M06/av-recognizer-stream-integration-and-asynchrony.csv`](../../components/M06/av-recognizer-stream-integration-and-asynchrony.csv): M06 topic "av-recognizer-stream-integration-and-asynchrony", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system](../labeling-audio-visual-speech-corpora-and-training-an-ann-hmm-audio-visual-speech-recognition-system/) (2000). First results on a new one-speaker number corpus (4.0% audio, 35.1% video-only error); the automatic labelling was not new and is judged only by downstream error rates.
- [Stream weight optimization of speech and lip image sequence for audio-visual speech recognition](../stream-weight-optimization-of-speech-and-lip-image-sequence-for-audio-visual-speech-recognition/) (2000). One speaker's Japanese words: 55 to 56 points over audio-only in heavy noise, all from the video stream; no gain in clean speech, and the weight estimator is never compared with other methods.
- [A hybrid ANN/HMM audio-visual speech recognition system](../a-hybrid-ann-hmm-audio-visual-speech-recognition-system/) (2001). Babble-noise results on a one-speaker number corpus (21.4% error at -6 dB against 22.1% video-only); the automatic audio-video weight is fitted and tested on the same noises.
- [Comparing audio- and a-posteriori-probability-based stream confidence measures for audio-visual speech recognition](../comparing-audio-and-a-posteriori-probability-based-stream-confidence-measures-for-audio-visual-speec/) (2001). Entropy, voicing and dispersion weights land 4.45%, 4.81% and 5.91% above a hand-set optimum; no paired test establishes the order, and all values are fitted and scored on the same noises.
- [Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans](../large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans/) (2001). Best result of its time on IBM's large-vocabulary audio-visual corpus (25.6% vs 35.21% WER in babble), but its machine-vs-human comparison uses different speakers, utterances and training conditions.
- [Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models](../estimation-of-speech-acoustics-from-visual-speech-features-a-comparison-of-linear-and-non-linear-mod/) (1999). No matched benchmark at the time (r = 0.55 to 0.64, one speaker); later linear results are level. First to compare static and velocity lip input; the network dates from 1989; split unclear.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

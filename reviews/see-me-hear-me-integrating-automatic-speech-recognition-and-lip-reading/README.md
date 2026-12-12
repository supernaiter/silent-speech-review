# See me, hear me: integrating automatic speech recognition and lip-reading

Paul Duchnowski, Uwe Meier, Alex Waibel. ICSLP 94, Yokohama, 1994. [doi:10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | One male speaker, 200 spelled German letter sequences, one day | Own small corpus |  | ● Standard (Two data sets, mumi-2 and mum9-10, undescribed.) |
| M02 Teacher signal | Letter transcripts; 62 phone labels for LDA | Transcripts |  | ● Standard (Phone labels also train the LDA.) |
| M03 Train / calibrate | Backpropagation, clean audio only | Backpropagation |  | ● Standard (No noisy training audio for Net-H.) |
| M04 Use-time act | Continuous spelling, recorded offline | Recorded utterances |  | ● Standard (Unchanged from 1993.) |
| M05 Sensing | Camcorder 30 fps, 144x80 lip box positioned by the speaker | Camera plus microphone |  | ● Standard (No markers; 10-20% size change degrades.) |
| M06 Decoding | PCA, LDA or DFT-ring lip coding; MS-TDNN with phone, hidden or input fusion | No projection of lip pixels, 4 of 8 prior (4 unclassified) | 4 of 8 | ▲ Ahead (Supervised LDA of lip pixels; fusion comparison untuned.) |
| M07 Runtime aids | One-stage DTW over letter models, no grammar | No language model |  | ● Standard (Arbitrary letter sequences.) |
| M08 Output | German letters | Letters or words |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline | Offline |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | Offline |  | – Not applicable (Offline study.) |
| M11 Eval reference | Spelled-letter transcripts | Transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | One speaker, 15 test sequences, bias tuned per condition | Speaker-dependent, two speakers, 2 of 8 prior (6 unclassified) | 2 of 8 | ● Standard (Fusion ranking undecided on about 90 test letters; later rerun favoured phone level.) |
| M13 Hardware & limits | Offline; no cost reported | Offline |  | – Not applicable (Offline study.) |

</details>

## Verdict

There is no shared measure for the headline: on one male speaker spelling German letters, visual-only letter accuracy is 38-55% across input codings (Table 1) and fusion cuts audio-only errors by 30-40% [[1]](#ref-1), while the same laboratory's 1993 system scored 31.6% and 46.9% visual-only on two other speakers with error cuts of 39% clean and 54% noisy [[2]](#ref-2)<!--calc-->, and its [later] 1996 system reached 55% visual-only on another one-speaker recording [[3]](#ref-3). The visual front end (M06) is ahead by design: a phone-supervised linear projection of lip pixels, used by none of the 4 classified earlier decoders (Appendix), cut the input from 384 to 32 values while staying within 2 points of gray levels or above them. The fusion-level conclusion is not supported here: the authors themselves call the comparison "more equivocal" (Sec. 3.2), Net-H's lead, which they call "marginally best", rests on about 90 test letters<!--calc-->, and Net-H and Net-I were untuned. The group's [later] rerun on 30 test sequences found phone-level fusion best [[3]](#ref-3). The coding result holds; the fusion ranking was settled against the abstract by later work.

## Against the field, component by component

### M06 Processing and decoding: visual input coding and fusion level

**Usual approach:** Of 8 earlier visual or audio-visual decoders, the 4 classified ones feed raw measurements: 24x16 gray levels or 13x13 FFT magnitudes [[2]](#ref-2), three lip-geometry parameters [[4]](#ref-4), lip markers [[5]](#ref-5) or static images (as described by Bregler et al.); the target projects the 384 gray levels onto 32 principal components or 32 discriminants trained on 62 phone labels (Sec. 2.2.2).

**State of the art:** The best later result on this task is the group's 1996 system, 55% visual-only on one speaker with 32 LDA coefficients and the same 170/30 split shape [[3]](#ref-3); the 1994 LDA scores of 52-53% (Table 1) are close to it, on different recordings.

None of the 4 classified earlier decoders projects lip pixels at all (Appendix), so the supervised projection is ahead. The [concurrent] Eigenlips study from the same laboratory used unsupervised principal components of the same 24x16 lip matrix [[6]](#ref-6), which takes PCA out of the claim but not the phone-labelled discriminant projection; both [later] systems from the group kept LDA [[3]](#ref-3), [[7]](#ref-7). The evidence for the coding is efficiency, not accuracy: LDA scores 53 against 55 for gray levels on mumi-2 and 52 against 44 on mum9-10 (Table 1), a change of -2 and +8 points<!--calc-->.

The fusion half is standard. Entropy-weighted combination at the phone and viseme layer (Net-P) is carried over from the 1993 system [[2]](#ref-2). Input-level (Net-I) and hidden-layer (Net-H) fusion ran untuned with Net-P's 15 hidden units (Sec. 3.2), as the authors note; Net-I scored below audio alone on clean speech (Sec. 3.1).

### M12 Evaluation: test size and the fusion ranking

**Usual approach:** 2 of the 8 earlier decoders state their test protocol, both speaker-dependent on two speakers (Appendix); the closest, on the same task, holds out 39 and 150 sequences [[2]](#ref-2), whereas the target tests one speaker on 15 sequences (Sec. 3).

**State of the art:** The group's [later] 1997 system tests one speaker on 30 sequences and reports 66.5% combined accuracy at 8 dB SNR against 36.2% audio-only [[7]](#ref-7).

At about 6 letters per sequence, the test set holds roughly 90 letters, so one letter moves accuracy by about 1.1 points<!--calc-->. Net-H's lead is "marginally best", lost at the highest noise level and shown only in Fig. 4 (Sec. 3.1), and the bias b was set to the empirical optimum per condition with no selection set named (Sec. 3.1). On these data the ranking is undecided. The [later] rerun with the same network family on 30 test sequences decided it for phone-level fusion, with Net-H and Net-I suffering more under noise [[3]](#ref-3).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | One male speaker, 200 spelled German letter sequences, one day | Own small corpus | – | standard |
| M02 Training-only supervision | Letter transcripts; 62 phone labels for LDA | Transcripts | – | standard |
| M03 Training and adaptation | Backpropagation, clean audio only | Backpropagation | – | standard |
| M04 Use-time action | Continuous spelling, recorded offline | Recorded utterances | – | standard |
| M05 Sensors | Camcorder 30 fps, 144x80 lip box positioned by the speaker | Camera plus microphone | – | standard |
| M06 Processing and decoding | PCA, LDA or DFT-ring lip coding; MS-TDNN with phone, hidden or input fusion | No projection of lip pixels, 4 of 8 prior (4 unclassified) (4) | [later] 55% visual-only [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | One-stage DTW over letter models, no grammar | No language model | – | standard |
| M08 Output | German letters | Letters or words | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Spelled-letter transcripts | Transcripts | – | standard |
| M12 Evaluation | One speaker, 15 test sequences, bias tuned per condition | Speaker-dependent, two speakers, 2 of 8 prior (6 unclassified) (2) | [later] 66.5% combined at 8 dB [[7]](#ref-7) | standard |
| M13 Device and cost | Offline; no cost reported | Offline | – | not applicable |

## Where the claims outrun the evidence

- The abstract's "Results suggest that integration of higher order input features works best" is stronger than Section 3.2, where the authors call the comparison "more equivocal" and note that only Net-P always beats both single modalities.
- The bias b is tuned per input coding and noise level (Sec. 3.1, footnote 3), so the 30-40% error reductions are best-case figures; the authors note a clean-speech optimum still helps under noise, without numbers.
- The abstract's "45-55%" visual-only range leaves out two Table 1 cells, 44 and 38 on mum9-10; the 72% figure (Sec. 3.1) has no test-set description.
- The factor-of-12 reduction "while maintaining recognition rates" (Abstract) holds for LDA but not for the 29 DFT ring values, which lose 6 points on mum9-10 against gray levels (Table 1)<!--calc-->.

## What the field needs next

- M12: compare the three fusion levels with a held-out speaker and the bias chosen on the cross-validation set.
- M06: test whether the discriminant projection improves speaker-independent accuracy over gray levels, which the authors name as a better test (Sec. 3.2).

## Questions for the authors

- Which data set chose the bias b, the 32 PCA and LDA dimensions and the stopping point of each network: training, cross-validation or test?
- What are the Net-P, Net-H and Net-I letter accuracies in Fig. 3 and Fig. 4 as numbers, and how many test letters do they rest on?

## Appendix: literature search

Population (both topics): visual and audio-visual speech decoders (lip or face video in, speech units, letters or words out) first public before 1995-03, from collection records first public 1995 or earlier whose title or component text names lip, lipreading, speechreading, visual or audio-visual speech, face or mouth (24 records, target excluded; pattern match tier), plus every decoder the target cites (7); merged by real title. Perception, memory, clinical and production studies without a decoder are excluded (23 of the 24 records). Dates against the target (1994-09): prior before 1994-03, [concurrent] 1994-03 to 1995-03, [later] after. Prior decoders: 8 (1 collection record, 7 cited by the target). One cited acoustic-only letter recognizer (Hild and Waibel 1993) is excluded. [Concurrent]: 1 (Eigenlips [[6]](#ref-6)). [Later] on the same task: 2 [[3]](#ref-3), [[7]](#ref-7).

**M06, lip-image-input-reduction-pre-1995.** Inclusion rule: the population above, classified by the visual input the recognizer receives (raw or filtered lip pixels, FFT magnitudes, static images, lip geometry, markers, optical flow, or a linear projection of lip pixels, unsupervised such as PCA or supervised such as LDA); projections of contour or geometric features are recorded separately; a design counts only when used. Counts: 24 records by pattern match, 23 with this component slot-filled (unique studies). Usual design: raw measurements with no projection of lip pixels, 4 of 4 classified prior decoders (confirmed), of 8 prior; 2 classified from their own text [[2]](#ref-2), [[4]](#ref-4), 2 from the description in Bregler et al. 1993, Sec. 6 (Stork et al. 1992 [[5]](#ref-5): lip markers, no visual feature extraction; Yuhas et al. 1989: static images); 4 unclassified (Goldschen 1993, Mase and Pentland 1991, Petajan 1984, Silsbee and Bovik 1993). Supervised projection of lip pixels: prior 0 of 4; [concurrent] 0, with 1 unsupervised (PCA); [later] 2 (LDA). Candidate counterexamples checked: principal components over geometric oral-cavity features (Goldschen) and a learned image codebook (Petajan et al. 1988) are not supervised projections of lip pixels. Read in full: [[2]](#ref-2), [[4]](#ref-4) (deciding priors), [[6]](#ref-6) ([concurrent]), [[3]](#ref-3) (state of the art, [later]), [[7]](#ref-7) ([later]).

**M12, spelled-letter-avsr-test-protocol.** Inclusion rule: the population above, classified by test protocol (number of test speakers, held-out material, test size); speaker-independent only when a test speaker is absent from training. Counts: 24 records by pattern match, 15 with this component slot-filled (unique studies). Usual design: speaker-dependent test on held-out sequences or repetitions, two speakers per study, 2 of 8 prior decoders (confirmed; 6 unclassified); test sizes 39 and 150 sequences [[2]](#ref-2) and 20 sets of five vowels per subject [[4]](#ref-4); [concurrent] six speakers and 346 test letters [[6]](#ref-6); [later] one speaker and 30 test sequences in both [[3]](#ref-3) and [[7]](#ref-7).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *Proc. 3rd International Conference on Spoken Language Processing (ICSLP 94)*, 1994, 547-550. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Target. [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
2. <a id="ref-2"></a>Bregler, C., Hild, H., Manke, S., Waibel, A. “Improving connected letter recognition by lipreading.” *Proc. IEEE International Conference on Acoustics, Speech, and Signal Processing (ICASSP 93)*, 1993, 1, 557-560. doi:[10.1109/ICASSP.1993.319179](https://doi.org/10.1109/ICASSP.1993.319179). Same group; the target's ref. 2.
3. <a id="ref-3"></a>Meier, U., Hürst, W., Duchnowski, P. “Adaptive bimodal sensor fusion for automatic speechreading.” *Proc. IEEE International Conference on Acoustics, Speech, and Signal Processing (ICASSP 96)*, 1996, 2, 833-836. doi:[10.1109/ICASSP.1996.543250](https://doi.org/10.1109/ICASSP.1996.543250). Same group. [later]
4. <a id="ref-4"></a>Watanabe, T., Kohda, M. “Lip-reading of Japanese vowels using neural networks.” *Proc. 1st International Conference on Spoken Language Processing (ICSLP 90)*, 1990, 1373-1376. doi:[10.21437/ICSLP.1990-207](https://doi.org/10.21437/ICSLP.1990-207). [wiki: isca-watanabe90_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-watanabe90_icslp/article.md)
5. <a id="ref-5"></a>Stork, D. G., Wolff, G., Levine, E. “Neural network lipreading system for improved speech recognition.” *Proc. International Joint Conference on Neural Networks (IJCNN 92)*, 1992, 2, 289-295. doi:[10.1109/IJCNN.1992.226994](https://doi.org/10.1109/IJCNN.1992.226994). The target's ref. 12.
6. <a id="ref-6"></a>Bregler, C., Konig, Y. “"Eigenlips" for robust speech recognition.” *Proc. IEEE International Conference on Acoustics, Speech, and Signal Processing (ICASSP 94)*, 1994, 2, 669-672. doi:[10.1109/ICASSP.1994.389567](https://doi.org/10.1109/ICASSP.1994.389567). Same laboratory. [concurrent]
7. <a id="ref-7"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of visual speech under real world conditions.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 97), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> Same group. [later] [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)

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
- [`components/M06/lip-image-input-reduction-pre-1995.csv`](../../components/M06/lip-image-input-reduction-pre-1995.csv): M06 topic "lip-image-input-reduction-pre-1995", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/spelled-letter-avsr-test-protocol.csv`](../../components/M12/spelled-letter-avsr-test-protocol.csv): M12 topic "spelled-letter-avsr-test-protocol", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [Estimation of speech acoustics from visual speech features: A comparison of linear and non-linear models](../estimation-of-speech-acoustics-from-visual-speech-features-a-comparison-of-linear-and-non-linear-mod/) (1999). No matched benchmark at the time (r = 0.55 to 0.64, one speaker); later linear results are level. First to compare static and velocity lip input; the network dates from 1989; split unclear.
- [Audio-Visual Speech Modeling for Continuous Speech Recognition](../audio-visual-speech-modeling-for-continuous-speech-recognition/) (2000). Best result of its time on continuous M2VTS digits (1.2% clean error vs 2.6% before), but the margin comes from a stronger acoustic model, not from fusion or the asynchrony modelling of the title.
- [Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system](../labeling-audio-visual-speech-corpora-and-training-an-ann-hmm-audio-visual-speech-recognition-system/) (2000). First results on a new one-speaker number corpus (4.0% audio, 35.1% video-only error); the automatic labelling was not new and is judged only by downstream error rates.
- [Stream weight optimization of speech and lip image sequence for audio-visual speech recognition](../stream-weight-optimization-of-speech-and-lip-image-sequence-for-audio-visual-speech-recognition/) (2000). One speaker's Japanese words: 55 to 56 points over audio-only in heavy noise, all from the video stream; no gain in clean speech, and the weight estimator is never compared with other methods.
- [A hybrid ANN/HMM audio-visual speech recognition system](../a-hybrid-ann-hmm-audio-visual-speech-recognition-system/) (2001). Babble-noise results on a one-speaker number corpus (21.4% error at -6 dB against 22.1% video-only); the automatic audio-video weight is fitted and tested on the same noises.
- [Comparing audio- and a-posteriori-probability-based stream confidence measures for audio-visual speech recognition](../comparing-audio-and-a-posteriori-probability-based-stream-confidence-measures-for-audio-visual-speec/) (2001). Entropy, voicing and dispersion weights land 4.45%, 4.81% and 5.91% above a hand-set optimum; no paired test establishes the order, and all values are fitted and scored on the same noises.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

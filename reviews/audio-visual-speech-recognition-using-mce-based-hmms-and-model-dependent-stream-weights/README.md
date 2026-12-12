# Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights

Chiyomi Miyajima, Keiichi Tokuda, Tadashi Kitamura. ICSLP 2000, Beijing, vol. 2, pp. 1023-1026, 2000. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced French digits read aloud, five sessions per speaker | Recorded voiced speech |  | ● Standard (–) |
| M02 Teacher signal | Word labels; how digits are cut from the recorded shots is not described | Word or unit labels |  | ● Standard (–) |
| M03 Train / calibrate | GPD (minimum classification error) training of audio and visual word HMMs; a GPD-trained weight pair per word model and per SNR | One weight pair for all classes (11 of 14); HMMs with no discriminative criterion | 7 of 8 | ● Standard (Both changes have uncited 1997 precedents; all four combinations are plotted (Fig. 5(a,b)) but only the joint gain (47-81%) is given in numbers.) |
| M04 Use-time act | Voiced speech, audio and lip video | Voiced speech |  | ● Standard (–) |
| M05 Sensing | Microphone (12 kHz) and colour face video at 25 frames/s; Gaussian noise added to the audio | Microphone plus mouth-region video |  | ● Standard (–) |
| M06 Decoding | Mel-cepstra; 16 x 8 lip pixels with lip tracking and intensity mean subtraction; per-stream word HMMs, weighted product | HMM recognizers with late stream integration |  | ● Standard (–) |
| M07 Runtime aids | Closed set of ten French digits; no language model | Closed vocabulary |  | ● Standard (–) |
| M08 Output | One digit word per utterance | Word class |  | ● Standard (–) |
| M09 Confirmation | None (offline study) | None |  | – Not applicable (–) |
| M10 Correction | None (offline study) | None |  | – Not applicable (–) |
| M11 Eval reference | M2VTS, 35 speakers, five sessions; jack-knife over speakers | Small multi-speaker audio-visual digit corpora |  | ● Standard (–) |
| M12 Evaluation | Error rate per SNR over 1750 test words against the authors' own baseline | Recognition rate over SNR with added noise |  | ● Standard (–) |
| M13 Hardware & limits | Laboratory recordings; cost and run time not given | Not reported in this era |  | ✕ Not reported (–) |

</details>

## Verdict

No earlier result shares the audio-visual headline: on speaker-independent isolated M2VTS digits (35 speakers, jack-knife, Gaussian noise at 6-24 dB) the system cuts the errors of the authors' own baseline, maximum-likelihood HMMs with one trained weight pair, by 47% to 81% (Fig. 5(c)) [[1]](#ref-1); its visual-only error of 18.2% (Fig. 2(c)) is below the 25.5% error<!--calc--> of the group's [concurrent] paper with the same lip crop on 37 speakers and four sessions [[2]](#ref-2). Both training changes (M03) are standard: GPD-trained visual-only word HMMs had already beaten Viterbi-trained ones in a single-speaker study [[3]](#ref-3), and a weight per unit model (letters) trained on training-set errors is Jourlin's design [[4]](#ref-4); the target cites neither. All four HMM and weight combinations are plotted (Fig. 5(a,b)), but only the joint gain is given in numbers, with no test, and at 24 dB the 67% reduction rests on at most about 8 errors out of 1750 tests<!--calc-->, so "significantly improved" (Abstract) is unsupported there.

## Against the field, component by component

### M03 Training: GPD training of the audio and visual HMMs

**Usual approach:** Of 24 earlier audio-visual recognizers, 8 describe HMM classifiers, and 7 of those 8 name no discriminative criterion; 8 others use neural networks (Appendix). The paper trains both word-HMM sets by segmental GPD.

**State of the art:** In 2017 sMBR sequence training lifted speaker-independent TCD-TIMIT lipreading from 43.61% to 51.29% word accuracy [[5]](#ref-5) [later]; different task, so the gap is one of design.

The closest prior reports that "GPD trained models perform" better than Viterbi-trained ones for its two visual-only recognizers on single-speaker connected digits (Table 3), while its audio-visual models stay Viterbi-trained (Potamianos et al.) [[3]](#ref-3). The target's comparisons are label-matched: audio-only error falls 11% to 50% across SNRs (Sec. 4.3) and visual-only error from 21.4% to 18.2% (Sec. 4.4). Verdict: standard; the paper extends GPD training to both streams and to speaker-independent tests.

### M03 Training: a weight pair per word model, trained by GPD at each SNR

**Usual approach:** Of the 14 earlier recognizers stating a weight rule, 11 share one pair across all classes, 1 attaches one to each word model, 2 are undetermined, and 9 set weights automatically or by training (Appendix).

**State of the art:** In 2022 a fusion network with frame-level reliability inputs reached a 51% average relative WER reduction over hybrid audio-only recognition on LRS2 [[6]](#ref-6) [later]; time-varying reliability has replaced static per-class weights.

Jourlin attached a weight to each letter model, optimised "to minimise error rate on a learning set", on two speakers' connected letters, and judged his gain "not significant" [[4]](#ref-4). The target credits GPD weight training to Potamianos and Graf (Sec. 1) [[7]](#ref-7) and combines it with per-unit weights. Under global tying, where a grid search is possible, the grid "gives slightly better performance" (Sec. 4.5); GPD's use is to make per-word weights tractable. The [concurrent] Nakamura et al. tune one shared pair per noise condition on 15 adaptation words recorded in the test environment, with a criterion they relate to minimum classification error [[8]](#ref-8). Verdict: standard; Fig. 5(b) is a stronger, speaker-independent demonstration of an existing design.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced French digits read aloud, five sessions per speaker | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Word labels; how digits are cut from the recorded shots is not described | Word or unit labels | – | standard |
| M03 Training and adaptation | GPD (minimum classification error) training of audio and visual word HMMs; a GPD-trained weight pair per word model and per SNR | One weight pair for all classes (11 of 14); HMMs with no discriminative criterion (7) | – | standard |
| M04 Use-time action | Voiced speech, audio and lip video | Voiced speech | – | standard |
| M05 Sensors | Microphone (12 kHz) and colour face video at 25 frames/s; Gaussian noise added to the audio | Microphone plus mouth-region video | – | standard |
| M06 Processing and decoding | Mel-cepstra; 16 x 8 lip pixels with lip tracking and intensity mean subtraction; per-stream word HMMs, weighted product | HMM recognizers with late stream integration | – | standard |
| M07 Lexicon and LM | Closed set of ten French digits; no language model | Closed vocabulary | – | standard |
| M08 Output | One digit word per utterance | Word class | – | standard |
| M09 Confirmation | None (offline study) | None | – | not applicable |
| M10 Correction | None (offline study) | None | – | not applicable |
| M11 Reference construction | M2VTS, 35 speakers, five sessions; jack-knife over speakers | Small multi-speaker audio-visual digit corpora | – | standard |
| M12 Evaluation | Error rate per SNR over 1750 test words against the authors' own baseline | Recognition rate over SNR with added noise | – | standard |
| M13 Device and cost | Laboratory recordings; cost and run time not given | Not reported in this era | – | not reported |

## Where the claims outrun the evidence

- No test or per-fold spread backs "significantly improved" (Abstract). At 24 dB the baseline's audio-only error is 0.69% (Fig. 2(b)) and audio-visual error stays at or below it (Sec. 4.6), so the baseline makes at most about 12 errors in 1750 tests there and the 67% reduction is a difference of at most about 8 errors<!--calc-->.
- The four combinations appear only as curves (Fig. 5(a,b)); the text puts a number only on the joint gain (Fig. 5(c)) and says per-word weights help "further" (Sec. 4.6).
- Weights are trained at exactly the test SNR (Sec. 3.2) and Gaussian noise is the sole noise type tested (Sec. 4.3). The baseline gets the same weights, so the comparison is fair, but an unknown SNR is untested, as the authors flag (Sec. 3.2).
- GPD step sizes differ by configuration, tenfold for the per-word weights between the two HMM systems (Sec. 4.2); no selection data are named.
- The visual front end (29.3% to 21.4% error, Sec. 4.4) echoes the group's uncited 1998 normalization work [[9]](#ref-9).

## What the field needs next

- M03: the plotted two-by-two values per SNR (ML or GPD HMMs, tied or per-word weights) with error counts and a paired test across the 35 folds.
- M03, M12: weights trained at one SNR or noise type and tested at others, with the SNR estimated.
- M11: the full protocol (speakers, word segmentation), since other M2VTS digit studies use other splits [[10]](#ref-10) [[11]](#ref-11).

## Questions for the authors

- How were the GPD slopes and step sizes chosen, and on which speakers?
- Why 35 speakers, and how are the digits cut from the continuously spoken shots?
- What are the plotted error rates and counts per SNR for each of the four HMM and weight combinations in Fig. 5(a,b)?

## Appendix: literature search

- M03, avsr-stream-weight-setting. Inclusion rule: audio-visual recognizers (audio plus mouth video in, words or speech units out; perception, synthesis, enhancement, tracking-only, corpus-only and single-modality studies excluded; versions merged by title; every recognizer the target cites added; target excluded), dated against 2000-10: prior before 2000-04, [concurrent] 2000-04 to 2001-04, [later] after 2001-04. Each is labelled for how weights are set and, where a rule is stated, whether one pair is shared by all classes or attached to each class model. Counts: 1011 unique studies in the keyword population (pattern match), 7345 with the processing slot filled (slot-filled). Prior population 24, 17 classified (confirmed, per-study labels): automatic or trained 9, manually per condition 3, none or fixed 2, not stated 3; 7 unclassified. Of the 14 stating a rule, 11 share one pair, 1 (Jourlin 1997) attaches one per word model, and 2 are undetermined (Movellan 1998; Potamianos and Graf 1998). [concurrent] included 5, among them [[8]](#ref-8). Deciding prior read: [[4]](#ref-4); later work read for the state of the art: [[6]](#ref-6). Known-item recall 1.0: the one audio-visual recognizer the target cites (its ref. 2) is in the population, added from the reference list because it is outside the collection.
- M03, avsr-discriminative-hmm-training. Inclusion rule: the same 24 prior recognizers, each labelled for how the audio and visual classifiers are trained: HMMs with a discriminative criterion (MCE/GPD, MMI, corrective training), HMMs with no discriminative criterion described, or neural networks. Discriminative training of the weights alone does not count; visual-only lip-readers (such as the group's 1998 Tulips1 system [[9]](#ref-9)) are outside the boundary. Counts: 1526 unique studies with the training slot filled (slot-filled); 60 unique studies (77 records) whose main text, reference lists removed, matches discriminative-training terms (pattern match, all signals). Labels (confirmed, per-study): neural network 8, HMM with no discriminative criterion 7, HMM trained by GPD 1 [[3]](#ref-3), unclassified 8. Keyword matches first public before 2000-04: 2 ([[3]](#ref-3), included; a human speechreading-training study, excluded). Same group, [concurrent]: the authors' NNSP 2000 report of the same framework (target ref. 5), outside the collection and not counted. Deciding prior read: [[3]](#ref-3); later work read for the state of the art: [[5]](#ref-5).
- Standing check. No earlier audio-visual recognizer in the collection reports speaker-independent isolated M2VTS digits. [[10]](#ref-10) recognizes continuous digit strings with the same 37 speakers in training and test; the [later] [[11]](#ref-11) trains on shots 1-3 and tests on shot 4; the group's [concurrent] visual-only paper [[2]](#ref-2) uses 37 speakers and four shots.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 2, 1023–1026. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Target. [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
2. <a id="ref-2"></a>Vanegas, O., Tokuda, K., Kitamura, T. “Lip Location Normalized Training for Visual Speech Recognition.” *IEICE Transactions on Information and Systems*, 2000, E83-D(11), 1969–1977. <https://search.ieice.org/bin/summary.php?id=e83-d_11_1969> Concurrent; same group; visual-only M2VTS digits, 37 speakers, four shots. [concurrent] [wiki: w1502046690-nitech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w1502046690-nitech/article.md)
3. <a id="ref-3"></a>Potamianos, G., Cosatto, E., Graf, H. P., Roe, D. B. “Speaker independent audio-visual database for bimodal ASR.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997, 65–68. <https://www.isca-archive.org/avsp_1997/potamianos97_avsp.html> Prior; GPD-trained word HMMs beat Viterbi-trained ones, single speaker, connected digits; not cited by the target. [wiki: isca-potamianos97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos97_avsp/article.md)
4. <a id="ref-4"></a>Jourlin, P. “Word-dependent acoustic-labial weights in HMM-based speech recognition.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997, 69–72. <https://www.isca-archive.org/avsp_1997/jourlin97_avsp.html> Prior; one weight per recognition unit, trained to minimise training-set errors; not cited by the target. [wiki: isca-jourlin97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jourlin97_avsp/article.md)
5. <a id="ref-5"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Interspeech 2017*, 2017, 3657–3661. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Later; sequence-discriminative training of hybrid DNN-HMM lipreading on TCD-TIMIT. [later] [wiki: isca-thangthai17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_interspeech/article.md) [wiki: isca-thangthai17-dnnsdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17-dnnsdt/article.md) [wiki: isca-thangthai17_lipdnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipdnn/article.md) [wiki: isca-thangthai17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipread/article.md)
6. <a id="ref-6"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22, 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; decision fusion network with time-varying reliability inputs. [later] [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md) [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
7. <a id="ref-7"></a>Potamianos, G., Graf, H. P. “Discriminative training of HMM stream exponents for audio-visual speech recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 1998)*, 1998, 6, 3733–3736. doi:[10.1109/ICASSP.1998.679695](https://doi.org/10.1109/ICASSP.1998.679695). Prior; stream exponents trained by GPD; target ref. 2.
8. <a id="ref-8"></a>Nakamura, S., Ito, H., Shikano, K. “Stream weight optimization of speech and lip image sequence for audio-visual speech recognition.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 3, 20–24. doi:[10.21437/ICSLP.2000-468](https://doi.org/10.21437/ICSLP.2000-468). Concurrent; one weight pair per noise condition from 15 adaptation words. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stream-weight-optimization-of-speech-and-lip-image-sequence-for-audio-visual-speech-recognition) [wiki: doi-10.21437-icslp.2000-468](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-icslp.2000-468/article.md)
9. <a id="ref-9"></a>Vanegas, O., Tanaka, A., Tokuda, K., Kitamura, T. “HMM-based visual speech recognition using intensity and location normalization.” *5th International Conference on Spoken Language Processing (ICSLP 1998)*, 1998. doi:[10.21437/ICSLP.1998-270](https://doi.org/10.21437/ICSLP.1998-270). Prior; same group; intensity and location normalization for HMM lip-reading on Tulips1. [wiki: isca-vanegas98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vanegas98_icslp/article.md)
10. <a id="ref-10"></a>Dupont, S., Luettin, J. “Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database.” *5th International Conference on Spoken Language Processing (ICSLP 1998)*, 1998. doi:[10.21437/ICSLP.1998-276](https://doi.org/10.21437/ICSLP.1998-276). Prior; continuous M2VTS digit strings, same 37 speakers in training and test. [wiki: isca-dupont98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dupont98_icslp/article.md)
11. <a id="ref-11"></a>Lucey, S., Sridharan, S., Chandran, V. “A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition.” *7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002, 1961–1964. doi:[10.21437/ICSLP.2002-443](https://doi.org/10.21437/ICSLP.2002-443). Later; M2VTS digits, shots 1-3 for training, shot 4 for testing. [later] [wiki: isca-lucey02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey02_icslp/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/avsr-discriminative-hmm-training.csv`](../../components/M03/avsr-discriminative-hmm-training.csv): M03 topic "avsr-discriminative-hmm-training", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M03/avsr-stream-weight-setting.csv`](../../components/M03/avsr-stream-weight-setting.csv): M03 topic "avsr-stream-weight-setting", every candidate paper with its decision (7345 slot-filled, 1011 pattern match, usual design in 15, 7 read in full)


## More reviews in Lip & face video

- [Audio-Visual Speech Modeling for Continuous Speech Recognition](../audio-visual-speech-modeling-for-continuous-speech-recognition/) (2000). Best result of its time on continuous M2VTS digits (1.2% clean error vs 2.6% before), but the margin comes from a stronger acoustic model, not from fusion or the asynchrony modelling of the title.
- [Labeling audio-visual speech corpora and training an ANN/HMM audio-visual speech recognition system](../labeling-audio-visual-speech-corpora-and-training-an-ann-hmm-audio-visual-speech-recognition-system/) (2000). First results on a new one-speaker number corpus (4.0% audio, 35.1% video-only error); the automatic labelling was not new and is judged only by downstream error rates.
- [Stream weight optimization of speech and lip image sequence for audio-visual speech recognition](../stream-weight-optimization-of-speech-and-lip-image-sequence-for-audio-visual-speech-recognition/) (2000). One speaker's Japanese words: 55 to 56 points over audio-only in heavy noise, all from the video stream; no gain in clean speech, and the weight estimator is never compared with other methods.
- [A hybrid ANN/HMM audio-visual speech recognition system](../a-hybrid-ann-hmm-audio-visual-speech-recognition-system/) (2001). Babble-noise results on a one-speaker number corpus (21.4% error at -6 dB against 22.1% video-only); the automatic audio-video weight is fitted and tested on the same noises.
- [Comparing audio- and a-posteriori-probability-based stream confidence measures for audio-visual speech recognition](../comparing-audio-and-a-posteriori-probability-based-stream-confidence-measures-for-audio-visual-speec/) (2001). Entropy, voicing and dispersion weights land 4.45%, 4.81% and 5.91% above a hand-set optimum; no paired test establishes the order, and all values are fitted and scored on the same noises.
- [Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans](../large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans/) (2001). Best result of its time on IBM's large-vocabulary audio-visual corpus (25.6% vs 35.21% WER in babble), but its machine-vs-human comparison uses different speakers, utterances and training conditions.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

# Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights

Chiyomi Miyajima, Keiichi Tokuda, Tadashi Kitamura. ICSLP 2000, Beijing, vol. 2, pp. 1023-1026, 2000. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446)

## Verdict

No earlier result shares the headline's condition: on speaker-independent isolated M2VTS digits (35 speakers, jack-knife, Gaussian noise at 6-24 dB) the system cuts the errors of the authors' own baseline, maximum-likelihood HMMs with one trained weight pair, by 47% to 81% (Fig. 5(c)) [[1]](#ref-1), while the group's [concurrent] visual-only paper reports 74.5% accuracy on 37 speakers and four sessions [[2]](#ref-2). Both training changes (M03) are standard: GPD-trained word HMMs had already beaten Viterbi-trained ones [[3]](#ref-3), and a weight per word model trained on training-set errors is Jourlin's design [[4]](#ref-4); the target cites neither. The text gives only the combined gain, not each change's share (Sec. 4.6). At high SNR the reductions rest on at most a dozen errors out of 1750 tests<!--calc-->, so "significantly improved" (Abstract) is unsupported there.

## Against the field, component by component

### M03 Training: GPD training of the audio and visual HMMs

**Usual approach:** Of 24 earlier audio-visual recognizers, 8 describe HMM classifiers, and 7 of those 8 name no discriminative criterion, the group's own 1998 lip-reader among them [[5]](#ref-5); 8 others use neural networks (Appendix). The paper trains both word-HMM sets by segmental GPD.

**State of the art:** In 2017 sMBR sequence training lifted speaker-independent TCD-TIMIT lipreading from 43.61% to 51.29% word accuracy [[6]](#ref-6) [later]; different task, so the gap is one of design.

The closest prior, the one earlier HMM system with a discriminative criterion, reports that "GPD trained models perform" better than Viterbi-trained ones on single-speaker connected digits (Potamianos et al.) [[3]](#ref-3). The target's comparisons are label-matched (same speakers, features and folds): audio-only error falls 11% to 50% across SNRs (Sec. 4.3) and visual-only error from 21.4% to 18.2% (Sec. 4.4). Verdict: standard; the paper adds a speaker-independent confirmation.

### M03 Training: a weight pair per word model, trained by GPD at each SNR

**Usual approach:** Of the 14 earlier recognizers stating a weight rule, 11 share one pair across all classes, 1 attaches one to each word model, 2 are undetermined, and 9 set weights automatically or by training (Appendix).

**State of the art:** In 2022 a decision-fusion network with frame-level reliability inputs reached a 51% average relative WER reduction over hybrid audio-only recognition on LRS2 [[7]](#ref-7) [later]; static per-class weights have given way to time-varying reliability.

Jourlin attached a weight to each recognition unit, optimised "to minimise error rate on a learning set", on two speakers' connected letters, and judged his gain "not significant" [[4]](#ref-4). The target credits GPD weight training to Potamianos and Graf (Sec. 1) [[8]](#ref-8), and its own tied-weight result shows GPD buys no accuracy: exhaustive search "gives slightly better performance" (Sec. 4.5). The [concurrent] Nakamura et al. tune one shared pair per noise condition on 15 adaptation words, also assuming a known SNR [[9]](#ref-9). Verdict: standard; Fig. 5(b) is a stronger, speaker-independent demonstration of an existing design.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced French digits read aloud, five sessions per speaker | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Word labels; how digits are cut from the recorded shots is not described | Word or unit labels | – | standard |
| M03 Training and adaptation | GPD (minimum classification error) training of audio and visual word HMMs; a GPD-trained weight pair per word model and per SNR | Weights shared by all classes (11 of 14 stating a rule); of 8 earlier HMM systems, those with no discriminative criterion (7) | – | standard |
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

- No test or per-fold spread backs "significantly improved" (Abstract). At 24 dB the baseline's audio-only error is 0.69% (Fig. 2(b)) and audio-visual error stays at or below it (Sec. 4.6), so the 67% reduction there is a difference of at most about 12 errors in 1750 tests<!--calc-->.
- The title credits two changes, but only their joint gain is quantified (Fig. 5(c)); the text says per-word weights help "further" with no number (Sec. 4.6).
- Weights are trained at exactly the test SNR (Sec. 3.2) and Gaussian noise is the sole noise type tested (Sec. 4.3). The baseline gets the same matched weights, so the comparison is fair, but robustness to an unknown SNR is untested; the authors flag this (Sec. 3.2) and defer non-stationary noise (Sec. 5).
- GPD step sizes differ by configuration, tenfold for the per-word weights between the two HMM systems (Sec. 4.2); no selection data are named.
- The visual front end (29.3% to 21.4% error, Sec. 4.4) echoes the group's uncited 1998 normalization work [[5]](#ref-5).

## What the field needs next

- M03: a two-by-two comparison (ML or GPD HMMs, tied or per-word weights) with error counts per SNR and a paired test across the 35 folds.
- M03, M12: weights trained at one SNR or noise type and tested at others, with the SNR estimated.
- M11: the full protocol (speakers, word segmentation), since other M2VTS digit studies use other splits [[10]](#ref-10) [[11]](#ref-11).

## Questions for the authors

- How were the GPD slopes and step sizes chosen, and on which speakers?
- Why 35 speakers, and how are the digits cut from the continuously spoken shots?
- What are the error counts per SNR for each of the four HMM and weight combinations?

## Appendix: literature search

- M03, avsr-stream-weight-setting. Inclusion rule: audio-visual recognizers (audio plus mouth video in, words or speech units out; perception, synthesis, enhancement, tracking-only, corpus-only and single-modality studies excluded; versions merged by title; every recognizer the target cites added; target excluded), dated against 2000-10: prior before 2000-04, [concurrent] 2000-04 to 2001-04, [later] after 2001-04. Each is labelled for how weights are set and, where a rule is stated, whether one pair is shared by all classes or attached to each class model. Counts: 1011 unique studies in the keyword population (pattern match), 7345 with the processing slot filled (slot-filled); every candidate has an include or exclude decision. Prior population 24, 17 classified (confirmed, per-study labels): automatic or trained 9, manually per condition 3, none or fixed 2, not stated 3; 7 unclassified. Of the 14 stating a rule, 11 share one pair, 1 (Jourlin 1997) attaches one per word model, and 2 are undetermined (Movellan 1998; Potamianos and Graf 1998). [concurrent] included 5, among them [[9]](#ref-9). Deciding prior read: [[4]](#ref-4); later work read for the state of the art: [[7]](#ref-7). Known-item recall 1.0: the one audio-visual recognizer the target cites (its ref. 2) is in the population, added from the reference list because it is outside the collection.
- M03, avsr-discriminative-hmm-training. Inclusion rule: the same 24 prior recognizers, each labelled for how the audio and visual classifiers are trained: HMMs with a discriminative criterion (MCE/GPD, MMI, corrective training), HMMs with no discriminative criterion described, or neural networks. Discriminative training of the weights alone does not count. Counts: 1526 unique studies with the training slot filled (slot-filled); 60 unique studies (77 records) whose main text, reference lists removed, matches discriminative-training terms (pattern match, all signals). Labels (confirmed, per-study): neural network 8, HMM with no discriminative criterion 7, HMM trained by GPD 1 [[3]](#ref-3), unclassified 8. Every keyword match first public before 2000-04 was inspected (2: [[3]](#ref-3), included; a human speechreading-training study, excluded). Deciding priors read: [[3]](#ref-3), [[5]](#ref-5); later work read for the state of the art: [[6]](#ref-6).
- Standing check. No earlier audio-visual recognizer in the collection reports speaker-independent isolated M2VTS digits. [[10]](#ref-10) recognizes continuous digit strings with the same 37 speakers in training and test; the [later] [[11]](#ref-11) trains on shots 1-3 and tests on shot 4; the group's [concurrent] visual-only paper [[2]](#ref-2) uses 37 speakers and four shots.

## References

Numbered by first citation. BibTeX in the same order and keys: [audio-visual-speech-recognition-using-mce-based-hmms-and-model-dependent-stream-weights.bib](audio-visual-speech-recognition-using-mce-based-hmms-and-model-dependent-stream-weights.bib).

1. <a id="ref-1"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 2, 1023–1026. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Target. [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
2. <a id="ref-2"></a>Vanegas, O., Tokuda, K., Kitamura, T. “Lip Location Normalized Training for Visual Speech Recognition.” *IEICE Transactions on Information and Systems*, 2000, E83-D(11), 1969–1977. <https://search.ieice.org/bin/summary.php?id=e83-d_11_1969> Concurrent; same group; visual-only M2VTS digits, 37 speakers, four shots. [concurrent] [wiki: w1502046690-nitech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w1502046690-nitech/article.md)
3. <a id="ref-3"></a>Potamianos, G., Cosatto, E., Graf, H. P., Roe, D. B. “Speaker independent audio-visual database for bimodal ASR.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997, 65–68. <https://www.isca-archive.org/avsp_1997/potamianos97_avsp.html> Prior; GPD-trained word HMMs beat Viterbi-trained ones, single speaker, connected digits; not cited by the target. [wiki: isca-potamianos97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos97_avsp/article.md)
4. <a id="ref-4"></a>Jourlin, P. “Word-dependent acoustic-labial weights in HMM-based speech recognition.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997, 69–72. <https://www.isca-archive.org/avsp_1997/jourlin97_avsp.html> Prior; one weight per recognition unit, trained to minimise training-set errors; not cited by the target. [wiki: isca-jourlin97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jourlin97_avsp/article.md)
5. <a id="ref-5"></a>Vanegas, O., Tanaka, A., Tokuda, K., Kitamura, T. “HMM-based visual speech recognition using intensity and location normalization.” *5th International Conference on Spoken Language Processing (ICSLP 1998)*, 1998. doi:[10.21437/ICSLP.1998-270](https://doi.org/10.21437/ICSLP.1998-270). Prior; same group; intensity and location normalization for HMM lip-reading on Tulips1. [wiki: isca-vanegas98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vanegas98_icslp/article.md)
6. <a id="ref-6"></a>Thangthai, K., Harvey, R. “Improving Computer Lipreading via DNN Sequence Discriminative Training Techniques.” *Interspeech 2017*, 2017, 3657–3661. doi:[10.21437/Interspeech.2017-106](https://doi.org/10.21437/Interspeech.2017-106). Later; sequence-discriminative training of hybrid DNN-HMM lipreading on TCD-TIMIT. [later] [wiki: isca-thangthai17_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_interspeech/article.md) [wiki: isca-thangthai17-dnnsdt](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17-dnnsdt/article.md) [wiki: isca-thangthai17_lipdnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipdnn/article.md) [wiki: isca-thangthai17_lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-thangthai17_lipread/article.md)
7. <a id="ref-7"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22, 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; decision fusion network with time-varying reliability inputs. [later] [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md) [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
8. <a id="ref-8"></a>Potamianos, G., Graf, H. P. “Discriminative training of HMM stream exponents for audio-visual speech recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 1998)*, 1998, 6, 3733–3736. doi:[10.1109/ICASSP.1998.679695](https://doi.org/10.1109/ICASSP.1998.679695). Prior; stream exponents trained by GPD; target ref. 2.
9. <a id="ref-9"></a>Nakamura, S., Ito, H., Shikano, K. “Stream weight optimization of speech and lip image sequence for audio-visual speech recognition.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 3, 20–23. doi:[10.21437/ICSLP.2000-468](https://doi.org/10.21437/ICSLP.2000-468). Concurrent; one weight pair per noise condition from 15 adaptation words. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stream-weight-optimization-of-speech-and-lip-image-sequence-for-audio-visual-speech-recognition) [wiki: doi-10.21437-icslp.2000-468](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-icslp.2000-468/article.md)
10. <a id="ref-10"></a>Dupont, S., Luettin, J. “Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database.” *5th International Conference on Spoken Language Processing (ICSLP 1998)*, 1998. doi:[10.21437/ICSLP.1998-276](https://doi.org/10.21437/ICSLP.1998-276). Prior; continuous M2VTS digit strings, same 37 speakers in training and test. [wiki: isca-dupont98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dupont98_icslp/article.md)
11. <a id="ref-11"></a>Lucey, S., Sridharan, S., Chandran, V. “A link between cepstral shrinking and the weighted product rule in audio-visual speech recognition.” *7th International Conference on Spoken Language Processing (ICSLP 2002)*, 2002, 1961–1964. doi:[10.21437/ICSLP.2002-443](https://doi.org/10.21437/ICSLP.2002-443). Later; M2VTS digits, shots 1-3 for training, shot 4 for testing. [later] [wiki: isca-lucey02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey02_icslp/article.md)

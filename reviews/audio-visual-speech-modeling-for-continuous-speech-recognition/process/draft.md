# Audio-Visual Speech Modeling for Continuous Speech Recognition

Stéphane Dupont, Juergen Luettin. IEEE Transactions on Multimedia 2(3), 141-151, 2000. [doi:10.1109/6046.865479](https://doi.org/10.1109/6046.865479)

## Verdict

On multispeaker continuous French digit strings from M2VTS, the paper's clean audio-visual error of 1.2% WER (Table I) [[1]](#ref-1) more than halves the 2.6% of the authors' own 1998 system [[2]](#ref-2), the one earlier result on this task (Appendix), and still stands (Appendix). The changed component, stream integration (M06), is ahead on that result, but the gain comes from in-step combination on a stronger acoustic model, not from the asynchrony modelling of the title: audio alone fell from 3.4% to 1.4% between versions, and with noise-robust features the in-step MODEL 1 beats both out-of-step variants (4.3% mean WER against 5.1% and 4.8%, Table II). Learning which out-of-step states to keep is new, since none of the 11 earlier audio-visual recognizers does it (Appendix), but it helps only with the weaker PLP features. The claim that earlier stream-independent systems addressed isolated words does not hold: 7 of the 11 recognize connected or continuous strings and 4 let the streams drift within a unit (Appendix) [[3]](#ref-3), [[4]](#ref-4).

## Against the field, component by component

### M06 Stream integration: multistream HMM with learned asynchrony

**Usual approach:** of 11 earlier audio-visual recognizers (Appendix), 7 test connected or continuous strings, with concatenated features or separate audio and visual models combined in step; 4 let the streams drift out of step within a unit [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2), and 3 set the stream weight from a noise or reliability estimate during recognition [[6]](#ref-6), [[7]](#ref-7), [[5]](#ref-5). None of the 11 learns which out-of-step states to keep or how long they last (Appendix); this paper prunes composite states by their prior, keeping 25 out-of-step states beside 52 in-step ones (§IV-D), and adds composite-state duration models.

**State of the art:** on continuous M2VTS digits, this paper's 1.2% clean WER (MODEL 1, Table I) against 2.6% for the 1998 word-asynchronous MODEL 2 with Gaussian mixtures [[2]](#ref-2), the one other value on the task (Appendix); the [concurrent] and [later] M2VTS studies use isolated digits [[8]](#ref-8), [[9]](#ref-9).

The clean gain over 1998 follows the audio side: audio alone improved by 2.0 points (3.4% to 1.4%)<!--calc-->; adding vision on clean speech "does not yield significant performance improvement" (§IV-C). The change between versions is the hybrid MLP state estimator (§IV-A) in place of Gaussian mixtures [[2]](#ref-2), which the paper never compares on its cuts.

Under white noise vision does the work, in step. With J-RASTA-PLP features MODEL 1 cuts the mean error from 12.1% to 4.3%, 64% relative<!--calc-->; asynchrony adds nothing (5.1%, pruned 4.8%), and with duration models the three sit at 4.2%, 4.6% and 4.5% (Table II). Pruning helps only with plain PLP (16.1% against 18.8% and 17.9%, §IV-D), and duration models erase even that (14.9% against 15.2% and 15.1%). The authors concede that asynchrony "did not yield any performance gain" with robust features (§IV-E).

Verdict: ahead on result: 1.2% against 2.6% on the same task, data and jack-knife design, far beyond the 0.3-point standard deviation over five cuts and 37 speakers. The credit goes to in-step weighted combination on a hybrid acoustic model, not to the learned asynchrony.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced French digit strings, M2VTS, 37 speakers | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts; Polyphone-trained initial segmentation | Transcripts | – | standard |
| M03 Training and adaptation | Viterbi training; weight by word-level classification error | Supervised training | – | standard |
| M04 Use-time action | Voiced speech with added white or car noise | Voiced speech with noise | – | standard |
| M05 Sensors | Microphone plus 25 Hz lip-model shape and intensity features | Microphone plus mouth video | – | standard |
| M06 Processing and decoding | Multistream MLP/HMM; in-step or word-level combination; pruned out-of-step states, duration models | Separate streams combined in step, or concatenated features (7) | 1.2% clean WER, this paper; 2.6% before [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | Ten-digit lexicon, ten-digit hypotheses only | Small closed vocabulary | – | standard |
| M08 Output | Digit strings | Word strings | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Fixed 0-9 transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Five jack-knife cuts, mean and SD; weight tuned on same-noise development data | One held-out set | – | standard |
| M13 Device and cost | Offline | Offline | – | not applicable |

## Where the claims outrun the evidence

- **Abstract versus Table II.** The abstract claims multistream modelling captures temporal dependencies "more accurately than traditional approaches"; the best robust-feature system is the in-step MODEL 1, and the authors' own "remains less conclusive" (§V) is the accurate summary.
- **Unacknowledged reversal.** The 1998 version reported "a significant performance improvement with MODEL2" over MODEL 1 [[2]](#ref-2); here that improvement "is not significant" (§IV-C), and footnote 7 names only Tomlinson et al. as contradicted.
- **Oracle weights.** For Tables I-II and Fig. 9 the weight is tuned "on the development set which is subject to the same noise as the test set" (§III-B4), so the 2.5% at 15 dB, against 7.2% for J-RASTA-PLP audio, assumes known noise. With an estimated SNR (7.6 dB error) on car noise, MODEL 1 reaches 3.7% against 10% for audio (Table III), still a large gain.
- **Prior work.** That earlier conditional-independence systems "have essentially addressed the problem of isolated word recognition" (§III-A) is contradicted by continuous systems from 1994 to 1997 [[6]](#ref-6), [[5]](#ref-5).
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

- **M06 av-recognizer-stream-integration-and-asynchrony.** Inclusion rule: audio-visual speech recognizers (acoustic and lip or face video combined, with an error-rate or accuracy result) first public before 2000-03, each labelled from its main text by task (isolated vs connected or continuous), stream combination (concatenated features; separate models combined in step; separate models allowed out of step within a word or sub-word unit), learned asynchrony structure (pruned composite states or asynchrony duration models), and a stream weight following a noise or reliability estimate at test time; perception, visual-only, synthesis, coding, tracking and speaker-identification studies and frameworks with no recognition result are excluded; versions merged by real title; [concurrent] (2000-03 to 2001-03) and [later] works listed, not counted. Candidates: pattern match on the records, 368 unique studies (slot-filled 7,345), plus a scan of every record before 2001 for audio-visual, lip-reading or speechreading terms. Population: 11 prior recognizers; connected or continuous strings 7 of 11; out of step within a unit 4 of 11; learned asynchrony structure 0 of 11; noise-driven weights 3 of 11; no unclassified study. Decoders the target cites with no source text in the collection: Tomlinson et al. 1996 (its ref. 23, out-of-step composite models as the target describes them), Potamianos and Graf 1998 (ref. 39), Bregler and Omohundro 1995, Yuhas et al. 1990, Silsbee and Bovik 1996, Petajan 1985. Tier: confirmed (design labels per study). Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6); read at the matching passage: [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9). Known-item recall of the keyword matches: 0.73 (8 of 11 population members; the other 3 came from the pre-2001 scan). Of the 30 recall-sample studies, one is first public before 2000-03 and it is in the population.

## References

Numbered by first citation. BibTeX in the same order and keys: [audio-visual-speech-modeling-for-continuous-speech-recognition.bib](audio-visual-speech-modeling-for-continuous-speech-recognition.bib).

1. <a id="ref-1"></a>Dupont, S., Luettin, J. “Audio-Visual Speech Modeling for Continuous Speech Recognition.” *IEEE Transactions on Multimedia*, 2000, 2(3), 141-151. doi:[10.1109/6046.865479](https://doi.org/10.1109/6046.865479). Target. Vol. 2, No. 3, September 2000.
2. <a id="ref-2"></a>Dupont, S., Luettin, J. “Using the Multi-Stream Approach for Continuous Audio-Visual Speech Recognition: Experiments on the M2VTS Database.” *Proc. 5th International Conference on Spoken Language Processing (ICSLP 98), Sydney*, 1998. doi:[10.21437/ICSLP.1998-276](https://doi.org/10.21437/ICSLP.1998-276). Prior; same authors; clean M2VTS digits: video 43.9%, audio 3.4%, audio-visual (MODEL 2) 2.6% WER. [wiki: isca-dupont98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dupont98_icslp/article.md)
3. <a id="ref-3"></a>Jourlin, P. “Word-Dependent Acoustic-Labial Weights in HMM-Based Speech Recognition.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 97), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/jourlin97_avsp.html> Prior; connected letters, synchronous and product (out-of-step) acoustic-labial models. [wiki: isca-jourlin97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jourlin97_avsp/article.md)
4. <a id="ref-4"></a>André-Obrecht, R., Jacob, B., Parlangeau, N. “Audio Visual Speech Recognition and Segmental Master Slave HMM.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 97), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/andreobrecht97_avsp.html> Prior; connected spelled French letters, master-slave HMMs. [wiki: isca-andreobrecht97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-andreobrecht97_avsp/article.md)
5. <a id="ref-5"></a>Rogozan, A., Deléglise, P., Alissali, M. “Adaptive Determination of Audio and Visual Weights for Automatic Speech Recognition.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 97), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/rogozan97_avsp.html> Prior; continuous spelling of French letters, SNR-adapted weights. [wiki: isca-rogozan97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rogozan97_avsp/article.md)
6. <a id="ref-6"></a>Duchnowski, P., Meier, U., Waibel, A. “See Me, Hear Me: Integrating Automatic Speech Recognition and Lip-Reading.” *Proc. 3rd International Conference on Spoken Language Processing (ICSLP 94), Yokohama*, 1994. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; continuous spelling, weights computed during recognition. [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
7. <a id="ref-7"></a>Meier, U., Stiefelhagen, R., Yang, J. “Preprocessing of Visual Speech under Real World Conditions.” *Proc. ESCA Workshop on Audio-Visual Speech Processing (AVSP 97), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/meier97_avsp.html> Prior; German continuous spelling with SNR-dependent weights. [wiki: isca-meier97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-meier97_avsp/article.md)
8. <a id="ref-8"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-Visual Speech Recognition Using MCE-Based HMMs and Model-Dependent Stream Weights.” *Proc. 6th International Conference on Spoken Language Processing (ICSLP 2000), Beijing*, 2000. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Concurrent; M2VTS isolated digits, speaker independent. [concurrent] [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
9. <a id="ref-9"></a>Lucey, S., Sridharan, S., Chandran, V. “A Link between Cepstral Shrinking and the Weighted Product Rule in Audio-Visual Speech Recognition.” *Proc. 7th International Conference on Spoken Language Processing (ICSLP 2002), Denver*, 2002. doi:[10.21437/ICSLP.2002-443](https://doi.org/10.21437/ICSLP.2002-443). Later; M2VTS isolated digits, shots 1-3 train, shot 4 test. [later] [wiki: isca-lucey02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lucey02_icslp/article.md)

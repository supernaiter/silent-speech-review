# Word-dependent acoustic-labial weights in HMM-based speech recognition

Pierre Jourlin. ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes, pp. 69-72, 1997. [ISCA Archive](https://www.isca-archive.org/avsp_1997/jourlin97_avsp.html)

## Verdict

No earlier result shares this condition: on two speakers' French connected letters in clean audio, the optimised weights give 79% (speaker PJ) and 93% (speaker JLS) against 78% and 91% audio-only (Table 2) [[1]](#ref-1); the closest earlier task, one speaker's spelled English letters, gained a 30% clean error-rate reduction from fusion [[2]](#ref-2), and a [concurrent] system on an ICP-Grenoble French letter corpus reached 95.4% against 90.8% audio-only [[3]](#ref-3). The one changed component, a weight per letter model fitted by simplex search to training-set errors (M03), is standard: the paper credits unit-dependent weighting to an earlier neural-network letter recognizer (Sec. 2.1) [[4]](#ref-4), and 3 of the 4 earlier recognizers stating a weight rule already set weights automatically (Appendix). What it adds is the move into HMMs with an error-count criterion, which its data do not show to matter: the gain it credits to the weights is one point for speaker PJ, about two letters of a test of roughly 240<!--calc-->, and nothing for the product models of speaker JLS (93% before and after, Table 2), which contradicts the abstract's claim of an increase "for both speakers and both systems". The author concedes the improvement "is not significant" (Sec. 4), and the weights stay within 0.43-0.61 of their 0.5 start (Table 1), so per-unit weights are never tested against one global weight.

## Against the field, component by component

### M03 Training and adaptation: one stream weight per letter, fitted to training errors

**Usual approach:** Of 14 earlier audio-visual recognizers, 4 state a weight rule: 3 set weights automatically, for example from output entropy during recognition [[2]](#ref-2), and 1 sweeps one global weighting manually across noise levels [[5]](#ref-5); where granularity is stated, 3 of 4 share one weight among all units (Appendix). The paper departs by fitting 27 free weights, one per letter and one for silence<!--calc-->, on the training recordings.

**State of the art:** Fusion is now learned from reliability inputs: a [later] 2022 decision fusion network beats oracle dynamic stream weighting and gives a 51% average relative WER reduction over hybrid audio-only recognition on LRS2 and LRS3 [[6]](#ref-6). A [later] 2000 study trained model-dependent HMM weights discriminatively on 35 speakers' French digits [[7]](#ref-7); no later result uses this paper's corpora, so the gap is design and scale.

The per-unit idea predates the paper, by its own account [[4]](#ref-4); neither earlier HMM recognizer whose granularity is stated uses it (Matthews et al. [[5]](#ref-5), and Su and Silsbee as the paper describes them, Sec. 1; Appendix). The contribution is the HMM version with a training-error criterion, and the argument against maximum likelihood for weights (Sec. 2.1.1) is sound. The evidence is thin: the weights are fitted on the data that trained the HMMs, with no held-out set, and errors are counted on fixed labelled segments, ignoring the weights' effect on segmentation (Sec. 2.2). Even the later study's 47-81% error reduction changes HMM training and weight granularity together [[7]](#ref-7). The [concurrent] ICP-Grenoble corpus of Rogozan et al. [[3]](#ref-3) is apparently the source of the JLS data (Sec. 3.1); their 95.4% is 2.4 points above the JLS best here<!--calc-->, on another split. Verdict: standard: not ahead by design, since unit-dependent weights came first, nor by result, since the gain is one point or none.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Two speakers reading random four-letter sequences aloud | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Segmented and labelled letter training data | Letter or phone labels with segment boundaries for HMM training | – | standard |
| M03 Training and adaptation | One weight per letter model and silence, simplex search minimising training-set segment errors | Automatic or trained weights shared by all units, of 4 stating a rule (3) | – | standard |
| M04 Use-time action | Voiced speech, audio and lip parameters | Voiced speech | – | standard |
| M05 Sensors | Microphone at 16 kHz plus chroma-key lip height, width and inner area at 50 Hz | Microphone plus mouth-region video or lip geometry | – | standard |
| M06 Processing and decoding | Synchronous bimodal HMM and product HMM; MFCC plus energy and lip geometry | Weighted multi-stream HMM | – | standard |
| M07 Lexicon and LM | 26 French letters plus silence; grammar not stated | Closed small vocabulary | – | standard |
| M08 Output | Letter sequence | Word or letter | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Two one-speaker French letter corpora (AMIBE speaker PJ, ICP speaker JLS), 70/30 split | Small one-speaker or few-speaker corpora | – | standard |
| M12 Evaluation | Letter recognition rate with insertions, clean audio, against audio-only, labial-only and equal weights | Recognition rate, often over SNR with added noise | – | standard |
| M13 Device and cost | Laboratory recording with blue-painted lips; cost not given | Not reported in this era | – | not reported |

## Where the claims outrun the evidence

- "For both speakers and both systems, the weights optimisation allows us to increase the recognition rate" (Abstract): Table 2 gives 93% for the JLS product models with equal and with optimised weights, and one point for both PJ systems.
- Before optimisation the fusion does not beat audio-only: PJ gets 78% either way, and JLS synchronous 86% against 91% (Table 2), so its 7-point gain repairs a fusion 5 points worse than audio alone<!--calc-->.
- 30% of 200 PJ recordings of four letters is about 240 test letters, so one point is two or three letters<!--calc-->; the JLS size is not stated (Sec. 3.1), and no significance test or second split is reported. The author himself calls the gain not significant and proposes a separate validation set (Sec. 4).

## What the field needs next

- M03: per-unit against one global weight, fitted by the same criterion on a held-out set, under added noise at several SNRs, as the earlier weighting studies did [[2]](#ref-2), [[5]](#ref-5), with a test that resolves one point.
- M03: the word-dependent weights against the [concurrent] SNR-adaptive scheme [[3]](#ref-3) on the shared ICP letter data with one split.

## Questions for the authors

- How many letters do the PJ and JLS test sets contain, and how many recordings does the JLS corpus hold?
- What does a single global weight, fitted by the same simplex criterion, give on both speakers?
- Is the JLS corpus the ICP-Grenoble recording set used by Rogozan et al. in the same workshop, and with which split?

## Appendix: literature search

- M03, avsr-stream-weight-setting. Inclusion rule: audio-visual recognizers (audio plus mouth video in, words or speech units out; perception, synthesis, enhancement, tracking-only, corpus-only, speaker-recognition and single-modality studies excluded; versions merged by title; every recognizer the target cites added, and every earlier recognizer cited by the two [concurrent] weighting papers [[8]](#ref-8), [[3]](#ref-3); target excluded), dated against 1997-09: prior before 1997-03, [concurrent] 1997-03 to 1998-03, [later] after 1998-03; each labelled for how the stream weights are set and for weight granularity where the source or the target's description states it. Counts: keyword population 1011 unique studies of all years (pattern match), 7345 with the processing slot filled (slot-filled); every candidate given an include or exclude decision. Prior population 14: 2 in the collection and 12 outside it (6 from the topic table, the target's refs. 3, 5, 7, 8 and 15, and one recognizer cited by [[3]](#ref-3)). Of the 4 classified (confirmed, per-study labels): automatic or trained 3 (two labelled from their source texts, one from a citing description), manually per condition 1; 3 of the 4 that state a rule; 10 unclassified, with no source text and no rule described. Weight granularity stated for 4: one weight for all units 3, per recognition unit 1 (the target's description of [[4]](#ref-4)). Same-author priors: the target's refs. 7 and 8, unclassified. [concurrent] included 9, among them [[8]](#ref-8), [[3]](#ref-3) and the author's companion paper on weight estimation [[9]](#ref-9). Deciding priors read: [[2]](#ref-2), [[5]](#ref-5); [concurrent] read: [[3]](#ref-3); [later] read: [[7]](#ref-7); state of the art: [[6]](#ref-6). Known-item recall 1.0: of 9 earlier audio-visual recognizers cited by the target or the two [concurrent] weighting papers, 1 is in the collection and was found; the 8 outside it were added.

## References

Numbered by first citation. BibTeX in the same order and keys: [word-dependent-acoustic-labial-weights-in-hmm-based-speech-recognition.bib](word-dependent-acoustic-labial-weights-in-hmm-based-speech-recognition.bib).

1. <a id="ref-1"></a>Jourlin, P. “Word-dependent acoustic-labial weights in HMM-based speech recognition.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997, 69–72. <https://www.isca-archive.org/avsp_1997/jourlin97_avsp.html> Target. [wiki: isca-jourlin97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jourlin97_avsp/article.md)
2. <a id="ref-2"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *3rd International Conference on Spoken Language Processing (ICSLP 94), Yokohama*, 1994, 547–550. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; entropy weights computed during recognition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
3. <a id="ref-3"></a>Rogozan, A., Deléglise, P., Alissali, M. “Adaptive determination of audio and visual weights for automatic speech recognition.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997, 61–64. <https://www.isca-archive.org/avsp_1997/rogozan97_avsp.html> Concurrent; SNR-adaptive weights on an ICP-Grenoble French connected-letter corpus. [concurrent] [wiki: isca-rogozan97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rogozan97_avsp/article.md)
4. <a id="ref-4"></a>Bregler, C., Hild, H., Manke, S., Waibel, A. “Improving connected letter recognition by lipreading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 1993)*, 1993, 1, 557–560. doi:[10.1109/ICASSP.1993.319179](https://doi.org/10.1109/ICASSP.1993.319179). Prior; target ref. 3; unit-dependent weighting in a neural-network recognizer, as the target describes it.
5. <a id="ref-5"></a>Matthews, I., Bangham, J. A., Cox, S. “Audiovisual speech recognition using multiscale nonlinear image decomposition.” *4th International Conference on Spoken Language Processing (ICSLP 1996)*, 1996, 38–41. doi:[10.21437/ICSLP.1996-10](https://doi.org/10.21437/ICSLP.1996-10). Prior; one global weighting swept per SNR. [wiki: isca-matthews96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-matthews96_icslp/article.md)
6. <a id="ref-6"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22, 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; decision fusion net over hybrid posteriors with reliability inputs. [later] [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md) [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
7. <a id="ref-7"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 2, 1023–1026. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Later; model-dependent stream weights trained by GPD. [later] [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
8. <a id="ref-8"></a>Cox, S., Matthews, I., Bangham, A. “Combining noise compensation with visual information in speech recognition.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997, 53–56. <https://www.isca-archive.org/avsp_1997/cox97_avsp.html> Concurrent; entropy-derived confidence weight per SNR. [concurrent] [wiki: isca-cox97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox97_avsp/article.md)
9. <a id="ref-9"></a>Jourlin, P. “Estimating acoustic-labial weights in connected speech recognition systems based on HMM.” *IEEE International Conference on Systems, Man, and Cybernetics (SMC 1997)*, 1997, 168–173. doi:[10.1109/ICSMC.1997.625743](https://doi.org/10.1109/ICSMC.1997.625743). Concurrent; same-author companion on weight estimation. [concurrent]

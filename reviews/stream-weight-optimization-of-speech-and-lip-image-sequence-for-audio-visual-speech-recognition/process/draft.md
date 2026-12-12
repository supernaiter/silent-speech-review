# Stream weight optimization of speech and lip image sequence for audio-visual speech recognition

Satoshi Nakamura, Hidetoshi Ito, Kiyohiro Shikano. ICSLP 2000, Beijing, vol. 3, pp. 20-23, 2000. doi:[10.21437/ICSLP.2000-468](https://doi.org/10.21437/ICSLP.2000-468)

## Verdict

No earlier result shares the headline's condition: on one female speaker's Japanese isolated words the estimated weights add 56.2 points at 10 dB, 55.2 at 0 dB and 15.2 at 20 dB over audio-only recognition [[1]](#ref-1), no other audio-visual recognizer has used this corpus (Appendix), and with no fixed-weight or oracle-weight row these gains measure the visual stream as much as the estimator. The changed component, one audio-video weight pair per noise condition searched on 15 adaptation words with a normalized log-likelihood margin (M03), is standard: 9 of the 13 earlier recognizers that state a weight rule set weights automatically or by training (Appendix), and discriminative weight training predates it [[2]](#ref-2), [[3]](#ref-3). The distinguishing claim, that the method "can reduce a number of adaptation words" (Abstract), is unsupported: no other estimator is run at any adaptation size, and the authors leave "comparison with the GPD methods" to future work (Sec. 5). The paper's own ref. 3 set per-SNR weights from an entropy confidence with no adaptation words, "close to ideal" [[4]](#ref-4); that baseline is missing too.

## Against the field, component by component

### M03 Adaptation: one stream weight per noise condition from a likelihood margin

**Usual approach:** Of the 13 earlier audio-visual recognizers that state a weight rule (16 classified of 23, Appendix), 9 set weights automatically or by training: entropy or confidence measures [[5]](#ref-5), [[4]](#ref-4), word-dependent weights optimised "to minimise error rate on a learning set" [[2]](#ref-2), and stream exponents trained by generalized probabilistic descent (GPD) [[3]](#ref-3), which the target says needs "many adaptation data" (Sec. 1); 2 set them manually per condition and 2 fix them. The paper's departure is small: one weight pair "tied for all phonemes and states" (Sec. 3.2), searched on 15 adaptation words per environment with a correct-against-best-competitor likelihood margin (Sec. 3.1), which the authors call "one kind of approximation of the minimum classification error" estimation (Sec. 3).

**State of the art:** A [later] 2022 fusion network with time-varying reliability inputs beats oracle dynamic stream weighting on LRS2 and LRS3, 51% relative WER reduction over hybrid audio-only [[6]](#ref-6); with no later result on this corpus the gap is one of design: frame-level reliability without adaptation words.

The criterion is the real step, since word accuracy on 15 words is too coarse to steer a search (Sec. 3.1), but it has precedents: Jourlin's discriminative criterion scored "the ratio of the corresponding model likelihood" against its competitors [[2]](#ref-2), and Cox et al. tried "the ratio of the highest likelihood to the" remaining ones as a confidence measure [[4]](#ref-4). The paper applies it to a few adaptation words per environment, so each noise condition must be known and sampled in advance (Sec. 3.2), as in the [concurrent] Nagoya system, whose GPD-trained tied weights assume "the SNR in test environment has been already measured" [[7]](#ref-7); Cox et al.'s entropy weight "does not require an estimate of the SNR to be made" [[4]](#ref-4). Verdict: standard: automatic and trained weights are the majority practice among the 13 earlier recognizers stating a rule (Appendix), and no matched result sets the estimator against any of them; the read priors use other speakers and vocabularies, so their numbers do not transfer.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | One female speaker reading Japanese words aloud | Recorded voiced speech | – | standard |
| M02 Training-only supervision | Phoneme HMMs trained on clean speech | Phoneme or word labels for HMM training | – | standard |
| M03 Training and adaptation | One weight pair per noise condition from 15 adaptation words, likelihood-margin search | Automatic or trained weights, of 13 stating a rule (9) | – | standard |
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

- "The results also show the proposed method can reduce a number of adaptation words" (Abstract): Fig. 6 sweeps dictionary size, not adaptation-set size, and neither maximum likelihood nor GPD estimation (Sec. 1) is run.
- The 1000-word estimation dictionary was chosen from Fig. 6, which plots accuracy "for the testing data" (Sec. 4.4).
- Adaptation words are "chosen at random from testing" environments (Sec. 4.4), and the authors note that the peak differs "between adaptation words and testing words" (Sec. 4.4). The paper states neither the number of test words nor whether the adaptation words are excluded from them (Secs. 4.3-4.4, Table 2); if they overlap, Fig. 7 is optimistic.
- The gains over audio-only (Abstract, Fig. 7) credit integration, not estimation: Fig. 1 shows interior peaks at almost every SNR, and Fig. 7 has no fixed-weight or best-weight row. The noise added to the audio is not named (Secs. 4.3-4.4).

## What the field needs next

- M03: the margin search, GPD training [[3]](#ref-3) and an entropy confidence weight [[4]](#ref-4) on the same speaker and noises at several adaptation-set sizes, with disjoint adaptation words, each reported against the best fixed and the oracle weight per SNR.
- M11: more speakers and named noise types.

## Questions for the authors

- Are the 15 adaptation words excluded from the scored test words, and how many test words, from what vocabulary, are scored in Fig. 7?
- What noise was added to the audio?
- Are the gains in the Abstract absolute percentage points?

## Appendix: literature search

- M03, avsr-stream-weight-setting. Inclusion rule: audio-visual recognizers (audio plus mouth video in, words or speech units out; perception, synthesis, enhancement, tracking-only and corpus-only studies and single-modality recognizers excluded; versions merged by title; every recognizer the target cites added; target excluded), dated against 2000-10: prior before 2000-04, [concurrent] 2000-04 to 2001-04, [later] after 2001-04; each labelled for how stream weights are set. Counts: keyword population 1011 unique studies of all years (pattern match), 7345 with the processing slot filled (slot-filled); every candidate given an include or exclude decision. Prior population 23: 16 in the collection and 7 known only from citing papers. Of the 16 classified (confirmed, per-study labels): automatic or trained 9, manually per condition 2, none or fixed 2, not stated 3; 9 of the 13 that state a rule. Unclassified 7: 6 cited works whose rule the citing paper does not describe and 1 with no source text. The target's ref. 5 [[3]](#ref-3) is absent from the collection and labelled from the target's Sec. 1; its refs. 4 and 6 are audio-only and excluded; its ref. 3 [[4]](#ref-4) is labelled automatic for its entropy-derived weight. [concurrent] included 5, among them [[7]](#ref-7). Deciding priors read: [[4]](#ref-4), [[2]](#ref-2); earlier entropy weights: [[5]](#ref-5); [concurrent] read: [[7]](#ref-7); later work read for the state of the art: [[6]](#ref-6). Known-item recall 1.0 (2 of 2 cited audio-visual recognizers in the collection).
- Same-group priors: the group's earlier audio-visual papers in the collection are speech-to-lip synthesis studies and are excluded as non-recognizers.
- Corpus check for the standing: keyword matches for the word-list size (5240) together with lip or visual terms over all main texts return no other audio-visual recognizer on this corpus.

## References

Numbered by first citation. BibTeX in the same order and keys: [stream-weight-optimization-of-speech-and-lip-image-sequence-for-audio-visual-speech-recognition.bib](stream-weight-optimization-of-speech-and-lip-image-sequence-for-audio-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Nakamura, S., Ito, H., Shikano, K. “Stream weight optimization of speech and lip image sequence for audio-visual speech recognition.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 3, 20–23. doi:[10.21437/ICSLP.2000-468](https://doi.org/10.21437/ICSLP.2000-468). Target. [wiki: doi-10.21437-icslp.2000-468](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-icslp.2000-468/article.md)
2. <a id="ref-2"></a>Jourlin, P. “Word-dependent acoustic-labial weights in HMM-based speech recognition.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997, 69–72. <https://www.isca-archive.org/avsp_1997/jourlin97_avsp.html> Prior; word-dependent weights minimising error rate on a learning set. [wiki: isca-jourlin97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jourlin97_avsp/article.md)
3. <a id="ref-3"></a>Potamianos, G., Graf, H. P. “Discriminative training of HMM stream exponents for audio-visual speech recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 1998)*, 1998, 3733–3736. doi:[10.1109/ICASSP.1998.679695](https://doi.org/10.1109/ICASSP.1998.679695). Prior; stream exponents trained by generalized probabilistic descent; target ref. 5.
4. <a id="ref-4"></a>Cox, S., Matthews, I., Bangham, A. “Combining noise compensation with visual information in speech recognition.” *ESCA Workshop on Audio-Visual Speech Processing (AVSP 1997)*, 1997, 53–56. <https://www.isca-archive.org/avsp_1997/cox97_avsp.html> Prior; entropy-derived confidence weight per SNR; target ref. 3. [wiki: isca-cox97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cox97_avsp/article.md)
5. <a id="ref-5"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *3rd International Conference on Spoken Language Processing (ICSLP 94)*, 1994. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; entropy weights computed during recognition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading) [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
6. <a id="ref-6"></a>Yu, W., Zeiler, S., Kolossa, D. “Reliability-Based Large-Vocabulary Audio-Visual Speech Recognition.” *Sensors*, 2022, 22, 5501. doi:[10.3390/s22155501](https://doi.org/10.3390/s22155501). Later; decision fusion net over hybrid posteriors with reliability inputs. [later] [wiki: pmc-9370936-reliability-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9370936-reliability-avsr/article.md) [wiki: doi-10.3390-s22155501](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22155501/article.md)
7. <a id="ref-7"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 2, 1023–1026. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Concurrent; GPD-trained globally tied and model-dependent stream weights, SNR assumed known. [concurrent] [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)

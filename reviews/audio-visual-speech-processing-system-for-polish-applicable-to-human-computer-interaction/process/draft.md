# Audio-visual speech-processing system for Polish applicable to human-computer interaction

Jadczyk, T. · Computer Science (AGH) 19(1):41–63 · 2018 · [DOI:10.7494/csci.2018.19.1.2398](https://doi.org/10.7494/csci.2018.19.1.2398)

## Verdict

The result has no shared yardstick, then or now: the best setup, a two-stream HMM on AAM lip features, recognises 78.57% of Polish phrases at 0 dB CHiME-3 noise against 63.99% audio-only [[1]](#ref-1), on a corpus no other study scores (Appendix); the earlier Polish audio-visual recognizer used its own data [[2]](#ref-2), and the nearest noisy benchmark today, English LRS3 at 0 dB babble, goes from 6.1% to 2.9% WER [[3]](#ref-3). Both changed parts of the decoder (M06) are standard: the multi-stream HMM is the design of 4 of 6 earlier recognizers we labelled (Appendix), and its ranking above early integration repeats Dupont and Luettin [[4]](#ref-4), who tested it for significance. The claimed cut of more than 30% in error at 0 dB compares two different recognizers, as the audio-only baseline has context-dependent phones and about 100 h of mostly clean training audio (Sec. 7.2), so the gain is not the visual stream's alone. The fusion ranking rests on 0 dB gaps of 2.04 and 3.33 points with no spread, about 1.3 points per binomial standard error even at 1000 test utterances<!--calc-->. Evaluation (M12) is not reported where it decides these conclusions: no spread, no test, no statement of training noise.

## Against the field, component by component

### M06 Visual features and stream fusion

**Usual approach:** Of 6 earlier audio-visual recognizers we labelled (Appendix), 4 combine the streams in a multi-stream or coupled HMM ([[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2)) and 2 in a deep network ([[7]](#ref-7), [[8]](#ref-8)); for lip features, AAMs with appearance parameters "outperform other types of feature" on GRID [[9]](#ref-9). The paper keeps the multi-stream HMM, with weights learned per phone state (Sec. 5), and adds a DBN with separate phone nodes per modality.

**State of the art:** Serdyuk et al. (2022) fuse a learned video front end with audio in one encoder trained on about 90k hours with multi-condition noise; on LRS3-TED at 0 dB babble, WER falls from 6.1% to 2.9% [[3]](#ref-3), a 52% relative cut<!--calc-->. Language, vocabulary, noise and metric differ, so the paper's 40% relative cut in phrase error at 0 dB<!--calc--> is not a comparable number.

Both rankings are reproductions. Multi-stream HMM above DBN above concatenation at 0 dB (78.57%, 76.53%, 75.24%; Table 2) is the order Dupont and Luettin found on French digits, where early integration "yields inferior results" and the asynchronous model's gain "is not significant" [[4]](#ref-4). AAM over DCT (Sec. 7.2) holds under model fusion, where both AAM rows beat both DCT rows at every SNR (Table 2), but not under concatenation, where DCT-40 beats AAM-I at every SNR except 0 dB (Table 1). Coupled HMMs had already recognised Polish commands under heavily disturbed audio [[2]](#ref-2), which the target does not cite (Sec. 2). Phone rather than viseme units for the visual stream (Sec. 5) are not tested against a viseme set. Verdict: standard.

### M12 Evaluation: unmatched baseline and untested rankings

**Usual approach:** Dupont and Luettin compare audio-only and audio-visual models in one framework, tune the weight on a development set "subject to the same noise as the test set", and test differences at .05 [[4]](#ref-4); the paper lacks all three, though its speaker rotation and CHiME-3 noise at eight SNRs (Sec. 7) are sound.

**State of the art:** Serdyuk et al. (2022) state their multi-condition training noise and report the audio-only model beside the audio-visual ones [[3]](#ref-3).

The authors concede that the audio-only system "was trained on a large amount of mostly clean data (near 100 h)" (Sec. 7.2) to explain its lead on clean audio (98.51%). At 0 dB the same mismatch mixes vision with a change of decoder, phone set, training data and unstated training noise; a two-stream HMM with zero visual weight would isolate vision. Every value of the DCT, HMM-AAM and DBN-DCT rows is a whole multiple of 1/126, while most values of the Audio and AAM rows are not<!--calc-->, so rows appear to score different numbers of phrases; at 126 phrases the 2.04-point lead over the DBN is about half a standard error<!--calc-->. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced Polish commands and read text, 24 speakers | Voiced read or prompted speech | – | standard |
| M02 Training-only supervision | Phone transcriptions from a pronunciation dictionary for both streams | Corpus labels or audio alignment | – | standard |
| M03 Training and adaptation | Two-stream HMM and DBN trained on 21 speakers per fold; audio-only baseline on about 100 h | Audio-only and audio-visual models trained on the same data | – | not reported |
| M04 Use-time action | Short phrases, offline, frontal face | Isolated words or short phrases, offline | – | standard |
| M05 Sensors | One frontal full-HD camera at 25 fps, one microphone | Camera and microphone | – | standard |
| M06 Processing and decoding | AAM or DCT lip features; concatenation, two-stream HMM or DBN | Multi-stream or coupled HMM (4) | – | standard |
| M07 Lexicon and LM | Grammar and phrase list not stated | Stated grammar or word list | – | not reported |
| M08 Output | Phrase transcription | Word or phrase labels | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus transcriptions | Corpus references | – | standard |
| M12 Evaluation | Speaker rotation, CHiME-3 noise at 8 SNRs; no spread, no test, unmatched baseline | Matched audio-only baseline, development-set weights, significance test | – | not reported |
| M13 Device and cost | Offline; authors report heavy visual computation without timing | Offline | – | not applicable |

## Where the claims outrun the evidence

- **"Word error rate".** The text's 24.76% "WER" (Sec. 7.2) is 100 minus a phrase recognition rate (Table 1 caption), a phrase error rate<!--calc-->.
- **Unfinished text.** "The AAM model with N parametrization points" (Sec. 7.2) leaves the fused AAM setup unnamed.

## What the field needs next

- M12: an audio-only two-stream HMM trained on the same speakers, with per-fold spread and a paired test between fusion methods.
- M06: viseme against phone units for the visual stream, and learned visual features in place of AAM, on the same corpus.
- M03: noise-mixed training for every system, stated, with unseen CHiME-3 environments held out.

## Questions for the authors

- Were the audio-visual models trained on clean or noise-mixed audio?
- Which grammar, phrase list or language model constrained decoding, and how many distinct phrases were tested?
- How many utterances does each row of Tables 1 and 2 score, and what is the spread across the eight folds?
- What stream weights did the two-stream HMM learn at 0 dB?

## Appendix: literature search

Dating: target first public 2018-02 (online 2018-02-19); prior before 2017-08, [concurrent] 2017-08 to 2018-08, [later] after 2018-08.

**M06, avsr-stream-fusion-and-weighting.** Inclusion rule: audio-visual recognizers (acoustic plus lip or face video, word or phrase output) dated before 2017-08 that the target cites, plus Polish-language audio-visual recognizers found in the collection or by a DOI search on the target's topic; every one of the target's 57 references has an include or exclude decision. Topic table counts: slot-filled 7,345 unique studies; pattern match 349 unique studies (keyword matches, main text). Population: 21 recognizers (20 cited, 1 Polish found by search); 6 with source text, each labelled from its text; 15 cited recognizers have no source text in the collection and carry no design label; the collection holds no prior Polish audio-visual recognizer, and its two Polish audio-visual records are a later child-speech diagnosis dataset and a lip-reading perception study (excluded). Design labels, 6 of 21: multi-stream or coupled HMM 4 [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2); deep network fusion 2 [[7]](#ref-7), [[8]](#ref-8); DBN fusion 0. Usual design at the time: multi-stream or coupled HMM, 4 of 6 labelled (confirmed). Papers read at the matching passage: [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6), [[8]](#ref-8), [[7]](#ref-7), [[9]](#ref-9), [[2]](#ref-2) (abstract), [[3]](#ref-3) [later]. Known-item recall of the topic table's subset rule: 1.0 on its own 7 seeds; on this review's 5 seeds (cited recognizers in the collection) 2 of 5 = 0.4, so the population above was built from the reference list, not from the table. Use of the target's corpus: the collection holds 2 later papers that cite it, both as a reference only.

**M12.** No topic table: the verdict rests on the target's own Tables 1–2 and Sec. 7 and on [[4]](#ref-4).

## References

Numbered by first citation. BibTeX in the same order and keys: [audio-visual-speech-processing-system-for-polish-applicable-to-human-computer-interaction.bib](audio-visual-speech-processing-system-for-polish-applicable-to-human-computer-interaction.bib).

1. <a id="ref-1"></a>Jadczyk, T. “Audio-visual speech-processing system for Polish applicable to human-computer interaction.” *Computer Science (AGH)*, 2018, 19(1), 41-63. doi:[10.7494/csci.2018.19.1.2398](https://doi.org/10.7494/csci.2018.19.1.2398). Target. Published online 19 February 2018. [wiki: doi-10.7494-csci.2018.19.1.2398](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.7494-csci.2018.19.1.2398/article.md)
2. <a id="ref-2"></a>Kubanek, M., Bobulski, J., Adrjanowicz, L. “Characteristics of the use of coupled hidden Markov models for audio-visual Polish speech recognition.” *Bulletin of the Polish Academy of Sciences: Technical Sciences*, 2012, 60(2), 307-316. doi:[10.2478/v10175-012-0041-6](https://doi.org/10.2478/v10175-012-0041-6). Polish audio-visual command recognizer with coupled HMMs; not cited by the target.
3. <a id="ref-3"></a>Serdyuk, D., Braga, O., Siohan, O. “Transformer-based video front-ends for audio-visual speech recognition for single and multi-person video.” *Interspeech 2022*, 2022. arXiv:[2201.10439](https://arxiv.org/abs/2201.10439). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/transformer-based-video-front-ends-for-audio-visual-speech-recognition-for-single-and-multi-person-video) [wiki: arxiv-2201.10439](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.10439/article.md)
4. <a id="ref-4"></a>Dupont, S., Luettin, J. “Audio-visual speech modeling for continuous speech recognition.” *IEEE Transactions on Multimedia*, 2000, 2(3), 141-151. doi:[10.1109/6046.865479](https://doi.org/10.1109/6046.865479). Cited by the target as [10]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-modeling-for-continuous-speech-recognition)
5. <a id="ref-5"></a>Nakamura, S., Ito, H., Shikano, K. “Stream weight optimization of speech and lip image sequence for audio-visual speech recognition.” *ICSLP 2000*, 2000. doi:[10.21437/ICSLP.2000-468](https://doi.org/10.21437/ICSLP.2000-468). Cited by the target as [34]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/stream-weight-optimization-of-speech-and-lip-image-sequence-for-audio-visual-speech-recognition) [wiki: doi-10.21437-icslp.2000-468](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-icslp.2000-468/article.md)
6. <a id="ref-6"></a>Noda, K., Yamaguchi, Y., Nakadai, K., Okuno, H. G., Ogata, T. “Audio-visual speech recognition using deep learning.” *Applied Intelligence*, 2015, 42, 722-737. doi:[10.1007/s10489-014-0629-7](https://doi.org/10.1007/s10489-014-0629-7). Cited by the target as [38]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-using-deep-learning) [wiki: doi-10.1007-s10489-014-0629-7](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1007-s10489-014-0629-7/article.md)
7. <a id="ref-7"></a>Ngiam, J., Khosla, A., Kim, M., Nam, J., Lee, H., Ng, A. Y. “Multimodal deep learning.” *Proceedings of the 28th International Conference on Machine Learning (ICML)*, 2011, 689-696. <https://icml.cc/2011/papers/399_icmlpaper.pdf> Cited by the target as [37]. [wiki: w2076462394-ngiamavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2076462394-ngiamavsr/article.md)
8. <a id="ref-8"></a>Mroueh, Y., Marcheret, E., Goel, V. “Deep multimodal learning for audio-visual speech recognition.” *ICASSP 2015*, 2015. arXiv:[1501.05396](https://arxiv.org/abs/1501.05396). Cited by the target as [32]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-multimodal-learning-for-audio-visual-speech-recognition) [wiki: arxiv-1501.05396](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1501.05396/article.md)
9. <a id="ref-9"></a>Lan, Y., Harvey, R., Theobald, B., Ong, E., Bowden, R. “Comparing visual features for lipreading.” *AVSP 2009*, 2009. <https://www.isca-archive.org/avsp_2009/lan09_avsp.html> [wiki: isca-lan09_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lan09_avsp/article.md)

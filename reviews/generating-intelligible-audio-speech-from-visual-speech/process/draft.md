# Generating Intelligible Audio Speech from Visual Speech

Thomas Le Cornu, Ben Milner. IEEE/ACM Transactions on Audio, Speech, and Language Processing 25(9), 2017. [doi:10.1109/TASLP.2017.2716178](https://doi.org/10.1109/TASLP.2017.2716178)

## Verdict

The paper [[1]](#ref-1) changes the estimator (M06: a DNN classifies visual windows into k-means audio codebook entries) and the excitation (M08: training-mean F0, aperiodicity looked up from the estimate). Both are standard: 6 of 23 prior silent-speech-to-audio systems already output real-audio inventory entries, closest the audio-and-EMG k-means codebook of [[2]](#ref-2), and 9 of 23 used excitation not from the test utterance (Appendix). The gain of 84.5% over 33.0% word accuracy (Table VIII) is mostly temporal context: regression with windows already reaches 77.3%, and classification adds 7.2 points without a significance test (inference). All results come from two clear GRID speakers, speaker-dependent, with configurations picked by objective scores and no selection set named (Section VI-C). Letters, the only 25-option slot, reach 31.3% for the best system (Table IX). The excitation protocol is sound: no test audio enters synthesis, unlike 8 of 23 prior systems (Appendix).

## Against the field, component by component

### M06 Processing: audio-codebook classification

**Usual approach:** Of 23 prior studies (Appendix), 17 regress spectral parameters continuously, as did the authors' 2015 system [[3]](#ref-3); 6 output real audio from an inventory: EMA database lookup [[4]](#ref-4), phone-driven unit selection [[5]](#ref-5), an audio-and-EMG k-means codebook [[2]](#ref-2). The paper picks entries with a trained classifier.

**State of the art:** Kefalas et al. (2023) [[6]](#ref-6) [later] list an end-to-end WGAN (2022) at 4.07% WER and ESTOI 0.468 on four seen GRID speakers (Table IV); the paper's best single-speaker ESTOI, 0.437 (Table III), is on other speakers (inference). Discrete targets returned: Choi et al. (2023) [[7]](#ref-7) [later] predict 200-cluster speech units; 50 of 165 video-to-speech studies name codebooks or discrete units (pattern match, Appendix).

The authors credit enhancement codebooks (Section I), not the three prior inventory systems. Classification beats regression in ESTOI for both speakers and temporal methods (Tables II-IV), but windows matter more: static ESTOI 0.200-0.263 against 0.384-0.437 (Tables II-III); in listening, windows add 44.3 points to regression and classification 7.2 more (inference). The authors name the cost: formant widening from VQ averaging (Section VI-C.3). Verdict: standard.

### M08 Output: excitation without test audio

**Usual approach:** Of the 23 prior studies (Appendix), 9 use excitation not taken from the test utterance and 8 copy F0 from the test recording, including [[4]](#ref-4) and [[2]](#ref-2); the 2015 system was unvoiced, with oracle F0 worth 7.5 points [[3]](#ref-3). The paper fixes F0 at the training mean (100 Hz male, 207 Hz female) and looks up aperiodicity in an 8-cluster joint codebook (Section V).

**State of the art:** Michelsanti et al. (2020) [[8]](#ref-8) [later] predict F0, aperiodicity and voicing from video: ESTOI 0.448 on four seen GRID speakers, 0.214 on 10 unseen (Table 3).

Training-data F0 removes a leak in the 2015 system, whose 216 Hz came from the test speaker (Section 2.1 of [[3]](#ref-3)); The aperiodicity codebook was tuned on MSE (Section V-A), never by listeners. Verdict: standard.

### M12 Evaluation: listeners, two clear speakers

**Usual approach:** 17 of 23 prior studies name a listener test, 2 a speaker-independent test (pattern match, Appendix); the 2015 prior had 20 listeners with unlimited replays [[3]](#ref-3). Here 32 listeners type three sentences per configuration, with standard deviations but no test (Table VIII).

**State of the art:** Kefalas et al. (2023) [[6]](#ref-6) [later] score 33 unseen GRID speakers with one ASR at 0.1% WER on real audio: 16.05% WER at best (Table VII).

Each configuration rests on 96 sentences (inference). Real video does not help the best system (83.0% against 84.5%), as the authors note (Section VI-C.1). The 82.6% of Vid2speech [[9]](#ref-9) [concurrent] used forced choice among GRID options, so it does not rank the systems. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | None; GRID read speech | Speech corpora | – | standard |
| M02 Training-only supervision | Paired audio; codebook labels | Paired audio | – | standard |
| M03 Training and adaptation | Per speaker; validation, seeds unstated | Per-corpus training | – | not reported |
| M04 Use-time action | Voiced speech, video at test | Voiced articulation | – | standard |
| M05 Sensors | Mouth AAM, 13 dimensions | Mouth features | – | standard |
| M06 Processing and decoding | Codebook classifier, windowed | Continuous regression (pattern match 17) | 4.07% WER, GRID seen [[6]](#ref-6) | standard |
| M07 Lexicon and LM | No language model | No language model | – | standard |
| M08 Output | Training-mean F0; aperiodicity codebook | Not from test utterance (pattern match 9) | Predicted F0, ESTOI 0.448 [[8]](#ref-8) | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | GRID speakers 3, 4; 800/200 split | Within-speaker splits | – | standard |
| M12 Evaluation | 32 listeners, no tests | Listener test (pattern match 17) | 16.05% WER, unseen GRID [[6]](#ref-6) | standard |
| M13 Device and cost | Offline; latency estimated | Laboratory recording | – | not reported |

## Where the claims outrun the evidence

- "Intelligible audio speech can be generated solely from visual speech information" [[1]](#ref-1) holds for two clear speakers, each trained and tested on itself (Section VI); every test word of the closed grammar occurs in the 800 training sentences (inference).
- Configurations were "identified" by objective tests (Section VI-C) while the only held-out data named are the 200 test sentences (Section VI) [[1]](#ref-1); the 2015 system stopped training on test-data R2 [[3]](#ref-3).
- The 33.0% REG baseline is given only as "the regression only approach" (Section VI-C) [[1]](#ref-1); the 2015 unvoiced systems scored 40.0% and 26.9% [[3]](#ref-3), so the 51.5-point gain mixes context, estimator and excitation (inference).
- The 150 ms latency "within the limit" (Section VII) [[1]](#ref-1) is half the visual window, not a measured runtime.
- Letters reach 31.3% and prepositions 83.3% against 100.0% for colours (Table IX) [[1]](#ref-1).

## What the field needs next

- M06: classification against regression at equal context on unseen speakers, selected on non-test data.
- M08: the aperiodicity codebook against unvoiced and oracle aperiodicity by listeners, plus F0 predicted from video [[8]](#ref-8).
- M12: unseen-speaker GRID scores from a fixed recognizer beside listeners, with significance tests.

## Questions for the authors

- Which data chose window, sequence and codebook sizes, and did listening-test sentences come from the 200 test sentences?
- Which features, estimator and excitation does REG use?
- Were listeners shown the GRID grammar, and could they replay clips?
- Which seeds drew the test sentences and initialized the networks?

## Appendix: literature search

- Setting (all three topics): audible speech synthesized from non-acoustic speech-production signals measured on the speaker (lip or face video alone, ultrasound, EMA or PMA, surface EMG, articulator imaging, intracortical). Target first public 2017-06 (early access); prior before 2016-12, [concurrent] 2016-12 to 2017-12. Prior population: 23 unique studies; [concurrent]: 8; 91 candidates excluded (talking-head or audiovisual TTS output 45, acoustic input 15, text input 9, recognition only 8, perception 7, inversion or analysis 5, reviews 2); versions merged by title. Field-wide counts come from the published 165-study video-to-speech tables.
- M06 video-to-speech-synthesis (published topic table, appended). Inclusion rule: prior studies in the setting, classified as continuous mapping (GMM, DNN, linear, HMM trajectory) or discrete inventory (codebook, unit selection, database lookup), and whether a trained classifier picks the inventory entry; each pattern hit read in context as design or mention. Slot-filled 7,345 unique studies; pattern match 165 unique studies (field-wide). Prior: continuous mapping 17, discrete inventory 6 (Kaburagi 1998, Hueber 2007, 2008 and 2010, Zahner 2014, Diener 2015), entry picked by a trained classifier 0, audio-side k-means codebook 1; [concurrent]: continuous 7, inventory 1. Field-wide: codebook, k-means or discrete units named in 50 of 165 (pattern match, mentions). Usual design: continuous mapping, 17 of 23 (pattern match). Read in full: [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6) [later], [[7]](#ref-7) [later], target. Known-item recall 1.0.
- M08 non-acoustic-signal-to-speech-output-route (published topic table, appended). Inclusion rule: the same 23 prior studies, classified by the excitation of the main synthesized output: not from the test utterance, copied from the test recording (audio or EGG), or carried by units or a TTS model; an oracle reference condition does not decide. Slot-filled 3,268 unique studies; pattern match 144 unique studies (published population). Prior: not from the test utterance 9, copied from the test recording 8, units or TTS model 3, unclassified 3; aperiodicity predicted without test audio 0. Usual design: excitation not from the test utterance, 9 of 23 (pattern match). Read in full: [[3]](#ref-3), [[2]](#ref-2), [[4]](#ref-4), [[8]](#ref-8) [later], target. Known-item recall 0.17.
- M12 video-to-speech-output-evaluation (published topic table, appended). Inclusion rule: the same 23 prior studies, classified by the evaluation their full text names (listener test, speaker-independent test, significance test or spread); related-work mentions included (upper bound). Slot-filled 6,960 unique studies; pattern match 165 unique studies (field-wide). Prior: listener test 17, speaker-independent named 2, significance or spread named 15; [concurrent]: 6, 3 and 6. Usual design: human listener test, 17 of 23 (pattern match). Read in full: [[3]](#ref-3), [[6]](#ref-6) [later], [[9]](#ref-9) [concurrent], target. Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [generating-intelligible-audio-speech-from-visual-speech.bib](generating-intelligible-audio-speech-from-visual-speech.bib).

1. <a id="ref-1"></a>Le Cornu, T., Milner, B. “Generating Intelligible Audio Speech From Visual Speech.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2017, 25(9), 1751-1761. doi:[10.1109/TASLP.2017.2716178](https://doi.org/10.1109/TASLP.2017.2716178). Target. Read as the accepted manuscript; volume, issue, pages and early-access date from the publisher record. [wiki: doi-10.1109-taslp.2017.2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp.2017.2716178/article.md) [wiki: doi-10.1109-taslp-2017-2716178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2716178/article.md)
2. <a id="ref-2"></a>Diener, L., Janke, M., Schultz, T. “Codebook Clustering for Unit Selection based EMG-to-Speech Conversion.” *Proc. Interspeech 2015*, 2015. doi:[10.21437/Interspeech.2015-523](https://doi.org/10.21437/Interspeech.2015-523). Prior; deciding prior for M06 and M08. [wiki: isca-diener15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-diener15_interspeech/article.md)
3. <a id="ref-3"></a>Le Cornu, T., Milner, B. “Reconstructing intelligible audio speech from visual speech features.” *Interspeech 2015*, 2015. doi:[10.21437/Interspeech.2015-139](https://doi.org/10.21437/Interspeech.2015-139). Prior of the same group; reference [17] of the target and the source of its REG baseline. [wiki: isca-cornu15-v2speech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cornu15-v2speech/article.md) [wiki: isca-cornu15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-cornu15_interspeech/article.md) [wiki: doi-10.21437-interspeech.2015-139](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.21437-interspeech.2015-139/article.md)
4. <a id="ref-4"></a>Kaburagi, T., Honda, M. “Determination of the vocal tract spectrum from the articulatory movements based on the search of an articulatory-acoustic database.” *Proc. ICSLP 1998*, 1998. doi:[10.21437/ICSLP.1998-357](https://doi.org/10.21437/ICSLP.1998-357). Prior; deciding prior for M06 and M08. [wiki: isca-kaburagi98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kaburagi98_icslp/article.md)
5. <a id="ref-5"></a>Hueber, T., Chollet, G., Denby, B., Stone, M., Zouari, L. “Ouisper: Corpus Based Synthesis Driven by Articulatory Data.” *Proc. 16th International Congress of Phonetic Sciences (ICPhS XVI)*, 2007. <https://www.neurones.espci.fr/Articles_PS/ICPHS2007.pdf> Prior; deciding prior for M06. [wiki: icphs2007-hueber-ouisper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icphs2007-hueber-ouisper/article.md)
6. <a id="ref-6"></a>Kefalas, T., Panagakis, Y., Pantic, M. “Large-scale unsupervised audio pre-training for video-to-speech synthesis.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32. doi:[10.1109/TASLP.2024.3382500](https://doi.org/10.1109/TASLP.2024.3382500). arXiv:[2306.15464](https://arxiv.org/abs/2306.15464). Read as arXiv v1 (2023); table numbers from that version. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-unsupervised-audio-pre-training-for-video-to-speech-synthesis) [wiki: arxiv-2306.15464-v2apretrain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.15464-v2apretrain/article.md)
7. <a id="ref-7"></a>Choi, J., Kim, M., Ro, Y. M. “Intelligible Lip-to-Speech Synthesis with Speech Units.” *Interspeech 2023*, 2023, 4349-4353. doi:[10.21437/Interspeech.2023-194](https://doi.org/10.21437/Interspeech.2023-194). arXiv:[2305.19603](https://arxiv.org/abs/2305.19603). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/intelligible-lip-to-speech-synthesis-with-speech-units) [wiki: arxiv-2305.19603](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.19603/article.md) [wiki: isca-choi23-liptospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23-liptospeech/article.md) [wiki: isca-choi23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-choi23_interspeech/article.md)
8. <a id="ref-8"></a>Michelsanti, D., Slizovskaia, O., Haro, G., Gómez, E., Tan, Z., Jensen, J. “Vocoder-Based Speech Synthesis from Silent Videos.” *Proc. Interspeech 2020*, 2020, 3530-3534. doi:[10.21437/Interspeech.2020-1026](https://doi.org/10.21437/Interspeech.2020-1026). arXiv:[2004.02541](https://arxiv.org/abs/2004.02541). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vocoder-based-speech-synthesis-from-silent-videos) [wiki: isca-michelsanti20-vid2voc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20-vid2voc/article.md) [wiki: isca-michelsanti20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20_interspeech/article.md)
9. <a id="ref-9"></a>Ephrat, A., Peleg, S. “Vid2speech: Speech Reconstruction from Silent Video.” *2017 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2017, 5095-5099. doi:[10.1109/ICASSP.2017.7953127](https://doi.org/10.1109/ICASSP.2017.7953127). arXiv:[1701.00495](https://arxiv.org/abs/1701.00495). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vid2speech-speech-reconstruction-from-silent-video) [wiki: arxiv-1701.00495](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1701.00495/article.md)

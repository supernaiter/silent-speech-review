# Synthesizing Speech from Electromyography using Voice Transformation Techniques

Arthur R. Toth, Michael Wand, Tanja Schultz. Interspeech 2009. [doi:10.21437/Interspeech.2009-229](https://doi.org/10.21437/Interspeech.2009-229)


**Section:** [Surface EMG](../../README.md#surface-emg)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Audible read Broadcast News sentences with parallel audio | Read sentences with parallel audio |  | ● Standard (Training data from audible speech only.) |
| M02 Teacher signal | Parallel-audio MFCC 1-24 (0-24 for whisper) targets | Paired audio spectral targets |  | ● Standard (Marker-offset alignment instead of DTW.) |
| M03 Train / calibrate | Speaker- and session-dependent GMM | Speaker-dependent models |  | ● Standard (E4 normalization not reported.) |
| M04 Use-time act | Audible test; silent test with audible-trained whisper mapping | Within one speaking mode; of 10 prior in the collection | 9 of 10 | ● Standard (Silent 79.8-94.90% WER against audible 33.3-91.90% over 27 sessions, both with predicted excitation.) |
| M05 Sensing | Five single-electrode EMG channels | Few-channel facial EMG |  | ● Standard (Authors question whether five channels suffice.) |
| M06 Decoding | E4 features; joint-density GMM with MLPG and global variance | HMM recognizer; of 13 prior | 8 of 13 | ● Standard (GMM mapping from articulography moved to EMG; no later MCD on this corpus.) |
| M07 Runtime aids | Trigram Broadcast News LM, 108 words, in the ASR proxy only | None in synthesis |  | ● Standard (LM weight selection data not stated.) |
| M08 Output | Sentence-level speech by direct mapping; F0 and power copied from audio, or noise excitation | Text or class output; of 13 prior | 10 of 13 | ▲ Ahead (First sentence-level speech output from EMG; prior EMG synthesis covered vowels, eight words or phonemes.) |
| M09 Confirmation | Offline | – |  | – Not applicable (Offline study.) |
| M10 Correction | Offline | – |  | – Not applicable (Offline study.) |
| M11 Eval reference | One speaker (100.007, 100.018); 14 speakers, 27 sessions (EMG-PIT) | Per-speaker audible corpus |  | ● Standard (100.007 test: 12 distinct sentences read ten times.) |
| M12 Evaluation | MCD; ASR WER on output; informal listening | Objective distortion plus ASR proxy |  | ● Standard (Both sides of the 15.7% against 18.0% comparison are best-of figures; no significance test.) |
| M13 Hardware & limits | Offline batch synthesis | Offline |  | ● Standard (Real-time use discussed as future work.) |

</details>

## Verdict

When it appeared, this was the first speech synthesized from surface EMG of read sentences, at 6.37 mean mel-cepstral distortion (MCD) and 15.7% ASR word error rate (WER) on one speaker's audible test with F0 and power copied from the reference audio [[1]](#ref-1), where earlier EMG synthesizers covered five vowels, eight words or classified phonemes [[2]](#ref-2); no later work reports a number under that condition, and today's best, 11.89% WER on silent open-vocabulary EMG of another corpus, needs guidance from a language-model-refined EMG-to-text recognizer [[3]](#ref-3), against the paper's silent 79.8% to 94.90% (Sec. 4.4). The output component (M08) carries this and is ahead as a first demonstration at sentence level; the mapping (M06) is Toda's articulography GMM moved to EMG, standard. The claim that synthesized speech is recognized better than EMG itself, 15.7% against 18.0% WER (Sec. 4.1.3), is not supported as stated; the authors note that F0 and power come from the test audio and argue, without testing it, that this matters little (Sec. 4.1.3), and the 2.3-point gap on 12 distinct sentences has no significance test. Audible-trained, audio-free whisper synthesis was near-unusable in both modes and worse on silent EMG (Sec. 4.4).

## Against the field, component by component

### M08 Output: sentence-level speech from EMG

**Usual approach:** 10 of 13 EMG speech decoders first public before 2009-03, counting the collection and the synthesizers Janke cites, output text or class labels [[4]](#ref-4) (Appendix). The three that output sound, as described by Janke [[2]](#ref-2), discriminate five vowels for a vowel synthesizer [[5]](#ref-5), map frames trained on seven phonemes to eight words, 70% correctly [[6]](#ref-6), or classify phonemes to drive a synthesizer [[7]](#ref-7).

**State of the art:** GETS (2026) [[3]](#ref-3), 11.89% WER on the silent Gaddy test set (Whisper-medium), guided by an EMG-to-text recognizer; not the paper's condition.

No earlier EMG system produced sentence-level speech (Appendix); the closest cross-mode design was recognition only [[8]](#ref-8). The route is not new: 3 of 4 earlier synthesis studies from other signals map frames directly [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), one recognizes phones first [[12]](#ref-12). Verdict ahead, first demonstration at sentence level.

### M06 Decoder: GMM mapping from E4 features

**Usual approach:** 8 of 13 earlier EMG decoders were HMM recognizers and none regressed acoustic features with a GMM (Appendix); the GMM mapping came from articulography [[13]](#ref-13), reproduced here at 4.46 MCD against Toda's 4.59 (Sec. 4).

**State of the art:** no later work reports MCD on this corpus; the group's later audible sessions reach 4.71 with codebook unit selection (2015) [[14]](#ref-14) and 5.21 with a DNN (2016) [[2]](#ref-2), from other speakers and not comparable with 6.37.

Mixture size barely matters, 6.37 to 6.77 MCD in the 10 ms column and 6.50 to 6.83 with a 5 ms shift (Table 2). Verdict standard.

### M04 Use-time action: audible-trained, silent-tested

**Usual approach:** 9 of the 10 earlier EMG decoders in the collection stay in one speaking mode; the audible-to-silent test existed once, for recognition [[8]](#ref-8) (Appendix).

**State of the art:** no later result under the paper's condition. Gaddy and Klein (2020) [[15]](#ref-15) show the same failure: an audible-only baseline at 88.8% WER on closed-vocabulary silent EMG, 3.6% with target transfer (human transcription, not an open-vocabulary best).

Silent-generated speech scores 79.8% to 94.90% WER against 33.3% to 91.90% for audible-generated speech (Sec. 4.4); the authors add that EMG-PIT's small per-speaker data may explain part of it (Sec. 4.4). Verdict standard; its first use for synthesis is credited under M08.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Audible read Broadcast News sentences with parallel audio | Read sentences with parallel audio | – | standard |
| M02 Training-only supervision | Parallel-audio MFCC 1-24 (0-24 for whisper) targets | Paired audio spectral targets | – | standard |
| M03 Training and adaptation | Speaker- and session-dependent GMM | Speaker-dependent models | – | standard |
| M04 Use-time action | Audible test; silent test with audible-trained whisper mapping | Within one speaking mode; of 10 prior in the collection (9) | – | standard |
| M05 Sensors | Five single-electrode EMG channels | Few-channel facial EMG | – | standard |
| M06 Processing and decoding | E4 features; joint-density GMM with MLPG and global variance | HMM recognizer; of 13 prior (8) | – | standard |
| M07 Lexicon and LM | Trigram Broadcast News LM, 108 words, in the ASR proxy only | None in synthesis | – | standard |
| M08 Output | Sentence-level speech by direct mapping; F0 and power copied from audio, or noise excitation | Text or class output; of 13 prior (10) | – | ahead |
| M09 Confirmation | Offline | – | – | not applicable |
| M10 Correction | Offline | – | – | not applicable |
| M11 Reference construction | One speaker (100.007, 100.018); 14 speakers, 27 sessions (EMG-PIT) | Per-speaker audible corpus | – | standard |
| M12 Evaluation | MCD; ASR WER on output; informal listening | Objective distortion plus ASR proxy | – | standard |
| M13 Device and cost | Offline batch synthesis | Offline | – | standard |

## Where the claims outrun the evidence

- Synthesized speech beating direct EMG recognition (Sec. 4.1.3): F0 and power come from the reference audio, a caveat the authors raise themselves (Sec. 4.1.3). Both sides are best-of figures, 15.7% from seven mixture sizes and 18.0% from "an optimal EMG recognizer" (Sec. 4.1.3); five of seven sizes are below 18.0% (Table 3), so selection does not create the gap, but nothing shows the 18.0% system shares the test split and language-model settings, and no significance test is given. Later field evidence runs the other way: on silent EMG, text recognition reaches 8.93% WER while synthesis guided by it reaches 11.89% [[3]](#ref-3).
- The audible-silent gap, read as EMG differing between modes (Sec. 4.4), rests on overlapping, unpaired session ranges.

## What the field needs next

- M08: excitation predicted from EMG, scored on the same test as the copied-F0 condition.
- M12: listener transcription against direct EMG recognition on unseen sentences.
- M05: the electrode count and placement ablation the authors call for (Sec. 4).

## Questions for the authors

- The language-model weight is set within the testing process by lattice rescoring (Sec. 4.1.2): was it tuned on the 120 test utterances, and the 18.0% recognizer likewise?
- Are the 12 distinct test sentences of 100.007 disjoint from the 38 training sentences?
- Which of the 28 EMG-PIT sessions was left out, and what are the per-session WERs?
- Which GMM covariance and E4 normalization were used?

## Appendix: literature search

Setting for every count: speech decoders and synthesizers driven by surface EMG of the speaker's articulatory muscles; versions merged by title; reviews, EMG beside audio, non-speech EMG and face-animation output excluded. Prior = first public before 2009-03 (target 2009-09); [concurrent] = 2009-03 to 2010-03.

- M08, surface-emg-speech-synthesis. Inclusion rule: systems that produce audible speech from surface EMG, by direct mapping or recognition then synthesis, classified by output unit (vowels, a small word or phoneme set, or read sentences) and speaking mode tested; EMG recognizers form the comparison population. Counts: slot-filled 3,268 unique studies; pattern match 13 unique studies. Population: all EMG speech decoders in the collection first public before 2009-03, plus synthesizers cited by Janke 2016: 13 prior unique studies, 10 in the collection, all text or class output (Chan 2001, Manabe 2003, Maier-Hein 2005, Jou 2006 twice, Walliczek 2006, Jou 2007, Wand 2007, Wand 2008, Meltzner 2008), and 3 synthesizers [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7) (Tsuji's 2005 phoneme classification merged with the 2008 article); 0 at sentence level. Recognizers Janke names outside the collection (Morse 1986, Jorgensen 2003) output words. 5 [concurrent]: 4 recognizers and one word-level acoustic predictor [[16]](#ref-16). Excluded: EMG to lip shape (Hirayama 1994), EMG to face motion (Kuratate 1999), two studies without an EMG decoder. All signals: 4 prior synthesis studies in the collection, 3 direct, 1 recognition then synthesis. Read in full: [[2]](#ref-2), [[8]](#ref-8), [[4]](#ref-4), [[3]](#ref-3). Known-item recall 0.75.
- M06, emg-speech-encoder-input-and-sequence-model. Inclusion rule: surface-EMG speech decoders classified by input representation and model. Counts: slot-filled 7,345; pattern match 83 unique studies. At the target's time, the same 13 prior decoders: HMM 8, neural network 3, unclassified 2, GMM regression 0. Read in full: [[4]](#ref-4), [[2]](#ref-2), [[14]](#ref-14). Known-item recall 0.25 on this review's four seeds (topic table 0.5).
- M04, overt-to-silent-transfer. Inclusion rule: a decoder trained only on overt speech applied to silent or covert speech without retraining, results reported; any signal. Counts: slot-filled 5,595; pattern match 33 unique studies; 23 confirmed. At the target's time: 1 prior confirmed [[8]](#ref-8); 9 of the 10 prior EMG decoders in the collection within one mode. Read in full: [[8]](#ref-8), [[15]](#ref-15), [[2]](#ref-2). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Toth, A. R., Wand, M., Schultz, T. “Synthesizing Speech from Electromyography using Voice Transformation Techniques.” *Proc. Interspeech 2009*, 2009, 652-655. doi:[10.21437/Interspeech.2009-229](https://doi.org/10.21437/Interspeech.2009-229). Target. [wiki: isca-toth09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth09_interspeech/article.md)
2. <a id="ref-2"></a>Janke, M. “EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals.” *Dissertation, Karlsruhe Institute of Technology*, 2016. <https://publikationen.bibliothek.kit.edu/1000054490> Same group; dissertation form of the IEEE/ACM TASLP 2017 article (doi:10.1109/TASLP.2017.2738568). [later] [wiki: doi-10.1109-taslp-2017-2738568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2738568/article.md)
3. <a id="ref-3"></a>Lee, J., Lee, J., Lee, K. “GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition.” *Proc. Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-1938](https://doi.org/10.21437/Interspeech.2026-1938). State of the art. [later] [wiki: isca-lee26r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26r_interspeech/article.md)
4. <a id="ref-4"></a>Jou, S., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. “Towards Continuous Speech Recognition Using Surface Electromyography.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212). Prior; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-continuous-speech-recognition-using-surface-electromyography) [wiki: isca-jou06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou06_interspeech/article.md)
5. <a id="ref-5"></a>Sugie, N., Tsunoda, K. “A Speech Prosthesis Employing a Speech Synthesizer: Vowel Discrimination from Perioral Muscle Activities and Vowel Production.” *IEEE Transactions on Biomedical Engineering*, 1985, BME-32(7), 485-490. doi:[10.1109/TBME.1985.325564](https://doi.org/10.1109/TBME.1985.325564). Prior; not cited by the target; described by Janke 2016.
6. <a id="ref-6"></a>Lam, Y., Leong, P. H., Mak, M. “Frame-Based SEMG-to-Speech Conversion.” *Proc. 49th IEEE International Midwest Symposium on Circuits and Systems (MWSCAS)*, 2006, 240-244. doi:[10.1109/MWSCAS.2006.382042](https://doi.org/10.1109/MWSCAS.2006.382042). Prior; not cited by the target; described by Janke 2016.
7. <a id="ref-7"></a>Tsuji, T., Bu, N., Arita, J., Ohga, M. “A Speech Synthesizer using Facial EMG Signals.” *International Journal of Computational Intelligence and Applications*, 2008, 7(1), 1-15. doi:[10.1142/S1469026808002119](https://doi.org/10.1142/S1469026808002119). Prior; not cited by the target; described by Janke 2016.
8. <a id="ref-8"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
9. <a id="ref-9"></a>Kaburagi, T., Honda, M. “Determination of the vocal tract spectrum from the articulatory movements based on the search of an articulatory-acoustic database.” *Proc. ICSLP 1998*, 1998. doi:[10.21437/ICSLP.1998-357](https://doi.org/10.21437/ICSLP.1998-357). Prior (EMA). [wiki: isca-kaburagi98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kaburagi98_icslp/article.md)
10. <a id="ref-10"></a>Engwall, O. “Articulatory synthesis using corpus-based estimation of line spectrum pairs.” *Proc. Interspeech 2005*, 2005. doi:[10.21437/Interspeech.2005-599](https://doi.org/10.21437/Interspeech.2005-599). Prior (EMA). [wiki: isca-engwall05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-engwall05_interspeech/article.md)
11. <a id="ref-11"></a>Hueber, T., Aversano, G., Chollet, G., Denby, B., Dreyfus, G., Oussar, Y., et al. “Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface.” *Proc. IEEE ICASSP 2007*, 2007, I-1245-I-1248. doi:[10.1109/ICASSP.2007.366140](https://doi.org/10.1109/ICASSP.2007.366140). Prior (ultrasound and lip video). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eigentongue-feature-extraction-for-an-ultrasound-based-silent-speech-interface) [wiki: icassp2007-hueber-eigentongue-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2007-hueber-eigentongue-ssi/article.md)
12. <a id="ref-12"></a>Hueber, T., Chollet, G., Denby, B., Stone, M., Zouari, L. “Ouisper: Corpus Based Synthesis Driven by Articulatory Data.” *Proc. 16th International Congress of Phonetic Sciences (ICPhS)*, 2007. <https://www.neurones.espci.fr/Articles_PS/ICPHS2007.pdf> Prior; recognition then synthesis from ultrasound and lip video. [wiki: icphs2007-hueber-ouisper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icphs2007-hueber-ouisper/article.md)
13. <a id="ref-13"></a>Toda, T., Black, A. W., Tokuda, K. “Mapping from Articulatory Movements to Vocal Tract Spectrum with Gaussian Mixture Model for Articulatory Speech Synthesis.” *Proc. 5th ISCA Speech Synthesis Workshop (SSW5)*, 2004. <https://www.isca-archive.org/ssw_2004/toda04_ssw.html> Prior; cited by the target as [2].
14. <a id="ref-14"></a>Diener, L., Janke, M., Schultz, T. “Codebook Clustering for Unit Selection based EMG-to-Speech Conversion.” *Proc. Interspeech 2015*, 2015. <https://www.isca-archive.org/interspeech_2015/diener15_interspeech.pdf> Later; same group. [later] [wiki: isca-diener15_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-diener15_interspeech/article.md)
15. <a id="ref-15"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proc. 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521-5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md)
16. <a id="ref-16"></a>Lee, K. “Prediction of Acoustic Feature Parameters Using Myoelectric Signals.” *IEEE Transactions on Biomedical Engineering*, 2010, 57(7), 1587-1595. doi:[10.1109/TBME.2010.2041455](https://doi.org/10.1109/TBME.2010.2041455). Concurrent (online 2010-02, print 2010-07); word-level identification; not in the collection. [concurrent]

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
- [`components/M04/overt-to-silent-transfer.csv`](../../components/M04/overt-to-silent-transfer.csv): M04 topic "overt-to-silent-transfer", every candidate paper with its decision (5595 slot-filled, 33 pattern match, usual design in 23, 104 read in full)
- [`components/M06/emg-speech-encoder-input-and-sequence-model.csv`](../../components/M06/emg-speech-encoder-input-and-sequence-model.csv): M06 topic "emg-speech-encoder-input-and-sequence-model", every candidate paper with its decision (7345 slot-filled, 83 pattern match, usual design in 18, 3 read in full)
- [`components/M08/surface-emg-speech-synthesis.csv`](../../components/M08/surface-emg-speech-synthesis.csv): M08 topic "surface-emg-speech-synthesis", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Surface EMG

- [Impact of Different Speaking Modes on EMG-based Speech Recognition](../impact-of-different-speaking-modes-on-emg-based-speech-recognition/) (2009). First sentence-level recognizer of silently mouthed EMG: one practised speaker reached 30.10% error, most stayed above 80%; the practice claim is confounded with more training data.
- [A Spectral Mapping Method for EMG-based Recognition of Silent Speech](../a-spectral-mapping-method-for-emg-based-recognition-of-silent-speech/) (2010). No earlier result shares its test; later same-group systems reach 34.7% to 48.29% silent error on other sessions. Its new mapping of silent toward audible EMG helps three of four setups, not the best.
- [Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition](../impact-of-lack-of-acoustic-feedback-in-emg-based-silent-speech-recognition/) (2010). Phone-class spectral mapping is new among EMG recognizers, but its 54.52% silent error has no shared measure with prior or later results, and the gain lacks a session-wide control.
- [Modeling Coarticulation in EMG-based Continuous Speech Recognition](../modeling-coarticulation-in-emg-based-continuous-speech-recognition/) (2010). Bundled phonetic-feature streams are new among non-acoustic recognizers but transfer acoustic-ASR clustering; test-set tuning inflates the gain; speaker-independent and silent claims untested.
- [Speech Recognition for Vocalized and Subvocal Modes of Production using Surface EMG Signals from the Neck and Face](../speech-recognition-for-vocalized-and-subvocal-modes-of-production-using-surface-emg-signals-from-the/) (2008). Three-mode test, 11-site array and co-activation HMM are standard; the 86.7% mouthed rate mixes two sessions, and a held-out session gives 38.85% (MFCC SVM) on this corpus.
- [Enhancing Multimodal Silent Speech Interfaces with Feature Selection](../enhancing-multimodal-silent-speech-interfaces-with-feature-selection/) (2014). Four-sensor digit recognition at 34.3% error, below earlier mouthed-word EMG recognizers; feature selection helps only the video stream, and no reported fusion beats the best single stream.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

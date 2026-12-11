# Synthesizing Speech from Electromyography using Voice Transformation Techniques

Arthur R. Toth, Michael Wand, Tanja Schultz. Interspeech 2009. [doi:10.21437/Interspeech.2009-229](https://doi.org/10.21437/Interspeech.2009-229)

## Verdict

When it appeared, this was the first speech synthesized from surface EMG of read sentences, at 6.37 mean mel-cepstral distortion (MCD) and 15.7% ASR word error rate (WER) on one speaker's audible test [[1]](#ref-1), where earlier EMG synthesizers covered eight words or classified phonemes [[2]](#ref-2); today the best EMG-to-speech system reaches 11.89% WER on silent EMG of the Gaddy corpus with text guidance [[3]](#ref-3), and the group's later DNN mapping 5.21 MCD on audible EMG [[2]](#ref-2). The output component (M08) carries this and is ahead as a first demonstration, for sentences and for speech from silently mouthed EMG; the mapping (M06) is Toda's articulography GMM moved to EMG, standard. The headline that synthesized speech is recognized better than EMG itself, 15.7% against 18.0% WER (Sec. 4.1.3), is not supported as stated: F0 and power are copied from the test audio, the best of seven mixture sizes is picked on the test set, and the test holds 12 distinct sentences (Sec. 4). The lasting finding is the silent test, 79.8% to 94.90% WER over 27 sessions (Sec. 4.4): audible-only training fails on silent EMG, as an audible-only baseline still did eleven years later at 88.8% before target transfer reached 3.6% [[4]](#ref-4).

## Against the field, component by component

### M08 Output: sentence-level speech from EMG

**Usual approach:** 10 of 12 EMG speech decoders first public before 2009-03 output text or class labels (Appendix), among them continuous recognition on a 108-word vocabulary [[5]](#ref-5). The two that output sound, as described by Janke [[2]](#ref-2), are a frame mapping trained on seven phonemes that generated eight words, 70% correctly [[6]](#ref-6), and a phoneme classifier driving a synthesizer [[7]](#ref-7).

**State of the art:** GETS (2026) [[3]](#ref-3), 11.89% WER on the silent Gaddy test set (Whisper) with EMG-to-text guidance, against 25.74% for Gaddy and Klein's direct mapping; corpus, vocabulary and evaluator differ from the paper's.

No earlier EMG decoder produced sentence-level speech (Appendix); the closest cross-mode design was recognition only [[8]](#ref-8). The route is not new: 3 of the 4 earlier synthesis studies from other signals map frames directly [[9]](#ref-9), [[10]](#ref-10), [[11]](#ref-11), one recognizes phones first [[12]](#ref-12). Verdict ahead, first demonstration. The authors state the limits: the 15.7% condition needs parallel audio, unusable for silent speech (Secs. 4, 4.2), and the whisper output was mostly unintelligible (Sec. 4.4).

### M06 Decoder: GMM mapping from E4 features

**Usual approach:** 8 of 12 earlier EMG decoders were HMM recognizers and none regressed acoustic features with a GMM (Appendix); the GMM mapping came from articulography [[13]](#ref-13), reproduced here at 4.46 MCD against Toda's 4.59 (Sec. 4).

**State of the art:** Janke (2016) [[2]](#ref-2), audible EMG, 5.21 mean MCD for a DNN and 5.69 for Gaussian mapping.

The EMG result is 1.91 MCD worse than the paper's articulography check<!--calc-->, with speakers and corpora differing, as the authors note (Sec. 4). Mixture size barely matters, 6.37 to 6.77 MCD (Table 2), and the authors concede E4 was chosen for recognition, not synthesis (Sec. 3.1). Verdict standard.

### M04 Use-time action: audible-trained, silent-tested

**Usual approach:** 11 of 12 earlier EMG decoders stay in one speaking mode; the audible-to-silent test existed once, for recognition [[8]](#ref-8) (Appendix).

**State of the art:** Gaddy and Klein (2020) [[4]](#ref-4), one speaker, silent EMG, closed vocabulary: audible-only baseline 88.8% human-transcription WER, target transfer 3.6%; open vocabulary ASR 91.2% against 68.0%.

Silent-generated speech scores 79.8% to 94.90% WER against 33.3% to 91.90% for audible-generated speech (Sec. 4.4), and the group's later audible-trained mappings degrade from 5.54 to 6.81 MCD on silent EMG [[2]](#ref-2). Verdict standard: the design follows Maier-Hein et al.; its first use for synthesis is credited under M08.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Audible read Broadcast News sentences with parallel audio | Read sentences with parallel audio | – | standard |
| M02 Training-only supervision | Parallel-audio MFCC 1-24 (0-24 for whisper) targets | Paired audio spectral targets | – | standard |
| M03 Training and adaptation | Speaker- and session-dependent GMM | Speaker-dependent models | – | standard |
| M04 Use-time action | Audible test; silent test with audible-trained whisper mapping | Within one speaking mode; of 12 prior (11) | Target transfer 3.6% WER, closed vocabulary, 2020 [[4]](#ref-4) | standard |
| M05 Sensors | Five single-electrode EMG channels | Few-channel facial EMG | – | standard |
| M06 Processing and decoding | E4 features; joint-density GMM with MLPG and global variance | HMM recognizer; of 12 prior (8) | DNN 5.21 MCD on audible EMG, 2016 [[2]](#ref-2) | standard |
| M07 Lexicon and LM | Trigram Broadcast News LM, 108 words, in the ASR proxy only | None in synthesis | – | standard |
| M08 Output | Sentence-level speech by direct mapping; F0 and power copied from audio, or noise excitation | Text or class output; of 12 prior (10) | 11.89% WER, silent Gaddy test, text-guided, 2026 [[3]](#ref-3) | ahead |
| M09 Confirmation | Offline | – | – | not applicable |
| M10 Correction | Offline | – | – | not applicable |
| M11 Reference construction | One speaker (100.007, 100.018); 14 speakers, 27 sessions (EMG-PIT) | Per-speaker audible corpus | – | standard |
| M12 Evaluation | MCD; ASR WER on output; informal listening | Objective distortion plus ASR proxy | – | standard |
| M13 Device and cost | Offline batch synthesis | Offline | – | standard |

## Where the claims outrun the evidence

- Synthesized speech beating direct EMG recognition (Sec. 4.1.3) has three confounds. F0 and power come from the reference audio; the authors concede this but do not test their argument that ASR down-weights excitation (Sec. 4.1.3). The best of seven mixture sizes is chosen on the test set, ranging from 15.7% to 19.2% (Table 3); the median, 17.2%, is 0.8 points below 18.0%<!--calc-->. The language-model weight is tuned on unstated data (Sec. 4.1.2) over 12 sentences read ten times (Sec. 4).
- The audible-silent gap, read as EMG differing between modes (Sec. 4.4), rests on two unpaired session ranges.

## What the field needs next

- M08: excitation predicted from EMG, scored on the same test as the copied-F0 condition.
- M12: listener transcription against direct EMG recognition on unseen sentences, language-model weight fixed on held-out data.
- M05: the electrode count and placement ablation the authors call for (Sec. 4).

## Questions for the authors

- Which data selected the language-model weight (Sec. 4.1.2)?
- Are the Table 2 MCD statistics over frames or utterances?
- Which of the 28 EMG-PIT sessions was left out, and what are the per-session WERs?
- Which GMM covariance and E4 normalization were used for EMG?

## Appendix: literature search

Setting for every count: speech decoders and synthesizers driven by surface EMG of the speaker's articulatory muscles; versions merged by title; reviews, EMG beside audio, non-speech EMG and face-animation output excluded. Prior = first public before 2009-03 (target 2009-09); [concurrent] = 2009-03 to 2010-03.

- M08, surface-emg-speech-synthesis. Inclusion rule: systems that produce audible speech from surface EMG, by direct mapping or recognition then synthesis, classified by output unit (small phoneme or word set versus read sentences) and speaking mode tested; EMG recognizers form the comparison population. Counts: slot-filled 3,268 unique studies; pattern match 13 unique studies. Population at the target's time: 12 prior unique EMG speech decoders, 10 in the collection, all text or class output (Chan 2001, Manabe 2003, Maier-Hein 2005, Jou 2006 twice, Walliczek 2006, Jou 2007, Wand 2007, Wand 2008, Meltzner 2008), and 2 synthesizers found through later citation [[6]](#ref-6), [[7]](#ref-7); 0 at sentence level; 4 [concurrent], all recognizers. Excluded: EMG to lip shape (Hirayama 1994), EMG to face motion (Kuratate 1999), two studies without an EMG decoder. All signals: 4 prior synthesis studies in the collection, 3 direct, 1 recognition then synthesis. Later EMG synthesis begins with [[14]](#ref-14) [later]. Every EMG decoder in the collection before 2009-03 was checked. Read in full: [[2]](#ref-2), [[8]](#ref-8), [[5]](#ref-5), [[3]](#ref-3). Known-item recall 0.75.
- M06, emg-speech-encoder-input-and-sequence-model. Inclusion rule: surface-EMG speech decoders classified by input representation and model. Counts: slot-filled 7,345; pattern match 83 unique studies. At the target's time, the same 12 prior decoders: HMM 8, neural network 3, unclassified 1, GMM regression 0. Read in full: [[5]](#ref-5), [[2]](#ref-2). Known-item recall 0.25 on this review's four seeds (topic table 0.5).
- M04, overt-to-silent-transfer. Inclusion rule: a decoder trained only on overt speech applied to silent or covert speech without retraining, results reported; any signal. Counts: slot-filled 5,595; pattern match 33 unique studies; 23 confirmed. At the target's time: 1 prior confirmed [[8]](#ref-8); 11 of 12 prior EMG decoders within one mode. Read in full: [[8]](#ref-8), [[4]](#ref-4), [[2]](#ref-2). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [synthesizing-speech-from-electromyography-using-voice-transformation-techniques.bib](synthesizing-speech-from-electromyography-using-voice-transformation-techniques.bib).

1. <a id="ref-1"></a>Toth, A. R., Wand, M., Schultz, T. “Synthesizing Speech from Electromyography using Voice Transformation Techniques.” *Proc. Interspeech 2009*, 2009, 652-655. doi:[10.21437/Interspeech.2009-229](https://doi.org/10.21437/Interspeech.2009-229). Target. [wiki: isca-toth09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth09_interspeech/article.md)
2. <a id="ref-2"></a>Janke, M. “EMG-to-Speech: Direct Generation of Speech from Facial Electromyographic Signals.” *Dissertation, Karlsruhe Institute of Technology*, 2016. <https://publikationen.bibliothek.kit.edu/1000054490> Same group; dissertation form of the IEEE/ACM TASLP 2017 article (doi:10.1109/TASLP.2017.2738568). [later] [wiki: doi-10.1109-taslp-2017-2738568](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-taslp-2017-2738568/article.md)
3. <a id="ref-3"></a>Lee, J., Lee, J., Lee, K. “GETS: Guiding EMG-to-Speech Synthesis via Silent Speech Recognition.” *Proc. Interspeech 2026*, 2026. doi:[10.21437/Interspeech.2026-1938](https://doi.org/10.21437/Interspeech.2026-1938). State of the art. [later] [wiki: isca-lee26r_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-lee26r_interspeech/article.md)
4. <a id="ref-4"></a>Gaddy, D., Klein, D. “Digital Voicing of Silent Speech.” *Proc. 2020 Conference on Empirical Methods in Natural Language Processing (EMNLP)*, 2020, 5521-5530. doi:[10.18653/v1/2020.emnlp-main.445](https://doi.org/10.18653/v1/2020.emnlp-main.445). arXiv:[2010.02960](https://arxiv.org/abs/2010.02960). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/digital-voicing-of-silent-speech) [wiki: arxiv-2010.02960](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2010.02960/article.md) [wiki: doi-10.18653-v1-2020.emnlp-main.445](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.18653-v1-2020.emnlp-main.445/article.md)
5. <a id="ref-5"></a>Jou, S., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. “Towards Continuous Speech Recognition Using Surface Electromyography.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212). Prior; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-continuous-speech-recognition-using-surface-electromyography) [wiki: isca-jou06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou06_interspeech/article.md)
6. <a id="ref-6"></a>Lam, Y., Leong, P. H., Mak, M. “Frame-Based SEMG-to-Speech Conversion.” *Proc. 49th IEEE International Midwest Symposium on Circuits and Systems (MWSCAS)*, 2006, 240-244. doi:[10.1109/MWSCAS.2006.382042](https://doi.org/10.1109/MWSCAS.2006.382042). Prior; not cited by the target; described by Janke 2016.
7. <a id="ref-7"></a>Tsuji, T., Bu, N., Arita, J., Ohga, M. “A Speech Synthesizer using Facial EMG Signals.” *International Journal of Computational Intelligence and Applications*, 2008, 7(1), 1-15. doi:[10.1142/S1469026808002119](https://doi.org/10.1142/S1469026808002119). Prior; not cited by the target; described by Janke 2016.
8. <a id="ref-8"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). Prior; cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
9. <a id="ref-9"></a>Kaburagi, T., Honda, M. “Determination of the vocal tract spectrum from the articulatory movements based on the search of an articulatory-acoustic database.” *Proc. ICSLP 1998*, 1998. doi:[10.21437/ICSLP.1998-357](https://doi.org/10.21437/ICSLP.1998-357). Prior (EMA). [wiki: isca-kaburagi98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kaburagi98_icslp/article.md)
10. <a id="ref-10"></a>Engwall, O. “Articulatory synthesis using corpus-based estimation of line spectrum pairs.” *Proc. Interspeech 2005*, 2005. doi:[10.21437/Interspeech.2005-599](https://doi.org/10.21437/Interspeech.2005-599). Prior (EMA). [wiki: isca-engwall05_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-engwall05_interspeech/article.md)
11. <a id="ref-11"></a>Hueber, T., Aversano, G., Chollet, G., Denby, B., Dreyfus, G., Oussar, Y., et al. “Eigentongue Feature Extraction for an Ultrasound-Based Silent Speech Interface.” *Proc. IEEE ICASSP 2007*, 2007, I-1245-I-1248. doi:[10.1109/ICASSP.2007.366140](https://doi.org/10.1109/ICASSP.2007.366140). Prior (ultrasound and lip video). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/eigentongue-feature-extraction-for-an-ultrasound-based-silent-speech-interface) [wiki: icassp2007-hueber-eigentongue-ssi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icassp2007-hueber-eigentongue-ssi/article.md)
12. <a id="ref-12"></a>Hueber, T., Chollet, G., Denby, B., Stone, M., Zouari, L. “Ouisper: Corpus Based Synthesis Driven by Articulatory Data.” *Proc. 16th International Congress of Phonetic Sciences (ICPhS)*, 2007. <https://www.neurones.espci.fr/Articles_PS/ICPHS2007.pdf> Prior; recognition then synthesis from ultrasound and lip video. [wiki: icphs2007-hueber-ouisper](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/icphs2007-hueber-ouisper/article.md)
13. <a id="ref-13"></a>Toda, T., Black, A. W., Tokuda, K. “Mapping from Articulatory Movements to Vocal Tract Spectrum with Gaussian Mixture Model for Articulatory Speech Synthesis.” *Proc. 5th ISCA Speech Synthesis Workshop (SSW5)*, 2004. <https://www.isca-archive.org/ssw_2004/toda04_ssw.html> Prior; cited by the target as [2].
14. <a id="ref-14"></a>Lee, K. “Prediction of Acoustic Feature Parameters Using Myoelectric Signals.” *IEEE Transactions on Biomedical Engineering*, 2010, 57(7), 1587-1595. doi:[10.1109/TBME.2010.2041455](https://doi.org/10.1109/TBME.2010.2041455). Later; not in the collection. [later]

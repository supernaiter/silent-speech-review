# Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans

Gerasimos Potamianos, Chalapathy Neti, Giridharan Iyengar, Eric Helmuth. Eurospeech 2001 (7th European Conference on Speech Communication and Technology), Aalborg, Denmark, pp. 1027-1030, 2001. [doi:10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294)

## Verdict

At publication this was the best result on the IBM ViaVoice speaker-independent large-vocabulary audio-visual task, 25.6% WER at 8.5 dB speech babble against 35.21% for the best system of the 2000 workshop on the same corpus [[1]](#ref-1) and 11.3% against 12.95% on clean audio [[2]](#ref-2); today the best figure on this task is the group's own [later] hybrid fusion, about 8 dB effective SNR gain against 6 dB here [[3]](#ref-3), and three current LRS2/LRS3 systems stay below 6 dB at the same 10 dB reference [[4]](#ref-4). The new best owes as much to a stronger audio-only system (38.5% against 48.10%) as to fusion; the decoder (M06) is ahead because full decoding lifts HiLDA's relative gain from 24% to 34%. The listener benchmark (M12) is ahead by design: none of 26 earlier recognizers tested listeners with audio in noise on its own material (Appendix). The comparison drawn from it does not hold as stated (§3-4): the machine is scored on 1,038 utterances of 26 speakers with models retrained for each noise level, the listeners on 30 to 50 utterances of one speaker heard in rising-SNR order. With clean-trained models the machine's gain falls to 4 dB (Sec. 3), so the "approximately equal" 6 dB gains and the "super-human" crossover below 4 dB rest on unequal conditions.

## Against the field, component by component

### M06 Decoding: full audio-visual decoding of large-vocabulary speech

**Usual approach:** 14 of 16 earlier audio-visual recognizers work on letters, digits or words, mostly with separate stream models [[5]](#ref-5) (Appendix); the one large-vocabulary recognizer, the 2000 workshop, rescored lattices: HiLDA 36.99% and a product HMM 35.21% against 48.10% audio-only [[1]](#ref-1). The paper decodes directly with the workshop's HiLDA features (Sec. 2.2).
**State of the art:** at publication, 25.6% WER at 8.5 dB against 35.21%; in 2003 the group's [later] hybrid fusion reaches about 8 dB effective SNR gain on the same task, against 6 dB here [[3]](#ref-3).

Both sides train on the same 17,111 utterances of 239 speakers and test on 26 held-out speakers; the paper places the workshop's babble condition, labelled 10 dB there [[1]](#ref-1), at 8.5 dB (Sec. 1). The 9.6-point lead equals the audio-only improvement from 48.10% to 38.5%<!--calc-->, so "better trained models and the use of full audio-visual decoding" (Sec. 3) are not separated. The fusion gain is the relative one: 34% with full decoding against 24% for HiLDA lattice rescoring and 27% for the workshop's best [[1]](#ref-1)<!--calc-->. Verdict: ahead, by result on a matched task, split and training set.

### M12 Evaluation: listeners on the recognizer's corpus across noise levels

**Usual approach:** 25 of 26 earlier recognizers measure no human panel on their own material (Appendix). The exception tested nine viewers on silent video of four digits, 89.93% for six untrained viewers against 89.58% for the HMM [[6]](#ref-6); others quote that figure [[7]](#ref-7) or test listeners on other stimuli than their recognizer's [[8]](#ref-8).
**State of the art:** later same-stimulus comparisons stay at syllables (2024) [[9]](#ref-9); the effective SNR gain survives as a machine metric, about 8 dB on this corpus (2003) [[3]](#ref-3) and below 6 dB for three current systems (2025) [[4]](#ref-4).

The paper's own references place earlier comparisons with audio-only systems (its ref. 12) or below word level (refs. 11, 13); its panel has 14 listeners at -0.5 dB and 10 elsewhere (Sec. 4). Verdict: ahead by design.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read dictation scripts, 290 speakers | Read prompts | – | standard |
| M02 Training-only supervision | Word transcripts of the read scripts | Transcripts of read prompts | – | standard |
| M03 Training and adaptation | Models retrained per noise level; clean-trained as mismatch | Noise-matched training | – | standard |
| M04 Use-time action | Offline, voiced read speech | Offline | – | standard |
| M05 Sensors | Frontal face video and 16 kHz audio | Camera plus microphone | – | standard |
| M06 Processing and decoding | Single-stream HMM on HiLDA features, full decoding | Small-vocabulary task in 14 of 16 prior | 8 dB effective SNR gain, same task (2003) [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | 10,400-word vocabulary; language model not described | Word lexicon and n-gram model | – | not reported |
| M08 Output | Word transcripts (WER) | Word sequence | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | Read scripts; spelling-corrected listener transcripts | Prompt text as reference | – | standard |
| M12 Evaluation | 14 and 10 listeners, audio-only and audio-visual, six noise levels; effective SNR gain | No listener test on the recognizer's own material in 25 of 26 prior | Machine only: 8 dB, same task (2003) [[3]](#ref-3) | ahead |
| M13 Device and cost | Studio recordings, offline | – | – | not applicable |

## Where the claims outrun the evidence

- Different material. Machine curves come from 26 speakers (Sec. 3), human curves from 50 utterances of one speaker at -0.5 dB and 30 elsewhere (Sec. 4); no machine WER is given on the listeners' utterances, so the crossover "below 4 dB" (Sec. 6) compares two test sets. The authors concede single-speaker sequences and few listeners (Sec. 5).
- Noise-matched machine, untrained listeners. Sec. 5 uses HMMs retrained at each SNR; trained on clean audio the machine gains 4 dB with HiLDA and 4.5 dB with concatenation (Sec. 3), not the 6 dB said to equal the listeners'.
- Exposure order: at -0.5 dB each listener hears the audio-only and then the audio-visual version of the same utterance (Sec. 4), so the drop from 56.0% to 37.8% mixes vision with a second hearing.
- A weak human baseline: clean human WER is "quite close" to the machine's 12.4%, which the authors attribute to proper names, 30% non-native listeners and transcribing lower-SNR utterances first (Sec. 5).
- No uncertainty: per-listener WER at -0.5 dB spans 45.9% to 81.7% audio-only (Sec. 4), yet Fig. 2 carries no interval.

## What the field needs next

- M12: score the machine on the listeners' utterances with a model not matched to each noise level, and counterbalance presentation order.
- M12: report effective SNR gain with an interval over speakers and at a low reference SNR [[4]](#ref-4).
- M06: separate full decoding from better acoustic models by decoding the workshop's models or rescoring lattices with the new ones.

## Questions for the authors

- What is the machine WER on the 50 and 30 utterances the listeners transcribed?
- How were the six 5-utterance blocks rotated over the 10 listeners?
- Is the 8.5 dB condition the workshop's 10 dB test audio with SNR computed differently?
- Which language model does the decoder use, and how many test words fall outside the 10,400-word vocabulary?

## Appendix: literature search

Population: one filtered decoder population (lip-reading, visual-only and audio-visual recognizers; perception, synthesis, tracking and coding studies removed; versions merged by record key and real title; target excluded), dated against 2001-09 (Eurospeech 2001, 3-7 September 2001): prior = first public before 2001-03, 26 recognizers, 25 in the collection plus Movellan 1995 [[6]](#ref-6) found through [[7]](#ref-7); 16 audio-visual and 10 visual-only; [concurrent] (2001-03 to 2002-03) 8; date unresolved 0.

- M12 avsr-human-listener-benchmark-in-noise (new topic). Inclusion rule: recognizers taking lip or face video whose own experiment measures human listeners or viewers on the same test material with the same measure; quoted human figures, perception studies without a recognizer, and machine and human results on different stimuli are excluded; the video-only topic table M12/human-lipreader-baseline treats this target as a boundary case. Collection counts: slot-filled 6960, keyword matches 5 unique studies in the study records and 1 more in main text only. Design labels over the 26 prior recognizers (main-text keyword matches read at the matching passage): humans measured on the recognizer's own material 1 [[6]](#ref-6) (silent video, no noise); human figure quoted from another paper on the same database 3, among them [[7]](#ref-7); listeners in noise on other stimuli, visual-only machine 1 [[8]](#ref-8); background statements only 5; no keyword match 16. Listeners with audio in noise on the recognizer's own material: 0 of 26. [Concurrent]: 0 of 8 (2 background statements). [Later] same design: 2 (Ma and Leijon 2009, consonants; [[9]](#ref-9), syllables); [[4]](#ref-4) re-uses this paper's human figure. Through the target's own references, outside the collection: its refs. 11 (below word level), 12 (audio-only) and 15 (listeners at one SNR, no recognizer). Usual design: no human panel on the recognizer's material, 25 of 26. Read: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[1]](#ref-1) (prior); [[3]](#ref-3), [[4]](#ref-4) ([later]). Recall sample: the 1 main-text-only match, a review of human speech-in-noise tests, excluded. Known-item recall 0.5 (1 of 2; [[8]](#ref-8) came from the population scan).
- M06 av-recognizer-stream-integration-and-asynchrony (topic table, appended). Inclusion rule: audio-visual speech recognizers with a recognition result, labelled by task and by how the streams are combined; perception studies, visual-only lip readers and synthesis excluded. Collection counts: slot-filled 7345, keyword matches 368 unique studies. Audio-visual recognizers for this review: 16 prior, the topic table's 11 (read there: [[10]](#ref-10), [[11]](#ref-11), [[12]](#ref-12), [[13]](#ref-13), [[5]](#ref-5)) plus 5 first public 2000-03 to 2001-03, among them [[1]](#ref-1). Design counts (of 16): letters, digits or words 14; phonetic classification on a large-vocabulary corpus 1; large-vocabulary word recognition 1 [[1]](#ref-1), by lattice rescoring; full audio-visual decoding of large-vocabulary speech 0; a single classifier on combined features 8; separate stream models 13 (a study counts under each design it runs). [Concurrent] audio-visual recognizers: 5. Usual design: small-vocabulary task, 14 of 16. Read: [[1]](#ref-1) (prior; best earlier value 35.21% WER), [[3]](#ref-3) ([later]). Known-item recall 0.75 in this review (12 of 16 by keyword matches); 0.73 in the topic table.

## References

Numbered by first citation. BibTeX in the same order and keys: [large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans.bib](large-vocabulary-audio-visual-speech-recognition-by-machines-and-humans.bib).

1. <a id="ref-1"></a>Neti, C., Potamianos, G., Luettin, J., Matthews, I., Glotin, H., Vergyri, D., et al. “Audio-Visual Speech Recognition.” *Workshop 2000 Final Report, Center for Language and Speech Processing, The Johns Hopkins University (IDIAP Research Report RR-00-35)*, 2000. <https://publications.idiap.ch/attachments/reports/2000/rr00-35.pdf> Prior; the 2000 workshop on the same corpus; the paper's ref. 5. [wiki: oa-W3099202502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/oa-W3099202502/article.md)
2. <a id="ref-2"></a>Potamianos, G., Neti, C., Iyengar, G., Helmuth, E. “Large-Vocabulary Audio-Visual Speech Recognition by Machines and Humans.” *7th European Conference on Speech Communication and Technology (Eurospeech 2001)*, 2001, 1027-1030. doi:[10.21437/Eurospeech.2001-294](https://doi.org/10.21437/Eurospeech.2001-294). Target. [concurrent] [wiki: isca-potamianos01_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos01_eurospeech/article.md)
3. <a id="ref-3"></a>Potamianos, G., Neti, C., Deligne, S. “Joint Audio-Visual Speech Processing for Recognition and Enhancement.” *Auditory-Visual Speech Processing (AVSP 2003)*, 2003. <https://www.isca-archive.org/avsp_2003/potamianos03_avsp.html> Later; same corpus and noise. [later] [wiki: isca-potamianos03_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_avsp/article.md)
4. <a id="ref-4"></a>Lin, Z., Harte, N. “Uncovering the Visual Contribution in Audio-Visual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2025)*, 2025, 1-5. doi:[10.1109/ICASSP49660.2025.10888423](https://doi.org/10.1109/ICASSP49660.2025.10888423). arXiv:[2412.17129](https://arxiv.org/abs/2412.17129). Later; effective SNR gains of current systems on LRS2 and LRS3. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/uncovering-the-visual-contribution-in-audio-visual-speech-recognition) [wiki: arxiv-2412.17129](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.17129/article.md)
5. <a id="ref-5"></a>Dupont, S., Luettin, J. “Using the multi-stream approach for continuous audio-visual speech recognition: experiments on the M2VTS database.” *Fifth International Conference on Spoken Language Processing (ICSLP 1998)*, 1998. doi:[10.21437/ICSLP.1998-276](https://doi.org/10.21437/ICSLP.1998-276). Prior; multi-stream HMMs on continuous digits. [wiki: isca-dupont98_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-dupont98_icslp/article.md)
6. <a id="ref-6"></a>Movellan, J. R. “Visual Speech Recognition with Stochastic Networks.” *Advances in Neural Information Processing Systems 7 (NIPS 1994)*, 1995, 851-858. <https://papers.nips.cc/paper/1994/hash/7b13b2203029ed80337f27127a9f1d28-Abstract.html> Prior; HMM and viewers on the same Tulips1 sample.
7. <a id="ref-7"></a>Luettin, J., Thacker, N. A., Beet, S. W. “Speechreading using shape and intensity information.” *Fourth International Conference on Spoken Language Processing (ICSLP 1996)*, 1996, 58-61. doi:[10.21437/ICSLP.1996-15](https://doi.org/10.21437/ICSLP.1996-15). Prior; quotes a human figure on Tulips1. [wiki: isca-luettin96_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-luettin96_icslp/article.md)
8. <a id="ref-8"></a>Czap, L. “Lip representation by image ellipse.” *Sixth International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 4, 93-96. doi:[10.21437/ICSLP.2000-759](https://doi.org/10.21437/ICSLP.2000-759). Prior; listeners in noise on other stimuli than its visual-only recognizer. [wiki: isca-czap00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-czap00_icslp/article.md)
9. <a id="ref-9"></a>Schweitzer, M., Montagnini, A., Fourtassi, A., Schatz, T. “Multimodal Integration in Audio-Visual Speech Recognition: How Far Are We From Human-Level Robustness?.” *NeurIPS 2024 Workshop on Behavioral Machine Learning*, 2024. <https://hal.science/hal-04801000> Later; listeners and AV-HuBERT on the same syllables. [later] [wiki: hal-4801000-avsrgap](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/hal-4801000-avsrgap/article.md)
10. <a id="ref-10"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *Third International Conference on Spoken Language Processing (ICSLP 1994)*, 1994. <https://www.isca-archive.org/icslp_1994/duchnowski94_icslp.html> Prior; spelled letters. [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)
11. <a id="ref-11"></a>Jourlin, P. “Word-dependent acoustic-labial weights in HMM-based speech recognition.” *Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997, 69-72. <https://www.isca-archive.org/avsp_1997/jourlin97_avsp.html> Prior; connected letters. [wiki: isca-jourlin97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jourlin97_avsp/article.md)
12. <a id="ref-12"></a>André-Obrecht, R., Jacob, B., Parlangeau, N. “Audio visual speech recognition and segmental master slave HMM.” *Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997. <https://www.isca-archive.org/avsp_1997/andreobrecht97_avsp.html> Prior; spelled letters. [wiki: isca-andreobrecht97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-andreobrecht97_avsp/article.md)
13. <a id="ref-13"></a>Rogozan, A., Deléglise, P., Alissali, M. “Adaptive determination of audio and visual weights for automatic speech recognition.” *Audio-Visual Speech Processing (AVSP 1997), Rhodes*, 1997, 61-64. <https://www.isca-archive.org/avsp_1997/rogozan97_avsp.html> Prior; spelled letters. [wiki: isca-rogozan97_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rogozan97_avsp/article.md)

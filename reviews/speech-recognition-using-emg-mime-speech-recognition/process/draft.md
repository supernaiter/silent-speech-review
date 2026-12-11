# Speech Recognition Using EMG; Mime Speech Recognition

Hiroyuki Manabe, Akira Hiraiwa, Toshiaki Sugimura. Eurospeech 2003. [doi:10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524)

## Verdict

On five Japanese vowels held without voice and read from three facial EMG sites, the paper's accuracy above 95% for each of three speakers [[1]](#ref-1) stood far above the 64% it reports for the earlier five-vowel EMG system [[2]](#ref-2), and later vowel studies have not beaten it: Watanabe et al. reach about 84% on five silent Japanese vowels from four neck channels [[3]](#ref-3) [later]. The recognizer (M06) is ahead: frame-wise classification of short RMS windows needs neither the acoustic trigger nor the segmented word records of the best read prior [[4]](#ref-4). The production mode (M04) and the finger-held electrodes (M05) are standard, since the mode of most earlier EMG recognizers is unresolved and sub-auditory EMG was decoded in the same months [[5]](#ref-5) [concurrent]. The vowel result first appeared in the group's CHI 2003 extended abstract [[6]](#ref-6) [concurrent]; this paper adds a consonant analysis without a recognizer. The abstract's claims about noise and about comprehensive EMG speech recognition have no experiment behind them.

## Against the field, component by component

### M06 Recognizer: single RMS frames and a small network

**Usual approach:** 3 of 6 earlier surface-EMG recognizers classify one feature vector per segmented utterance record (Appendix); Chan et al. cut 1024 ms records on the acoustic channel and classify ten voiced digits [[4]](#ref-4). The paper classifies single frames of three RMS values with a 3-6-5 network and no temporal context (Sec. 5.2).
**State of the art:** Watanabe et al. (2018) reach about 84% on five silent Japanese vowels with a CNN, four suprahyoid channels, five speakers and per-speaker 10-fold cross-validation [[3]](#ref-3); they put earlier vowel studies, including this group's 2005 journal version, at 95% or more. Dobrucki et al. (2016) report 97.67% on six Polish vowels from one speaker in one session [[7]](#ref-7).

On the same vowel set and site count, the step from 64% [[2]](#ref-2) to above 95% is about 31 points<!--calc-->, far beyond any repetition spread; the 1985 value is as the paper reports it, without its protocol (Sec. 3). A frame needs no word boundary, so silent input needs no audio, unlike the acoustic segmentation of Chan et al. [[4]](#ref-4). Verdict: ahead.

### M04 Production mode: vowels mimed without voice

**Usual approach:** the 2 earlier unvoiced-speech recognizers in the collection both decode whispered audio [[8]](#ref-8); of 6 earlier EMG recognizers, Chan et al. use voiced speech and 5 have no stated or resolved production mode (Appendix).
**State of the art:** Watanabe et al. (2018) report about 84% on five silent Japanese vowels [[3]](#ref-3); this paper's level still stands.

No prior in the population (Appendix) decodes speech articulated without sound, but the paper describes the 1985 five-vowel study without its production mode (Sec. 3), and Jorgensen et al. published sub-auditory EMG word recognition in July 2003 [[5]](#ref-5). A first demonstration is not established. Verdict: standard.

### M05 Sensors: three finger-held facial electrodes

**Usual approach:** 3 of 6 earlier EMG recognizers state a count, and all use three to five sites: three facial sites [[2]](#ref-2), four neck and temple sites [[9]](#ref-9), five channels [[4]](#ref-4) (Appendix).
**State of the art:** four suprahyoid channels give about 84% on the same vowel task (Watanabe et al., 2018) [[3]](#ref-3).

Finger-held electrodes (Sec. 5.1, Fig. 2) have no precedent among the 6 priors (Appendix) and are offered as support for phone integration, but they are not compared with attached electrodes and contact pressure is not reported (Sec. 5.1). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Back-propagation, 1000 passes | Per-speaker training | – | standard |
| M02 Training-only supervision | Vowel identity labels | Unit identity labels | – | standard |
| M03 Training and adaptation | Same speakers' repetition sets | Per-speaker data | – | standard |
| M04 Use-time action | Static vowels mimed without voice | Whispered speech (2) | About 84% on five silent Japanese vowels, 5 speakers [[3]](#ref-3) | standard |
| M05 Sensors | 3 facial sites, finger-held electrodes | 3 to 5 channels (3) | – | standard |
| M06 Processing and decoding | Single RMS frames, 3-6-5 network | Utterance-record classifier (3) | About 84% on five silent Japanese vowels, 4 channels [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | None | None for isolated units | – | standard |
| M08 Output | Vowel class or relaxed | Unit class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Five vowels, 10 trials of 12 s each | Prompted isolated units | – | standard |
| M12 Evaluation | 3 speakers, held-out repetition sets | 2-3 speakers, one recording (3) | – | standard |
| M13 Device and cost | Phone integration argued | Not reported | – | not reported |

## Where the claims outrun the evidence

- The method "improves speech recognition accuracy in noisy environments" (Abstract; Sec. 1): no noisy condition, acoustic recognizer or fusion is tested (Sec. 5).
- "The feasibility of basing comprehensive speech recognition systems on EMG is shown" (Abstract) rests on consonant features seen in /aCa/ recordings without any classifier (Sec. 6). The authors themselves report that most consonant features were unstable (Sec. 7) and that continuous speech needs the preceding articulatory state (Sec. 4.3).
- The headline frame length of 200 ms is the best point of a sweep from 20 to 400 ms scored on the held-out sets (Fig. 4); no separate selection set exists. The real-time setting of 400 ms gives about 94% for Subject C (Fig. 4), so selection moves the result by about one point and does not undo it.
- Each class is a 12-second static posture (Sec. 5.1), so test frames are near copies of a held posture, not vowels in context; with relaxed as a sixth class, chance is about 16.7%<!--calc-->, which the paper does not report.

## What the field needs next

- M04: voiced and mimed modes in the same speakers and setup, as Maier-Hein et al. later did for words [[10]](#ref-10) [later].
- M12: tests on re-attached electrodes and a held-out speaker, which finger-held placement makes essential.
- M06: vowels inside syllables or words, where frames span transitions; continuous EMG recognition later moved to phone models [[11]](#ref-11) [later].

## Questions for the authors

- Was one network trained per speaker, or one pooled over the three speakers?
- How were relaxed frames labelled, and were they part of the nine training sets?
- What output level counted as a node "firing", and how were ties between nodes resolved?
- Was the absence of voice checked with a microphone during the 12-second trials?

## Appendix: literature search

Population and cutoff: speech recognizers from signals measured on the speaker; usual-approach counts use the surface-EMG subset first public before 2003-03 (6 studies: Sugie and Tsunoda 1985, Morse and O'Brien 1986, Morse 1989, Morse et al. 1991, Chan et al. 2001 with its journal version, Chan 2002); [concurrent] 2003-03 to 2004-03 (Jorgensen et al. 2003; the group's CHI 2003 extended abstract, merged with the target as an earlier report of the same experiment; NAM recognizers of 2003); later works labelled [later]. Every work the target cites is in the population.

- M04 unvoiced-speech-recognition. Inclusion rule: unvoiced-speech recognizers (whisper, murmur, mimed or silent articulation) from any signal except lip video, first public before 2003-03, with the production mode of the dated EMG population. Counts: slot-filled 5595 unique; pattern match 506 unique. Usual design before the target: whispered speech from an air microphone, 2 of 2 (pattern match, dated); EMG modes: vocalized 1, unresolved 5. Read: Chan et al. 2001 [[4]](#ref-4). Known-item recall 1.0.
- M05 facial-emg-channel-layout. Inclusion rule: surface-EMG recognizers before 2003-03 by channel count and attachment. Counts: slot-filled 7329 unique; pattern match 17 unique. Usual design: three to five channels, 3 of 6 (confirmed; 3 unresolved). Known-item recall 0.0.
- M06 emg-isolated-unit-recognizer-features-and-classifier. Inclusion rule: surface-EMG recognizers of isolated units by input unit and classifier family. Counts: slot-filled 7345 unique; pattern match 238 unique. Usual design: utterance-record classifier, 3 of 6 (confirmed); frame-wise RMS classification 0 of 6. Read: Chan et al. 2001 [[4]](#ref-4) (prior); Watanabe et al. 2018 [[3]](#ref-3) and Dobrucki et al. 2016 [[7]](#ref-7) (later). Known-item recall 1.0.
- M12 emg-decoder-speaker-and-session-count. Inclusion rule: surface-EMG recognizers before 2003-03 by speakers tested and held-out session. Counts: slot-filled 6960 unique; pattern match 126 unique. Usual design: two or three speakers within one recording, 3 of 6 (confirmed; 3 unresolved); held-out session 0. Known-item recall 0.67.

## References

Numbered by first citation. BibTeX in the same order and keys: [speech-recognition-using-emg-mime-speech-recognition.bib](speech-recognition-using-emg-mime-speech-recognition.bib).

1. <a id="ref-1"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Speech Recognition Using EMG; Mime Speech Recognition.” *Proc. Eurospeech 2003*, 2003, 2717-2720. doi:[10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524). [wiki: isca-manabe03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-manabe03_eurospeech/article.md)
2. <a id="ref-2"></a>Sugie, N., Tsunoda, K. “A Speech Prosthesis Employing a Speech Synthesizer - Vowel Discrimination from Perioral Muscle Activities and Vowel Production.” *IEEE Transactions on Biomedical Engineering*, 1985, BME-32(7), 485-490. doi:[10.1109/TBME.1985.325564](https://doi.org/10.1109/TBME.1985.325564).
3. <a id="ref-3"></a>Watanabe, T., Oyama, T., Fukumi, M. “Estimation of Tongue Motion and Vowels of Silent Speech Based on EMG from Suprahyoid Muscles using CNN.” *IEEJ Transactions on Electronics, Information and Systems*, 2018, 138(7), 828-837. doi:[10.1541/ieejeiss.138.828](https://doi.org/10.1541/ieejeiss.138.828). [later] [wiki: doi-10.1541-ieejeiss-138-828](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1541-ieejeiss-138-828/article.md)
4. <a id="ref-4"></a>Chan, A. D. C., Englehart, K., Hudgins, B., Lovely, D. F. “Hidden Markov Model Classification of Myoelectric Signals in Speech.” *Proc. 23rd Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 2001, 1727-1730. doi:[10.1109/IEMBS.2001.1020550](https://doi.org/10.1109/IEMBS.2001.1020550). Same recording as Chan et al., Medical and Biological Engineering and Computing 39 (2001) 500-504, doi:10.1007/BF02345373 (target reference [3]) [wiki: dtic-ada410037](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/dtic-ada410037/article.md)
5. <a id="ref-5"></a>Jorgensen, C., Lee, D. D., Agabon, S. “Sub Auditory Speech Recognition Based on EMG Signals.” *Proc. International Joint Conference on Neural Networks (IJCNN 2003)*, 2003. doi:[10.1109/IJCNN.2003.1224072](https://doi.org/10.1109/IJCNN.2003.1224072). [concurrent]
6. <a id="ref-6"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Unvoiced Speech Recognition Using EMG - Mime Speech Recognition.” *CHI '03 Extended Abstracts on Human Factors in Computing Systems*, 2003, 794-795. doi:[10.1145/765891.765996](https://doi.org/10.1145/765891.765996). Earlier report of the same vowel experiment (target reference [4]) [concurrent]
7. <a id="ref-7"></a>Dobrucki, A. B., Pruchnicki, P., Plaskota, P., Staroniewicz, P., Brachmański, S., Walczyński, M. “Silent Speech Recognition by Surface Electromyography.” *New Trends and Developments in Metrology*, 2016. doi:[10.5772/60467](https://doi.org/10.5772/60467). [later] [wiki: doi-10.5772-60467](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5772-60467/article.md)
8. <a id="ref-8"></a>Tatara, K., Ito, T., Zolfaghari, P., Takeda, K., Itakura, F. “Experiments on Recognition of Lavalier Microphone Speech and Whispered Speech in Real World Environments.” *Proc. ICSLP 2002*, 2002. doi:[10.21437/ICSLP.2002-215](https://doi.org/10.21437/ICSLP.2002-215). [wiki: isca-tatara02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tatara02_icslp/article.md)
9. <a id="ref-9"></a>Morse, M. S., Gopalan, Y. N., Wright, M. “Speech Recognition Using Myoelectric Signals with Neural Networks.” *Proc. 13th Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 1991, 1877-1878. doi:[10.1109/IEMBS.1991.684800](https://doi.org/10.1109/IEMBS.1991.684800).
10. <a id="ref-10"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
11. <a id="ref-11"></a>Jou, S., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. “Towards Continuous Speech Recognition Using Surface Electromyography.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-continuous-speech-recognition-using-surface-electromyography) [wiki: isca-jou06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou06_interspeech/article.md)

# Speech Recognition Using EMG; Mime Speech Recognition

Hiroyuki Manabe, Akira Hiraiwa, Toshiaki Sugimura. Eurospeech 2003. [doi:10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524)


**Section:** [Brain signals (EEG, MEG, intracortical)](../../README.md#brain-signals-eeg-meg-intracortical)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Back-propagation, 1000 passes | Per-speaker training |  | ● Standard (Learning rate, stopping rule and initialisation not stated.) |
| M02 Teacher signal | Vowel identity labels | Unit identity labels |  | ● Standard (Labelling of relaxed frames not stated.) |
| M03 Train / calibrate | Same speakers' repetition sets | Per-speaker data |  | ● Standard (Per-speaker or pooled model not stated.) |
| M04 Use-time act | Static vowels mimed without voice | Vocalized or unresolved | 1 of 6 | ● Standard (1 of 6 earlier EMG recognizers voiced, 5 unresolved; concurrent sub-auditory EMG.) |
| M05 Sensing | 3 facial sites, finger-held electrodes | 3 to 5 channels | 3 of 6 | ● Standard (No precedent among 3 priors with stated attachment; never compared with attached electrodes.) |
| M06 Decoding | Single RMS frames, 3-6-5 network | Utterance-record classifier | 3 of 6 | ● Standard (Audio-free vowel classification already in the 1985 real-time system (64% or 71% as reported).) |
| M07 Runtime aids | None | None for isolated units |  | ● Standard (Isolated static vowels.) |
| M08 Output | Vowel class or relaxed | Unit class |  | ● Standard (Firing threshold not stated.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Five vowels, 10 trials of 12 s each | Prompted isolated units |  | ● Standard (Silence of trials not verified acoustically.) |
| M12 Evaluation | 3 speakers, held-out repetition sets | 2-3 speakers, one recording | 3 of 6 | ● Standard (Frame length chosen on the held-out sets (Fig. 4).) |
| M13 Hardware & limits | Phone integration argued | Not reported |  | ✕ Not reported (No device, latency or wear test for the phone claim.) |

</details>

## Verdict

Among five-vowel EMG recognizers, the paper's accuracy above 95% for each of three speakers on Japanese vowels held without voice [[1]](#ref-1) was the highest reported to that date, but not on a shared measure: the earlier three-site system is known only as 64% (the paper's Sec. 3) or 71% in real time [[2]](#ref-2), and today the level is matched, not exceeded, by Murakami et al. at 95% or more as Watanabe et al. report it [[3]](#ref-3), [[4]](#ref-4) [later]. On small isolated-unit sets, EMG accuracy above 95% predates it (Chan et al., ten voiced digits) [[5]](#ref-5). The recognizer (M06), the production mode (M04) and the finger-held electrodes (M05) are standard: Sugie and Tsunoda already classified facial EMG vowels without audio in real time [[6]](#ref-6), the mode of most earlier EMG recognizers is unresolved, and sub-auditory EMG was decoded in the same months [[7]](#ref-7) [concurrent]. The vowel result first appeared in the group's CHI 2003 extended abstract (reference 4 of the paper); this paper adds a consonant analysis without a recognizer. The abstract's claims about noise and about comprehensive EMG speech recognition have no experiment behind them.

## Against the field, component by component

### M06 Recognizer: single RMS frames and a small network

**Usual approach:** of 6 earlier surface-EMG recognizers, 3 classify one feature vector per segmented utterance record and 1, the five-vowel system of Sugie and Tsunoda, codes binary muscle states for an automaton (Appendix); Chan et al. cut 1024 ms records on the acoustic channel [[5]](#ref-5). The paper classifies single frames of three RMS values with a 3-6-5 network and no temporal context (Sec. 5.2).
**State of the art:** 95% or more on five Japanese vowels (Murakami et al., 2016, as Watanabe et al. report it) [[3]](#ref-3); neck-only EMG with a CNN gives about 84% (Watanabe et al., 2018) [[4]](#ref-4).

Classifying facial EMG continuously without audio was already done in real time by Sugie and Tsunoda [[2]](#ref-2), [[8]](#ref-8), so the frame-wise design departs from the word-record classifiers, not from the vowel prior. The gap to that prior, 64% as the paper reports it (Sec. 3) or 71% [[2]](#ref-2), sets an offline test on 12-second static postures, with the frame length picked on the held-out sets (Fig. 4), against a real-time system of unknown protocol. Verdict: standard.

### M04 Production mode: vowels mimed without voice

**Usual approach:** of 6 earlier EMG recognizers, 1 uses voiced speech (Chan et al.) [[5]](#ref-5) and 5 have no stated or resolved production mode (Appendix); earlier unvoiced-speech recognizers on other signals decode whispered audio [[9]](#ref-9).
**State of the art:** 95% or more on five Japanese vowels (Murakami et al., 2016, as Watanabe et al. report it) [[3]](#ref-3).

Sugie and Tsunoda built their prosthesis for speakers without voice, but the paper does not give its production mode (Sec. 3), and Jorgensen et al. published sub-auditory EMG word recognition in July 2003 [[7]](#ref-7). A first demonstration of mimed-vowel recognition is not established. Verdict: standard.

### M05 Sensors: three finger-held facial electrodes

**Usual approach:** 3 of 6 earlier EMG recognizers state a count, all three to five sites: three facial sites [[6]](#ref-6), four neck and temple sites [[10]](#ref-10), five channels [[5]](#ref-5) (Appendix).
**State of the art:** –; four neck channels give about 84% on five silent vowels (Watanabe et al., 2018) [[4]](#ref-4), a site contrast rather than a better result.

Finger-held electrodes (Sec. 5.1, Fig. 2) have no precedent among the 3 priors whose attachment is stated (Appendix) and are offered as support for phone integration, but they are not compared with attached electrodes and contact pressure is not reported (Sec. 5.1). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Back-propagation, 1000 passes | Per-speaker training | – | standard |
| M02 Training-only supervision | Vowel identity labels | Unit identity labels | – | standard |
| M03 Training and adaptation | Same speakers' repetition sets | Per-speaker data | – | standard |
| M04 Use-time action | Static vowels mimed without voice | Vocalized or unresolved (1) | 95% or more on five Japanese vowels [[3]](#ref-3) | standard |
| M05 Sensors | 3 facial sites, finger-held electrodes | 3 to 5 channels (3) | – | standard |
| M06 Processing and decoding | Single RMS frames, 3-6-5 network | Utterance-record classifier (3) | 95% or more on five Japanese vowels [[3]](#ref-3) | standard |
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
- The 200 ms frame length behind the headline is the best point of a 20-400 ms sweep scored on the held-out sets (Fig. 4, 20 ms period); the real-time system (400 ms length, 200 ms period) has no reported accuracy (Sec. 5.2).
- Each class is a 12-second static posture (Sec. 5.1), so test frames are near copies of a held posture, not vowels in context; with relaxed as a sixth class, chance is about 16.7%<!--calc-->, which the paper does not report.

## What the field needs next

- M04: voiced and mimed modes in the same speakers and setup, as Maier-Hein et al. later did for words [[11]](#ref-11) [later].
- M12: tests on re-attached electrodes and a held-out speaker, which finger-held placement makes essential.
- M06: vowels inside syllables or words, where frames span transitions; continuous EMG recognition later moved to phone models [[12]](#ref-12) [later].

## Questions for the authors

- Was one network trained per speaker, or one pooled over the three speakers?
- How were relaxed frames labelled, and were they part of the nine training sets?
- What output level counted as a node "firing", and how were ties between nodes resolved?
- Was the absence of voice checked with a microphone during the 12-second trials?

## Appendix: literature search

Population and cutoff: the first public date is 2003-04 (the CHI 2003 extended abstract of the same vowel experiment, merged with this paper). Usual-approach counts use the surface-EMG recognizers first public before 2002-10 (6 studies: Sugie and Tsunoda 1985, Morse and O'Brien 1986, Morse 1989, Morse et al. 1991, Chan et al. 2001 with its journal version, Chan 2002); [concurrent] 2002-10 to 2003-10 (Jorgensen et al. 2003; NAM recognizers of 2003); later works labelled [later]. Every work the target cites is in the population. Sugie and Tsunoda 1985 is described from the target, Denby et al. 2010 and Schultz and Wand 2010.

- M04 unvoiced-speech-recognition. Inclusion rule: the production mode of the 6 dated surface-EMG recognizers; unvoiced-speech recognizers on other signals (except lip video) first public before 2002-10 as context. Counts: slot-filled 5595 unique; pattern match 506 unique. EMG modes: vocalized 1 of 6, unresolved 5 (confirmed); other signals: whispered audio 2 of 2 (pattern match). Read: Chan et al. 2001 [[5]](#ref-5). Known-item recall 1.0.
- M05 facial-emg-channel-layout. Inclusion rule: surface-EMG recognizers before 2002-10 by channel count and attachment. Counts: slot-filled 7329 unique; pattern match 17 unique. Usual design: three to five channels, 3 of 6 (confirmed; 3 unresolved); finger-held electrodes 0 of 3 with stated attachment. Known-item recall 0.0.
- M06 emg-isolated-unit-recognizer-features-and-classifier. Inclusion rule: surface-EMG recognizers of isolated units by input unit and classifier family. Counts: slot-filled 7345 unique; pattern match 238 unique. Usual design: utterance-record classifier, 3 of 6 (confirmed); binary muscle-state coding with an automaton, without audio, 1 of 6; unresolved 2. Read: Chan et al. 2001 [[5]](#ref-5) (prior); Denby et al. 2010 [[2]](#ref-2) and Schultz and Wand 2010 [[8]](#ref-8) at their descriptions of the 1985 system; Watanabe et al. 2018 [[4]](#ref-4) and Dobrucki et al. 2016 [[13]](#ref-13) (later). Known-item recall 1.0.
- M12 emg-decoder-speaker-and-session-count. Inclusion rule: surface-EMG recognizers before 2002-10 by speakers tested and held-out session. Counts: slot-filled 6960 unique; pattern match 126 unique. Usual design: two or three speakers within one recording, 3 of 6 (confirmed; 3 unresolved); held-out session 0. Known-item recall 0.67.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Manabe, H., Hiraiwa, A., Sugimura, T. “Speech Recognition Using EMG; Mime Speech Recognition.” *Proc. Eurospeech 2003*, 2003, 2717-2720. doi:[10.21437/Eurospeech.2003-524](https://doi.org/10.21437/Eurospeech.2003-524). The vowel experiment was first reported in the CHI 2003 extended abstract, pp. 794-795, doi:10.1145/765891.765996 (April 2003; paper reference [4]) [wiki: isca-manabe03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-manabe03_eurospeech/article.md)
2. <a id="ref-2"></a>Denby, B., Schultz, T., Honda, K., Hueber, T., Gilbert, J. M., Brumberg, J. S. “Silent Speech Interfaces.” *Speech Communication*, 2010, 52(4), 270-287. doi:[10.1016/j.specom.2009.08.002](https://doi.org/10.1016/j.specom.2009.08.002). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/silent-speech-interfaces) [wiki: doi-10.1016-j.specom.2009.08.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.08.002/article.md)
3. <a id="ref-3"></a>Murakami, H., Muraji, M., Shirafuji, T. “Recognition of Single Japanese Sounds using sEMG Signals and Membership Functions.” *IEEJ Transactions on Electronics, Information and Systems*, 2016, 136(12), 1821-1826. doi:[10.1541/ieejeiss.136.1821](https://doi.org/10.1541/ieejeiss.136.1821). In Japanese; result as Watanabe et al. 2018 report it [later]
4. <a id="ref-4"></a>Watanabe, T., Oyama, T., Fukumi, M. “Estimation of Tongue Motion and Vowels of Silent Speech Based on EMG from Suprahyoid Muscles using CNN.” *IEEJ Transactions on Electronics, Information and Systems*, 2018, 138(7), 828-837. doi:[10.1541/ieejeiss.138.828](https://doi.org/10.1541/ieejeiss.138.828). [later] [wiki: doi-10.1541-ieejeiss-138-828](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1541-ieejeiss-138-828/article.md)
5. <a id="ref-5"></a>Chan, A. D. C., Englehart, K., Hudgins, B., Lovely, D. F. “Hidden Markov Model Classification of Myoelectric Signals in Speech.” *Proc. 23rd Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 2001, 1727-1730. doi:[10.1109/IEMBS.2001.1020550](https://doi.org/10.1109/IEMBS.2001.1020550). Same recording as Chan et al., Medical and Biological Engineering and Computing 39 (2001) 500-504, doi:10.1007/BF02345373 (target reference [3]) [wiki: dtic-ada410037](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/dtic-ada410037/article.md)
6. <a id="ref-6"></a>Sugie, N., Tsunoda, K. “A Speech Prosthesis Employing a Speech Synthesizer - Vowel Discrimination from Perioral Muscle Activities and Vowel Production.” *IEEE Transactions on Biomedical Engineering*, 1985, BME-32(7), 485-490. doi:[10.1109/TBME.1985.325564](https://doi.org/10.1109/TBME.1985.325564).
7. <a id="ref-7"></a>Jorgensen, C., Lee, D. D., Agabon, S. “Sub Auditory Speech Recognition Based on EMG Signals.” *Proc. International Joint Conference on Neural Networks (IJCNN 2003)*, 2003, 4, 3128-3133. doi:[10.1109/IJCNN.2003.1224072](https://doi.org/10.1109/IJCNN.2003.1224072). [concurrent]
8. <a id="ref-8"></a>Schultz, T., Wand, M. “Modeling Coarticulation in EMG-based Continuous Speech Recognition.” *Speech Communication*, 2010, 52(4), 341-353. doi:[10.1016/j.specom.2009.12.002](https://doi.org/10.1016/j.specom.2009.12.002). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/modeling-coarticulation-in-emg-based-continuous-speech-recognition) [wiki: doi-10.1016-j.specom.2009.12.002](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1016-j.specom.2009.12.002/article.md)
9. <a id="ref-9"></a>Tatara, K., Ito, T., Zolfaghari, P., Takeda, K., Itakura, F. “Experiments on Recognition of Lavalier Microphone Speech and Whispered Speech in Real World Environments.” *Proc. ICSLP 2002*, 2002, 653-656. doi:[10.21437/ICSLP.2002-215](https://doi.org/10.21437/ICSLP.2002-215). [wiki: isca-tatara02_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tatara02_icslp/article.md)
10. <a id="ref-10"></a>Morse, M. S., Gopalan, Y. N., Wright, M. “Speech Recognition Using Myoelectric Signals with Neural Networks.” *Proc. 13th Annual International Conference of the IEEE Engineering in Medicine and Biology Society*, 1991, 1877-1878. doi:[10.1109/IEMBS.1991.684800](https://doi.org/10.1109/IEMBS.1991.684800).
11. <a id="ref-11"></a>Maier-Hein, L., Metze, F., Schultz, T., Waibel, A. “Session Independent Non-Audible Speech Recognition Using Surface Electromyography.” *IEEE Workshop on Automatic Speech Recognition and Understanding (ASRU 2005)*, 2005, 331-336. doi:[10.1109/ASRU.2005.1566521](https://doi.org/10.1109/ASRU.2005.1566521). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/session-independent-non-audible-speech-recognition-using-surface-electromyography) [wiki: doi-10.1109-asru.2005.1566521](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-asru.2005.1566521/article.md)
12. <a id="ref-12"></a>Jou, S., Schultz, T., Walliczek, M., Kraft, F., Waibel, A. “Towards Continuous Speech Recognition Using Surface Electromyography.” *Proc. Interspeech 2006*, 2006. doi:[10.21437/Interspeech.2006-212](https://doi.org/10.21437/Interspeech.2006-212). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-continuous-speech-recognition-using-surface-electromyography) [wiki: isca-jou06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-jou06_interspeech/article.md)
13. <a id="ref-13"></a>Dobrucki, A. B., Pruchnicki, P., Plaskota, P., Staroniewicz, P., Brachmański, S., Walczyński, M. “Silent Speech Recognition by Surface Electromyography.” *New Trends and Developments in Metrology*, 2016. doi:[10.5772/60467](https://doi.org/10.5772/60467). [later] [wiki: doi-10.5772-60467](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.5772-60467/article.md)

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
- [`components/M04/unvoiced-speech-recognition.csv`](../../components/M04/unvoiced-speech-recognition.csv): M04 topic "unvoiced-speech-recognition", every candidate paper with its decision (5595 slot-filled, 506 pattern match, usual design in 3, 5 read in full)
- [`components/M05/facial-emg-channel-layout.csv`](../../components/M05/facial-emg-channel-layout.csv): M05 topic "facial-emg-channel-layout", every candidate paper with its decision (7329 slot-filled, 17 pattern match, usual design in 2, 2 read in full)
- [`components/M06/emg-isolated-unit-recognizer-features-and-classifier.csv`](../../components/M06/emg-isolated-unit-recognizer-features-and-classifier.csv): M06 topic "emg-isolated-unit-recognizer-features-and-classifier", every candidate paper with its decision (7345 slot-filled, 238 pattern match, usual design in 3, 4 read in full)
- [`components/M12/emg-decoder-speaker-and-session-count.csv`](../../components/M12/emg-decoder-speaker-and-session-count.csv): M12 topic "emg-decoder-speaker-and-session-count", every candidate paper with its decision (6960 slot-filled, 126 pattern match, usual design in 80, 5 read in full)


## More reviews in Brain signals (EEG, MEG, intracortical)

- [Adaptation for Soft Whisper Recognition Using a Throat Microphone](../adaptation-for-soft-whisper-recognition-using-a-throat-microphone/) (2004). Paired-channel training data and stacked adaptation are standard; the evaluation is behind: quiet room only, about 420 test words, recipe chosen on test.
- [Session Independent Non-Audible Speech Recognition Using Surface Electromyography](../session-independent-non-audible-speech-recognition-using-surface-electromyography/) (2005). Held-out-session sEMG testing with session pooling and adaptation is ahead for its time; the audible vs non-audible test is new but confounded with recording block.
- [Sub-Word Unit based Non-Audible Speech Recognition using Surface Electromyography](../sub-word-unit-based-non-audible-speech-recognition-using-surface-electromyography/) (2006). First recognizer of silently mouthed words absent from training: 62.4% on 16 unseen words, two speakers. Its ranking of phones over syllables rests on a 0.5-point gap.
- [Towards Continuous Speech Recognition Using Surface Electromyography](../towards-continuous-speech-recognition-using-surface-electromyography/) (2006). Continuous phone HMMs and a trigram LM are new to sEMG but standard; one speaker, one session (evaluation, behind); 86.8% to 32.0% WER mixes features with a test-tuned delay.
- [Continuous Speech Recognition Using Articulatory Data](../continuous-speech-recognition-using-articulatory-data/) (2000). First continuous-sentence recognizer helped by measured tongue, velum and palate data (about 6% fewer errors); later work on its corpus cut errors 25%. Crude PCA fusion understates the gain.
- [Phone Recognition from Ultrasound and Optical Video Sequences for a Silent Speech Interface](../phone-recognition-from-ultrasound-and-optical-video-sequences-for-a-silent-speech-interface/) (2008). Best ultrasound phone recognizer of 2008, at 60% with a frontal lip camera; its robustness claim rests on a comparison with a 2007 system on other data and a word list.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

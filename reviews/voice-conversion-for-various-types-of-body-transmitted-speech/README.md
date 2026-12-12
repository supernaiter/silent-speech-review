# Voice Conversion for Various Types of Body Transmitted Speech

Tomoki Toda, Keigo Nakamura, Hidehiko Sekimoto, Kiyohiro Shikano. IEEE ICASSP, 2009. DOI: [10.1109/ICASSP.2009.4960405](https://doi.org/10.1109/ICASSP.2009.4960405)


**Section:** [Acoustic, whisper & wearable motion sensors](../../README.md#acoustic-whisper--wearable-motion-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read Japanese sentences, four speakers | Read-aloud parallel sentences |  | ● Standard (50 training sentences per speaker.) |
| M02 Teacher signal | Simultaneous air recording | Parallel air recording |  | ● Standard (No labels.) |
| M03 Train / calibrate | Speaker-dependent models | Speaker-dependent paired training |  | ● Standard (Per input style.) |
| M04 Use-time act | Normal and soft voiced speech | Normal voiced, murmur, whisper or artificial input; of 16 prior converters | 16 of 16 | ▲ Ahead (First with soft input.) |
| M05 Sensing | Murmur microphone behind the ear | Bone, throat or tissue sensor |  | ● Standard (8 kHz stated.) |
| M06 Decoding | Mixture mapping of spectrum and aperiodicity; input F0 kept | Learned mapping from paired recordings; of 9 prior restorers | 6 of 9 | ● Standard (Priors not cited.) |
| M07 Runtime aids | None | None |  | – Not applicable (Not used.) |
| M08 Output | Air speech in the input's own style | Air recording of the same utterance |  | ● Standard (Soft-to-normal failed.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline.) |
| M11 Eval reference | Simultaneous air speech | Parallel air recording |  | ● Standard (Same sentences.) |
| M12 Evaluation | Opinion scores, ten listeners | Listener scores or distances |  | ● Standard (Tuned on test set.) |
| M13 Hardware & limits | Offline laboratory | Offline laboratory |  | ● Standard (Offline.) |

</details>

## Verdict

When it appeared, the new result, body-transmitted normal speech raised from about 2.40 to 3.70 and soft body-transmitted speech from about 2.05 to 3.15 on a five-point quality scale (four speakers, Fig. 2) [[1]](#ref-1), shared no measure with earlier converters of body-conducted voiced speech, scored for example by rhyme tests and spectral distances [[2]](#ref-2) or Itakura distance [[3]](#ref-3); today a deep bandwidth-extension model lifts listener quality of body-conducted speech by roughly 20% on a 0-100 scale on another corpus [[4]](#ref-4), again no shared measure. The mapping for normal voiced input is standard: 6 of 9 earlier restorers already learned it from paired body and air recordings, the rest used reconstruction filters (Appendix), and the paper cites none of them. Soft voiced input is ahead as a first demonstration: none of 16 earlier body-conducted converters took it (Appendix); with a soft target it improves (3.15), with a normal-speech target it does not (2.15), though the two arms also differ in F0 handling. "Very significant improvements" (Sec. 6) rests on comparisons with unprocessed input only, in quiet, with settings tuned on the evaluation set (Sec. 5.1).

## Against the field, component by component

### M06 Processing: mapping body-conducted normal speech to air speech

**Usual approach:** A mapping learned from paired body and air recordings that keeps the input's own source (6 of 9 earlier restorers; 3 used reconstruction filters [[5]](#ref-5); Appendix): Vu et al. map bone-conducted line spectral frequencies with a recurrent network and keep the LP residue [[2]](#ref-2); Rama Murty et al. map throat spectra with a paired codebook and keep pitch and energy [[3]](#ref-3); a neural-network mapping of throat spectra dates from 2007 [[6]](#ref-6). BTOS-to-Speech does the same with a joint-density mixture model, adds a mapped aperiodicity, and uses the extracted F0 as is (Sec. 4.1).

**State of the art:** The best listener-scored result in the population, from 2025, is a deep bandwidth-extension model, roughly 20% higher MUSHRA quality than raw forehead, in-ear and throat signals (Vibravox, French, 21 listeners), with severely degraded signals still below fair (<40) [[4]](#ref-4); corpus, scale and sensors differ, so no gap is defined.

Scores are read from Fig. 2. The gain is about 1.3 points, about 54% over the unprocessed input, closing about 72% of the distance to air speech at 4.20<!--calc-->, but no earlier method or reconstruction filter is run (Sec. 5). Vu et al. had noted that the group's conversion "was only applied for unvoiced speech" [[2]](#ref-2); the paper fills that gap uncited, citing only an air-and-bone fusion method (Sec. 1). [Later] work dropped the assumption shared with the priors, that the input's own source suffices: envelope-only mapping is "limited by the methods used to generate the excitation signal" [[7]](#ref-7), so the excitation is mapped too, in 2013 by a phone-dependent mixture model [[8]](#ref-8). Verdict: standard.

### M04 Use-time action: soft voiced speech as input

**Usual approach:** Normal-level voiced, murmured, whispered or artificial-source input; none of 16 earlier body-conducted converters takes soft voiced speech (Appendix) [[2]](#ref-2), [[9]](#ref-9). Here soft ("small") voiced speech for private talk is a second input (Sec. 2.1).

**State of the art:** None of the 10 later converters of body-conducted voiced speech, through 2026, takes soft input (Appendix); the group's overviews restate this result, so the 3.15 stands unmatched.

Conversion to soft air speech lifts the score by about 1.1 points, about 54%, to within about 0.5 of soft air speech at 3.65<!--calc-->, beyond the confidence intervals of about 0.12 (Fig. 2). Converting the same input to normal speech gives 2.15, no gain; the authors name voicing inconsistency between soft and normal speech as "one of main factors" (Sec. 5.2). The same-style target repeats the group's 2006 move to "avoid the F0 estimation" [[9]](#ref-9). Verdict: ahead as a first demonstration: none of the 16 earlier converters, and no earlier record from any sensor, converts soft voiced speech (Appendix). Four speakers are pooled. The 3.15 against 2.15 contrast changes target and F0 transform together, so the voicing explanation stays a hypothesis.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read Japanese sentences, four speakers | Read-aloud parallel sentences | – | standard |
| M02 Training-only supervision | Simultaneous air recording | Parallel air recording | – | standard |
| M03 Training and adaptation | Speaker-dependent models | Speaker-dependent paired training | – | standard |
| M04 Use-time action | Normal and soft voiced speech | Normal voiced, murmur, whisper or artificial input; of 16 prior converters (16) | – | ahead |
| M05 Sensors | Murmur microphone behind the ear | Bone, throat or tissue sensor | – | standard |
| M06 Processing and decoding | Mixture mapping of spectrum and aperiodicity; input F0 kept | Learned mapping from paired recordings; of 9 prior restorers (6) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Air speech in the input's own style | Air recording of the same utterance | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Simultaneous air speech | Parallel air recording | – | standard |
| M12 Evaluation | Opinion scores, ten listeners | Listener scores or distances | – | standard |
| M13 Device and cost | Offline laboratory | Offline laboratory | – | standard |

## Where the claims outrun the evidence

- "Very significant improvements" (Sec. 6) rests on opinion scores against unprocessed input; no intelligibility test, objective distortion or competing method is reported (Secs. 5.1-5.2), although learned mappings and reconstruction filters existed (Appendix).
- Noise robustness is the stated purpose of body-transmitted normal speech (Sec. 2.1), yet no condition has added noise and converted speech is not compared with noisy air-microphone speech (Secs. 5.1-5.2).
- Settings were tuned on the evaluation set, the source of the listening sentences (Sec. 5.1).
- The sampling frequency is given as 8 kHz while aperiodicity is measured in bands up to 6-8 kHz (Sec. 5.1); one of the two is wrong.

## What the field needs next

- M06: BTOS-to-Speech against envelope mapping with the input source [[2]](#ref-2) and against excitation mapping [[7]](#ref-7) on one corpus, with listeners and an intelligibility test.
- M04, M12: converted speech against noisy air-microphone speech at several noise levels.
- M04 and M08: soft-to-soft against soft-to-normal with the same F0 handling, per speaker.

## Questions for the authors

- Was speech sampled at 8 kHz, or at a rate that covers the top aperiodicity band?
- Did all four speakers improve, and by how much each?
- What was the background noise level during recording?

## Appendix: literature search

M06, body-conducted-voiced-speech-conversion. Inclusion rule: systems that convert or enhance voiced speech from a bone, throat, tissue, murmur, in-ear or forehead sensor into air-like speech using the conducted channel alone at use time, merged by real title, classified by how the mapping is obtained and where the excitation comes from; recognizers, systems also using an air microphone, murmur or whisper input, artificial-source input, reverse conversion, sensor, analysis, corpus and review papers and same-group overviews excluded; candidates without a year checked. Counts: slot-filled 7,345 unique studies; keyword matches over component text 95 unique studies (pattern match, upper bound); 2 further records from a main-text keyword search for body-conducted or throat-microphone speech near enhancement or conversion terms; every candidate decided; 14 unique studies included: 2 prior, the target, 1 [concurrent] [[10]](#ref-10), 10 [later]. Window: prior before 2008-10, [concurrent] 2008-10 to 2009-10. Prior population: 9 restorers, 2 in the collection and 7 outside it, labelled from the accounts in [[2]](#ref-2) Sec. 1 and [[3]](#ref-3) (reference list) or from their titles. Learned mappings from paired recordings, 6 of 9: [[11]](#ref-11), [[12]](#ref-12), [[6]](#ref-6), [[2]](#ref-2), [[13]](#ref-13), [[3]](#ref-3) (Vu et al. 2007 and Rama Murty et al. 2008 read and confirmed, both keeping the input's source). Reconstruction or inverse filters derived from air-conducted reference, 3 of 9: [[5]](#ref-5), [[14]](#ref-14) and a 2006 journal study by Vu et al. (J. Signal Processing 10(6)) named in [[2]](#ref-2). Known-item recall 1.0 (5 of 5). Read in full: [[2]](#ref-2), [[3]](#ref-3); at the matching passage: [[4]](#ref-4), [[7]](#ref-7), [[8]](#ref-8).

M04, body-conducted-voiced-input-speaking-style. Inclusion rule: same population, classified by the speaking style of the voiced input (normal level or soft). Prior population: the 9 voiced restorers above plus the 7 earlier converters of murmur, whisper or artificial-source speech in the collection (Toda and Shikano 2005; Nakagiri et al. 2006 [[9]](#ref-9); four papers by Nakamura et al. 2006-2008; Tran et al. 2008), 16 in total; soft voiced input: 0 of 16. Later voiced converters with soft input: 0 of 10. Any-signal check: main-text keyword search of records first public up to 2010 or without a year for soft, small, quiet or low-volume speech near conversion, enhancement, mapping, restoration or synthesis terms, 31 records, all decided; none first public before 2008-10 converts soft voiced speech. Known-item recall 1.0 (5 of 5, same population). Read: [[2]](#ref-2), [[3]](#ref-3); at the matching passage: [[9]](#ref-9).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Toda, T., Nakamura, K., Sekimoto, H., Shikano, K. “Voice Conversion for Various Types of Body Transmitted Speech.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2009, 3601-3604. doi:[10.1109/ICASSP.2009.4960405](https://doi.org/10.1109/ICASSP.2009.4960405). [wiki: doi-10.1109-icassp.2009.4960405](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2009.4960405/article.md)
2. <a id="ref-2"></a>Vu, T. T., Seide, G., Unoki, M., Akagi, M. “Method of LP-based Blind Restoration for Improving Intelligibility of Bone-Conducted Speech.” *Interspeech 2007*, 2007, 966-969. doi:[10.21437/Interspeech.2007-344](https://doi.org/10.21437/Interspeech.2007-344). [wiki: isca-tat07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tat07_interspeech/article.md)
3. <a id="ref-3"></a>Rama Murty, K. S., Khurana, S., Itankar, Y. U., Kesheorey, M. R., Yegnanarayana, B. “Efficient Representation of Throat Microphone Speech.” *Interspeech 2008*, 2008, 2610-2613. doi:[10.21437/Interspeech.2008-647](https://doi.org/10.21437/Interspeech.2008-647). [wiki: isca-ramamurty08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ramamurty08_interspeech/article.md)
4. <a id="ref-4"></a>Joubaud, T., Hauret, J., Zimpfer, V., Bavu, É. “French Listening Tests for the Assessment of Intelligibility, Quality, and Identity of Body-Conducted Speech Enhancement.” *Interspeech 2025*, 2025, 5483-5487. doi:[10.21437/Interspeech.2025-1947](https://doi.org/10.21437/Interspeech.2025-1947). arXiv:[2506.04495](https://arxiv.org/abs/2506.04495). [later] [wiki: arxiv-2506.04495](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.04495/article.md)
5. <a id="ref-5"></a>Tamiya, T., Shimamura, T. “Reconstruction Filter Design for Bone-Conducted Speech.” *Interspeech 2004 - ICSLP*, 2004, 1085-1088. doi:[10.21437/Interspeech.2004-378](https://doi.org/10.21437/Interspeech.2004-378). Design as reported by Vu et al. 2007.
6. <a id="ref-6"></a>Shahina, A., Yegnanarayana, B. “Mapping Speech Spectra from Throat Microphone to Close-Speaking Microphone: A Neural Network Approach.” *EURASIP Journal on Advances in Signal Processing*, 2007, 2007, 87219. doi:[10.1155/2007/87219](https://doi.org/10.1155/2007/87219). Design as reported by Rama Murty et al. 2008.
7. <a id="ref-7"></a>Medabalimi, A. J. X., Reddy Mallidi, S. H., Yegnanarayana, B. “Speaker-Dependent Mapping of Source and System Features for Enhancement of Throat Microphone Speech.” *Interspeech 2010*, 2010, 985-988. doi:[10.21437/Interspeech.2010-328](https://doi.org/10.21437/Interspeech.2010-328). [later] [wiki: isca-medabalimi10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-medabalimi10_interspeech/article.md)
8. <a id="ref-8"></a>Turan, M. A. T., Erzin, E. “A New Statistical Excitation Mapping for Enhancement of Throat Microphone Recordings.” *Interspeech 2013*, 2013, 3244-3248. doi:[10.21437/Interspeech.2013-719](https://doi.org/10.21437/Interspeech.2013-719). [later] [wiki: isca-turan13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-turan13_interspeech/article.md)
9. <a id="ref-9"></a>Nakagiri, M., Toda, T., Kashioka, H., Shikano, K. “Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion.” *Interspeech 2006 - ICSLP*, 2006, 2270-2273. doi:[10.21437/Interspeech.2006-583](https://doi.org/10.21437/Interspeech.2006-583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion) [wiki: isca-nakagiri06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakagiri06_interspeech/article.md)
10. <a id="ref-10"></a>Anand, J. M., Yegnanarayana, B., Gupta, S., Kesheorey, M. R. “Speaker Dependent Mapping for Low Bit Rate Coding of Throat Microphone Speech.” *Interspeech 2009*, 2009, 1087-1090. doi:[10.21437/Interspeech.2009-33](https://doi.org/10.21437/Interspeech.2009-33). [concurrent] [wiki: isca-anand09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anand09_interspeech/article.md)
11. <a id="ref-11"></a>Vu, T. T., Unoki, M., Akagi, M. “A Study on an LP-based Model for Restoring Bone-Conducted Speech.” *First International Conference on Communications and Electronics*, 2006, 294-299. doi:[10.1109/CCE.2006.350802](https://doi.org/10.1109/CCE.2006.350802). Design as reported by Vu et al. 2007.
12. <a id="ref-12"></a>Shimamura, T., Mamiya, J., Tamiya, T. “Improving Bone-Conducted Speech Quality via Neural Network.” *IEEE International Symposium on Signal Processing and Information Technology*, 2006, 628-632. doi:[10.1109/ISSPIT.2006.270876](https://doi.org/10.1109/ISSPIT.2006.270876). Design as stated in its title.
13. <a id="ref-13"></a>Vu, T. T., Unoki, M., Akagi, M. “An LP-based Blind Model for Restoring Bone-Conducted Speech.” *Second International Conference on Communications and Electronics*, 2008. doi:[10.1109/CCE.2008.4578960](https://doi.org/10.1109/CCE.2008.4578960). Design as stated in its title.
14. <a id="ref-14"></a>Shimamura, T., Tamiya, T. “A Reconstruction Filter for Bone-Conducted Speech.” *48th Midwest Symposium on Circuits and Systems*, 2005, 2, 1847-1850. doi:[10.1109/MWSCAS.2005.1594483](https://doi.org/10.1109/MWSCAS.2005.1594483). Design as stated in its title.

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
- [`components/M04/body-conducted-voiced-input-speaking-style.csv`](../../components/M04/body-conducted-voiced-input-speaking-style.csv): M04 topic "body-conducted-voiced-input-speaking-style", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/body-conducted-voiced-speech-conversion.csv`](../../components/M06/body-conducted-voiced-speech-conversion.csv): M06 topic "body-conducted-voiced-speech-conversion", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Acoustic, whisper & wearable motion sensors

- [Improvement to a NAM-captured whisper-to-speech system](../improvement-to-a-nam-captured-whisper-to-speech-system/) (2010). First whisper-to-speech converter with face input and a longer F0 window (F0 error 10.90% to 9.15% on one speaker); the face gain is small and its listening test is not significant.
- [Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor](../unvoiced-speech-recognition-using-tissue-conductive-acoustic-sensor/) (2007). Level with the best murmur dictation result when published (93.9%, one talker), but it repeats the authors' 2005 experiment; noise robustness is untested for murmur.
- [Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion](../improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion/) (2006). Best on its own matched test when published (75.85% vs 71.77% word correct) by outputting whisper instead of voiced speech; one speaker, lead untested.
- [Non-Audible Murmur (NAM) Recognition](../non-audible-murmur-nam-recognition/) (2006). Sensor, murmur mode and HMM retraining are the authors' 2003 design, standard for lack of repetition; noise robustness lacks levels and an air baseline.
- [A Tissue-Conductive Acoustic Sensor Applied in Speech Recognition for Privacy](../a-tissue-conductive-acoustic-sensor-applied-in-speech-recognition-for-privacy/) (2005). Level with the best murmur dictation result of its time (93.9%, one talker); its murmur keyword spotter is new but shown once and reported a month earlier; no air microphone is tested in noise.
- [Remodeling of the Sensor for Non-Audible Murmur (NAM)](../remodeling-of-the-sensor-for-non-audible-murmur-nam/) (2005). Level with the best earlier murmur dictation result (about 92.5% against 93.5% in 2004, one speaker); the soft-silicone sensor was in a 2005 thesis; noise robustness is untested.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

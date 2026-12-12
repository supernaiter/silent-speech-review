# Voice Conversion for Various Types of Body Transmitted Speech

Tomoki Toda, Keigo Nakamura, Hidehiko Sekimoto, Kiyohiro Shikano. IEEE ICASSP, 2009. DOI: [10.1109/ICASSP.2009.4960405](https://doi.org/10.1109/ICASSP.2009.4960405)

## Verdict

When it appeared, the new result, body-transmitted normal speech raised from about 2.40 to 3.70 and soft body-transmitted speech from about 2.05 to 3.15 on a five-point quality scale (four speakers, Fig. 2) [[1]](#ref-1), shared no measure with the two earlier converters of body-conducted voiced speech, scored by rhyme tests and spectral distances [[2]](#ref-2) or Itakura distance [[3]](#ref-3); today a deep bandwidth-extension model lifts listener quality of body-conducted speech by roughly 20% on a 0-100 scale on another corpus [[4]](#ref-4), again no shared measure. The mapping for normal voiced input is standard: both earlier converters already learned it from paired body and air recordings and kept the input's excitation (2 of 2; Appendix), and the paper cites neither. Soft voiced input is ahead as a first demonstration: no earlier converter from any sensor took it (Appendix), and the paper shows that a soft target is what makes it work, 3.15 against 2.15 with a normal-speech target. "Very significant improvements" (Sec. 6) rests on comparisons with unprocessed input only, in quiet, with settings tuned on the evaluation set (Sec. 5.1).

## Against the field, component by component

### M06 Processing: mapping body-conducted normal speech to air speech

**Usual approach:** Both earlier converters of body-conducted voiced speech learned a frame-wise mapping from paired body and air recordings and kept the source of the input (2 of 2; Appendix): Vu et al. map bone-conducted line spectral frequencies with a recurrent network and keep the LP residue [[2]](#ref-2); Rama Murty et al. map throat spectra with a paired codebook and keep pitch and energy [[3]](#ref-3), citing a neural-network mapping of throat spectra from 2007 [[5]](#ref-5). BTOS-to-Speech does the same with a joint-density mixture model, adds a mapped aperiodicity, and uses the extracted F0 as is (Sec. 4.1).

**State of the art:** The best listener-scored result in the population, from 2025, is a deep bandwidth-extension model, roughly 20% higher MUSHRA quality than raw forehead, in-ear and throat signals (Vibravox, French, 21 listeners), with severely degraded signals still below fair (<40) [[4]](#ref-4); corpus, scale and sensors differ, so no gap is defined.

The gain is 1.30 points, 54% over the unprocessed input, closing 72% of the distance to analysis-synthesized air speech at 4.20<!--calc-->, but no earlier method or fixed equalizer is run (Sec. 5). Vu et al. had noted that the group's mixture-model conversion "was only applied for unvoiced speech" [[2]](#ref-2); the paper fills that gap without citing them, and its only cited enhancement work fuses an air microphone (Sec. 1). [Later] work dropped the assumption shared with the priors, that the input's own source suffices: envelope-only mapping is "limited by the methods used to generate the excitation signal" [[6]](#ref-6), so the excitation is mapped too, in 2013 by a phone-dependent mixture model [[7]](#ref-7). Verdict: standard.

### M04 Use-time action: soft voiced speech as input

**Usual approach:** Normal-level voiced speech (2 of 2 earlier converters; Appendix) [[2]](#ref-2), [[3]](#ref-3). Here soft ("small") voiced speech for private talk is a second input (Sec. 2.1).

**State of the art:** No converter outside the group has reported soft voiced input since 2009 (Appendix); the group's later overviews restate it, so the 3.15 stands unmatched.

Conversion to soft air speech lifts the score by 1.10 points, 54%, to within 0.50 of analysis-synthesized soft speech at 3.65<!--calc-->, far beyond the confidence intervals of about 0.12 (Fig. 2). Converting the same input to normal speech gives 2.15, no gain; the authors name voicing inconsistency between soft and normal speech as "one of main factors" (Sec. 5.2). The same-style target repeats the group's 2006 murmur-to-whisper move to "avoid the F0 estimation" [[8]](#ref-8). Verdict: ahead as a first demonstration: none of the 2 earlier converters, and no earlier record from any sensor, converts soft voiced speech (Appendix). Repetition: four speakers pooled, no per-speaker scores. The 3.15 against 2.15 contrast changes target and F0 transform together, so the voicing explanation stays a hypothesis.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read Japanese sentences, four speakers | Read-aloud parallel sentences | – | standard |
| M02 Training-only supervision | Simultaneous air recording | Parallel air recording | – | standard |
| M03 Training and adaptation | Speaker-dependent models | Speaker-dependent paired training | – | standard |
| M04 Use-time action | Normal and soft voiced speech | Normal-level voiced; of 2 prior converters (2) | – | ahead |
| M05 Sensors | Murmur microphone behind the ear | Bone, throat or tissue sensor | – | standard |
| M06 Processing and decoding | Mixture mapping of spectrum and aperiodicity; input F0 kept | Learned mapping, input source kept; of 2 prior converters (2) | – | standard |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Air speech in the input's own style | Air recording of the same utterance | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | Simultaneous air speech | Parallel air recording | – | standard |
| M12 Evaluation | Opinion scores, ten listeners | Listener scores or distances | – | standard |
| M13 Device and cost | Offline laboratory | Offline laboratory | – | standard |

## Where the claims outrun the evidence

- "Very significant improvements" (Sec. 6) rests on opinion scores against unprocessed input; no intelligibility test, objective distortion or competing method is reported (Secs. 5.1-5.2), although learned body-to-air mappings existed [[2]](#ref-2), [[3]](#ref-3).
- Noise robustness is the stated purpose of body-transmitted normal speech (Sec. 2.1), yet no condition has added noise and converted speech is not compared with noisy air-microphone speech (Secs. 5.1-5.2).
- Mixture counts and segment length were tuned on the evaluation set, the source of the listening sentences (Sec. 5.1).
- The sampling frequency is given as 8 kHz while aperiodicity is measured in bands up to 6-8 kHz (Sec. 5.1); one of the two is wrong.

## What the field needs next

- M06: BTOS-to-Speech against envelope mapping with the input source [[2]](#ref-2) and against excitation mapping [[6]](#ref-6) on one corpus, with listeners and an intelligibility test.
- M04 and M12: converted body-conducted speech against noisy air-microphone speech at several noise levels.
- M04 and M08: soft-to-soft against soft-to-normal with the same F0 handling, per speaker.

## Questions for the authors

- Was speech sampled at 8 kHz, or at a rate that covers the top aperiodicity band?
- Did all four speakers improve, and by how much each?
- What was the background noise level during recording?

## Appendix: literature search

M06, body-conducted-voiced-speech-conversion. Inclusion rule: systems that convert or enhance voiced speech from a bone, throat, tissue, murmur, in-ear or forehead sensor into air-like speech using the conducted channel alone at use time, merged by real title, classified by how the mapping is obtained and where the excitation comes from; recognizers, systems also using an air microphone, murmur or whisper input, artificial-source input, reverse conversion, sensor, analysis, corpus and review papers and same-group overviews excluded; candidates without a year checked. Counts: slot-filled 7,345 unique studies; keyword matches over component text 95 unique studies (pattern match, upper bound); 2 further records from a main-text keyword search for body-conducted or throat-microphone speech near enhancement or conversion terms; every candidate decided; 14 unique studies included: 2 prior, the target, 1 [concurrent] [[9]](#ref-9), 10 [later]. Window: prior before 2008-10, [concurrent] 2008-10 to 2009-10. Prior population: 2 converters, both a learned frame-wise mapping with the input's own source (2 of 2, confirmed); one further learned mapping outside the collection [[5]](#ref-5) labelled from the account by Rama Murty et al. Known-item recall 1.0 (5 of 5). Read in full: [[2]](#ref-2), [[3]](#ref-3); at the matching passage: [[4]](#ref-4), [[6]](#ref-6), [[7]](#ref-7).

M04, body-conducted-voiced-input-speaking-style. Inclusion rule: same population, classified by the speaking style of the voiced input (normal level or soft). Prior population: 2 converters, both normal-level input (2 of 2, confirmed). Any-signal check: main-text keyword search of records first public up to 2010 or without a year for soft, small, quiet or low-volume speech near conversion, enhancement, mapping, restoration or synthesis terms, 31 records, all decided; none first public before 2008-10 converts soft voiced speech. Known-item recall 1.0 (5 of 5, same population). Read: [[2]](#ref-2), [[3]](#ref-3); at the matching passage: [[8]](#ref-8).

## References

Numbered by first citation. BibTeX in the same order and keys: [voice-conversion-for-various-types-of-body-transmitted-speech.bib](voice-conversion-for-various-types-of-body-transmitted-speech.bib).

1. <a id="ref-1"></a>Toda, T., Nakamura, K., Sekimoto, H., Shikano, K. “Voice Conversion for Various Types of Body Transmitted Speech.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2009, 3601-3604. doi:[10.1109/ICASSP.2009.4960405](https://doi.org/10.1109/ICASSP.2009.4960405). [wiki: doi-10.1109-icassp.2009.4960405](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2009.4960405/article.md)
2. <a id="ref-2"></a>Vu, T. T., Seide, G., Unoki, M., Akagi, M. “Method of LP-based Blind Restoration for Improving Intelligibility of Bone-Conducted Speech.” *Interspeech 2007*, 2007, 966-969. doi:[10.21437/Interspeech.2007-344](https://doi.org/10.21437/Interspeech.2007-344). [wiki: isca-tat07_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-tat07_interspeech/article.md)
3. <a id="ref-3"></a>Rama Murty, K. S., Khurana, S., Itankar, Y. U., Kesheorey, M. R., Yegnanarayana, B. “Efficient Representation of Throat Microphone Speech.” *Interspeech 2008*, 2008, 2610-2613. doi:[10.21437/Interspeech.2008-647](https://doi.org/10.21437/Interspeech.2008-647). [wiki: isca-ramamurty08_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ramamurty08_interspeech/article.md)
4. <a id="ref-4"></a>Joubaud, T., Hauret, J., Zimpfer, V., Bavu, É. “French Listening Tests for the Assessment of Intelligibility, Quality, and Identity of Body-Conducted Speech Enhancement.” *Interspeech 2025*, 2025, 5483-5487. doi:[10.21437/Interspeech.2025-1947](https://doi.org/10.21437/Interspeech.2025-1947). arXiv:[2506.04495](https://arxiv.org/abs/2506.04495). [later] [wiki: arxiv-2506.04495](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.04495/article.md)
5. <a id="ref-5"></a>Shahina, A., Yegnanarayana, B. “Mapping Speech Spectra from Throat Microphone to Close-Speaking Microphone: A Neural Network Approach.” *EURASIP Journal on Advances in Signal Processing*, 2007, 2007, 87219. doi:[10.1155/2007/87219](https://doi.org/10.1155/2007/87219). Design as reported by Rama Murty et al. 2008.
6. <a id="ref-6"></a>Medabalimi, A. J. X., Reddy Mallidi, S. H., Yegnanarayana, B. “Speaker-Dependent Mapping of Source and System Features for Enhancement of Throat Microphone Speech.” *Interspeech 2010*, 2010, 985-988. doi:[10.21437/Interspeech.2010-328](https://doi.org/10.21437/Interspeech.2010-328). [later] [wiki: isca-medabalimi10_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-medabalimi10_interspeech/article.md) [wiki: isca-medabalimi10](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-medabalimi10/article.md)
7. <a id="ref-7"></a>Turan, M. A. T., Erzin, E. “A New Statistical Excitation Mapping for Enhancement of Throat Microphone Recordings.” *Interspeech 2013*, 2013, 3244-3248. doi:[10.21437/Interspeech.2013-719](https://doi.org/10.21437/Interspeech.2013-719). [later] [wiki: isca-turan13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-turan13_interspeech/article.md)
8. <a id="ref-8"></a>Nakagiri, M., Toda, T., Kashioka, H., Shikano, K. “Improving Body Transmitted Unvoiced Speech with Statistical Voice Conversion.” *Interspeech 2006 - ICSLP*, 2006, 2270-2273. doi:[10.21437/Interspeech.2006-583](https://doi.org/10.21437/Interspeech.2006-583). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improving-body-transmitted-unvoiced-speech-with-statistical-voice-conversion) [wiki: isca-nakagiri06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nakagiri06_interspeech/article.md)
9. <a id="ref-9"></a>Anand, J. M., Yegnanarayana, B., Gupta, S., Kesheorey, M. R. “Speaker Dependent Mapping for Low Bit Rate Coding of Throat Microphone Speech.” *Interspeech 2009*, 2009, 1087-1090. doi:[10.21437/Interspeech.2009-33](https://doi.org/10.21437/Interspeech.2009-33). [concurrent] [wiki: isca-anand09_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-anand09_interspeech/article.md)

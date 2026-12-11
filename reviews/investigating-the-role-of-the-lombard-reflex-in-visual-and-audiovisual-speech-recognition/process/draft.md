# Investigating the role of the Lombard reflex in visual and audiovisual speech recognition

Panikos Heracleous, Miki Sato, Carlos T. Ishi, Norihiro Hagita. AVSP 2010 (International Conference on Auditory-Visual Speech Processing), 2010. [ISCA Archive](https://www.isca-archive.org/avsp_2010/heracleous10_avsp.html)

## Verdict

There is no shared measure to rank this paper on: its headline, a 7% to 22% relative drop in visual-only phoneme accuracy when clean-trained models meet Lombard speech (44.16% to 41.09% and 38.94% for the male speaker, 43.19% to 33.78% for the female) [[1]](#ref-1), was preceded by a 2001 test on Lombard speech [[2]](#ref-2), and later 54-speaker studies do not reproduce it: a plain-trained lip reader scores 27.84% WER on Lombard speech against 27.66% on plain speech [[3]](#ref-3), and mismatched visual Lombard speech is recognized better, not worse [[4]](#ref-4). Both changed components, testing lip reading on Lombard speech (M04) and adding Lombard speech to training (M01), are standard. The priority claim (§1) does not hold, and the Lombard-training gains are not separated from the gain of 100 extra training utterances. The audio-visual results rest on unweighted feature concatenation, behind the stream-weighted fusion of the time, which is why audio-visual recognition loses 11 to 15 points to audio alone on clean speech<!--calc-->. What stands is a two-speaker observation, repeated with 7 speakers in the group's journal extension [[5]](#ref-5), [[4]](#ref-4).

## Against the field, component by component

### M04 Use-time condition: lip reading tested on Lombard speech

**Usual approach:** all 41 earlier lip-reading and audio-visual recognizers in the Appendix population train and test on speech recorded in quiet with noise added to the audio; one tests in moving cars, where Lombard production is not separated from noise [[6]](#ref-6). The paper isolates it with babble in headphones (§3.1), the right design.

**State of the art:** [later] 2019, Lombard GRID, 54 speakers, subject-independent: a plain-trained visual model scores 27.84% WER on Lombard against 27.66% on plain speech, and 25.00% with Lombard training [[3]](#ref-3); on the same corpus mismatched visual Lombard speech is recognized better (+4%) [[4]](#ref-4).

The authors write that such experiments "have not been presented so far" (§1), yet Potamianos and Neti cite Huang and Chen 2001, "Consideration of Lombard effect for speechreading" [[6]](#ref-6), whose abstract reports tests on "speech with the Lombard effect" [[2]](#ref-2). Verdict: standard: not first, and not reproduced at scale; Marxer et al. trace the conflict to small speaker numbers [[4]](#ref-4).

### M01 Training-time action: Lombard speech in the training set

**Usual approach:** none of the 41 earlier recognizers in the Appendix population trains on Lombard speech; for body-conducted recognition the same group already trained multi-level Lombard models [[7]](#ref-7). The paper adds 100 Lombard utterances at 75 dBA (§3.5).

**State of the art:** [later] 2019, Lombard training lowers subject-independent visual WER on Lombard GRID from 27.84% to 25.00% [[3]](#ref-3).

The 9% to 23% relative audio-visual gains (§4) compare models trained with and without the added utterances; no clean model with 100 more utterances is reported, so quantity and speaking style are confounded. Verdict: standard, a transfer of the group's own practice.

### M06 Fusion: unweighted feature concatenation

**Usual approach:** 12 of 25 earlier audio-visual recognizers in the Appendix population weight the streams; the best read, a two-stream HMM with an exponent tuned on held-out data, lowers clean speaker-independent WER from 1.52% (audio) to 1.29% [[6]](#ref-6). The paper concatenates raw features with no weight, "probably the simplest" approach (§3.4).

**State of the art:** – on this task; weighted fusion has not lost to audio on clean speech since 2003 [[6]](#ref-6).

Clean accuracy falls from 86.56% to 75.46% (male) and from 83.54% to 68.61% (female) when video is added (§3.6). Verdict: behind the best comparable work: at least three earlier systems weight streams, and the missing weight produces this loss.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 100 Lombard utterances (75 dBA babble in headphones) added to clean training | Training on speech recorded in quiet only, among 41 prior recognizers (41) | Lombard GRID, video-only, subject-independent: 25.00% WER with Lombard training vs 27.84% without [[3]](#ref-3) | standard |
| M02 Training-only supervision | Phoneme labels | Transcripts or labels | – | standard |
| M03 Training and adaptation | Speaker-dependent context-independent phoneme HMMs (HTK) | Speaker-dependent HMMs | – | standard |
| M04 Use-time action | Visual and audio-visual tests on Lombard speech (70 and 80 dBA babble in headphones) and on speech recorded with babble playback | Trained and tested on speech recorded in quiet, among 41 prior recognizers (41) | Lombard GRID, video-only, subject-independent: plain-trained 27.84% WER on Lombard vs 27.66% on plain speech [[3]](#ref-3) | standard |
| M05 Sensors | Microphone; camera with commercial face tracker, 38 points at 30 Hz, six lip parameters | Mouth region or lip contour features | – | standard |
| M06 Processing and decoding | Unweighted concatenation of 36 audio and 18 visual features, one HMM | Stream-weighted multi-stream HMM, 12 of 25 prior (12) | – | behind |
| M07 Lexicon and LM | Phoneme recognition, no language model stated | Phoneme loop | – | standard |
| M08 Output | Phoneme sequence | Phoneme or word sequence | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | Prompted sentence transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Two speakers, one male and one female; phoneme accuracy; no significance test | Small speaker-dependent lab studies | – | standard |
| M13 Device and cost | Commercial real-time face tracker; no recognizer runtime | – | – | not reported |

## Where the claims outrun the evidence

- **"Unnecessary" audio-visual recognition in clean conditions (§3.6).** This follows from the fusion choice, not the modalities (M06 above).
- **"A relative decrease of almost 10%" (§4).** It averages two speakers whose drops differ threefold<!--calc-->, and the authors attribute the largest, female at 70 dBA, possibly to lip-parameter extraction errors and missed frames (§3.5): a tracking effect, not a Lombard one. Two speakers, about 2,806 test phonemes per condition (§3.2) and no significance test cannot carry the claim against the later corpora [[4]](#ref-4), [[3]](#ref-3).

## What the field needs next

- M04: test lip reading on Lombard speech with tracking failures counted and excluded.
- M01: add 100 clean utterances as a control beside the 100 Lombard ones, per speaker.
- M06: rerun the audio-visual comparison with stream weights tuned on held-out data.

## Questions for the authors

- How were the 250 clean utterances divided between training and the clean test set?
- How many frames did the tracker miss per condition and speaker?
- What were the visual accuracies of the Lombard-trained models in Figs. 5 and 6?

## Appendix: literature search

Topic M04, lombard-speech-in-visual-speech-recognition. Inclusion rule: automatic lip-reading or audio-visual speech recognizers among the studies whose record names lip reading, visual or audio-visual speech recognition, dated against 2010-09 (prior before 2010-03, [concurrent] 2010-03 to 2011-03); design of interest is a test on visual speech produced while the talker hears noise; perception, articulation-measurement, synthesis, tracking-only and corpus-only studies excluded; in-car recordings count as noise-produced speech but not as an isolated Lombard test; versions count once. Counts: slot-filled 5,595 unique studies; pattern match 1,075 unique studies; prior recognizers 41. Usual design: trained and tested on speech recorded in quiet, 41 of 41 (pattern match); Lombard keyword in the main text of a prior recognizer 0 of 41; in-car test 1 of 41 [[6]](#ref-6). [Concurrent]: the target only. [Later] recognizers tested on Lombard speech: [[3]](#ref-3) and three others in the collection. Not in the collection: [[2]](#ref-2) (prior), [[5]](#ref-5) and [[4]](#ref-4) ([later]). Known-item recall on six later visual Lombard studies: 6 of 6 (1.0).

Topic M01, lombard-speech-in-recognizer-training-data. Inclusion rule: the same 41 prior recognizers, classified by whether training includes speech produced while hearing noise; noise added after recording does not count. Counts: slot-filled 3,882 unique studies; pattern match 1,075 unique studies. Usual design: training on speech recorded in quiet only, 41 of 41 (pattern match); Lombard training 0 of 41. Same-group prior outside the population: [[7]](#ref-7). Known-item recall: 5 of 6 (0.83).

Topic M06, avsr-stream-fusion-and-weighting (topic table appended). Inclusion rule: audio-visual recognizers of the topic table dated before 2010-03, excluding perception, acoustic-estimation, tracking-only, corpus-only and visual-only studies: 25 prior studies, classified by the fusion design the main text names (pattern match, related-work mentions included). Counts: slot-filled 7,345 unique studies; pattern match 349 unique studies; stream-weighted multi-stream HMM 12 of 25 (usual design); feature concatenation named 14 of 25. Known-item recall on six prior stream-weighting studies: 6 of 6 (1.0).

Papers read in full or at the matching passage: [[6]](#ref-6), [[7]](#ref-7) (prior); [[3]](#ref-3), [[4]](#ref-4) ([later]). Cited from its abstract: [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [investigating-the-role-of-the-lombard-reflex-in-visual-and-audiovisual-speech-recognition.bib](investigating-the-role-of-the-lombard-reflex-in-visual-and-audiovisual-speech-recognition.bib).

1. <a id="ref-1"></a>Heracleous, P., Sato, M., Ishi, C. T., Hagita, N. “Investigating the role of the Lombard reflex in visual and audiovisual speech recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/heracleous10_avsp.html> Target. [wiki: isca-heracleous10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous10_avsp/article.md)
2. <a id="ref-2"></a>Huang, F. J., Chen, T. “Consideration of Lombard effect for speechreading.” *2001 IEEE Fourth Workshop on Multimedia Signal Processing*, 2001, 613-618. doi:[10.1109/MMSP.2001.962800](https://doi.org/10.1109/MMSP.2001.962800). Prior; not cited by the target; cited by Potamianos and Neti 2003.
3. <a id="ref-3"></a>Ma, P., Petridis, S., Pantic, M. “Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition.” *Interspeech 2019*, 2019. doi:[10.21437/Interspeech.2019-2726](https://doi.org/10.21437/Interspeech.2019-2726). arXiv:[1906.02112](https://arxiv.org/abs/1906.02112). Later; state of the art for M04 and M01. [later] [wiki: isca-ma19b-lombard](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma19b-lombard/article.md) [wiki: arxiv-1906.02112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.02112/article.md) [wiki: isca-ma19b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma19b_interspeech/article.md)
4. <a id="ref-4"></a>Marxer, R., Barker, J., Alghamdi, N., Maddock, S. “The impact of the Lombard effect on audio and visual speech recognition systems.” *Speech Communication*, 2018, 100, 58-68. doi:[10.1016/j.specom.2018.04.006](https://doi.org/10.1016/j.specom.2018.04.006). Later; 54-speaker Lombard GRID study. [later]
5. <a id="ref-5"></a>Heracleous, P., Ishi, C. T., Sato, M., Ishiguro, H., Hagita, N. “Analysis of the visual Lombard effect and automatic recognition experiments.” *Computer Speech & Language*, 2013, 27(1), 288-300. doi:[10.1016/j.csl.2012.06.003](https://doi.org/10.1016/j.csl.2012.06.003). Later; same group; journal extension. [later]
6. <a id="ref-6"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; deciding prior for M04 and M06. [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
7. <a id="ref-7"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor.” *EURASIP Journal on Advances in Signal Processing*, 2007, 2007, 94068. doi:[10.1155/2007/94068](https://doi.org/10.1155/2007/94068). Prior; same group; multi-level Lombard training. [wiki: eurasip2007-heracleous-tissue-conductive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/eurasip2007-heracleous-tissue-conductive/article.md) [wiki: doi-10.1155-2007-94068](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2007-94068/article.md)

# Investigating the role of the Lombard reflex in visual and audiovisual speech recognition

Panikos Heracleous, Miki Sato, Carlos T. Ishi, Norihiro Hagita. AVSP 2010 (International Conference on Auditory-Visual Speech Processing), 2010. [ISCA Archive](https://www.isca-archive.org/avsp_2010/heracleous10_avsp.html)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | 100 Lombard utterances (75 dBA babble in headphones) added to clean training | Training on speech recorded in quiet, 40 of 41 prior recognizers | 40 of 41 | ● Standard (Audio-side practice transferred by the same group; gain confounded with 100 extra utterances.) |
| M02 Teacher signal | Phoneme labels | Transcripts or labels |  | ● Standard (No auxiliary supervision.) |
| M03 Train / calibrate | Speaker-dependent context-independent phoneme HMMs (HTK) | Speaker-dependent HMMs |  | ● Standard (43 phoneme HMMs, 16 Gaussians per state.) |
| M04 Use-time act | Visual and audio-visual tests on Lombard speech (70 and 80 dBA babble in headphones) and on speech recorded with babble playback | Speech recorded in quiet, 40 of 41 prior recognizers | 40 of 41 | ● Standard (A 2001 audio-visual test on Lombard speech precedes it; at most the visual-only test is new, shown on two speakers.) |
| M05 Sensing | Microphone; camera with commercial face tracker, 38 points at 30 Hz, six lip parameters | Mouth region or lip contour features |  | ● Standard (Geometric lip features normalized by eye distance.) |
| M06 Decoding | Raw concatenation of 36 audio and 18 visual features, no stream weight or projection, one HMM | Stream weights or projected feature fusion (field split) |  | ▼ Behind (Audio-visual accuracy falls below audio alone on clean speech; weighted and projected fusion of the time did not on clean studio speech.) |
| M07 Runtime aids | Phoneme recognition, no language model stated | Phoneme loop |  | ● Standard (Not stated.) |
| M08 Output | Phoneme sequence | Phoneme or word sequence |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | – |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | – |  | – Not applicable (Offline study.) |
| M11 Eval reference | Prompted sentence transcripts | Corpus transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | Two speakers, one male and one female; phoneme accuracy; no significance test | Small speaker-dependent lab studies |  | ● Standard (Two speakers carry the main conclusion; later 54-speaker studies disagree.) |
| M13 Hardware & limits | Commercial real-time face tracker; no recognizer runtime | – |  | ✕ Not reported (No runtime or cost reported.) |

</details>

## Verdict

There is no shared measure to rank this paper on: its headline, a 7% to 22% relative drop in visual-only phoneme accuracy when clean-trained models meet Lombard speech (44.16% to 41.09% and 38.94% for the male speaker, 43.19% to 33.78% for the female) [[1]](#ref-1)<!--calc-->, came after an audio-visual recognizer had been tested on Lombard speech in 2001 [[2]](#ref-2), and on 54 Lombard GRID speakers the effect is negligible or reversed: a plain-trained lip reader scores 27.84% WER on Lombard against 27.66% on plain speech for 12 unseen speakers [[3]](#ref-3), and mismatched visual Lombard speech is recognized better [[4]](#ref-4). Both changed components, testing lip reading on Lombard speech (M04) and adding Lombard speech to training (M01), are standard. The audio-visual results rest on raw feature concatenation with neither stream weights nor a projection, behind the fusion of the time; audio-visual recognition loses 11 to 15 points to audio alone on clean speech<!--calc-->. The stated relative gains do not all follow from the stated accuracies. What stands is a two-speaker observation, repeated with 7 speakers in the group's journal extension [[5]](#ref-5), [[4]](#ref-4).

## Against the field, component by component

### M04 Use-time condition: lip reading tested on Lombard speech

**Usual approach:** 40 of 41 earlier lip-reading and audio-visual recognizers in the Appendix population record training and test speech in quiet, and none names the Lombard effect; one trains and tests in moving cars, where Lombard production is not separated from noise [[6]](#ref-6). Headphone babble (§3.1) isolates it, the right design.

**State of the art:** [later] 2019, Lombard GRID (English grid sentences, end-to-end model, 36/6/12 speaker split): a plain-trained visual model scores 27.84% WER on Lombard against 27.66% on plain speech [[3]](#ref-3); with HMM recognizers on the same corpus, mismatched visual Lombard speech is recognized better (+4%) [[4]](#ref-4).

The authors write that such experiments "have not been presented so far" (§1), yet Potamianos and Neti cite Huang and Chen 2001, "Consideration of Lombard effect for speechreading" [[6]](#ref-6), whose abstract reports an audio-visual recognizer tested on "speech with the Lombard effect" [[2]](#ref-2). Verdict: standard: at most the visual-only test is new, shown once on two speakers. Marxer et al. trace the later conflict to small speaker numbers [[4]](#ref-4).

### M01 Training-time action: Lombard speech in the training set

**Usual approach:** none of the 41 earlier recognizers in the Appendix population trains on Lombard speech; audio recognition had been tested on Lombard speech since 1990 (its reference 3, [[7]](#ref-7)), and the same group already trained multi-level Lombard models for a body-conducted microphone [[8]](#ref-8). The paper adds 100 Lombard utterances at 75 dBA (§3.5).

**State of the art:** [later] 2019, Lombard GRID: adding Lombard speech at 25% of the plain training set halves the gap to Lombard-only training [[3]](#ref-3).

The gains (§4) compare models trained with and without the added utterances, with no clean model given 100 more utterances. A small drop on clean test data (44.16% to 43.41%, male visual) suggests style matters too. Verdict: standard, a transfer of the group's own practice.

### M06 Fusion: raw feature concatenation

**Usual approach:** earlier audio-visual recognizers either weight the streams, as in [[9]](#ref-9), [[6]](#ref-6) and [[10]](#ref-10), or project the concatenated vector before one HMM; on clean studio speech Potamianos and Neti report both beating audio, 1.52% audio against 1.46% projected feature fusion and 1.29% weighted decision fusion (WER, speaker-independent). The paper concatenates raw audio and lip features with neither (§3.4).

**State of the art:** – (no result on this task since 2010).

Clean accuracy falls from 86.56% to 75.46% (male) and from 83.54% to 68.61% (female) when video is added (§3.6). The authors blame visual confusions and the higher dimension (§3.6), which weighting or projection address. Verdict: behind the best comparable work, on design: weighted fusion was in at least three earlier systems, and the best one read did not lose to audio on clean studio speech.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | 100 Lombard utterances (75 dBA babble in headphones) added to clean training | Training on speech recorded in quiet, 40 of 41 prior recognizers (40) | – | standard |
| M02 Training-only supervision | Phoneme labels | Transcripts or labels | – | standard |
| M03 Training and adaptation | Speaker-dependent context-independent phoneme HMMs (HTK) | Speaker-dependent HMMs | – | standard |
| M04 Use-time action | Visual and audio-visual tests on Lombard speech (70 and 80 dBA babble in headphones) and on speech recorded with babble playback | Speech recorded in quiet, 40 of 41 prior recognizers (40) | – | standard |
| M05 Sensors | Microphone; camera with commercial face tracker, 38 points at 30 Hz, six lip parameters | Mouth region or lip contour features | – | standard |
| M06 Processing and decoding | Raw concatenation of 36 audio and 18 visual features, no stream weight or projection, one HMM | Stream weights or projected feature fusion (field split) | – | behind |
| M07 Lexicon and LM | Phoneme recognition, no language model stated | Phoneme loop | – | standard |
| M08 Output | Phoneme sequence | Phoneme or word sequence | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | Prompted sentence transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Two speakers, one male and one female; phoneme accuracy; no significance test | Small speaker-dependent lab studies | – | standard |
| M13 Device and cost | Commercial real-time face tracker; no recognizer runtime | – | – | not reported |

## Where the claims outrun the evidence

- **"A relative decrease of almost 10%" (§4).** It repeats the male average of 9% (§3.5) and omits the female 70-dBA drop of about 22%<!--calc-->, which the authors attribute possibly to lip-parameter extraction errors and missed frames (§3.5). Two speakers with no significance test (§3.2) cannot carry it.
- **Stated relative gains (§3.6).** Male 48.09% to 57.4% is 19.4%, not 16%; 40.41% to 52.24% is 29.3%, not 23%; female 34.18% to 40.97% is 19.9%, not 17%<!--calc-->.

## What the field needs next

- M04: test lip reading on Lombard speech with missed tracker frames counted and excluded.
- M01: add 100 clean utterances as a control beside the 100 Lombard ones, per speaker.
- M06: rerun with weighted or projected fusion before judging clean conditions (§3.6 calls audio-visual recognition unnecessary there).

## Questions for the authors

- How were the 250 clean utterances divided between training and the clean test set?
- What were the visual accuracies of the Lombard-trained models in Figs. 5 and 6?

## Appendix: literature search

Topic M04, lombard-speech-in-visual-speech-recognition. Inclusion rule: automatic lip-reading or audio-visual speech recognizers among the studies whose record names lip reading, visual or audio-visual speech recognition, dated against 2010-09 (prior before 2010-03, [concurrent] 2010-03 to 2011-03); design of interest is a test on visual speech produced while the talker hears noise; perception, articulation-measurement, synthesis, tracking-only and corpus-only studies excluded; in-car recordings count as noise-produced speech but not as an isolated Lombard test; versions count once. Counts: slot-filled 5,595 unique studies; pattern match 1,075 unique studies; prior recognizers 41. Usual design: trained and tested on speech recorded in quiet, 40 of 41 (pattern match, keyword matches); Lombard keyword in the main text of a prior recognizer 0 of 41; in-car training and test 1 of 41 [[6]](#ref-6). [Concurrent]: the target only. [Later] recognizers tested on Lombard speech: [[3]](#ref-3) and three others in the collection. Not in the collection: [[2]](#ref-2) (prior), [[5]](#ref-5) and [[4]](#ref-4) ([later]). Known-item recall on six later visual Lombard studies: 6 of 6 (1.0).

Topic M01, lombard-speech-in-recognizer-training-data. Inclusion rule: the same 41 prior recognizers, classified by whether training includes speech produced while hearing noise; noise added after recording does not count. Counts: slot-filled 3,882 unique studies; pattern match 1,075 unique studies. Usual design: training on speech recorded in quiet only, 40 of 41 (pattern match, keyword matches); Lombard training 0 of 41. Same-group prior outside the population: [[8]](#ref-8); audio prior cited by the target: [[7]](#ref-7). Known-item recall: 5 of 6 (0.83).

Topic M06, avsr-stream-fusion-and-weighting. Inclusion rule: audio-visual recognizers of the topic table dated before 2010-03, excluding perception, acoustic-estimation, tracking-only, corpus-only and visual-only studies: 25 prior studies, classified by the fusion design the main text names (pattern match, related-work mentions included). Counts: slot-filled 7,345 unique studies; pattern match 349 unique studies; stream weighting named 12 of 25, feature concatenation named 14 of 25 (mention counts; the field is split, no single usual design); weighted fusion confirmed on reading in [[9]](#ref-9), [[6]](#ref-6), [[10]](#ref-10). Known-item recall on six prior stream-weighting studies: 6 of 6 (1.0).

Papers read in full or at the matching passage: [[6]](#ref-6), [[9]](#ref-9), [[10]](#ref-10), [[8]](#ref-8) (prior); [[3]](#ref-3), [[4]](#ref-4) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Heracleous, P., Sato, M., Ishi, C. T., Hagita, N. “Investigating the role of the Lombard reflex in visual and audiovisual speech recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/heracleous10_avsp.html> Target. [wiki: isca-heracleous10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous10_avsp/article.md)
2. <a id="ref-2"></a>Huang, F. J., Chen, T. “Consideration of Lombard effect for speechreading.” *2001 IEEE Fourth Workshop on Multimedia Signal Processing*, 2001, 613-618. doi:[10.1109/MMSP.2001.962800](https://doi.org/10.1109/MMSP.2001.962800). Prior; not cited by the target; cited by Potamianos and Neti 2003.
3. <a id="ref-3"></a>Ma, P., Petridis, S., Pantic, M. “Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition.” *Interspeech 2019*, 2019. doi:[10.21437/Interspeech.2019-2726](https://doi.org/10.21437/Interspeech.2019-2726). arXiv:[1906.02112](https://arxiv.org/abs/1906.02112). Later; state of the art for M04 and M01. [later] [wiki: isca-ma19b-lombard](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma19b-lombard/article.md) [wiki: arxiv-1906.02112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.02112/article.md) [wiki: isca-ma19b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma19b_interspeech/article.md)
4. <a id="ref-4"></a>Marxer, R., Barker, J., Alghamdi, N., Maddock, S. “The impact of the Lombard effect on audio and visual speech recognition systems.” *Speech Communication*, 2018, 100, 58-68. doi:[10.1016/j.specom.2018.04.006](https://doi.org/10.1016/j.specom.2018.04.006). Later; 54-speaker Lombard GRID study. [later]
5. <a id="ref-5"></a>Heracleous, P., Ishi, C. T., Sato, M., Ishiguro, H., Hagita, N. “Analysis of the visual Lombard effect and automatic recognition experiments.” *Computer Speech & Language*, 2013, 27(1), 288-300. doi:[10.1016/j.csl.2012.06.003](https://doi.org/10.1016/j.csl.2012.06.003). Later; same group; journal extension. [later]
6. <a id="ref-6"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *Eurospeech 2003*, 2003. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; deciding prior for M04 and M06. [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
7. <a id="ref-7"></a>Hanson, B. A., Applebaum, T. H. “Robust speaker-independent word recognition using static, dynamic and acceleration features: experiments with Lombard and noisy speech.” *International Conference on Acoustics, Speech, and Signal Processing (ICASSP 1990)*, 1990, 857-860. doi:[10.1109/ICASSP.1990.115973](https://doi.org/10.1109/ICASSP.1990.115973). Prior; cited by the target as ref. [3].
8. <a id="ref-8"></a>Heracleous, P., Kaino, T., Saruwatari, H., Shikano, K. “Unvoiced Speech Recognition Using Tissue-Conductive Acoustic Sensor.” *EURASIP Journal on Advances in Signal Processing*, 2007, 2007, 94068. doi:[10.1155/2007/94068](https://doi.org/10.1155/2007/94068). Prior; same group; multi-level Lombard training. [wiki: eurasip2007-heracleous-tissue-conductive](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/eurasip2007-heracleous-tissue-conductive/article.md) [wiki: doi-10.1155-2007-94068](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1155-2007-94068/article.md)
9. <a id="ref-9"></a>Miyajima, C., Tokuda, K., Kitamura, T. “Audio-visual speech recognition using MCE-based HMMs and model-dependent stream weights.” *6th International Conference on Spoken Language Processing (ICSLP 2000)*, 2000, 2, 1023-1026. doi:[10.21437/ICSLP.2000-446](https://doi.org/10.21437/ICSLP.2000-446). Prior; trained stream weights. [wiki: isca-miyajima00_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miyajima00_icslp/article.md)
10. <a id="ref-10"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423-435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). Prior; multi-stream HMM fusion. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn) [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)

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
- [`components/M01/lombard-speech-in-recognizer-training-data.csv`](../../components/M01/lombard-speech-in-recognizer-training-data.csv): M01 topic "lombard-speech-in-recognizer-training-data", every candidate paper with its decision (3882 slot-filled, 1075 pattern match, usual design in 41, 2 read in full)
- [`components/M04/lombard-speech-in-visual-speech-recognition.csv`](../../components/M04/lombard-speech-in-visual-speech-recognition.csv): M04 topic "lombard-speech-in-visual-speech-recognition", every candidate paper with its decision (5595 slot-filled, 1075 pattern match, usual design in 41, 2 read in full)
- [`components/M06/avsr-stream-fusion-and-weighting.csv`](../../components/M06/avsr-stream-fusion-and-weighting.csv): M06 topic "avsr-stream-fusion-and-weighting", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 26, 5 read in full)


## More reviews in Lip & face video

- [A Study of Influence of Word Lip Reading by Change of Frame Rate](../a-study-of-influence-of-word-lip-reading-by-change-of-frame-rate/) (2010). No shared measure: 94.6% on its own 25-word Japanese corpus with 60 fps video, 90% or more at matched rates down to 10 fps; its claim that test frame rate matters more may stem from the matcher.
- [An Investigation Into Features For Multi-View Lipreading](../an-investigation-into-features-for-multi-view-lipreading/) (2010). No shared measure: on two speakers a new DCT mask cut frontal-trained profile WER from 45.56% to 22.78%; first error curve over ten head angles. The mask was chosen using the profile test data.
- [Evaluation of a Silent Speech Interface Based on Magnetic Sensing](../evaluation-of-a-silent-speech-interface-based-on-magnetic-sensing/) (2010). PMA sensing and velocity-only HMM features are standard; one speaker spoke aloud, pooled sessions were re-split at random, and endpoints came from audio.
- [Improving Visual Features for Lip-reading](../improving-visual-features-for-lip-reading/) (2010). No earlier result on its 12-speaker corpus to compare with: 0.44 speaker-independent viseme accuracy against 0.78 for audio. Its feature steps follow earlier IBM work; AAM over DCT is contested.
- [Real-time audio-visual voice activity detection for speech recognition in noisy environments](../real-time-audio-visual-voice-activity-detection-for-speech-recognition-in-noisy-environments/) (2010). No shared measure: a live lip-motion gate for speech recognition that matched its audio-only detector in mall noise and lost 8 points in office noise; the detector itself is never scored.
- [Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition](../adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn/) (2009). Uncertainty-compensated fusion is standard: the authors' own 2006 design, after confidence-driven local weights; over per-SNR tuned weights it adds 2.3 or 0.6 WACC points.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

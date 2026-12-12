# Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition

Pingchuan Ma, Stavros Petridis, Maja Pantic. Interspeech 2019, 2019. [doi:10.21437/Interspeech.2019-2726](https://doi.org/10.21437/Interspeech.2019-2726) · [arXiv:1906.02112](https://arxiv.org/abs/1906.02112)

## Verdict

First of its kind: with 12 held-out speakers of the Lombard GRID corpus it gives the first speaker-independent lip-reading results on Lombard speech, 25.00% frontal video-only WER after Lombard training against 27.84% after plain training [[1]](#ref-1); the only earlier recognition study on this corpus scored 51.0% keyword accuracy with every test speaker seen in training [[2]](#ref-2), and the closest later figure, 64.88%, is from a model trained elsewhere [[3]](#ref-3). Testing on Lombard speech from held-out speakers (M04) is ahead of the four earlier Lombard recognition studies, none of the three read holding speakers out (Appendix); adding Lombard speech to training (M01) is standard. The Lombard-training gain replicates the earlier corpus study in relative terms, about 10% fewer word errors here against about 9% fewer keyword errors there<!--calc-->. The text calls the multi-speaker visual mismatch an improvement (§5.1), but plain-trained lip readers are worse on Lombard speech in all three table comparisons, by 0.14 to 0.46 points with no run spread (Tables 1-2)<!--calc-->.

## Against the field, component by component

### M04 Use-time condition: lip reading tested on Lombard speech from held-out speakers

**Usual approach:** 161 of 166 earlier lip-reading and audio-visual recognizers in the Appendix population train and test on speech recorded in quiet; four record in moving cars, where Lombard production is not separated from noise [[4]](#ref-4); one tests on Lombard speech [[5]](#ref-5). The paper tests on Lombard speech of 12 unseen speakers, frontal and profile (§5.2).

**State of the art:** this paper, 2019: 25.00% frontal and 39.45% profile video-only WER on Lombard speech of held-out speakers (Table 2) [[1]](#ref-1); the later 64.88% frontal figure is a model trained on other data and scored on all speakers [[3]](#ref-3) [later], not a matched condition.

Four earlier studies test recognizers on Lombard speech (Appendix): [[6]](#ref-6); Heracleous et al. with two speakers [[5]](#ref-5) and with four and three [[7]](#ref-7); and Marxer et al., trained on 54 x 49 utterances of the same 54 speakers they tested [[2]](#ref-2). None of the three read holds speakers out (Appendix). The closest design is the group's own 2018 study, which tested held-out subjects across speech modes and found 3.3- and 8.3-point drops for whispered and silent speech [[8]](#ref-8); the paper does not cite it. Deep audio-visual enhancement had already used Lombard GRID with unseen speakers [[9]](#ref-9), so the "first" claim (Abstract) holds for recognition only. Verdict: ahead, by design, repeated over 12 test speakers and two camera views.

Marxer et al. found visual Lombard speech recognized better by plain-trained models, 45.9% against 41.3% keyword accuracy [[2]](#ref-2); here such models lose 0.46, 0.18 and 0.14 WER points (Tables 1-2)<!--calc-->. Marxer et al. score letters and digits, the paper all six words, four from closed sets of four (§2), so the disagreement the authors note (§5.1) stays unresolved without keyword scores from the same models.

### M01 Training-time action: Lombard speech in the training set

**Usual approach:** 161 of 166 earlier recognizers in the Appendix population train only on speech recorded in quiet, four on in-car recordings; Heracleous et al. added Lombard utterances to clean training [[5]](#ref-5) and Marxer et al. trained separate Lombard systems [[2]](#ref-2). The paper adds Lombard shares of 25% and 50% to plain training (Fig. 4).

**State of the art:** this paper, 2019: Lombard training cuts WER on Lombard speech of held-out speakers from 27.84% to 25.00% (frontal) and from 47.61% to 39.45% (profile) (Table 2) [[1]](#ref-1); no later study varies the share.

The L-L against NL-L comparison is label-matched, 50 utterances per speaker each (§2). The relative gain, 10.2% frontal and 17.1% profile<!--calc-->, is close to the 9.4% keyword error reduction Marxer et al. obtained with seen speakers<!--calc--> [[2]](#ref-2). The share sweep is new, but "NL, 0.25L" trains on 125% of the plain set<!--calc-->, so part of the halved gap (§5.2) is more data. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Lombard-only, plain-only and plain plus 25% or 50% Lombard training | Training on speech recorded in quiet only, 161 of 166 prior recognizers (161) | – | standard |
| M02 Training-only supervision | Character transcripts | Transcripts | – | standard |
| M03 Training and adaptation | Streams trained separately, then fused and fine-tuned | End-to-end training of each stream (same group) | – | standard |
| M04 Use-time action | Tests on Lombard speech (80 dB SPL noise in headphones), 12 held-out speakers, two views | Speech recorded in quiet, 161 of 166 prior recognizers (161) | 25.00% frontal video-only WER, held-out speakers [[1]](#ref-1) | ahead |
| M05 Sensors | Microphone and frontal or profile camera (Lombard GRID) | Frontal mouth video | – | standard |
| M06 Processing and decoding | ResNet-18 and 1-D convolutional streams, BGRU fusion, CTC, from [[10]](#ref-10) | End-to-end convolutional and recurrent audio-visual recognizers | – | standard |
| M07 Lexicon and LM | Character CTC, no language model stated | Closed GRID grammar | – | standard |
| M08 Output | Character sequence of six-word sentences | Word or character sequence | – | standard |
| M09 Confirmation | None (offline) | – | – | not applicable |
| M10 Correction | None (offline) | – | – | not applicable |
| M11 Reference construction | Corpus transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | WER, one run per condition; audio-visual results as curves | One run per condition | – | standard |
| M13 Device and cost | Not reported | – | – | not reported |

## Where the claims outrun the evidence

- **"A slight improvement of 0.45%" (§5.1).** Table 1 gives 26.05% WER for NL-L and 25.59% for NL-NL: Lombard test speech is 0.46 points worse<!--calc-->. Table 2 shows the same sign (27.84% against 27.66%; 47.61% against 47.47%).
- **"Correct estimate" of visual performance (§5.2, §6).** It rests on gaps of 0.14 to 0.18 points from one run per condition<!--calc-->; Marxer et al. report a standard error of 0.7 points on this corpus [[2]](#ref-2).
- **A small Lombard share "significantly" helps (Abstract).** The mixtures add Lombard utterances to the full plain set (Fig. 4), with no plain-only model of equal size.

## What the field needs next

- M04: score the same models on GRID letters and digits to settle the sign disagreement with the earlier keyword study.
- M01: replace, rather than add, plain utterances with Lombard ones at fixed training size.
- M12: repeat each condition over seeds and report audio-visual WER as numbers.

## Questions for the authors

- Which noise type and SNRs were used at test time (§4.2)?
- What run-to-run spread do the video-only models show?

## Appendix: literature search

Topic M04, lombard-speech-in-visual-speech-recognition (topic table extended for this review). Inclusion rule: automatic lip-reading or audio-visual speech recognizers among the topic-table candidates, merged by title and dated against 2019-06 (prior before 2018-12; [concurrent] 2018-12 to 2019-12; empty years resolved from arXiv ids or first pages); design of interest is a test on visual speech produced while the talker hears noise, and whether test speakers are held out; human lip-reading, perception, neural, corpus-only, synthesis, enhancement, detection and survey studies excluded; in-car recordings count as noise-produced speech but not as an isolated Lombard test. Counts: slot-filled 5595 unique studies; pattern match 1075 unique studies; merged candidates 1147; prior recognizers 166 (257 prior candidates excluded); [concurrent] recognizers besides the target 24, none tested on Lombard speech. Usual design: trained and tested on speech recorded in quiet, 161 of 166 (pattern match, main-text keyword classification); in-car 4 of 166; Lombard test 1 of 166 [[5]](#ref-5). Prior Lombard recognition tests not in the collection: [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2); held-out speakers in the three read: 0. Main-text keyword "lombard" with lip reading or audio-visual recognition named, whole collection: 70 texts, all among the candidates; recall sample of 30 drawn with seed 1. Excluded from the count and named: [[9]](#ref-9) (enhancement). Known-item recall on six visual Lombard studies: 6 of 6 (1.0).

Topic M01, lombard-speech-in-recognizer-training-data (topic table extended for this review). Inclusion rule: the same 166 prior recognizers, classified by whether training contains speech produced while the talker hears noise and whether Lombard and plain speech are mixed at set shares; noise added to recorded audio is not Lombard training. Counts: slot-filled 3882 unique studies; pattern match 1075 unique studies. Usual design: training on speech recorded in quiet only, 161 of 166 (pattern match), plus 4 in-car; Lombard training 1 of 166 [[5]](#ref-5), one fixed share; outside the collection [[2]](#ref-2), [[7]](#ref-7). Known-item recall: 6 of 6 (1.0) in this population; 0.83 when dated against 2010-09.

Papers read in full or at the matching passage: [[2]](#ref-2), [[5]](#ref-5), [[8]](#ref-8), [[4]](#ref-4), [[9]](#ref-9) (prior); [[3]](#ref-3) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [investigating-the-lombard-effect-influence-on-end-to-end-audio-visual-speech-recognition.bib](investigating-the-lombard-effect-influence-on-end-to-end-audio-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Ma, P., Petridis, S., Pantic, M. “Investigating the Lombard Effect Influence on End-to-End Audio-Visual Speech Recognition.” *Interspeech 2019*, 2019, 4090-4094. doi:[10.21437/Interspeech.2019-2726](https://doi.org/10.21437/Interspeech.2019-2726). arXiv:[1906.02112](https://arxiv.org/abs/1906.02112). Target. [wiki: isca-ma19b-lombard](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma19b-lombard/article.md) [wiki: arxiv-1906.02112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1906.02112/article.md) [wiki: isca-ma19b_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma19b_interspeech/article.md)
2. <a id="ref-2"></a>Marxer, R., Barker, J., Alghamdi, N., Maddock, S. “The impact of the Lombard effect on audio and visual speech recognition systems.” *Speech Communication*, 2018, 100, 58-68. doi:[10.1016/j.specom.2018.04.006](https://doi.org/10.1016/j.specom.2018.04.006). Prior; Lombard GRID with GMM-HMM recognizers, every test speaker seen in training; cited by the target as ref. [13].
3. <a id="ref-3"></a>Jain, R., Harte, N. “AVSRBench: A Multi-Condition AVSR Benchmark.” *arXiv preprint*, 2026. doi:[10.48550/arXiv.2609.10366](https://doi.org/10.48550/arXiv.2609.10366). arXiv:[2609.10366](https://arxiv.org/abs/2609.10366). Later; pretrained recognizers scored on Lombard GRID without in-domain training. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/avsrbench-a-multi-condition-avsr-benchmark) [wiki: arxiv-2609.10366-avsrbench](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2609.10366-avsrbench/article.md)
4. <a id="ref-4"></a>Potamianos, G., Neti, C. “Audio-Visual Speech Recognition in Challenging Environments.” *Eurospeech 2003*, 2003, 1293-1296. doi:[10.21437/Eurospeech.2003-410](https://doi.org/10.21437/Eurospeech.2003-410). Prior; in-car audio-visual recognition. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-speech-recognition-in-challenging-environments) [wiki: isca-potamianos03_eurospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-potamianos03_eurospeech/article.md)
5. <a id="ref-5"></a>Heracleous, P., Sato, M., Ishi, C. T., Hagita, N. “Investigating the role of the Lombard reflex in visual and audiovisual speech recognition.” *International Conference on Auditory-Visual Speech Processing (AVSP 2010)*, 2010. <https://www.isca-archive.org/avsp_2010/heracleous10_avsp.html> Prior; two speakers, Lombard utterances added to training. [wiki: isca-heracleous10_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-heracleous10_avsp/article.md)
6. <a id="ref-6"></a>Huang, F. J., Chen, T. “Consideration of Lombard effect for speechreading.” *2001 IEEE Fourth Workshop on Multimedia Signal Processing*, 2001, 613-618. doi:[10.1109/MMSP.2001.962800](https://doi.org/10.1109/MMSP.2001.962800). Prior; not cited by the target.
7. <a id="ref-7"></a>Heracleous, P., Ishi, C. T., Sato, M., Ishiguro, H., Hagita, N. “Analysis of the visual Lombard effect and automatic recognition experiments.” *Computer Speech & Language*, 2013, 27(1), 288-300. doi:[10.1016/j.csl.2012.06.003](https://doi.org/10.1016/j.csl.2012.06.003). Prior; cited by the target as ref. [16].
8. <a id="ref-8"></a>Petridis, S., Shen, J., Cetin, D., Pantic, M. “Visual-Only Recognition of Normal, Whispered and Silent Speech.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018, 6219-6223. doi:[10.1109/ICASSP.2018.8461596](https://doi.org/10.1109/ICASSP.2018.8461596). arXiv:[1802.06399](https://arxiv.org/abs/1802.06399). Prior; same group; subject-independent speaking-mode mismatch; not cited by the target. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-only-recognition-of-normal-whispered-and-silent-speech) [wiki: arxiv-1802.06399](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06399/article.md) [wiki: doi-10.1109-icassp.2018.8461596](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-icassp.2018.8461596/article.md)
9. <a id="ref-9"></a>Michelsanti, D., Tan, Z., Sigurdsson, S., Jensen, J. “Effects of Lombard Reflex on the Performance of Deep-learning-based Audio-visual Speech Enhancement Systems.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2019)*, 2019, 6615-6619. doi:[10.1109/ICASSP.2019.8682713](https://doi.org/10.1109/ICASSP.2019.8682713). arXiv:[1811.06250](https://arxiv.org/abs/1811.06250). Prior; enhancement on Lombard GRID; cited by the target as ref. [17]. [wiki: arxiv-1811.06250](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.06250/article.md)
10. <a id="ref-10"></a>Petridis, S., Stafylakis, T., Ma, P., Cai, F., Tzimiropoulos, G., Pantic, M. “End-to-End Audiovisual Speech Recognition.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2018)*, 2018, 6548-6552. doi:[10.1109/ICASSP.2018.8461326](https://doi.org/10.1109/ICASSP.2018.8461326). arXiv:[1802.06424](https://arxiv.org/abs/1802.06424). Prior; same group; architecture the target adapts. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audiovisual-speech-recognition) [wiki: arxiv-1802.06424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1802.06424/article.md)

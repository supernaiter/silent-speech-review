# Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments

Guan-Lin Chao, William Chan, Ian Lane. Interspeech 2016. [doi:10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599) · [arXiv:1906.05962](https://arxiv.org/abs/1906.05962)

## Verdict

No earlier result shares this paper's measure: on its own 0 dB two-talker GRID mixtures the target's lips cut WER from 26.3% to 4.4% and a target identity code to 3.6% [[1]](#ref-1), while the nearest prior, a clean-trained recogniser with male targets and female maskers, reached 76.44% word accuracy at 0 dB [[2]](#ref-2); no later work uses this protocol, and single-target recognition with one interfering talker at 0 dB now reaches 3.5% WER on LRS2 [[3]](#ref-3). The processing change is ahead by design: none of the 3 earlier audio-visual recognisers of simultaneous talkers trained on the mixtures with the target's lips as input (Appendix). The identity code is standard: recognisers of simultaneous talkers already used the target's identity to choose speaker-dependent models [[4]](#ref-4), [[5]](#ref-5), and the code is the audio-only speaker code the paper cites (Sec. 1). The strongest confound is the baseline: at equal level the audio-only model gets no cue for which talker to transcribe (Sec. 3.1), so its 26.3% includes picking the wrong talker, which either cue fixes. The ranking of identity ahead of vision rests on 3.6% against 4.4% from one run each, for 31 enrolled speakers, with an extra hidden layer in the targeted audio-visual models (Sec. 3.3).

## Against the field, component by component

### M06 Processing: one recogniser trained on the mixture with the target's lips

**Usual approach:** all 3 earlier audio-visual recognisers of simultaneous talkers train on clean speech and handle the competing talker outside the acoustic model (Appendix): separation by direction [[4]](#ref-4), stream weights from an estimated SNR [[2]](#ref-2), or lips selecting acoustic fragments [[5]](#ref-5). Here mixture filterbanks and target mouth pixels are concatenated and the DNN is trained on the mixtures, without separation (Sec. 2.1).

**State of the art:** no later GRID two-talker result. The task moved to YouTube overlaps [[6]](#ref-6) and joint models for every talker [[7]](#ref-7), [[8]](#ref-8); the best single-target result is 3.5% WER with one interfering talker at 0 dB on LRS2, with a 1526-hour added training set [[3]](#ref-3) (2025).

Verdict: ahead. Training on the mixture lets the network learn which energy goes with the target's mouth. The gain, 26.3% to 4.4% (Table 2), an 83% relative reduction<!--calc-->, does not compare with Shao and Barker's 49.63% to 76.44% word accuracy at 0 dB, where video alone gave 73.09%, because their masker is always the other gender [[2]](#ref-2). In Sec. 3.4 the authors blame network capacity when video does not help a targeted model.

### M03 Adaptation: a one-hot identity code of the target

**Usual approach:** none of the 78 earlier audio-visual recognisers feeds an identity code or speaker embedding to the recogniser; 6 adapt models per speaker (Appendix). For simultaneous talkers, a known target [[5]](#ref-5) or face recognition [[4]](#ref-4) selected speaker-dependent models, and audio-only systems identified both talkers first [[9]](#ref-9).

**State of the art:** the best current single-target system designates the target by face video, with no identity input [[3]](#ref-3) (2025).

Verdict: standard. The code indexes the corpus's 34 speakers (Sec. 3.2.3), so it serves enrolled speakers only, like speaker-dependent models; the paper's own speaker-dependent models reach 3.9% and 3.4% against 3.6% (Table 2), on 6 speakers. The [concurrent] i-vector input of Miao and Metze [[10]](#ref-10) has no competing talker.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read GRID commands, voiced | Voiced read speech | – | standard |
| M02 Training-only supervision | GMM-HMM frame alignments to 2,371 phoneme labels | Forced-alignment targets for a hybrid acoustic model | – | standard |
| M03 Training and adaptation | One-hot identity code of the target, network adapted from the speaker-independent model | No speaker identity code or embedding fed to the recogniser (78) | – | standard |
| M04 Use-time action | Target utterance mixed with one other GRID talker at equal level, one channel | Voiced speech | – | standard |
| M05 Sensors | One microphone channel plus a 60 x 30 gray-scale mouth crop of the target | Camera plus microphone | – | standard |
| M06 Processing and decoding | Hybrid DNN trained on the mixtures, target mouth pixels concatenated to the filterbanks, no separation | Recogniser trained on clean speech; competing talker handled by separation, stream weighting or fragment selection (3) | [[3]](#ref-3) 3.5% WER, LRS2, one interfering talker at 0 dB (2025); no later GRID result | ahead |
| M07 Lexicon and LM | Decoder, grammar and language model not stated | Decoding settings stated | – | not reported |
| M08 Output | Word transcript of the target talker | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | GRID transcripts of the target utterance | Corpus transcripts | – | standard |
| M12 Evaluation | WER on 540 test mixtures at 0 dB, no repeated runs or significance tests | WER on a held-out set | – | standard |
| M13 Device and cost | 4 or 5 hidden layers of 2,048 units; no latency | Offline model size only | – | standard |

## Where the claims outrun the evidence

- **Baseline without a target cue.** Equal-weight mixing with the mixture cut to the target's length (Sec. 3.1) leaves only length to tell which talker is wanted. Audio-only challenge systems that identified both talkers reached 10% and 9% WER at 0 dB on same- and different-gender pairs [[9]](#ref-9), scored on the target's letter and digit [[5]](#ref-5); 26.3% is not the attainable audio-only level.
- **Identity ahead of vision.** The gap is 0.8 points, about 26 of the 3,240 target words in 540 test mixtures<!--calc-->, with no repeated runs or test (Table 2); the authors call the A, B, C ordering a weak tendency (Sec. 3.4).
- **Size and training.** Targeted audio-visual models have 5 hidden layers against 4 (Sec. 3.3) and are trained further from the speaker-independent ones (Sec. 2.2).
- **Cocktail party.** One interferer at 0 dB, no noise, a command grammar (Sec. 3.1).

## What the field needs next

- M06: an audio-only model given a target cue, and a video-only model, on the same mixtures.
- M03: identity from an enrolment utterance, tested on held-out speakers.
- M12: target-to-masker ratios from -9 to 6 dB and same- and different-gender pairs, as in the challenge protocol [[5]](#ref-5).

## Questions for the authors

- Are all test targets training speakers, as the code over corpus speakers (Sec. 3.2.3) and the CHiME split (Sec. 3.1) imply, though the model is called speaker-independent (Sec. 1)?
- How many runs stand behind each Table 2 cell, and is 3.6% against 4.4% significant?
- What decoder, grammar or language model is used?

## Appendix: literature search

- Dating: target first public 2016-09 (Interspeech 2016, 8-12 September 2016; the arXiv posting is from 2019). Prior before 2016-03, [concurrent] 2016-03 to 2017-03.
- M06, multi-talker-av-recognition-fusion-of-all-faces. Inclusion rule: audio-visual recognisers whose test input holds two or more simultaneous talkers and that transcribe at least one named talker, with visual input from the talkers, merged by real title, plus every decoder the target cites; separation or enhancement without transcription, babble or non-speech noise, perception studies, audio-only multi-talker recognisers and datasets excluded. Counts: 7,403 unique studies slot-filled for M06; 101 unique keyword matches in the topic table; a search of 80 records up to 2016 for simultaneous-talker terms (main text, reference lists removed). Prior population 3, [concurrent] 0. Usual design: clean-trained recogniser with separation, stream weighting or fragment selection, 3 of 3 (pattern match, all labelled); trained on the mixtures with the target's lips as input: 0 of 3. Excluded: four audio-visual separation records without a recogniser, two audio-only, four babble or noise. Known-item recall 1.0 (3 of 3). Read in full: [[4]](#ref-4), [[2]](#ref-2), [[5]](#ref-5) (prior); [[3]](#ref-3) ([later], state of the art). Earlier reads of the topic table: [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8) ([later]).
- M03, avsr-speaker-embedding-conditioning. Inclusion rule: AVSR decoders naming audio-visual speech recognition, merged by title and version, plus the decoders the target cites (three without a record counted as such), labelled by the speaker information the recogniser receives at use time. Counts: 7,345 unique studies slot-filled; 349 unique keyword matches; 78 prior, 7 [concurrent], 2 date unresolved. Usual design: no identity code or embedding, 78 of 78 (pattern match, all labelled); speaker adaptation by transforms 6; known identity selecting speaker-dependent models 1 [[5]](#ref-5); [concurrent] identity input 1 [[10]](#ref-10). Outside the population: [[4]](#ref-4), [[9]](#ref-9). Known-item recall 1.0. Read in full: [[5]](#ref-5), [[4]](#ref-4), [[9]](#ref-9) (prior), [[10]](#ref-10) ([concurrent]).

## References

Numbered by first citation. BibTeX in the same order and keys: [speaker-targeted-audio-visual-models-for-speech-recognition-in-cocktail-party-environments.bib](speaker-targeted-audio-visual-models-for-speech-recognition-in-cocktail-party-environments.bib).

1. <a id="ref-1"></a>Chao, G., Chan, W., Lane, I. “Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments.” *Interspeech 2016*, 2016, 2120-2124. doi:[10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599). arXiv:[1906.05962](https://arxiv.org/abs/1906.05962). Target; Interspeech 2016, San Francisco, 8-12 September 2016; re-posted as arXiv 1906.05962 in 2019. [wiki: isca-chao16-spktarget](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16-spktarget/article.md) [wiki: isca-chao16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16_interspeech/article.md)
2. <a id="ref-2"></a>Shao, X., Barker, J. “Audio-Visual Speech Recognition in the Presence of a Competing Speaker.” *Interspeech 2006 - ICSLP*, 2006, 1292-1295. doi:[10.21437/Interspeech.2006-380](https://doi.org/10.21437/Interspeech.2006-380). Prior; GRID two-talker mixtures, male targets and female maskers, Table 3. [wiki: isca-shao06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shao06_interspeech/article.md)
3. <a id="ref-3"></a>Nguyen, T., Pham, N. Q., Waibel, A. “Cocktail-Party Audio-Visual Speech Recognition.” *Interspeech 2025*, 2025, 1828-1832. doi:[10.21437/Interspeech.2025-676](https://doi.org/10.21437/Interspeech.2025-676). arXiv:[2506.02178](https://arxiv.org/abs/2506.02178). LRS2 with one or two interfering talkers, Table 1. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cocktail-party-audio-visual-speech-recognition) [wiki: isca-nguyen25b-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b-cocktail/article.md) [wiki: arxiv-2506.02178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02178/article.md)
4. <a id="ref-4"></a>Nakadai, K., Matsuura, D., Okuno, H. G., Tsujino, H. “Improvement of Three Simultaneous Speech Recognition By Using AV Integration and Scattering Theory for Humanoid.” *Auditory-Visual Speech Processing (AVSP) 2003*, 2003. <https://www.isca-archive.org/avsp_2003/nakadai03_avsp.html> Prior; three simultaneous talkers, direction- and speaker-dependent models chosen by face recognition. [wiki: avsp-nakadai03-humanoidavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp-nakadai03-humanoidavsr/article.md)
5. <a id="ref-5"></a>Barker, J., Shao, X. “Audio-Visual Speech Fragment Decoding.” *Auditory-Visual Speech Processing (AVSP) 2007*, 2007. <https://www.isca-archive.org/avsp_2007/barker07_avsp.html> Prior; audio-visual Speech Separation Challenge, known- and unknown-speaker decoding. [wiki: isca-barker07_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07_avsp/article.md) [wiki: isca-barker07-avsfd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07-avsfd/article.md)
6. <a id="ref-6"></a>Rose, R., Siohan, O., Tripathi, A., Braga, O. “End-to-end audio-visual speech recognition for overlapping speech.” *Interspeech 2021*, 2021, 3016-3020. doi:[10.21437/Interspeech.2021-1621](https://doi.org/10.21437/Interspeech.2021-1621). Two-talker overlapped YouTube speech. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-for-overlapping-speech) [wiki: isca-rose21-overlapav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21-overlapav/article.md) [wiki: isca-rose21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21_interspeech/article.md)
7. <a id="ref-7"></a>Wu, Y., Li, C., Yang, S., Wu, Z., Qian, Y. “Audio-Visual Multi-Talker Speech Recognition in a Cocktail Party.” *Interspeech 2021*, 2021, 3021-3025. doi:[10.21437/Interspeech.2021-2128](https://doi.org/10.21437/Interspeech.2021-2128). Joint audio-visual multi-talker recognizer on LRS2 mixtures. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-multi-talker-speech-recognition-in-a-cocktail-party) [wiki: isca-wu21e-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e-cocktail/article.md) [wiki: isca-wu21e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e_interspeech/article.md)
8. <a id="ref-8"></a>Rose, R., Siohan, O. “End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module.” *Interspeech 2022*, 2022, 2828-2832. doi:[10.21437/Interspeech.2022-10866](https://doi.org/10.21437/Interspeech.2022-10866). Multi-talker audio-visual transducer, rebuilt two-talker test set. [later] [wiki: isca-rose22-activespeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose22-activespeaker/article.md)
9. <a id="ref-9"></a>Kristjansson, T., Hershey, J., Olsen, P., Rennie, S., Gopinath, R. “Super-Human Multi-Talker Speech Recognition: The IBM 2006 Speech Separation Challenge System.” *Interspeech 2006 - ICSLP*, 2006. doi:[10.21437/Interspeech.2006-25](https://doi.org/10.21437/Interspeech.2006-25). Prior; audio-only, Speech Separation Challenge two-talker GRID test, Table 3. [wiki: isca-kristjansson06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kristjansson06_interspeech/article.md)
10. <a id="ref-10"></a>Miao, Y., Metze, F. “Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach.” *Interspeech 2016*, 2016, 3414-3418. doi:[10.21437/Interspeech.2016-412](https://doi.org/10.21437/Interspeech.2016-412). i-vectors in audio-visual adaptive training, no competing talker. [concurrent] [wiki: isca-miao16-opendomain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miao16-opendomain/article.md)

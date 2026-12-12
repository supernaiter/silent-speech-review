# Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments

Guan-Lin Chao, William Chan, Ian Lane. Interspeech 2016. [doi:10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599) · [arXiv:1906.05962](https://arxiv.org/abs/1906.05962)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read GRID commands, voiced | Voiced read speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | GMM-HMM frame alignments to 2,371 phoneme labels | Forced-alignment targets for a hybrid acoustic model |  | ● Standard (Hybrid practice of the time (Sec. 3.3).) |
| M03 Train / calibrate | One-hot identity code of the target, network adapted from the speaker-independent model | No speaker identity code or embedding fed to the recogniser | 78 of 78 | ● Standard (0 of 78 earlier AVSR decoders take an identity input; known identity already chose models [@barker2007fragment].) |
| M04 Use-time act | Target utterance mixed with one other GRID talker at equal level, one channel | Voiced speech |  | ● Standard (Equal level only.) |
| M05 Sensing | One microphone channel plus a 60 x 30 gray-scale mouth crop of the target | Camera plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Hybrid DNN trained on the mixtures, target mouth pixels concatenated, no separation | Separate the target first, or reweight clean-trained models | 6 of 6 | ▲ Ahead (0 of 6 earlier audio-visual recognisers of simultaneous talkers do this.) |
| M07 Runtime aids | Decoder, grammar and language model not stated | Decoding settings stated |  | ✕ Not reported (Sec. 2 and Sec. 3.3 give no decoding settings.) |
| M08 Output | Word transcript of the target talker | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline recognition study.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline recognition study.) |
| M11 Eval reference | GRID transcripts of the target utterance | Corpus transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | WER on 540 test mixtures at 0 dB, no repeated runs or significance tests | WER on a held-out set |  | ● Standard (0 dB only, unlike the challenge protocol [@barker2007fragment].) |
| M13 Hardware & limits | 4 or 5 hidden layers of 2,048 units; no latency | Offline model size only |  | ● Standard (Offline study; sizes given in Sec. 3.3.) |

</details>

## Verdict

No earlier result shares this paper's measure: on its own 0 dB two-talker GRID mixtures the target's lips cut WER from 26.3% to 4.4% and a target identity code to 3.6% [[1]](#ref-1), while the nearest priors, with male targets and female maskers at 0 dB, reached 76.44% [[2]](#ref-2) and 72% word accuracy [[3]](#ref-3); no later work uses this protocol, and with one interfering talker at 0 dB open-vocabulary recognition now reaches 2.3% WER on LRS3 [[4]](#ref-4). The processing change is ahead as a first demonstration: none of the 6 earlier audio-visual recognisers of simultaneous talkers fed the target's lips to a recogniser trained on the raw mixture (Appendix). The identity code is standard: recognisers of simultaneous talkers already used the target's identity to choose speaker-dependent models [[5]](#ref-5), [[6]](#ref-6), and the code is an identity input like the i-vector and speaker-code inputs to audio-only networks that the paper cites (Sec. 1). The strongest confound is the baseline: at equal level the audio-only model gets no cue for which talker to transcribe (Sec. 3.1), so its 26.3% includes picking the wrong talker, which either cue fixes. Identity ranks ahead of vision on 3.6% against 4.4% from one run each, for 31 enrolled speakers, with identity models trained further from the speaker-independent ones (Sec. 2.2).

## Against the field, component by component

### M06 Processing: one recogniser trained on the mixture with the target's lips

**Usual approach:** none of the 6 earlier audio-visual recognisers of simultaneous talkers gives the target's lips to a recogniser trained on the raw mixture (Appendix). Four separate first: by direction, with models trained on separated speech [[5]](#ref-5), or by visually derived masks before a clean-trained recogniser [[7]](#ref-7), [[8]](#ref-8), [[3]](#ref-3). Two train on clean speech and weight streams by an estimated SNR [[2]](#ref-2) or let lips select fragments [[6]](#ref-6). Here mixture filterbanks and target mouth pixels are concatenated and the DNN is trained on the mixtures, without separation (Sec. 2.1).

**State of the art:** no later GRID two-talker result. Work moved to YouTube overlaps [[9]](#ref-9) and joint models [[10]](#ref-10), [[11]](#ref-11). With one interfering talker at 0 dB, single-target recognition reaches 2.3% WER on LRS3 [[4]](#ref-4) (2025), 2.9% with AV-HuBERT on 433 h [[12]](#ref-12), and 3.5% on LRS2 with a 1526-hour added set [[13]](#ref-13).

Verdict: ahead, under the first-demonstration rule; DNN recognition of single-channel multi-talker speech itself was audio-only prior work [[14]](#ref-14). The gain, 26.3% to 4.4% (Table 2), an 83% relative reduction<!--calc-->, does not compare with Shao and Barker's 49.63% to 76.44% word accuracy (video alone 73.09%), whose masker is always the other gender [[2]](#ref-2). In Sec. 3.4 the authors blame network capacity when video does not help a targeted model, yet the best 5-layer targeted audio-visual model (3.6%) only equals the best 4-layer targeted audio-only one (3.6%; Sec. 3.3; Table 2).

### M03 Adaptation: a one-hot identity code of the target

**Usual approach:** none of the 78 earlier audio-visual recognisers feeds an identity code or speaker embedding to the recogniser; 6 adapt models per speaker (Appendix). For simultaneous talkers, a known target [[6]](#ref-6) or face recognition [[5]](#ref-5) selected speaker-dependent models; audio-only systems identified both talkers first [[15]](#ref-15).

**State of the art:** the best current single-target systems designate the target by face video, with no identity input [[4]](#ref-4) (2025).

Verdict: standard. No earlier audio-visual recogniser took an identity input (Appendix), but a one-hot code does what known-identity model selection did [[6]](#ref-6), [[5]](#ref-5). The code indexes the corpus's 34 speakers (Sec. 3.2.3), so it serves enrolled speakers only; the paper's speaker-dependent models reach 3.9% and 3.4% against 3.6% (Table 2), on 6 speakers.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read GRID commands, voiced | Voiced read speech | – | standard |
| M02 Training-only supervision | GMM-HMM frame alignments to 2,371 phoneme labels | Forced-alignment targets for a hybrid acoustic model | – | standard |
| M03 Training and adaptation | One-hot identity code of the target, network adapted from the speaker-independent model | No speaker identity code or embedding fed to the recogniser (78) | – | standard |
| M04 Use-time action | Target utterance mixed with one other GRID talker at equal level, one channel | Voiced speech | – | standard |
| M05 Sensors | One microphone channel plus a 60 x 30 gray-scale mouth crop of the target | Camera plus microphone | – | standard |
| M06 Processing and decoding | Hybrid DNN trained on the mixtures, target mouth pixels concatenated, no separation | Separate the target first, or reweight clean-trained models (6) | [[4]](#ref-4) 2.3% WER, LRS3, one speech interferer at 0 dB (2025); no later GRID result | ahead |
| M07 Lexicon and LM | Decoder, grammar and language model not stated | Decoding settings stated | – | not reported |
| M08 Output | Word transcript of the target talker | Text | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | GRID transcripts of the target utterance | Corpus transcripts | – | standard |
| M12 Evaluation | WER on 540 test mixtures at 0 dB, no repeated runs or significance tests | WER on a held-out set | – | standard |
| M13 Device and cost | 4 or 5 hidden layers of 2,048 units; no latency | Offline model size only | – | standard |

## Where the claims outrun the evidence

- **Baseline without a target cue.** With equal-weight mixing cut to the target's length (Sec. 3.1), presumably only length marks the wanted talker. Audio-only challenge systems that identified both talkers reached 10% and 9% WER at 0 dB on same- and different-gender pairs [[15]](#ref-15), scored on the target's letter and digit [[6]](#ref-6); 26.3% is far from the attainable audio-only level.
- **Identity ahead of vision.** The gap is 0.8 points, about 26 of the 3,240 target words in 540 test mixtures<!--calc-->, with no repeated runs or test (Table 2); the authors call the A, B, C ordering a weak tendency (Sec. 3.4).
- **Cocktail party.** One interferer at 0 dB, a command grammar (Sec. 3.1).

## What the field needs next

- M06: a target-cued audio-only model and a video-only model on the same mixtures.
- M03: identity from an enrolment utterance, tested on held-out speakers.
- M12: target-to-masker ratios from -9 to 6 dB and same- and different-gender pairs, as in the challenge protocol [[6]](#ref-6).

## Questions for the authors

- Are all test targets training speakers, as the code over corpus speakers (Sec. 3.2.3) and the CHiME split (Sec. 3.1) imply, though the model is called speaker-independent (Sec. 1)?
- How many runs stand behind each Table 2 cell, and is 3.6% against 4.4% significant?
- What decoder, grammar or language model is used?

## Appendix: literature search

- Dating: target first public 2016-09 (Interspeech 2016, 8-12 September 2016; the arXiv posting is from 2019). Prior before 2016-03, [concurrent] 2016-03 to 2017-03.
- M06, multi-talker-av-recognition-fusion-of-all-faces. Inclusion rule: audio-visual recognisers whose test input holds two or more simultaneous talkers and that transcribe at least one named talker, with visual input from the talkers, merged by real title, plus every decoder the target cites; separation or enhancement without transcription, babble or non-speech noise, perception studies, audio-only multi-talker recognisers and datasets excluded. Counts: 7,403 unique studies slot-filled for M06; 101 unique keyword matches in the topic table; a search of 80 records up to 2016 for simultaneous-talker terms (main text, reference lists removed). Prior population 6 (journal versions of Nakadai 2003, Shao 2006 and Barker 2007 merged), [concurrent] 0. Usual design: separation first 4 of 6, clean-trained stream weighting or fragment selection 2 of 6 (pattern match, all labelled); target lips into a recogniser trained on the raw mixture: 0 of 6. Excluded: two audio-only, four babble or noise. Outside the population: [[14]](#ref-14) (audio-only). Known-item recall 1.0 (5 of 5 seeds: the earlier dated population of the topic table and two separation-then-recognition studies identified apart from this search). Read in full: [[5]](#ref-5), [[2]](#ref-2), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[3]](#ref-3) (prior); [[4]](#ref-4), [[12]](#ref-12), [[13]](#ref-13) ([later], state of the art). Earlier reads of the topic table: [[10]](#ref-10), [[9]](#ref-9), [[11]](#ref-11) ([later]).
- M03, avsr-speaker-embedding-conditioning. Inclusion rule: AVSR decoders naming audio-visual speech recognition, merged by title and version, plus the decoders the target cites (three without a record counted as such), labelled by the speaker information the recogniser receives at use time. Counts: 7,345 unique studies slot-filled; 349 unique keyword matches; 78 prior, 7 [concurrent], 2 date unresolved. Usual design: no identity code or embedding, 78 of 78 (pattern match, all labelled); speaker adaptation by transforms 6; known identity selecting speaker-dependent models 1 [[6]](#ref-6); [concurrent] identity input 1 [[16]](#ref-16). Outside the population: [[5]](#ref-5), [[15]](#ref-15). Known-item recall 1.0. Read in full: [[6]](#ref-6), [[5]](#ref-5), [[15]](#ref-15) (prior), [[16]](#ref-16) ([concurrent]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Chao, G., Chan, W., Lane, I. “Speaker-Targeted Audio-Visual Models for Speech Recognition in Cocktail-Party Environments.” *Interspeech 2016*, 2016, 2120-2124. doi:[10.21437/Interspeech.2016-599](https://doi.org/10.21437/Interspeech.2016-599). arXiv:[1906.05962](https://arxiv.org/abs/1906.05962). Target; Interspeech 2016, San Francisco, 8-12 September 2016; re-posted as arXiv 1906.05962 in 2019. [wiki: isca-chao16-spktarget](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16-spktarget/article.md) [wiki: isca-chao16_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chao16_interspeech/article.md)
2. <a id="ref-2"></a>Shao, X., Barker, J. “Audio-Visual Speech Recognition in the Presence of a Competing Speaker.” *Interspeech 2006 - ICSLP*, 2006, 1292-1295. doi:[10.21437/Interspeech.2006-380](https://doi.org/10.21437/Interspeech.2006-380). Prior; GRID two-talker mixtures, male targets and female maskers, Table 3. [wiki: isca-shao06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shao06_interspeech/article.md)
3. <a id="ref-3"></a>Khan, F., Milner, B. “Using audio and visual information for single channel speaker separation.” *Interspeech 2015*, 2015, 1517-1521. doi:[10.21437/Interspeech.2015-360](https://doi.org/10.21437/Interspeech.2015-360). Prior; GRID, male target and female competing talker at 0 dB, audio-visual soft mask then a GRID whole-word recogniser. [wiki: isca-khan15-avsep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-khan15-avsep/article.md)
4. <a id="ref-4"></a>Kim, S., Jang, K., Bae, S., Cho, S., Yun, S. “MoHAVE: Mixture of Hierarchical Audio-Visual Experts for Robust Speech Recognition.” *Proceedings of the 42nd International Conference on Machine Learning (ICML), PMLR 267*, 2025. arXiv:[2502.10447](https://arxiv.org/abs/2502.10447). LRS3 with speech noise from held-out LRS3 (Table 5). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mohave-mixture-of-hierarchical-audio-visual-experts-for-robust-speech-recognition) [wiki: arxiv-2502.10447](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.10447/article.md)
5. <a id="ref-5"></a>Nakadai, K., Matsuura, D., Okuno, H. G., Tsujino, H. “Improvement of Three Simultaneous Speech Recognition By Using AV Integration and Scattering Theory for Humanoid.” *Auditory-Visual Speech Processing (AVSP) 2003*, 2003. <https://www.isca-archive.org/avsp_2003/nakadai03_avsp.html> Prior; three simultaneous talkers, direction- and speaker-dependent models chosen by face recognition. [wiki: avsp-nakadai03-humanoidavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/avsp-nakadai03-humanoidavsr/article.md)
6. <a id="ref-6"></a>Barker, J., Shao, X. “Audio-Visual Speech Fragment Decoding.” *Auditory-Visual Speech Processing (AVSP) 2007*, 2007. <https://www.isca-archive.org/avsp_2007/barker07_avsp.html> Prior; audio-visual Speech Separation Challenge, known- and unknown-speaker decoding. [wiki: isca-barker07_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07_avsp/article.md) [wiki: isca-barker07-avsfd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-barker07-avsfd/article.md)
7. <a id="ref-7"></a>Khan, F., Milner, B. “Speaker Separation Using Visual Speech Features and Single-channel Audio.” *Interspeech 2013*, 2013, 3264-3268. doi:[10.21437/Interspeech.2013-723](https://doi.org/10.21437/Interspeech.2013-723). Prior; visually derived Wiener filter, then a monophone recogniser of the target. [wiki: isca-khan13-vissep](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-khan13-vissep/article.md) [wiki: isca-khan13_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-khan13_interspeech/article.md)
8. <a id="ref-8"></a>Khan, F., Milner, B. “Speaker Separation using Visually-derived Binary Masks.” *Auditory-Visual Speech Processing (AVSP) 2013*, 2013. <https://www.isca-archive.org/avsp_2013/khan13_avsp.html> Prior; visually derived binary masks, then a monophone recogniser of the target. [wiki: isca-khan13_avsp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-khan13_avsp/article.md)
9. <a id="ref-9"></a>Rose, R., Siohan, O., Tripathi, A., Braga, O. “End-to-end audio-visual speech recognition for overlapping speech.” *Interspeech 2021*, 2021, 3016-3020. doi:[10.21437/Interspeech.2021-1621](https://doi.org/10.21437/Interspeech.2021-1621). Two-talker overlapped YouTube speech. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-for-overlapping-speech) [wiki: isca-rose21-overlapav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21-overlapav/article.md) [wiki: isca-rose21_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose21_interspeech/article.md)
10. <a id="ref-10"></a>Wu, Y., Li, C., Yang, S., Wu, Z., Qian, Y. “Audio-Visual Multi-Talker Speech Recognition in a Cocktail Party.” *Interspeech 2021*, 2021, 3021-3025. doi:[10.21437/Interspeech.2021-2128](https://doi.org/10.21437/Interspeech.2021-2128). Joint audio-visual multi-talker recognizer on LRS2 mixtures. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-multi-talker-speech-recognition-in-a-cocktail-party) [wiki: isca-wu21e-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e-cocktail/article.md) [wiki: isca-wu21e_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wu21e_interspeech/article.md)
11. <a id="ref-11"></a>Rose, R., Siohan, O. “End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module.” *Interspeech 2022*, 2022, 2828-2832. doi:[10.21437/Interspeech.2022-10866](https://doi.org/10.21437/Interspeech.2022-10866). Multi-talker audio-visual transducer, rebuilt two-talker test set. [later] [wiki: isca-rose22-activespeaker](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rose22-activespeaker/article.md)
12. <a id="ref-12"></a>Shi, B., Hsu, W., Mohamed, A. “Robust Self-Supervised Audio-Visual Speech Recognition.” *Interspeech 2022*, 2022. doi:[10.21437/Interspeech.2022-99](https://doi.org/10.21437/Interspeech.2022-99). arXiv:[2201.01763](https://arxiv.org/abs/2201.01763). LRS3 with one secondary speech utterance mixed in (Table 2). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/robust-self-supervised-audio-visual-speech-recognition) [wiki: arxiv-2201.01763](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.01763/article.md) [wiki: isca-shi22-robustav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22-robustav/article.md) [wiki: isca-shi22_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-shi22_interspeech/article.md)
13. <a id="ref-13"></a>Nguyen, T., Pham, N. Q., Waibel, A. “Cocktail-Party Audio-Visual Speech Recognition.” *Interspeech 2025*, 2025, 1828-1832. doi:[10.21437/Interspeech.2025-676](https://doi.org/10.21437/Interspeech.2025-676). arXiv:[2506.02178](https://arxiv.org/abs/2506.02178). LRS2 with one or two interfering talkers, Table 1. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/cocktail-party-audio-visual-speech-recognition) [wiki: isca-nguyen25b-cocktail](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-nguyen25b-cocktail/article.md) [wiki: arxiv-2506.02178](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.02178/article.md)
14. <a id="ref-14"></a>Weng, C., Yu, D., Seltzer, M. L., Droppo, J. “Deep Neural Networks for Single-Channel Multi-Talker Speech Recognition.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2015, 23(10), 1670-1679. doi:[10.1109/TASLP.2015.2444659](https://doi.org/10.1109/TASLP.2015.2444659). Prior; audio-only DNN recognition of single-channel multi-talker speech.
15. <a id="ref-15"></a>Kristjansson, T., Hershey, J., Olsen, P., Rennie, S., Gopinath, R. “Super-Human Multi-Talker Speech Recognition: The IBM 2006 Speech Separation Challenge System.” *Interspeech 2006 - ICSLP*, 2006. doi:[10.21437/Interspeech.2006-25](https://doi.org/10.21437/Interspeech.2006-25). Prior; audio-only, Speech Separation Challenge two-talker GRID test, Table 3. [wiki: isca-kristjansson06_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-kristjansson06_interspeech/article.md)
16. <a id="ref-16"></a>Miao, Y., Metze, F. “Open-Domain Audio-Visual Speech Recognition: A Deep Learning Approach.” *Interspeech 2016*, 2016, 3414-3418. doi:[10.21437/Interspeech.2016-412](https://doi.org/10.21437/Interspeech.2016-412). i-vectors in audio-visual adaptive training, no competing talker. [concurrent] [wiki: isca-miao16-opendomain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-miao16-opendomain/article.md)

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
- [`process/draft.md`](process/draft.md): the review as first written, before the independent evaluation
- [`process/claims-draft.md`](process/claims-draft.md): claim table of the draft: every claim mapped to a note or a count
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M03/avsr-speaker-embedding-conditioning.csv`](../../components/M03/avsr-speaker-embedding-conditioning.csv): M03 topic "avsr-speaker-embedding-conditioning", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/multi-talker-av-recognition-fusion-of-all-faces.csv`](../../components/M06/multi-talker-av-recognition-fusion-of-all-faces.csv): M06 topic "multi-talker-av-recognition-fusion-of-all-faces", every candidate paper with its decision (7403 slot-filled, 101 pattern match, usual design in 6, 4 read in full)


## More reviews in Lip & face video

- [A Silent Speech System based on Permanent Magnet Articulography and Direct Synthesis](../a-silent-speech-system-based-on-permanent-magnet-articulography-and-direct-synthesis/) (2016). MFA mapping and whispered direct-synthesis output are standard; tested only on overt speech of non-impaired speakers, one speaker for intelligibility.
- [A three-dimensional approach to Visual Speech Recognition using Discrete Cosine Transforms](../a-three-dimensional-approach-to-visual-speech-recognition-using-discrete-cosine-transforms/) (2016). Level with the best earlier VidTimit viseme result (39.4% vs about 37-38%); its claim that 3D features beat 2D rests on other papers' numbers from different test speakers.
- [An Articulatory-Based Singing Voice Synthesis Using Tongue and Lips Imaging](../an-articulatory-based-singing-voice-synthesis-using-tongue-and-lips-imaging/) (2016). First singing synthesis driven by tongue and lip images (4.3 dB spectral distortion vs 5.2 dB for its PCA arm), but pitch comes from a throat sensor and the listening test reports no scores.
- [An Optimal Set of Flesh Points on Tongue and Lips for Speech-Movement Classification](../an-optimal-set-of-flesh-points-on-tongue-and-lips-for-speech-movement-classification/) (2016). Best 25-word EMA classification of its time (96.88% vs 93.71% earlier) with four tongue and lip sensors, but subset tests existed since 2010 and its table does not show the set is minimal.
- [Deep Complementary Bottleneck Features for Visual Speech Recognition](../deep-complementary-bottleneck-features-for-visual-speech-recognition/) (2016). Pixel bottleneck features predate it (Takashima 2015); DCT injection is new, but its 2-3 point gain has no spread reported and a size tuned on test; 58.1% matches 2009 AVLetters work.
- [Direct Speech Generation for a Silent Speech Interface based on Permanent Magnet Articulography](../direct-speech-generation-for-a-silent-speech-interface-based-on-permanent-magnet-articulography/) (2016). Magnet-sensor speech synthesis with no matched earlier score; the group's 2017 follow-up reached 92% intelligibility for one speaker. Its session-shift compensation is new but shown once.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

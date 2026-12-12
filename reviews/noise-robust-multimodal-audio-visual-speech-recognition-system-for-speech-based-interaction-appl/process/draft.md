# Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications

Jeon S, Kim MS. Sensors 22(20):7738, 2022. [doi:10.3390/s22207738](https://doi.org/10.3390/s22207738)

## Verdict

Scored only on its own unreleased 54-keyword recordings, the system's 98.12% mean audio-visual word accuracy in clean audio, against 91.42% for the cloud recognizer alone [[1]](#ref-1), had no other result on the same data at publication and has none today; the same authors' system of six months earlier reported 89.76% to 95.01% across eight noise types on a 20-keyword set [[2]](#ref-2). Both changed components repeat that paper: a frozen commercial cloud recognizer whose word output is concatenated with a lip-reading network, used by none of 110 earlier audio-visual recognizers (standard, Appendix), and a 3D-CNN lip-reader with a recurrent back-end, as in 2 of 4 earlier self-recorded word lip-readers (standard, Appendix). The central claim, that vision adds 6.7 points to the cloud recognizer in clean audio, is confounded: the audio-only row is the open-vocabulary cloud transcript, the audio-visual row a classifier trained on the 54 keywords, and no audio-only version of that classifier is reported (Sec. 5.5, Table A3). At -20 dB the fused system only matches lip-reading alone (88.84% against 88.79%, hallway noise), so robustness at low SNR comes from the visual network, not from combining streams.

## Against the field, component by component

### M03 Training: frozen commercial cloud recognizer as the audio stream

**Usual approach:** In 108 of 110 earlier audio-visual speech recognizers the audio stream is trained with the visual stream and no audio-only pretrained recognizer is reused (Appendix). The paper sends audio to the Microsoft Azure service as delivered and trains only the lip-reading network and the fusion layer on 300-dimensional Word2Vec vectors of the returned words (Sec. 3.1).

**State of the art:** None as of 2022 or today: the 54-keyword recordings are not released (Data Availability Statement), and no other system is scored on them (Appendix).

Where earlier audio-visual work used a commercial recognizer, it was an audio-only reference, such as the Google Speech API at 22.6% WER on clean LRS sentences [[3]](#ref-3). The one earlier design that keeps an audio recognizer frozen rescores its lattices with visual unit posteriors [[4]](#ref-4), so vision chooses among audio hypotheses; the target fuses one returned word string, so a misrecognized word enters as a confident wrong vector and the alternatives are discarded. The combination of Microsoft API output, Word2Vec and a concatenated 3D-CNN lip-reader was published by the same authors six months earlier, with the same participant description (40 people, mean age 29.14 years) [[2]](#ref-2), and the target does not compare against it. What is new is a 54-keyword vocabulary (against 20) and a new evaluation, not a new component. Verdict: standard.

### M06 Processing: 3D-CNN lip-reading network with a recurrent back-end

**Usual approach:** Among earlier classifiers of self-recorded closed word sets, 2 of 4 use a convolutional front-end with a recurrent back-end, one being the authors' April 2022 paper (Appendix); the target keeps it: three 3D-CNN stages with spatial attention, a bidirectional GRU and CTC (Sec. 3.2).

**State of the art:** The closest matched design (2019) reached 88.2% on ten self-recorded digits from six speakers with a random 80/20 division [[5]](#ref-5); the target's visual-only 88.79% is on 54 keywords and unseen speakers (Sec. 5.5), so the values do not rank the systems.

The one change from the April 2022 network, spatial attention in each multiscale branch (Sec. 3.2.1), has no ablation, and the six-front-end comparison of [[2]](#ref-2) is not repeated (Sec. 5, Table 4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Keywords spoken 100 times | Prompted repetitions | – | standard |
| M02 Training-only supervision | Keyword labels only | Text labels | – | standard |
| M03 Training and adaptation | Frozen Azure recognizer | Audio trained with video, 108 of 110 (108) | – | standard |
| M04 Use-time action | Voiced commands, added noise | Voiced speech | – | standard |
| M05 Sensors | Head-mounted webcam and microphone | Camera with microphone | – | standard |
| M06 Processing and decoding | 3D-CNN, BiGRU, CTC; transcript vectors concatenated | CNN with recurrent back-end, 2 of 4 (2) | – | standard |
| M07 Lexicon and LM | CTC beam search | Closed set | – | standard |
| M08 Output | One of 54 keywords | Closed word set | – | standard |
| M09 Confirmation | Command moves a virtual object | Direct command | – | standard |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Prompted keyword | Prompt text | – | standard |
| M12 Evaluation | Within-speaker validation; unseen speakers in noise tests | Held-out speakers | – | not reported |
| M13 Device and cost | Cloud call; latency not reported | Offline or local | – | not reported |

## Where the claims outrun the evidence

- **Vision credited with a closed-vocabulary gain.** Audio-only scores (90.37% to 92.90% clean) are the cloud transcript against the prompted keyword; audio-visual scores (97.85% to 98.60%) come from a network trained on the keywords (Sec. 5.5). The arm that separates the two, the transcript through the same classifier without video, is missing.
- **Little fusion gain where noise is worst.** At -20 dB the audio-visual accuracy is 87.70% (café) and 88.57% (station) against 88.79% for lip-reading alone (Table A3); "reduces the error rates in noisy environments" (Sec. 2) holds against the cloud recognizer only.
- **Contributions not shown.** Sec. 1 promises front-end and cloud-recognizer comparisons and "higher computational efficiency"; Sec. 5 has only hyperparameter sweeps.
- **Selection on the reported split.** The 98.698% character accuracy is the best setting, each scored on the 30% validation sample (Sec. 5.3, 5.4), which holds later repetitions by the same speakers (Sec. 4.1).
- **Synthetic noise.** Noise is mixed in at fixed SNRs (Sec. 4.3) while the abstract names cafés and museums; the authors concede that conversation use is difficult (Sec. 6) and that cloud performance depends on provider and date (Sec. 3.1).
- **Class count.** 54 keywords (Sec. 4.1), but 53 classes in the appendix.

## What the field needs next

- M03: the cloud transcript through the same keyword classifier without video, and fusion of the N-best list or confidences, against hypothesis rescoring as in [[4]](#ref-4).
- M12: released recordings or a public audio-visual word set, with evaluation speaker count and repeated runs.
- M04 and M13: speech recorded in real noise; latency and version of the cloud call.

## Questions for the authors

- How many people took part in the noise evaluation, and what do the ± values span?
- Are the 40 participants the same people as in the April 2022 paper?
- Why 53 classes when the keyword table lists 54?

## Appendix: literature search

**M03, topic avsr-pretrained-audio-recognizer-extension.** Inclusion rule: the 349 unique studies of this topic table that name audio-visual speech recognition (314 included after removing surveys, corpora and perception studies), re-dated against 2022-10-12: prior before 2022-04, [concurrent] 2022-04 to 2023-04; the authors' April 2022 paper, cited by the target and not reached by the filter, added as a same-group prior. Each study is labelled by how its audio stream is obtained. Dated population: 110 prior, 13 [concurrent], 19 date unresolved (2022 or 2023 without a month)<!--calc-->, 142 [later], 29 undated. Usual design: audio trained with the visual stream, no audio-only pretrained recognizer, 108 of 110 (confirmed, per-study labels); audio-only pretrained model trained further 1; frozen recognizer with lattices rescored by visual posteriors 1 [[4]](#ref-4); commercial cloud recognizer output fused with video 0. Keyword matches for commercial or cloud recognizers over the 314 main texts: 12; the prior ones use the recognizer as an audio-only baseline [[3]](#ref-3), for label filtering, as a voicemail transcriber without video, or name it in passing. Read in full: [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3). Known-item recall: 0 of 1 (0.0; the April 2022 paper, added by citation); the table's first run gave 0.67.

**M06, topic self-recorded-word-lipreading-cnn-recurrent.** Inclusion rule: deep-network classifiers of closed word, phrase or digit sets from camera video recorded by the authors (public benchmarks excluded), with the include decisions and design labels of this topic table, re-dated against 2022-10-12; the authors' April 2022 paper counted as a same-group prior. Counts: 6,960 slot-filled and 407 keyword-matched unique studies; 4 prior, 2 date unresolved, 4 [concurrent] or [later]. Usual design: convolutional front-end with recurrent back-end, 2 of 4 (confirmed); of the 2 date-unresolved studies, 1 has it. Read in full: [[5]](#ref-5), [[2]](#ref-2). Known-item recall: 1 of 1 (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [noise-robust-multimodal-audio-visual-speech-recognition-system-for-speech-based-interaction-appl.bib](noise-robust-multimodal-audio-visual-speech-recognition-system-for-speech-based-interaction-appl.bib).

1. <a id="ref-1"></a>Jeon, S., Kim, M. S. “Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications.” *Sensors*, 2022, 22(20), 7738. doi:[10.3390/s22207738](https://doi.org/10.3390/s22207738). Target. Published 2022-10-12. [wiki: doi-10.3390-s22207738](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22207738/article.md) [wiki: pmc-9609693-mavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9609693-mavsr/article.md)
2. <a id="ref-2"></a>Jeon, S., Kim, M. S. “End-to-End Lip-Reading Open Cloud-Based Speech Architecture.” *Sensors*, 2022, 22(8), 2938. doi:[10.3390/s22082938](https://doi.org/10.3390/s22082938). Same authors; published 2022-04-12, six months before the target. [concurrent] [wiki: doi-10.3390-s22082938](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22082938/article.md) [wiki: pmc-9029225-cloudlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9029225-cloudlip/article.md)
3. <a id="ref-3"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md)
4. <a id="ref-4"></a>Sarı, L., Hasegawa-Johnson, M., Kumaran, S., Stemmer, G., Nair, K. N. “Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR.” *Proceedings of Interspeech 2018*, 2018. doi:[10.21437/Interspeech.2018-2359](https://doi.org/10.21437/Interspeech.2018-2359). Prior. [wiki: isca-sari18-avicar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sari18-avicar/article.md)
5. <a id="ref-5"></a>Lu, Y., Li, H. “Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory.” *Applied Sciences*, 2019, 9(8), 1599. doi:[10.3390/app9081599](https://doi.org/10.3390/app9081599). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho) [wiki: doi-10.3390-app9081599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app9081599/article.md)

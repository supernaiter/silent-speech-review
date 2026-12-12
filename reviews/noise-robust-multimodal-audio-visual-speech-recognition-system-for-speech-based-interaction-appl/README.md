# Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications

Jeon S, Kim MS. Sensors 22(20):7738, 2022. [doi:10.3390/s22207738](https://doi.org/10.3390/s22207738)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Keywords spoken 100 times | Prompted repetitions |  | ● Standard (–) |
| M02 Teacher signal | Keyword labels only | Text labels |  | ● Standard (–) |
| M03 Train / calibrate | Frozen Azure recognizer | Audio trained with video, 108 of 111 | 108 of 111 | ● Standard (Repeats the April 2022 design) |
| M04 Use-time act | Voiced commands, added noise | Voiced speech |  | ● Standard (–) |
| M05 Sensing | Head-mounted webcam and microphone | Camera with microphone |  | ● Standard (–) |
| M06 Decoding | 3D-CNN, BiGRU, CTC; transcript vectors concatenated | CNN with recurrent back-end, 2 of 4 | 2 of 4 | ● Standard (Attention added, no ablation) |
| M07 Runtime aids | CTC beam search | Closed set |  | ● Standard (–) |
| M08 Output | One of 54 keywords | Closed word set |  | ● Standard (–) |
| M09 Confirmation | Command moves a virtual object | Direct command |  | ● Standard (–) |
| M10 Correction | None | None |  | – Not applicable (–) |
| M11 Eval reference | Prompted keyword | Prompt text |  | ● Standard (–) |
| M12 Evaluation | Within-speaker validation; unseen speakers in noise tests | Held-out speakers |  | ✕ Not reported (Speaker count not stated) |
| M13 Hardware & limits | Cloud call; latency not reported | Offline or local |  | ✕ Not reported (–) |

</details>

## Verdict

Scored only on its own unreleased 54-keyword recordings, the system's 98.12% mean audio-visual word accuracy in clean audio, against 91.42% for the cloud recognizer alone [[1]](#ref-1), had no other result on the same data at publication and has none today; the same authors' system of six months earlier reported 89.76% to 95.01% under eight noise types, not clean audio, on a 20-keyword set [[2]](#ref-2). Both changed components repeat that paper: a frozen commercial cloud recognizer whose word output is concatenated with a lip-reading network, used by no earlier recognizer but that paper (1 of 111, Appendix; standard), and a 3D-CNN lip-reader with a recurrent back-end, as in 2 of 4 earlier self-recorded word lip-readers and in LipNet, the baseline of [[2]](#ref-2) (standard, Appendix). The central claim, that vision adds 6.7 points to the cloud recognizer in clean audio, is confounded: the audio-only row, scored as in [[2]](#ref-2) by matching the returned word to the prompt, is the open-vocabulary cloud output, the audio-visual row a classifier trained on the 54 keywords, and no audio-only version of that classifier is reported (Table A3). At -20 dB the fused system only matches lip-reading alone (88.84% against 88.79%, hallway), so low-SNR robustness comes from the visual network.

## Against the field, component by component

### M03 Training: frozen commercial cloud recognizer as the audio stream

**Usual approach:** In 108 of 111 earlier audio-visual speech recognizers the audio stream is trained with the visual stream and no audio-only pretrained recognizer is reused (Appendix). The paper sends audio to the Microsoft Azure service as delivered and trains only the lip-reading network and the fusion layer on 300-dimensional Word2Vec vectors of the returned words (Sec. 3.1).

**State of the art:** None as of 2022 or today: the 54-keyword recordings are not released (Data Availability Statement), and no other system is scored on them (Appendix).

Where earlier audio-visual work used a commercial recognizer, it was an audio-only reference, such as the Google Speech API at 22.6% WER on clean LRS sentences [[3]](#ref-3). The one earlier design that keeps an audio recognizer frozen rescores its lattices with visual unit posteriors [[4]](#ref-4), so vision weighs scored audio hypotheses; the target embeds a fixed list of returned words (five in [[2]](#ref-2)) with no recognizer scores, so vision cannot weigh them by confidence. The combination of Microsoft API output, Word2Vec and a concatenated 3D-CNN lip-reader was published by the same authors six months earlier, with the same participant description (40 people, mean age 29.14 years) [[2]](#ref-2), and the target does not compare against it. New are 54 keywords (against 20) and a new evaluation, not a component. Verdict: standard.

### M06 Processing: 3D-CNN lip-reading network with a recurrent back-end

**Usual approach:** Among earlier classifiers of self-recorded closed word sets, 2 of 4 use a convolutional front-end with a recurrent back-end, one being the authors' April 2022 paper (Appendix); the target keeps it: three 3D-CNN stages with spatial attention, a bidirectional GRU and CTC (Sec. 3.2).

**State of the art:** The closest matched design (2019) reached 88.2% on ten self-recorded digits from six speakers with a random 80/20 division [[5]](#ref-5); the target's visual-only 88.79% is on 54 keywords and unseen speakers (Sec. 5.5), so the values do not rank the systems.

The one change from the April 2022 network, spatial attention in each multiscale branch (Sec. 3.2.1), has no ablation, and the six-front-end comparison of [[2]](#ref-2) is not repeated (Sec. 5, Table 4). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Keywords spoken 100 times | Prompted repetitions | – | standard |
| M02 Training-only supervision | Keyword labels only | Text labels | – | standard |
| M03 Training and adaptation | Frozen Azure recognizer | Audio trained with video, 108 of 111 (108) | – | standard |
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

- **Vision credited with a closed-vocabulary gain.** Audio-only scores (90.37% to 92.90% clean) match the cloud output to the prompt, as in [[2]](#ref-2); audio-visual scores (97.85% to 98.60%) come from a network trained on the keywords (Sec. 5.5). The arm that separates the two, the transcript through the same classifier without video, is missing.
- **Little fusion gain where noise is worst.** At -20 dB the audio-visual accuracy is 87.70% (café) and 88.57% (station) against 88.79% for lip-reading alone (Table A3); "reduces the error rates in noisy environments" (Sec. 2) holds against the cloud recognizer only.
- **Contributions not shown.** Sec. 1 promises front-end and cloud-recognizer comparisons and "higher computational efficiency"; Sec. 5 has no such comparison and no timing.
- **Selection on the reported split.** The 98.698% character accuracy is the best setting, each scored on the 30% validation sample (Sec. 5.3, 5.4), which holds repetitions 21-30, 51-60 and 81-90 by the same speakers, interleaved with training ones (Sec. 4.1).
- **Synthetic noise.** Noise is mixed in at fixed SNRs (Sec. 4.3) while the abstract names cafés and museums; the authors concede that conversation use is difficult (Sec. 6) and that cloud performance depends on provider and date (Sec. 3.1).
- **Class count.** 54 keywords (Sec. 4.1); 53 classes in Appendix A.

## What the field needs next

- M03: the cloud transcript through the same keyword classifier without video, and fusion that keeps recognizer confidences, against hypothesis rescoring as in [[4]](#ref-4).
- M12: released recordings or a public audio-visual word set, with evaluation speaker count and repeated runs.
- M04 and M13: speech recorded in real noise; latency and version of the cloud call.

## Questions for the authors

- How many people took part in the noise evaluation, and what do the ± values span?
- Are the 40 participants the same people as in the April 2022 paper?

## Appendix: literature search

**M03, topic avsr-pretrained-audio-recognizer-extension.** Inclusion rule: the 349 unique studies of this topic table that name audio-visual speech recognition (314 included after removing surveys, corpora and perception studies), re-dated against 2022-10-12: prior before 2022-04, [concurrent] 2022-04 to 2023-04; the authors' April 2022 paper, cited by the target and not reached by the filter, added as a same-group prior. Each study is labelled by how its audio stream is obtained. Dated population: 110 prior plus the added paper (111), 13 [concurrent], 19 date unresolved (2022 or 2023 without a month)<!--calc-->, 142 [later], 29 undated. Usual design: audio trained with the visual stream, no audio-only pretrained recognizer, 108 of 111 (confirmed, per-study labels); audio-only pretrained model trained further 1; frozen recognizer with lattices rescored by visual posteriors 1 [[4]](#ref-4); commercial cloud recognizer output fused with video 1 of 111, the authors' April 2022 paper [[2]](#ref-2). Keyword matches for commercial or cloud recognizers over the 314 main texts: 12; the prior ones use the recognizer as an audio-only baseline [[3]](#ref-3), for label filtering, as a voicemail transcriber without video, or name it in passing. Read in full: [[2]](#ref-2), [[4]](#ref-4), [[3]](#ref-3). Known-item recall: 0 of 1 (0.0; the April 2022 paper, added by citation); over the topic table's three seeds, 0.67.

**M06, topic self-recorded-word-lipreading-cnn-recurrent.** Inclusion rule: deep-network classifiers of closed word, phrase or digit sets from camera video recorded by the authors (public benchmarks excluded), with the include decisions and design labels of this topic table, re-dated against 2022-10-12; the authors' April 2022 paper counted as a same-group prior; the boundary follows the closed-set task. Counts: 6,960 slot-filled and 407 keyword-matched unique studies; 4 prior, 2 date unresolved, 4 [concurrent] or [later]. Usual design: convolutional front-end with recurrent back-end, 2 of 4 (confirmed); of the 2 date-unresolved studies, 1 has it. Read in full: [[5]](#ref-5), [[2]](#ref-2). Known-item recall: 1 of 1 (1.0).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Jeon, S., Kim, M. S. “Noise-Robust Multimodal Audio-Visual Speech Recognition System for Speech-Based Interaction Applications.” *Sensors*, 2022, 22(20), 7738. doi:[10.3390/s22207738](https://doi.org/10.3390/s22207738). Target. Published 2022-10-12. [wiki: doi-10.3390-s22207738](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22207738/article.md) [wiki: pmc-9609693-mavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9609693-mavsr/article.md)
2. <a id="ref-2"></a>Jeon, S., Kim, M. S. “End-to-End Lip-Reading Open Cloud-Based Speech Architecture.” *Sensors*, 2022, 22(8), 2938. doi:[10.3390/s22082938](https://doi.org/10.3390/s22082938). Prior: same authors, cited by the target; published 2022-04-12, exactly six months before the target. [wiki: doi-10.3390-s22082938](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22082938/article.md) [wiki: pmc-9029225-cloudlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9029225-cloudlip/article.md)
3. <a id="ref-3"></a>Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Lip Reading Sentences in the Wild.” *Proceedings of the IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017. doi:[10.1109/CVPR.2017.367](https://doi.org/10.1109/CVPR.2017.367). arXiv:[1611.05358](https://arxiv.org/abs/1611.05358). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-sentences-in-the-wild) [wiki: arxiv-1611.05358](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1611.05358/article.md)
4. <a id="ref-4"></a>Sarı, L., Hasegawa-Johnson, M., Kumaran, S., Stemmer, G., Nair, K. N. “Speaker Adaptive Audio-Visual Fusion for the Open-Vocabulary Section of AVICAR.” *Proceedings of Interspeech 2018*, 2018. doi:[10.21437/Interspeech.2018-2359](https://doi.org/10.21437/Interspeech.2018-2359). Prior. [wiki: isca-sari18-avicar](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sari18-avicar/article.md)
5. <a id="ref-5"></a>Lu, Y., Li, H. “Automatic Lip-Reading System Based on Deep Convolutional Neural Network and Attention-Based Long Short-Term Memory.” *Applied Sciences*, 2019, 9(8), 1599. doi:[10.3390/app9081599](https://doi.org/10.3390/app9081599). Prior. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/automatic-lip-reading-system-based-on-deep-convolutional-neural-network-and-attention-based-long-sho) [wiki: doi-10.3390-app9081599](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-app9081599/article.md)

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
- [`components/M03/avsr-pretrained-audio-recognizer-extension.csv`](../../components/M03/avsr-pretrained-audio-recognizer-extension.csv): M03 topic "avsr-pretrained-audio-recognizer-extension", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M06/self-recorded-word-lipreading-cnn-recurrent.csv`](../../components/M06/self-recorded-word-lipreading-cnn-recurrent.csv): M06 topic "self-recorded-word-lipreading-cnn-recurrent", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer](../a-single-self-supervised-model-for-many-speech-modalities-enables-zero-shot-modality-transfer/) (2022). One model at 1.2/1.4/27.2% LRS3 WER in 2022: level on audio-visual and audio, 0.3 behind the best video result; first to read video from audio-only labels.
- [DAVIS: Driver's Audio-Visual Speech Recognition](../davis-driver-s-audio-visual-speech-recognition/) (2022). Reports no accuracy, so it has no standing; the group's own later system reaches 98.65% on the same 62 car commands, and DAVIS's context-weighted fusion of lips and audio is never tested.
- [Decoding lip language using triboelectric sensors with deep learning](../decoding-lip-language-using-triboelectric-sensors-with-deep-learning/) (2022). Triboelectric mouth sensors and a prototype head are standard; a shuffled split with one described participant and no spread reported is behind.
- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory and multi-head, multi-depth addressing are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention Module Integrated Multiple CNNs and Cascaded Local Self-Attention-CTC](../end-to-end-sentence-level-multi-view-lipreading-architecture-with-spatial-attention-module-integrate/) (2022). Claims the best OuluVS2 ten-phrase result, but its 97.55% is a character-level score set against earlier phrase accuracies (best 93.6% frontal); every new block had a lip-reading precedent.
- [FastLTS: Non-Autoregressive End-to-End Unconstrained Lip-to-Speech Synthesis](../fastlts-non-autoregressive-end-to-end-unconstrained-lip-to-speech-synthesis/) (2022). Parallel decoder, learned-feature GAN generator and transformer front end are standard; 9.14x mel speedup is real, but evaluation drops the STOI/ESTOI its Lip2Wav baseline reported.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

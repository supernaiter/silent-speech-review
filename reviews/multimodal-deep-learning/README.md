# Multimodal Deep Learning

Jiquan Ngiam, Aditya Khosla, Mingyu Kim, Juhan Nam, Honglak Lee, Andrew Y. Ng · Proceedings of the 28th International Conference on Machine Learning (ICML), Bellevue, 2011, pp. 689–696 · [paper](https://icml.cc/2011/papers/399_icmlpaper.pdf)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Read letters and digits (benchmark corpora) | Benchmark corpora as released |  | ● Standard (AVLetters, CUAVE; extra unlabeled AVLetters2, Stanford and TIMIT data for feature learning.) |
| M02 Teacher signal | Audio as unlabeled reconstruction target for video features | No audio in visual feature training, of 12 earlier | 12 of 7,388 | ▲ Ahead (AVLetters lead over the best earlier result disappears when audio reconstruction is removed (Sec. 4.7); extra unlabeled corpora in feature learning.) |
| M03 Train / calibrate | Sparse RBM pretraining, autoencoder fine-tuning, linear SVM | Supervised HMM or SVM training |  | ● Standard (Selection data for the sparsity target not stated (Sec. 4).) |
| M04 Use-time act | Zero input for absent modality; feature fusion | Test-time stream fusion in HMMs |  | ● Standard (Fusion helps only at 0 dB; shared representation below its own CCA baseline (Table 4).) |
| M05 Sensing | Detector-cropped mouth region; spectrogram | Tracked mouth region |  | ● Standard (Authors concede no pose or perspective correction (Sec. 4.3).) |
| M06 Decoding | Stacked sparse RBM and deep autoencoder features | Hand-engineered visual features, of 12 earlier | 11 of 7,388 | ● Standard (Without the audio cue the learned features stay below local binary patterns (54.2% against 58.85%).) |
| M07 Runtime aids | None (isolated classes) | None |  | – Not applicable (Closed-set classification.) |
| M08 Output | Letter, digit or syllable class | Letter or word class |  | ● Standard (McGurk test uses three syllable classes.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Own odd/even CUAVE speaker split | Per-paper CUAVE splits |  | ● Standard (No fixed CUAVE protocol existed (Sec. 4.2); the split is reused by later deep-learning work.) |
| M12 Evaluation | Accuracy, ± 2 s.d., run count not given | One accuracy per system |  | ● Standard (AVLetters lead exceeds the stated spread; no significance test.) |
| M13 Hardware & limits | Not reported | Not reported |  | ● Standard (Offline benchmark study.) |

</details>

## Verdict

On visual-only AVLetters letter classification (third repetition tested), the video deep autoencoder trained with audio as a reconstruction target reached 64.4% ± 2.4% [[1]](#ref-1) with extra unlabeled audio-visual data from other corpora in feature learning, 5.55 points above the best earlier result, 58.85% with local binary patterns [[2]](#ref-2), [[3]](#ref-3), and today trails CorrRNN's 81.85% under the same split and condition [[4]](#ref-4) [later]<!--calc-->. The lead comes from using audio only during feature learning (ahead): the authors' ablation, trained on the same extra data, falls below the earlier best without it, and none of the 12 earlier recognizers in the Appendix trains visual features this way. Unsupervised deep features by themselves are standard, since the video RBM (54.2%) stays below local binary patterns. Fusion helps only in 0 dB white noise, and the shared representation loses to the authors' own CCA baseline in both directions. On CUAVE there is no shared measure with earlier work (Table 1b); its odd/even speaker split was reused by later deep-learning work [[4]](#ref-4), [[5]](#ref-5).

## Against the field, component by component

### M02 Training-only supervision: audio as a reconstruction target for video features

**Usual approach:** none of the 12 earlier recognizers in the population (Appendix) uses audio to shape visual features; 7 use audio as a second input stream, in training and at test [[6]](#ref-6), [[7]](#ref-7). Outside that population, Yuhas et al. trained a network to predict the auditory signal from video and fused the prediction with noisy audio at test, as the target notes (Sec. 5) [[8]](#ref-8), and EMG recognizers took phone alignments from parallel audio [[9]](#ref-9). Here unlabeled audio is a training-only reconstruction target for visual features used without audio at test.

**State of the art:** CorrRNN (2017) reaches 81.85% on AVLetters and 96.22% on CUAVE with features learned from audio and video and video at training and test, against 64.4% and 68.7% here [[4]](#ref-4) [later].

The 5.55-point margin is more than twice the 2.4-point (2 s.d.) initialization spread; later listings on the same protocol give local binary patterns 58.9 [[3]](#ref-3) and 58.85% [[10]](#ref-10)<!--calc-->. Removing audio reconstruction lowers the result by 14.3% on AVLetters and 7.7% on CUAVE (Sec. 4.7); read as points or as relative loss, 64.4% minus 14.3% lies below 58.85%<!--calc-->. Labels match, but feature learning adds unlabeled AVLetters2, a 23-speaker Stanford set and TIMIT, and AVLetters itself has no raw audio (Sec. 4.2); the no-audio ablation uses the same extra data. Verdict: ahead, by result on the same test split and by the narrower design above.

### M06 Representation: unsupervised deep features with a linear SVM

**Usual approach:** 11 of the 12 earlier recognizers in the population (Appendix) use hand-engineered visual features (eigenlips, DCT, active appearance models, sieves) with HMM or SVM classifiers [[6]](#ref-6), [[7]](#ref-7); the other, cited by the target, is a supervised network on lip pixels [[11]](#ref-11).

**State of the art:** learned deep features are used by 12 of 19 later included works (Appendix); on the target's AVLetters split the best visual-at-test value is CorrRNN's 81.85% (2017) [[4]](#ref-4) [later].

The video RBM reaches 54.2% ± 3.3% on AVLetters and 65.4% on CUAVE (Table 1), and the shallow audio-cued variant loses 5.0% on AVLetters against the deep one (Sec. 4.7). The CUAVE visual-only 68.7% sits inside the 64% to 83% range of earlier values, which use other splits: six test speakers over several splits [[6]](#ref-6) or leave-one-speaker-out over 36 runs [[7]](#ref-7). No earlier recognizer in the population learned features without labels, but the component alone does not beat the earlier best; its contribution is credited under M02. Verdict: standard.

### M04 Use-time action: fusion under noise and a shared representation

**Usual approach:** earlier CUAVE audio-visual systems fuse streams in HMMs and test other noise on their own splits [[7]](#ref-7), [[6]](#ref-6).

**State of the art:** on the target's CUAVE split CorrRNN (2017) reaches 90.88% at 0 dB and 96.11% clean [[4]](#ref-4), and XFlow (2017) 96.9% clean [[5]](#ref-5) [later], against 82.2% and 94.4% here.

Bimodal plus audio-RBM features give 82.2% against 75.8% for audio alone at 0 dB, but 94.4% against 95.8% with clean audio (Table 2). The shared representation scores 30.7% and 24.3% against 57.3% and 91.7% for CCA on RBM features (Table 4), as the authors state (Sec. 4.6). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read letters and digits (benchmark corpora) | Benchmark corpora as released | – | standard |
| M02 Training-only supervision | Audio as unlabeled reconstruction target for video features | No audio in visual feature training, of 12 earlier (12) | 81.85% AVLetters, video at test [[4]](#ref-4) | ahead |
| M03 Training and adaptation | Sparse RBM pretraining, autoencoder fine-tuning, linear SVM | Supervised HMM or SVM training | – | standard |
| M04 Use-time action | Zero input for absent modality; feature fusion | Test-time stream fusion in HMMs | 90.88% CUAVE at 0 dB [[4]](#ref-4) | standard |
| M05 Sensors | Detector-cropped mouth region; spectrogram | Tracked mouth region | – | standard |
| M06 Processing and decoding | Stacked sparse RBM and deep autoencoder features | Hand-engineered visual features, of 12 earlier (11) | 81.85% AVLetters, video at test [[4]](#ref-4) | standard |
| M07 Lexicon and LM | None (isolated classes) | None | – | not applicable |
| M08 Output | Letter, digit or syllable class | Letter or word class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Own odd/even CUAVE speaker split | Per-paper CUAVE splits | – | standard |
| M12 Evaluation | Accuracy, ± 2 s.d., run count not given | One accuracy per system | – | standard |
| M13 Device and cost | Not reported | Not reported | – | standard |

## Where the claims outrun the evidence

- The best-result claim (Abstract) asserts significance over hand-engineered features without a test (Sec. 4.3).
- The ± intervals (Table 1, Table 2) give no run count, so the CUAVE gap between 68.7% ± 1.8% and 65.4% ± 0.6% cannot be weighed against run-to-run variation.
- Ablation losses ("decreased by 7.7%") do not say points or relative (Sec. 4.7).
- The McGurk result (Table 3, 58.7% /da/) gives no SVM split or speaker overlap (Sec. 4.5).

## What the field needs next

- M02: an audio-target ablation with the extra unlabeled corpora held fixed, separating the audio cue from added video.
- M04: shared-representation training that beats CCA on the same CUAVE split, as CorrRNN later reports [[4]](#ref-4).
- M12: repeated runs with a stated count on AVLetters and CUAVE.

## Questions for the authors

- How many initializations and noise draws underlie each ± interval?
- On which data were the sparsity target, PCA whitening and CCA fitted?
- What was the SVM partition in the McGurk experiment?

## Appendix: literature search

**M02, audio-as-training-only-cue-for-visual-speech.** Inclusion rule: speech recognizers reporting results on AVLetters, AVLetters2 or CUAVE, merged by real title, plus every speech decoder the target cites that is in the collection; speaker identification, voice activity detection, tracking, surveys and mention-only works excluded. Candidates: 92 records, 91 studies; 12 prior included (10 with source text), 8 prior excluded, 1 [concurrent] excluded, 19 [later] included, 52 [later] excluded. Component recorded for 31 studies in the collection. Usual design: audio not used to train visual features, 12 of 12 prior (pattern match); audio as a test-time stream 7 of 12. Main-text keyword matches for cross-modal training wording over the 1,108 records first public before 2011 with source text: 0. Read: [[6]](#ref-6), [[7]](#ref-7), [[9]](#ref-9) (prior); [[10]](#ref-10), [[3]](#ref-3), [[4]](#ref-4) (state of the art). Yuhas et al. 1989, cited by the target, is not in the collection and is excluded from the count. Known-item recall 1.0 (3 of 3 cited decoders).

**M06, avletters-cuave-learned-visual-features.** Same inclusion rule and population. Component recorded for 7,345 studies in the collection. Usual design: hand-engineered visual features with HMM or SVM classifiers, 11 of 12 prior (pattern match); supervised network on pixels 1 of 12; unsupervised deep feature learning 0 of 12, and 0 main-text keyword matches (Boltzmann, autoencoder, deep belief) over the 1,108 pre-2011 records. Later included works with learned deep features: 12 of 19. Read: [[6]](#ref-6), [[7]](#ref-7), [[11]](#ref-11) (prior); [[10]](#ref-10), [[4]](#ref-4), [[5]](#ref-5) (state of the art). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Ngiam, J., Khosla, A., Kim, M., Nam, J., Lee, H., Ng, A. Y. “Multimodal Deep Learning.” *Proceedings of the 28th International Conference on Machine Learning (ICML)*, 2011, 689-696. <https://icml.cc/2011/papers/399_icmlpaper.pdf> Target. [wiki: w2076462394-ngiamavsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w2076462394-ngiamavsr/article.md)
2. <a id="ref-2"></a>Zhao, G., Barnard, M., Pietikäinen, M. “Lipreading With Local Spatiotemporal Descriptors.” *IEEE Transactions on Multimedia*, 2009, 11(7), 1254-1265. doi:[10.1109/TMM.2009.2030637](https://doi.org/10.1109/TMM.2009.2030637). Prior; best earlier AVLetters value on the two-repetitions-train protocol, as listed by the target (Table 1a), Mesbah et al. (2019) and Petridis et al. (2019).
3. <a id="ref-3"></a>Petridis, S., Wang, Y., Ma, P., Li, Z., Pantic, M. “End-to-End Visual Speech Recognition for Small-Scale Datasets.” *Pattern Recognition Letters*, 2020, 131, 421-427. doi:[10.1016/j.patrec.2020.01.022](https://doi.org/10.1016/j.patrec.2020.01.022). arXiv:[1904.01954](https://arxiv.org/abs/1904.01954). Later; AVLetters values on the standard protocol. [later] [wiki: arxiv-1904.01954](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1904.01954/article.md)
4. <a id="ref-4"></a>Yang, X., Ramesh, P., Chitta, R., Madhvanath, S., Bernal, E. A., Luo, J. “Deep Multimodal Representation Learning from Temporal Data.” *IEEE Conference on Computer Vision and Pattern Recognition (CVPR)*, 2017, 5066-5074. doi:[10.1109/CVPR.2017.538](https://doi.org/10.1109/CVPR.2017.538). arXiv:[1704.03152](https://arxiv.org/abs/1704.03152). Later; best AVLetters and CUAVE values on the target split. [later] [wiki: arxiv-1704.03152](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1704.03152/article.md)
5. <a id="ref-5"></a>Cangea, C., Veličković, P., Liò, P. “XFlow: Cross-modal Deep Neural Networks for Audiovisual Classification.” *IEEE Transactions on Neural Networks and Learning Systems*, 2020, 31(9), 3711-3720. doi:[10.1109/TNNLS.2019.2945992](https://doi.org/10.1109/TNNLS.2019.2945992). arXiv:[1709.00572](https://arxiv.org/abs/1709.00572). Later; audio-visual results on the target split. [later] [wiki: arxiv-1709.00572](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1709.00572/article.md)
6. <a id="ref-6"></a>Papandreou, G., Katsamanis, A., Pitsikalis, V., Maragos, P. “Adaptive Multimodal Fusion by Uncertainty Compensation With Application to Audiovisual Speech Recognition.” *IEEE Transactions on Audio, Speech, and Language Processing*, 2009, 17(3), 423-435. doi:[10.1109/TASL.2008.2011515](https://doi.org/10.1109/TASL.2008.2011515). Prior; CUAVE audio-visual recognition on its own split. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptive-multimodal-fusion-by-uncertainty-compensation-with-application-to-audiovisual-speech-recogn) [wiki: doi-10.1109-tasl.2008.2011515](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tasl.2008.2011515/article.md)
7. <a id="ref-7"></a>Gurban, M., Thiran, J. “Information Theoretic Feature Extraction for Audio-Visual Speech Recognition.” *IEEE Transactions on Signal Processing*, 2009, 57(12), 4765-4776. doi:[10.1109/TSP.2009.2026513](https://doi.org/10.1109/TSP.2009.2026513). Prior; CUAVE leave-one-speaker-out with babble noise. [wiki: doi-10.1109-tsp.2009.2026513](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tsp.2009.2026513/article.md)
8. <a id="ref-8"></a>Yuhas, B. P., Goldstein, M. H., Sejnowski, T. J. “Integration of acoustic and visual speech signals using neural networks.” *IEEE Communications Magazine*, 1989, 27(11), 65-71. doi:[10.1109/35.41402](https://doi.org/10.1109/35.41402). Prior, cited by the target (Sec. 5); video-to-audio prediction fused with noisy audio at test.
9. <a id="ref-9"></a>Janke, M., Wand, M., Schultz, T. “Impact of Lack of Acoustic Feedback in EMG-based Silent Speech Recognition.” *Proc. Interspeech 2010*, 2010, 2686-2689. doi:[10.21437/Interspeech.2010-712](https://doi.org/10.21437/Interspeech.2010-712). Prior; training-only use of parallel audio for EMG alignments. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/impact-of-lack-of-acoustic-feedback-in-emg-based-silent-speech-recognition) [wiki: isca-janke10-emgfeedback](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-janke10-emgfeedback/article.md)
10. <a id="ref-10"></a>Mesbah, A., Berrahou, A., Hammouchi, H., Berbia, H., Qjidaa, H., Daoudi, M. “Lip Reading with Hahn Convolutional Neural Networks.” *Image and Vision Computing*, 2019, 88, 76-83. doi:[10.1016/j.imavis.2019.04.010](https://doi.org/10.1016/j.imavis.2019.04.010). Later; AVLetters on the same two-repetition split. [later] [wiki: w3082193865-hahncnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/w3082193865-hahncnn/article.md)
11. <a id="ref-11"></a>Duchnowski, P., Meier, U., Waibel, A. “See me, hear me: integrating automatic speech recognition and lip-reading.” *Proc. ICSLP 1994*, 1994. doi:[10.21437/ICSLP.1994-139](https://doi.org/10.21437/ICSLP.1994-139). Prior; supervised network on lip pixels, cited by the target. [wiki: isca-duchnowski94_icslp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-duchnowski94_icslp/article.md)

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
- [`process/claims.md`](process/claims.md): claim table of the published review
- [`components/M02/audio-as-training-only-cue-for-visual-speech.csv`](../../components/M02/audio-as-training-only-cue-for-visual-speech.csv): M02 topic "audio-as-training-only-cue-for-visual-speech", every candidate paper with its decision (31 slot-filled, 91 pattern match, usual design in 12, 5 read in full)
- [`components/M06/avletters-cuave-learned-visual-features.csv`](../../components/M06/avletters-cuave-learned-visual-features.csv): M06 topic "avletters-cuave-learned-visual-features", every candidate paper with its decision (7345 slot-filled, 91 pattern match, usual design in 11, 6 read in full)


## More reviews in Other sensors

- [Structured neuronal encoding and decoding of human speech features](../structured-neuronal-encoding-and-decoding-of-human-speech-features/) (2012). Single units from STG and rAC/MOF and a sparse linear decoder are standard; the 93% vowel accuracy pools 606 units over 11 patients, behind per-patient decoding.
- [Conversion from Facial Myoelectric Signals to Speech: A Unit Selection Approach](../conversion-from-facial-myoelectric-signals-to-speech-a-unit-selection-approach/) (2014). Level with the group's earlier Gaussian mapping on two shared sessions (5.75/5.19 vs 5.92/5.6 dB), on 20 and 13 utterances that also set the unit settings; claimed naturalness gain unmeasured.
- [Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory](../articulatory-to-speech-conversion-using-bi-directional-long-short-term-memory/) (2018). No matched benchmark at the time: 30.1% listener WER from EMA alone on the full mngu0 split; predicting F0 and voicing from articulation predates it, and its superiority claims rest on other data.
- [An epidermal sEMG tattoo-like patch as a new human-machine interface for patients with loss of voice](../an-epidermal-semg-tattoo-like-patch-as-a-new-human-machine-interface-for-patients-with-loss-of-voice/) (2020). Below the best earlier EMG result (89-92% on 5-6 commands vs 95.5% on 10 digits with 3 channels, 2005); the skin patch repeats the group's 2019 design; one tester, no voice-loss patient.
- [Ultrasound-based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis](../ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis/) (2020). Decoding, output standard: mel + pretrained WaveGlow is new to ultrasound but predates it from ECoG; 0.10 dB MCD gain, vocoder not isolated; evaluation behind: no intelligibility test.
- [Force-induced ion generation in zwitterionic hydrogels for a sensitive silent-speech sensor](../force-induced-ion-generation-in-zwitterionic-hydrogels-for-a-sensitive-silent-speech-sensor/) (2023). No matched prior: 95% on 26 Morse-coded letters is a two-pulse switch task, not speech, with its test cohort unstated; the hydrogel's fivefold sensitivity is never tested in recognition.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

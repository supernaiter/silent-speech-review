# Vocoder-Based Speech Synthesis from Silent Videos

Daniel Michelsanti, Olga Slizovskaia, Gloria Haro, Emilia Gómez, Zheng-Hua Tan, Jesper Jensen. Interspeech 2020 (arXiv April 2020). [DOI](https://doi.org/10.21437/Interspeech.2020-1026) · [arXiv:2004.02541](https://arxiv.org/abs/2004.02541)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | No user training action; GRID read sentences | Reading tasks |  | ● Standard (Unchanged.) |
| M02 Teacher signal | CTC character head trained with the vocoder-feature decoders | Acoustic targets only (text loss in 0 of 10 earlier video synthesizers) |  | ● Standard (Multi-task idea of a 2018 ultrasound system (HMM states); adds transcripts; ESTOI +0.007 to +0.013, no repeated runs reported.) |
| M03 Train / calibrate | Joint end-to-end training per split; best validation PESQ checkpoint | Per-corpus training |  | ● Standard (Unchanged; no seeds or repeated runs.) |
| M04 Use-time act | Voiced read speech, video alone at test | Voiced articulation |  | ● Standard (Unchanged.) |
| M05 Sensing | Frontal video, aligned face (128x96) or its lower half, 7 frames | Mouth or face crop from video |  | ● Standard (Mouth suffices on seen speakers.) |
| M06 Decoding | GAN's encoder; WORLD-feature decoders (envelope, aperiodicity, F0, voicing) | Parametric vocoder features | 5 of 10 | ▲ Ahead (By result on seen GRID speakers: ESTOI 0.448 without the text head against 0.329; WER lead depends on the scorer; not ahead on unseen speakers.) |
| M07 Runtime aids | None; best-path CTC decoding | No language model |  | ● Standard (Unchanged.) |
| M08 Output | Waveform in the seen speakers' voices plus character text | Synthesized audio |  | ● Standard (Text output is a by-product of the PESQ-selected model.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | GRID: four seen speakers pooled 90/5/5; 15/7/10 unseen-speaker split | Within-corpus splits |  | ● Standard (Utterance split and seed not stated.) |
| M12 Evaluation | PESQ, ESTOI; WER of the CTC head, not of the speech | Objective scores, no repeated runs |  | ● Standard (No ASR on synthesized speech, no chance level, no spread.) |
| M13 Hardware & limits | Real time claimed; no latency or hardware | Laboratory or benchmark only |  | ✕ Not reported (Real-time claim unquantified.) |

</details>

## Verdict

At first public (April 2020) [[1]](#ref-1) had the highest ESTOI on the four seen GRID speakers, 0.448 without its text head and 0.455 with it against 0.329 for the 2019 GAN [[2]](#ref-2) (Table 3). Its word error rate (WER) lead depends on the scorer (9.29% against 19.94% [[3]](#ref-3), 22.14% against 21.11% [[4]](#ref-4)); today the best on the same data is 4.07% [[4]](#ref-4), 3.67% with extra audio pre-training [[5]](#ref-5). On unseen speakers it was not ahead: ESTOI rose (0.227 against 0.198), but both re-scorings give it a higher WER than the GAN. The output route (M06) is ahead by result on seen speakers, not by design: the encoder follows the GAN's, and parametric vocoder features were the commonest route of the time. The CTC text head (M02) is standard: it follows a 2018 ultrasound multi-task design [[6]](#ref-6) and moves ESTOI by 0.007 to 0.013 with no repeated runs reported<!--calc-->. The weakest claim is joint recognition: the reported WER comes from the text head of a PESQ-selected model, not from the speech.

## Against the field, component by component

### M06 Processing and decoding: WORLD-feature output route

**Usual approach:** Of 10 classified earlier video-to-speech synthesizers (Appendix), 5 predict parametric vocoder features (STRAIGHT or LPC), 4 a spectrogram and 1 [[2]](#ref-2) the waveform; neural vocoders came later (49 of 165 studies of all years). The paper keeps the GAN's encoder (Sec. 2.3) and outputs WORLD features with F0, aperiodicity and voicing (Sec. 1), a set from the authors' own audio work (Sec. 2.2).

**State of the art:** On the four seen GRID speakers under one recognizer, 4.07% WER for an end-to-end GAN of 2021 trained on the same paired data [[4]](#ref-4) and 3.67% (2023) with about 3,500 hours of extra audio pre-training [[5]](#ref-5), against 9.29% [[3]](#ref-3); on unseen speakers 16.05% against 38.15% (Table VII).

Label-matched, the lead holds: without the text head, trained like the GAN on paired audio and video alone, ESTOI is 0.448 against 0.329 (Table 3), 36% higher<!--calc-->. No run spread is reported for either system, but the 0.119 gap is far above the 0.016 range among the four configurations (Table 3), and the lead survives an independent re-scoring (Table IV of [[3]](#ref-3))<!--calc-->. No label-matched WER exists: the released samples (ESTOI 0.455) come from the model trained with transcripts. The strongest earlier counterexample [[7]](#ref-7), on GRID speakers 1 to 4 (three shared) with an 80/20 split, reaches 0.462 on two speakers but averages 0.385<!--calc-->. With the GAN's encoder and preprocessing (Sec. 2.2), the gain sits mainly in the output route, though no variant isolates it. Verdict: ahead, by result on the matched seen-speaker condition.

### M02 Training-only supervision: auxiliary CTC text loss

**Usual approach:** None of the 10 earlier video-to-speech synthesizers puts a text loss on a shared encoder (Appendix); across signals one earlier synthesizer does, an ultrasound network with HMM-state and vocoder targets, about 7% relative error reduction in both tasks [[6]](#ref-6). The paper moves this design to video with a CTC loss (Table 1) and does not cite it.

**State of the art:** In a 2023 lip-to-speech system on LRS2, removing the feature-level CTC loss raises ASR WER from 60.54% to 84.27% (Table 1 of [[8]](#ref-8), [later]), a 28% relative reduction<!--calc-->; only the CTC row uses transcripts.

Here the text head adds 0.007 and 0.008 ESTOI on seen and 0.013 and 0.008 on unseen speakers (Table 3), 1.6% to 6.1% relative<!--calc-->. The sides are not label-matched: the head brings transcripts. All eight PESQ and ESTOI deltas share a sign across inputs and splits (Table 3), but with no repeated runs reported, deltas this small cannot be separated from run-to-run variation and do not carry the authors' statement that the text decoder benefits reconstruction (Sec. 3.2). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | No user training action; GRID read sentences | Reading tasks | – | standard |
| M02 Training-only supervision | CTC character head trained with the vocoder-feature decoders | Acoustic targets only (text loss in 0 of 10 earlier video synthesizers) | – | standard |
| M03 Training and adaptation | Joint end-to-end training per split; best validation PESQ checkpoint | Per-corpus training | – | standard |
| M04 Use-time action | Voiced read speech, video alone at test | Voiced articulation | – | standard |
| M05 Sensors | Frontal video, aligned face (128x96) or its lower half, 7 frames | Mouth or face crop from video | – | standard |
| M06 Processing and decoding | GAN's encoder; WORLD-feature decoders (envelope, aperiodicity, F0, voicing) | Parametric vocoder features (5) | WER 4.07% [[4]](#ref-4) (3.67% with extra pre-training [[5]](#ref-5)) against 9.29%, GRID seen, one recognizer | ahead |
| M07 Lexicon and LM | None; best-path CTC decoding | No language model | – | standard |
| M08 Output | Waveform in the seen speakers' voices plus character text | Synthesized audio | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | GRID: four seen speakers pooled 90/5/5; 15/7/10 unseen-speaker split | Within-corpus splits | – | standard |
| M12 Evaluation | PESQ, ESTOI; WER of the CTC head, not of the speech | Objective scores, no repeated runs | – | standard |
| M13 Device and cost | Real time claimed; no latency or hardware | Laboratory or benchmark only | – | not reported |

## Where the claims outrun the evidence

- "Simultaneously reconstruct and recognise" (Abstract): the WER (Table 3) is best-path CTC decoding of the text head (Sec. 2.4), not ASR on the audio, unlike the 26.6% ASR WER of [[2]](#ref-2).
- The checkpoint is chosen by validation PESQ (Table 1), which the authors concede favours reconstruction over recognition on unseen speakers (Sec. 3.2).
- "Improvement over existing video-to-speech approaches" (Abstract): the authors themselves call the unseen-speaker ESTOI gain slight and PESQ similar (Sec. 3.2); both re-scorings give the GAN the lower unseen-speaker WER (32.76% against 38.15% [[3]](#ref-3); 37.10% against 55.23% [[4]](#ref-4)).
- "Real time" (Abstract) rests on no latency or hardware figure in Sec. 2 or Sec. 3.

## What the field needs next

- M06: WORLD features against a mel-spectrogram and neural vocoder behind one fixed encoder, seen and unseen speakers.
- M02: with and without the CTC loss, three or more seeds, ASR WER on the speech, GRID and an open-vocabulary corpus.
- M12: one ASR scorer and one PESQ implementation for all systems, plus a WER chance level for the six-word GRID grammar (Sec. 2.1).

## Questions for the authors

- Which utterances, drawn with which seed, form the seen-speaker 5% test set?

## Appendix: literature search

Target first public 2020-04 (arXiv 2004.02541 v1); prior means first public before 2019-10, [concurrent] 2019-10 to 2020-10, [later] after 2020-10; versions merged by title. Re-scored values use one GRID recognizer on each system's released test samples ([[3]](#ref-3), [[5]](#ref-5)) or one GRID recognizer on the authors' own samples ([[4]](#ref-4); 4.23% on real audio); Lip2Wav is scored with a commercial recognizer.

- M06 video-to-speech-acoustic-route-and-grid-result (prior-time classification for this review; all-years counts from the video-to-speech-synthesis topic table, which points to it). Inclusion rule: video-to-speech synthesizers (speech generated from lip or face video alone at test) among the keyword-matched studies of the video-to-speech topic, classified in the text by acoustic route (parametric vocoder features, spectrogram with a separate inversion, direct waveform, neural vocoder); audio input at test, face or lip generation, other sensors, text-driven synthesis and surveys excluded; versions once. Counts: slot-filled 7,345 and keyword matches 165 unique studies (187 entries, each decided: 109 excluded, 78 included); across all years neural vocoder 49, parametric vocoder 41, Griffin-Lim 16, auditory spectrogram 3 (keyword matches, main text). Prior: 11 synthesizers, 10 classified (Le Cornu and Milner 2015 and 2017, Vid2Speech, [[7]](#ref-7), Lip2AudSpec, Kumar et al. 2018, Lipper, [[2]](#ref-2), Hush-Hush Speak, LipSound); MyLipper (2018), cited by the target, not in the collection, unclassified. Acoustic route, confirmed: parametric vocoder 5 of 10 (STRAIGHT 2, LPC or LSP 3), spectrogram 4, direct waveform 1, neural vocoder 0. Same-group priors: the authors' vocoder-feature prediction for singing (2017, 2019; target refs. 27 and 28), excluded as audio or score input. [Concurrent]: [[9]](#ref-9). Known-item recall 1.0 (9 of the 10 earlier synthesizers the target cites; MyLipper not in the collection). Read in full: [[2]](#ref-2), [[7]](#ref-7), [[9]](#ref-9), [[4]](#ref-4), [[3]](#ref-3), [[5]](#ref-5).
- M02 auxiliary-phoneme-loss-in-speech-synthesis (topic table). Inclusion rule: speech synthesis from a non-acoustic signal (EMG, ultrasound, articulography, video, neural) whose training adds a phoneme, phone-state, CTC or text classification loss on a shared encoder; recognition-only models, recognize-then-TTS systems and regression-only auxiliary targets excluded; versions counted once. Counts: slot-filled 31 and keyword matches 34 unique studies of all years, 10 of them synthesis studies with such a loss. At the target's time: 6 prior keyword-matched studies, 1 synthesizer with an auxiliary unit loss ([[6]](#ref-6)), the rest recognition or corpora; 0 of the 10 prior video-to-speech synthesizers of the M06 topic (LipSound's CTC lip reader is a second stage on generated spectrograms; Kumar et al. 2018 train their text classifier separately). Known-item recall 1.0 (2 of 2 known papers, counted per paper). Read in full: [[6]](#ref-6), [[8]](#ref-8) [later].

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Michelsanti, D., Slizovskaia, O., Haro, G., Gómez, E., Tan, Z., Jensen, J. “Vocoder-Based Speech Synthesis from Silent Videos.” *Proc. Interspeech 2020*, 2020, 3530-3534. doi:[10.21437/Interspeech.2020-1026](https://doi.org/10.21437/Interspeech.2020-1026). arXiv:[2004.02541](https://arxiv.org/abs/2004.02541). Target. Read as the Interspeech 2020 proceedings version. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vocoder-based-speech-synthesis-from-silent-videos) [wiki: isca-michelsanti20-vid2voc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20-vid2voc/article.md) [wiki: isca-michelsanti20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20_interspeech/article.md)
2. <a id="ref-2"></a>Vougioukas, K., Ma, P., Petridis, S., Pantic, M. “Video-Driven Speech Reconstruction using Generative Adversarial Networks.” *Interspeech 2019*, 2019, 4125-4129. doi:[10.21437/Interspeech.2019-1445](https://doi.org/10.21437/Interspeech.2019-1445). arXiv:[1906.06301](https://arxiv.org/abs/1906.06301). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/video-driven-speech-reconstruction-using-generative-adversarial-networks) [wiki: isca-vougioukas19_ganv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vougioukas19_ganv2s/article.md)
3. <a id="ref-3"></a>Kefalas, T., Panagakis, Y., Pantic, M. “Large-scale unsupervised audio pre-training for video-to-speech synthesis.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 2255-2268. doi:[10.1109/TASLP.2024.3382500](https://doi.org/10.1109/TASLP.2024.3382500). arXiv:[2306.15464](https://arxiv.org/abs/2306.15464). Read as arXiv:2306.15464 v1; journal version cited. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-unsupervised-audio-pre-training-for-video-to-speech-synthesis) [wiki: arxiv-2306.15464-v2apretrain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.15464-v2apretrain/article.md)
4. <a id="ref-4"></a>Mira, R., Vougioukas, K., Ma, P., Petridis, S., Schuller, B. W., Pantic, M. “End-to-End Video-To-Speech Synthesis using Generative Adversarial Networks.” *IEEE Transactions on Cybernetics*, 2023, 53(6), 3454-3466. doi:[10.1109/TCYB.2022.3162495](https://doi.org/10.1109/TCYB.2022.3162495). arXiv:[2104.13332](https://arxiv.org/abs/2104.13332). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-video-to-speech-synthesis-using-generative-adversarial-networks) [wiki: arxiv-2104.13332](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.13332/article.md)
5. <a id="ref-5"></a>Kefalas, T., Panagakis, Y., Pantic, M. “Audio-visual video-to-speech synthesis with synthesized input audio.” *arXiv preprint*, 2023. arXiv:[2307.16584](https://arxiv.org/abs/2307.16584). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-video-to-speech-synthesis-with-synthesized-input-audio) [wiki: arxiv-2307.16584-av2acascade](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.16584-av2acascade/article.md)
6. <a id="ref-6"></a>Tóth, L., Gosztolya, G., Grósz, T., Markó, A., Csapó, T. G. “Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces.” *Proc. Interspeech 2018*, 2018, 3172–3176. doi:[10.21437/Interspeech.2018-1078](https://doi.org/10.21437/Interspeech.2018-1078). [wiki: isca-toth18-multitask](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth18-multitask/article.md) [wiki: isca-toth18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth18_interspeech/article.md) [wiki: isca-toth18_mtlussi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth18_mtlussi/article.md)
7. <a id="ref-7"></a>Ephrat, A., Halperin, T., Peleg, S. “Improved Speech Reconstruction from Silent Video.” *2017 IEEE International Conference on Computer Vision Workshops (ICCVW)*, 2017, 455-462. doi:[10.1109/ICCVW.2017.61](https://doi.org/10.1109/ICCVW.2017.61). arXiv:[1708.01204](https://arxiv.org/abs/1708.01204). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improved-speech-reconstruction-from-silent-video) [wiki: arxiv-1708.01204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01204/article.md)
8. <a id="ref-8"></a>Kim, M., Hong, J., Ro, Y. M. “Lip-to-Speech Synthesis in the Wild with Multi-task Learning.” *2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10095582](https://doi.org/10.1109/ICASSP49357.2023.10095582). arXiv:[2302.08841](https://arxiv.org/abs/2302.08841). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-in-the-wild-with-multi-task-learning) [wiki: arxiv-2302.08841](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08841/article.md)
9. <a id="ref-9"></a>Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. V. “Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2020, 13793-13802. doi:[10.1109/CVPR42600.2020.01381](https://doi.org/10.1109/CVPR42600.2020.01381). arXiv:[2005.08209](https://arxiv.org/abs/2005.08209). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis) [wiki: arxiv-2005.08209](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.08209/article.md) [wiki: cvf-prajwal20-lip2wav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-prajwal20-lip2wav/article.md)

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
- [`components/M02/auxiliary-phoneme-loss-in-speech-synthesis.csv`](../../components/M02/auxiliary-phoneme-loss-in-speech-synthesis.csv): M02 topic "auxiliary-phoneme-loss-in-speech-synthesis", every candidate paper with its decision (31 slot-filled, 34 pattern match, usual design in 10, 3 read in full)
- [`components/M06/video-to-speech-acoustic-route-and-grid-result.csv`](../../components/M06/video-to-speech-acoustic-route-and-grid-result.csv): M06 topic "video-to-speech-acoustic-route-and-grid-result", every candidate paper with its decision (7345 slot-filled, 165 pattern match, usual design in 5, 7 read in full)
- [`components/M06/video-to-speech-synthesis.csv`](../../components/M06/video-to-speech-synthesis.csv): M06 topic "video-to-speech-synthesis", every candidate paper with its decision (7345 slot-filled, 165 pattern match, usual design in 49, 3 read in full)


## More reviews in Lip & face video

- [ASR is all you need: cross-modal distillation for lip reading](../asr-is-all-you-need-cross-modal-distillation-for-lip-reading/) (2020). ASR-teacher labels replaced transcribed-data alignment targets; standard: LRS2 parity holds, but effects differ across datasets, one WER each, and distillation is not isolated.
- [Audio-visual Multi-channel Recognition of Overlapped Speech](../audio-visual-multi-channel-recognition-of-overlapped-speech/) (2020). First to train a lip-steered microphone-array front end jointly with a lip-fed recognizer: 16.85% vs 39.07% WER on replayed two-talker speech; video in the recognizer alone gives most of that gain.
- [Audio-Visual Recognition of Overlapped Speech for the LRS2 Dataset](../audio-visual-recognition-of-overlapped-speech-for-the-lrs2-dataset/) (2020). Gated AV fusion for overlapped speech is standard: AV-driven fusion weights (2006) and mixture recognition with lips (2016) came first; 15.20% to 10.31% WER, no seeds; test interferers unstated.
- [Can We Read Speech Beyond the Lips? Rethinking RoI Selection for Deep Visual Speech Recognition](../can-we-read-speech-beyond-the-lips-rethinking-roi-selection-for-deep-visual-speech-recognition/) (2020). Face Cutout is ahead but untested on mouth crops; the face RoI is standard, as face and mouth were compared before; the GRID 2.9% claim relies on an LM.
- [Deformation Flow Based Two-Stream Network for Lip Reading](../deformation-flow-based-two-stream-network-for-lip-reading/) (2020). Learned deformation-flow stream and two-way distillation: standard; flow ties PWC-Net in a like pipeline; 0.06-point LRW margin omits a prior 84.33%; LRW-1000 +3.74.
- [Disentangling Homophemes in Lip Reading using Perplexity Analysis](../disentangling-homophemes-in-lip-reading-using-perplexity-analysis/) (2020). First pre-trained language model as a lip-reading word stage, but tested only on perfect visemes from transcripts (18.0% LRS2 WER); no bigram baseline, and a later GRU halves the error.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

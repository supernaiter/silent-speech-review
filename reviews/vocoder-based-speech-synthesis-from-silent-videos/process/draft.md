# Vocoder-Based Speech Synthesis from Silent Videos

Daniel Michelsanti, Olga Slizovskaia, Gloria Haro, Emilia Gómez, Zheng-Hua Tan, Jesper Jensen. Interspeech 2020 (arXiv April 2020). [DOI](https://doi.org/10.21437/Interspeech.2020-1026) · [arXiv:2004.02541](https://arxiv.org/abs/2004.02541)

## Verdict

At first public (April 2020) [[1]](#ref-1) was the best video-to-speech system on the four seen GRID speakers: ESTOI 0.455 against 0.329 for the 2019 GAN [[2]](#ref-2) (Table 3), and 9.29% against 19.94% word error rate (WER) under one later recognizer [[3]](#ref-3); today the best is 3.67% [[4]](#ref-4). On unseen speakers it was not ahead: ESTOI rose (0.227 against 0.198), but under that recognizer its WER is higher (38.15% against 32.76%) [[3]](#ref-3). The network and WORLD-feature route (M06) is ahead by result on seen speakers, not by design: parametric vocoder features were the commonest route of the time. The CTC text head (M02) is standard: it follows a 2018 ultrasound multi-task design [[5]](#ref-5) and moves ESTOI by 0.007 to 0.013 in a lone run per configuration. The weakest claim is joint recognition: the 15.1% and 51.6% WER come from the text head of a PESQ-selected model, not from the speech.

## Against the field, component by component

### M06 Processing and decoding: WORLD features from a video network

**Usual approach:** Of 10 classified earlier video-to-speech synthesizers (Appendix), 5 predict parametric vocoder features (STRAIGHT or LPC), 4 a spectrogram and 1 [[2]](#ref-2) the waveform; neural vocoders, named by 49 of 165 studies of all years, came later. The paper stays parametric and adds F0, aperiodicity and voicing to the envelope (Sec. 1).

**State of the art:** On the four seen GRID speakers under one recognizer, 3.67% WER from an audio-visual cascade with about 3,500 hours of audio pre-training (Table III of [[4]](#ref-4), [later]) against 9.29%; on unseen speakers 16.05% for an end-to-end GAN of 2022 against 38.15% (Table VII of [[3]](#ref-3)).

On the matched condition the lead is large, ESTOI 0.455 against 0.329, 38% higher<!--calc-->, and the variant without the text head, trained like the GAN on paired audio and video alone, still reaches 0.448 (Table 3), so extra labels do not carry it. Re-scoring the released samples [[3]](#ref-3) reproduces both ESTOI values and halves the WER (Table IV); PESQ falls for both (1.61 and 1.47 against 1.90 and 1.71) but keeps its order. The strongest earlier counterexample, a 2017 spectrogram system on other GRID speakers with an 80/20 split [[6]](#ref-6), reaches ESTOI 0.462 on single speakers but averages 0.385<!--calc-->. On unseen speakers PESQ ties (1.19 to 1.25 against 1.24, Table 3) and ESTOI rises, but the re-scored WER is worse. Whether the WORLD targets or the encoder carry the gain is untested: every variant in Table 3 keeps the same targets. Verdict: ahead, by result on the matched seen-speaker condition.

### M02 Training-only supervision: auxiliary CTC text loss

**Usual approach:** Synthesizers from non-acoustic signals train on acoustic targets; 10 synthesis studies add a phoneme, phone-state or CTC loss (Appendix). The closest earlier design trains HMM-state and vocoder targets on one ultrasound network, about 7% relative error reduction in both tasks [[5]](#ref-5); the paper moves it to video with a CTC loss (Table 1) and does not cite it.

**State of the art:** In a 2023 lip-to-speech system on LRS2, removing the feature-level CTC loss raises ASR WER from 60.54% to 84.27% (Table 1 of [[7]](#ref-7), [later]), a 28% relative reduction on the synthesized speech<!--calc-->; only the CTC row uses transcripts.

Here the text head adds 0.007 and 0.008 ESTOI on seen speakers (Table 3), 1.6% and 1.8% relative, and 0.013 and 0.008 on unseen speakers, 6.1% and 4.0%<!--calc-->. The sides are not label-matched: the head brings transcripts. Each is a lone run with the checkpoint chosen by validation PESQ (Table 1), too small to carry the authors' statement that the text decoder benefits reconstruction (Sec. 3.2). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | No user training action; GRID read sentences | Reading tasks | – | standard |
| M02 Training-only supervision | CTC character head trained with the vocoder-feature decoders | Acoustic targets only (text loss in 10 synthesis studies) | – | standard |
| M03 Training and adaptation | Joint end-to-end training per split; best validation PESQ checkpoint | Per-corpus training | – | standard |
| M04 Use-time action | Voiced read speech, video alone at test | Voiced articulation | – | standard |
| M05 Sensors | Frontal video, aligned face (128x96) or its lower half, 7 frames | Mouth or face crop from video | – | standard |
| M06 Processing and decoding | WORLD features: spectral envelope, aperiodicity, F0, voicing | Parametric vocoder features (5) | WER 3.67% [[4]](#ref-4) against 9.29%, GRID seen speakers, one recognizer | ahead |
| M07 Lexicon and LM | None; best-path CTC decoding | No language model | – | standard |
| M08 Output | Waveform in the seen speakers' voices plus character text | Synthesized audio | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | GRID: four seen speakers pooled 90/5/5; 15/7/10 unseen-speaker split | Within-corpus splits | – | standard |
| M12 Evaluation | PESQ, ESTOI; WER of the CTC head, not of the speech | Objective scores, a lone run | – | standard |
| M13 Device and cost | Real time claimed; no latency or hardware | Laboratory or benchmark only | – | not reported |

## Where the claims outrun the evidence

- "Simultaneously reconstruct and recognise" (Abstract): the WER (Table 3) is best-path CTC decoding of the text head (Sec. 2.4), not ASR on the audio, unlike the 26.6% ASR WER of [[2]](#ref-2).
- The checkpoint is chosen by validation PESQ (Table 1), which the authors concede favours reconstruction over recognition on unseen speakers (69.3% against 51.6% WER, Sec. 3.2).
- "Improvement over existing video-to-speech approaches" (Abstract) holds for seen speakers only; on unseen ones the GAN's speech has the lower WER under one recognizer [[3]](#ref-3).
- "Real time" (Abstract) rests on no latency or hardware figure in Sec. 2 or Sec. 3.
- No WER chance level is given for the six-word grammar (Sec. 2.1), so 51.6% has no floor.

## What the field needs next

- M06: WORLD features against a mel-spectrogram and neural vocoder behind one fixed visual encoder, on seen and unseen speakers.
- M02: the model with and without the CTC loss, three or more seeds, scored by ASR WER on the speech, on GRID and an open-vocabulary corpus.
- M12: one ASR scorer and one PESQ implementation for all systems, plus a GRID chance level.

## Questions for the authors

- Which utterances, drawn with which seed, form the seen-speaker 5% test set?
- What ASR WER does the synthesized speech reach with and without the text head?

## Appendix: literature search

Target first public 2020-04 (arXiv 2004.02541 v1); prior means first public before 2019-10, [concurrent] 2019-10 to 2020-10, [later] after 2020-10; versions merged by title. Re-scored values use one GRID recognizer on each system's released test samples [[3]](#ref-3), [[4]](#ref-4); Lip2Wav is scored with a commercial recognizer.

- M06 video-to-speech-acoustic-route-and-grid-result. Inclusion rule: video-to-speech synthesizers (speech generated from lip or face video alone at test) among the keyword-matched studies of the video-to-speech topic, classified in the text by acoustic route (parametric vocoder features, spectrogram with a separate inversion, direct waveform, neural vocoder); audio input at test, face or lip generation, other sensors, text-driven synthesis and surveys excluded; versions once. Counts: slot-filled 7,345 and keyword matches 165 unique studies; across all years neural vocoder 49, parametric vocoder 41, Griffin-Lim 16, auditory spectrogram 3 (keyword matches, main text). Prior: 11 synthesizers, 10 classified (Le Cornu and Milner 2015 and 2017, Vid2Speech, [[6]](#ref-6), Lip2AudSpec, Kumar et al. 2018, Lipper, [[2]](#ref-2), Hush-Hush Speak, LipSound); MyLipper (2018), cited by the target, unclassified. Acoustic route, confirmed: parametric vocoder 5 of 10 (STRAIGHT 2, LPC or LSP 3), spectrogram 4, direct waveform 1, neural vocoder 0. [Concurrent]: [[8]](#ref-8). Known-item recall 1.0 (9 of 9 earlier synthesizers cited by the target). Read in full: [[2]](#ref-2), [[6]](#ref-6), [[8]](#ref-8), [[3]](#ref-3), [[4]](#ref-4).
- M02 auxiliary-phoneme-loss-in-speech-synthesis (topic table). Inclusion rule: speech synthesis from a non-acoustic signal (EMG, ultrasound, articulography, video, neural) whose training adds a phoneme, phone-state, CTC or text classification loss on a shared encoder; recognition-only models, recognize-then-TTS systems and regression-only auxiliary targets excluded; versions counted once. Counts: slot-filled 31 and keyword matches 34 unique studies; an auxiliary phoneme, phone-state or CTC loss in 10 synthesis studies (keyword matches). Known-item recall 1.0 (2 of 2 known papers, counted per paper). Read in full: [[5]](#ref-5), [[7]](#ref-7) [later].

## References

Numbered by first citation. BibTeX in the same order and keys: [vocoder-based-speech-synthesis-from-silent-videos.bib](vocoder-based-speech-synthesis-from-silent-videos.bib).

1. <a id="ref-1"></a>Michelsanti, D., Slizovskaia, O., Haro, G., Gómez, E., Tan, Z., Jensen, J. “Vocoder-Based Speech Synthesis from Silent Videos.” *Proc. Interspeech 2020*, 2020, 3530-3534. doi:[10.21437/Interspeech.2020-1026](https://doi.org/10.21437/Interspeech.2020-1026). arXiv:[2004.02541](https://arxiv.org/abs/2004.02541). Target. Read as the Interspeech 2020 proceedings version. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/vocoder-based-speech-synthesis-from-silent-videos) [wiki: isca-michelsanti20-vid2voc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20-vid2voc/article.md) [wiki: isca-michelsanti20_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-michelsanti20_interspeech/article.md)
2. <a id="ref-2"></a>Vougioukas, K., Ma, P., Petridis, S., Pantic, M. “Video-Driven Speech Reconstruction using Generative Adversarial Networks.” *Interspeech 2019*, 2019. doi:[10.21437/Interspeech.2019-1445](https://doi.org/10.21437/Interspeech.2019-1445). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/video-driven-speech-reconstruction-using-generative-adversarial-networks) [wiki: isca-vougioukas19_ganv2s](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-vougioukas19_ganv2s/article.md)
3. <a id="ref-3"></a>Kefalas, T., Panagakis, Y., Pantic, M. “Large-scale unsupervised audio pre-training for video-to-speech synthesis.” *IEEE/ACM Transactions on Audio, Speech, and Language Processing*, 2024, 32, 2255-2268. doi:[10.1109/TASLP.2024.3382500](https://doi.org/10.1109/TASLP.2024.3382500). arXiv:[2306.15464](https://arxiv.org/abs/2306.15464). Read as arXiv:2306.15464 v1; journal version cited. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-unsupervised-audio-pre-training-for-video-to-speech-synthesis) [wiki: arxiv-2306.15464-v2apretrain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.15464-v2apretrain/article.md)
4. <a id="ref-4"></a>Kefalas, T., Panagakis, Y., Pantic, M. “Audio-visual video-to-speech synthesis with synthesized input audio.” *arXiv preprint*, 2023. arXiv:[2307.16584](https://arxiv.org/abs/2307.16584). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-video-to-speech-synthesis-with-synthesized-input-audio) [wiki: arxiv-2307.16584-av2acascade](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.16584-av2acascade/article.md)
5. <a id="ref-5"></a>Tóth, L., Gosztolya, G., Grósz, T., Markó, A., Csapó, T. G. “Multi-Task Learning of Speech Recognition and Speech Synthesis Parameters for Ultrasound-based Silent Speech Interfaces.” *Proc. Interspeech 2018*, 2018, 3172–3176. doi:[10.21437/Interspeech.2018-1078](https://doi.org/10.21437/Interspeech.2018-1078). [wiki: isca-toth18-multitask](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth18-multitask/article.md) [wiki: isca-toth18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth18_interspeech/article.md) [wiki: isca-toth18_mtlussi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth18_mtlussi/article.md)
6. <a id="ref-6"></a>Ephrat, A., Halperin, T., Peleg, S. “Improved Speech Reconstruction from Silent Video.” *2017 IEEE International Conference on Computer Vision Workshops (ICCVW)*, 2017, 455-462. doi:[10.1109/ICCVW.2017.61](https://doi.org/10.1109/ICCVW.2017.61). arXiv:[1708.01204](https://arxiv.org/abs/1708.01204). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/improved-speech-reconstruction-from-silent-video) [wiki: arxiv-1708.01204](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1708.01204/article.md)
7. <a id="ref-7"></a>Kim, M., Hong, J., Ro, Y. M. “Lip-to-Speech Synthesis in the Wild with Multi-task Learning.” *2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023. arXiv:[2302.08841](https://arxiv.org/abs/2302.08841). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-to-speech-synthesis-in-the-wild-with-multi-task-learning) [wiki: arxiv-2302.08841](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2302.08841/article.md)
8. <a id="ref-8"></a>Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. V. “Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2020, 13793-13802. doi:[10.1109/CVPR42600.2020.01381](https://doi.org/10.1109/CVPR42600.2020.01381). arXiv:[2005.08209](https://arxiv.org/abs/2005.08209). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis) [wiki: arxiv-2005.08209](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.08209/article.md) [wiki: cvf-prajwal20-lip2wav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-prajwal20-lip2wav/article.md)

# Generative Adversarial Networks (GANs) for Audio-Visual Speech Recognition in Artificial Intelligence IoT

Yibo He, Kah Phooi Seng, Li Minn Ang. Information 14(10):575, 2023. [doi:10.3390/info14100575](https://doi.org/10.3390/info14100575)

## Verdict

At publication the best system here, TM-CTC on GFP-GAN restored mouth crops, reached 6.8% WER on LRS2 and 8.0% on LRS3 (clean audio-visual, beam search with a language model) [[1]](#ref-1), behind the best earlier results on public LRW and LRS data, 3.7% and 2.3% [[2]](#ref-2) (1.5% and 0.9% with added automatically labelled data [[3]](#ref-3)); the best today are 1.4% on LRS2 [later] [[4]](#ref-4) and 0.68% on LRS3 [later] [[5]](#ref-5). The one changed component is a generative step on the video before the recogniser (M06): face restoration of the mouth crops is ahead by design, since none of 429 earlier recognisers restores its input frames (Appendix), while the Wav2Lip variant repeats the authors' own uncited February 2023 study [[6]](#ref-6). The accuracy gain credited to face restoration is not established: on LRS2 it is 0.2 to 0.9 WER points, no larger than the change in the same group's TM-CTC baseline between its two 2023 papers, and on LRS3 it is measured against a baseline weaker than the TM-CTC result of the recogniser's own source [[7]](#ref-7). The energy-efficiency claim rests on training hours and on a storage figure that contradicts itself (§4.5). The recogniser, curriculum, noise mixing and language-model decoding follow TM-CTC [[7]](#ref-7) and its public reproduction [[8]](#ref-8).

## Against the field, component by component

### M06 Processing: generative restoration of the lip video before recognition

**Usual approach:** the recogniser takes the cropped mouth or face region of the corpus video with no generative model on the frames: 385 of 386 earlier recognisers (Appendix), including the TM-CTC source [[7]](#ref-7). The paper passes the 112 × 112 mouth crops through GFP-GAN at scaling factor 1 (§4.2) and, as a variant, trains on Wav2Lip-regenerated video (§3.3).

**State of the art:** the best clean audio-visual results, none with restored frames, are 0.68% WER on LRS3 with 1,759 h of LRS3 and VoxCeleb2 (2026, [later]) [[5]](#ref-5) and 1.4% on LRS2 (2024, [later]) [[4]](#ref-4); the paper's 8.0% and 6.8% (Tables 2–3) were behind the best earlier systems already [[2]](#ref-2), [[3]](#ref-3).

None of the 429 earlier recognisers (386 prior, 43 of unresolved month) names face restoration, super-resolution or deblurring in its main text, and the one earlier study that regenerates the lip video is the authors' Sensors paper [[6]](#ref-6); 30 sampled records outside the population held no counterexample (Appendix). Face restoration before recognition is therefore ahead by design, tested on LRS2, LRS3 and LRW. The Wav2Lip variant is a repeat: its rows in Tables 2 and 3 (LRS2 11.9% and 8.4% clean, 35.7% and 27.9% with noise; LRS3 13.8% and 12.6% clean) equal the Sensors rows to the decimal [[6]](#ref-6), and in Tables 2, 3 and 6 it is worse than the baseline in every cell, against the claim that "both architectures outperformed the AVSR architecture alone" (§4.4).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2, LRS3 overt speech; LRW subset | Recorded speech video corpora | – | standard |
| M02 Training-only supervision | Character transcripts (CTC) | Transcript supervision | – | standard |
| M03 Training and adaptation | Curriculum, 5 dB noise mix, MV-LRS front end | Curriculum and noise mixing | – | standard |
| M04 Use-time action | Overt speech | Overt speech | – | standard |
| M05 Sensors | Camera video and microphone | Camera and microphone | – | standard |
| M06 Processing and decoding | GFP-GAN restoration of mouth crops; Wav2Lip variant | No generative step on the video (385) | [[5]](#ref-5) (2026): LRS3 clean AV WER 0.68% | ahead |
| M07 Lexicon and LM | Beam search with external LM | Beam search with LM | – | standard |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Corpus test sets; LRW random subset | Official test splits | – | not reported |
| M12 Evaluation | WER, one value per system | Test-set WER | – | not reported |
| M13 Device and cost | Training hours as energy proxy | Device measurements | – | not reported |

## Where the claims outrun the evidence

- **The face-restoration gain is inside the baseline's own drift.** On LRS2 the paper's TM-CTC baseline reads 10.6% and 7.0% clean, 30.3% and 22.8% with noise (Table 2); the same authors reported 10.8% and 7.1% clean, 32.2% and 23.7% with noise eight months earlier [[6]](#ref-6). That shift, 0.1 to 1.9 points<!--calc-->, matches the credited gain of 0.2 to 0.9 points<!--calc-->, while the Wav2Lip rows did not move. The public TM-CTC reproduction whose curriculum and batch-halving rule §4.2 restates releases an audio-visual model at 10.3% and 6.8% on clean LRS2 [[8]](#ref-8), the GFP-GAN system's beam-search value. No repeated runs are reported, and the baseline's source is not stated.
- **The LRS3 gain is against a weak baseline.** The LRS3 baseline gives 10.8% with the language model (Table 3), while the TM-CTC audio-visual model of the recogniser's source reached 7.5% on the same test set [[7]](#ref-7); the GFP-GAN system at 8.0% does not reach that figure.
- **Train or test.** The abstract, repeating the Sensors abstract [[6]](#ref-6), says "testing was performed using the original data", while §4.2 feeds every cropped sequence through GFP-GAN.
- **Noise conditions.** Training adds 5 dB noise (§4.2) and the test level is not given (§4.4), so the noisy rows do not compare with the 0 dB babble results of the TM-CTC source [[7]](#ref-7).
- **Energy and storage.** Energy efficiency is measured as training time (§4.5), and the pipelines with an added GAN stage train faster than the baseline (72 h against 96 h, clean LRS2, Table 4), unexplained. A 400 KB sequence against 160 KB collected is called a 37% storage reduction (§4.5), though 400 KB is 2.5 times 160 KB<!--calc-->. Federated learning (§5.1) is not tested.
- **LRW.** WER on randomly selected LRW samples (Table 6, §4.5) comes without the sample size; the authors concede that robustness and transfer to other devices remain open (§6).

## What the field needs next

- M06: test face restoration on degraded video (low resolution, compression, blur) against the same recogniser run several times on untouched crops, with restoration at training only and at test only as separate arms.
- M13: measure energy and latency of inference on an embedded device, not training hours on a server GPU.

## Questions for the authors

- Were the TM-CTC baseline rows of Tables 2 and 3 retrained, and why do they differ from the Sensors values while the Wav2Lip rows are identical?
- Was GFP-GAN applied to the test videos, the training videos, or both?
- What noise type and SNR were used for the "added noise" test condition?
- How many runs and seeds stand behind each WER, and what is their spread?
- Which LRW samples, and how many, were used for Table 6?
- How does a pipeline with an added GAN stage train in fewer hours than the baseline?

## Appendix: literature search

M06, lip-video-generative-restoration-before-recognition (generative restoration of the lip video before recognition). Inclusion rule: lip-reading and audio-visual speech recognisers with an error-rate or accuracy result, among studies whose record names lip reading, visual speech recognition or AVSR, merged by title and dated against 2023-10 (prior before 2023-04; [concurrent] 2023-04 to 2024-04). Design compared: a generative model applied to the video before the recogniser (face restoration, super-resolution, deblurring, or Wav2Lip-type regeneration of the lip video). Excluded: talking-face generators without a recogniser, audio-visual enhancement without transcription, ordinary cropping and augmentation, and records matched only by a main-text keyword.

- Counts: 7,345 unique studies with the processing slot filled; 1,049 unique studies match the recogniser terms; 970 further records match only the main-text keywords.
- Population: 386 prior recognisers (unique by title), 43 with unresolved month, 55 [concurrent], 31 from 2024 without a month, 201 [later].
- Usual design: no generative step on the video, 385 of 386 prior recognisers, tier pattern match (main-text keyword matches, upper bound for presence). Main-text keyword matches among the 429 prior or unresolved recognisers: super-resolution 0, face restoration 0, deblurring 0, Wav2Lip 4 (three records of [[6]](#ref-6); one talking-face generator without a recogniser).
- Recall sample: 30 keyword-only records outside the population (seed 1), read at the matching passage; none restores or regenerates a recogniser's input video.
- Known-item recall: 1.0 (2 of 2 seeds: [[7]](#ref-7), [[3]](#ref-3)).
- Read in full or at the reporting passage: [[6]](#ref-6), [[7]](#ref-7), [[2]](#ref-2) (prior); [[3]](#ref-3) (prior, standing); [[4]](#ref-4), [[5]](#ref-5) (state of the art); [[8]](#ref-8) (results and training notes).

## References

Numbered by first citation. BibTeX in the same order and keys: [generative-adversarial-networks-gans-for-audio-visual-speech-recognition-in-artificial-intelligence.bib](generative-adversarial-networks-gans-for-audio-visual-speech-recognition-in-artificial-intelligence.bib).

1. <a id="ref-1"></a>He, Y., Seng, K. P., Ang, L. M. “Generative Adversarial Networks (GANs) for Audio-Visual Speech Recognition in Artificial Intelligence IoT.” *Information*, 2023, 14(10), 575. doi:[10.3390/info14100575](https://doi.org/10.3390/info14100575). Target. [wiki: doi-10.3390-info14100575](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-info14100575/article.md)
2. <a id="ref-2"></a>Ma, P., Petridis, S., Pantic, M. “End-to-End Audio-Visual Speech Recognition with Conformers.” *ICASSP 2021 - 2021 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7613-7617. doi:[10.1109/ICASSP39728.2021.9414567](https://doi.org/10.1109/ICASSP39728.2021.9414567). arXiv:[2102.06657](https://arxiv.org/abs/2102.06657). Prior; best earlier LRS2/LRS3 audio-visual result with public LRW and LRS training data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/end-to-end-audio-visual-speech-recognition-with-conformers) [wiki: arxiv-2102.06657](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.06657/article.md)
3. <a id="ref-3"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior; best earlier LRS2/LRS3 audio-visual result with added automatically labelled data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
4. <a id="ref-4"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Later; best LRS2 clean audio-visual WER. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md)
5. <a id="ref-5"></a>Cheng, Z., Tan, Z., Zhu, Z. “DoubleHelix: Structured Cross-Modal Fusion for Audio-Visual Speech Recognition with LLMs.” *arXiv preprint*, 2026. arXiv:[2607.29112](https://arxiv.org/abs/2607.29112). Later; best LRS3 clean audio-visual WER. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/doublehelix-structured-cross-modal-fusion-for-audio-visual-speech-recognition-with-llms) [wiki: arxiv-2607.29112](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112/article.md) [wiki: arxiv-2607.29112-doublehelix](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.29112-doublehelix/article.md)
6. <a id="ref-6"></a>He, Y., Seng, K. P., Ang, L. M. “Multimodal Sensor-Input Architecture with Deep Learning for Audio-Visual Speech Recognition in Wild.” *Sensors*, 2023, 23(4), 1834. doi:[10.3390/s23041834](https://doi.org/10.3390/s23041834). Prior; same authors; deciding prior for M06 (Wav2Lip-regenerated training video with TM-CTC). [wiki: doi-10.3390-s23041834](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s23041834/article.md) [wiki: pmc-9959127-avsrwild](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9959127-avsrwild/article.md) [wiki: pmc-9959127-wav2lip-avsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9959127-wav2lip-avsr/article.md)
7. <a id="ref-7"></a>Afouras, T., Chung, J. S., Senior, A., Vinyals, O., Zisserman, A. “Deep Audio-Visual Speech Recognition.” *IEEE Transactions on Pattern Analysis and Machine Intelligence*, 2022, 44(12), 8717-8727. doi:[10.1109/TPAMI.2018.2889052](https://doi.org/10.1109/TPAMI.2018.2889052). arXiv:[1809.02108](https://arxiv.org/abs/1809.02108). Prior; source of the TM-CTC recogniser; deciding prior for M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deep-audio-visual-speech-recognition) [wiki: arxiv-1809.02108](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.02108/article.md)
8. <a id="ref-8"></a>smeetrs “deep_avsr: A PyTorch reproduction of the TM-CTC model of Deep Audio-Visual Speech Recognition.” *GitHub repository smeetrs/deep_avsr*, 2020. <https://github.com/smeetrs/deep_avsr> Prior; public TM-CTC reproduction on LRS2 with released weights and test WERs.

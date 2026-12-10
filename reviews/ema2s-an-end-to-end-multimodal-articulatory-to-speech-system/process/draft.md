# EMA2S: An End-to-End Multimodal Articulatory-to-Speech System

Yu-Wen Chen, Kuo-Hsuan Hung, Shang-Yi Chuang, Jonathan Sherman, Wen-Chin Huang, Xugang Lu, Yu Tsao. IEEE ISCAS, 2021. [doi:10.1109/ISCAS51556.2021.9401485](https://doi.org/10.1109/ISCAS51556.2021.9401485) · [arXiv:2102.03786](https://arxiv.org/abs/2102.03786)

## Verdict

EMA2S [[1]](#ref-1) reached 7.176 dB MCD and a 0.868 ASR character correct rate against 7.815 dB and 0.818 for the authors' own run of the BLSTM-WORLD system of [[2]](#ref-2) on a three-speaker NTT EMA corpus that no other study reports on, so it shared no measure with earlier work at publication and shares none today; the best EMA-to-speech figure now, 18.5% listener WER for one MNGU0 speaker with F0 from the recorded speech [[3]](#ref-3), is on another corpus and measure. Both changed components are standard: the pretrained neural vocoder (M06) is new among EMA and PMA synthesizers (Appendix) but ECoG-to-speech used one in 2018 [[4]](#ref-4), and three earlier video and ECoG systems already trained against a speech autoencoder's latent, the idea behind the training-only spectral encoder (M02, Appendix). The gain over the baseline does not come from the end-to-end design: with the spectrogram loss alone the system loses to WORLD on all four metrics, and the mel loss carries most of the improvement (Table I). The evaluation shows that listeners prefer the output to the baseline, not how intelligible it is.

## Against the field, component by component

### M06 Processing: spectrogram mapping with a neural vocoder

**Usual approach:** All 8 earlier EMA or PMA synthesizers with source text, of 24 in all (Appendix), voiced parametric features with STRAIGHT, WORLD or MLSA, as the authors note (§I); the baseline drives WORLD from a BLSTM [[2]](#ref-2). EMA2S voices a 513-bin spectrogram with Parallel WaveGAN pretrained on the Japanese JNAS corpus, unadapted (§III-A, §IV-A).

**State of the art:** A [later] 2022 HiFi-GAN-based model reaches 18.5% listener WER for one MNGU0 speaker, with F0 estimated from the recorded speech added to the EMA input [[3]](#ref-3); the BLSTM-WORLD lineage scored 30.1% there [[2]](#ref-2). EMA2S gives no comparable number.

In 2018 an ECoG decoder already voiced a predicted log-mel spectrogram with a WaveNet trained on a much larger speech corpus [[4]](#ref-4); EMA2S carries that design over to EMA. Its own ablation shows the vocoder is not what wins. S I (spectrogram loss only) is worse than the WORLD baseline on MCD (8.264 vs 7.815 dB, 5.7% worse), PESQ, STOI and CCR (Table I)<!--calc-->. Adding the mel loss (S II) beats the baseline on all four and lowers MCD by 11.3% relative to S I<!--calc-->. Targets, normalization and vocoder all differ from the baseline (§IV-B), so the final 8.2% MCD gain is not the end-to-end design's<!--calc-->. Verdict: standard.

### M02 Training-only supervision: speech-latent target

**Usual approach:** Of 7 earlier studies synthesizing speech from a non-acoustic signal (Appendix), 3 regress spectral targets directly, as the baseline does [[2]](#ref-2), and 3 predict a speech autoencoder's bottleneck for its decoder [[5]](#ref-5) [[6]](#ref-6) [[7]](#ref-7). EMA2S pulls the EMA embedding toward a jointly trained spectral encoder's embedding with a deep feature loss while the decoder keeps training (§III-B).

**State of the art:** A [later] 2024 reuse [[8]](#ref-8) reaches 18.091% Whisper WER on voiced EMG-to-speech with this loss against 18.866% without (Table 4).

The 44 references of EMA2S take the deep feature loss from speech denoising and cite none of the three latent-target studies (Appendix). What it adds is the cross-modal loss with a decoder that keeps training, and its own evidence for that is mixed. S III (deep feature loss, no mel loss) beats S I on PESQ, STOI and CCR (1.303/0.697/0.831 vs 1.259/0.679/0.796) but is worse on MCD (8.445 vs 8.264 dB); added to the mel-loss system it moves MCD from 7.334 to 7.176 dB (2.2%) and CCR from 0.841 to 0.868 (3.2%), one run each<!--calc-->. The later reuse raises WER for tri-modal MRI-to-speech (41.326% vs 39.005%, Table 3) [[8]](#ref-8). Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Read-aloud sentences, voiced | Reading tasks | – | standard |
| M02 Training-only supervision | Match a spectral encoder's embedding | Direct regression, tied with autoencoder latent (3) | 18.09% WER, EMG, loss adopted [[8]](#ref-8) | standard |
| M03 Training and adaptation | Pooled speakers; JNAS vocoder | Per-corpus training | – | standard |
| M04 Use-time action | Voiced speech with EMA | Voiced articulation | – | standard |
| M05 Sensors | Nine EMA coils; four-coil subset | EMA coils on lips, jaw, tongue | – | standard |
| M06 Processing and decoding | EMA to spectrogram, Parallel WaveGAN | Parametric vocoder features (8) | 18.5% listener WER, MNGU0, EMA plus F0 [[3]](#ref-3) | standard |
| M07 Lexicon and LM | None | No language model | – | standard |
| M08 Output | Waveform in the recorded voice | Synthesized audio | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Same-speaker 304/50 split | Within-corpus splits | – | standard |
| M12 Evaluation | MCD, PESQ, STOI, ASR CCR; A/B preference | Listener tests in 16 earlier studies | 18.5% listener WER, MNGU0, EMA plus F0 [[3]](#ref-3) | standard |
| M13 Device and cost | Laboratory EMA, offline | Laboratory recording | – | not applicable |

## Where the claims outrun the evidence

- The abstract says joint mel-spectrogram and deep feature loss training "can effectively improve system performance", but the deep feature loss alone raises MCD from 8.264 to 8.445 dB, and the gains over S II come from one run per system (§IV-C.2, Table I).
- S III adds both a pretrained spectral encoder and the deep feature loss to S I, so its gains are not the loss's alone (§IV-C.2).
- The 83% preference (§IV-C.3) shows the output is preferred, not intelligible: Table I has no natural-speech reference and the recognizer behind CCR is unnamed (§IV-A), while 16 earlier studies had listeners transcribe or identify synthesized speech (Appendix), the baseline paper with an analysis-synthesis ceiling (30.1% vs 14.3% WER) [[2]](#ref-2).
- The same three speakers appear in training and test (304/50 utterances each); sessions and sentence overlap are unstated (§IV-A).

## What the field needs next

- M06: both systems voiced by the same neural vocoder, to separate mapping from vocoder.
- M02: the deep feature ablation over several seeds, against a frozen-decoder bottleneck target as in [[5]](#ref-5).
- M12: listener transcription with an analysis-synthesis ceiling on a public corpus such as MNGU0, so the result can be placed against [[2]](#ref-2) and [[3]](#ref-3).

## Questions for the authors

- Which ASR engine computed CCR, and what CCR does natural speech reach?
- How were the 50 test utterances per speaker chosen, and do their sentences occur in training?
- How many training runs were used, and over which data was the EMA maximum for normalization computed?

## Appendix: literature search

- M06 articulography-to-speech-synthesis. Inclusion rule: studies that synthesize speech audio from measured articulatory kinematics (EMA, PMA or other magnetic tracking) and state how acoustic features become a waveform; acoustic-to-articulatory inversion, talking-head animation and parameter-driven articulatory synthesizers excluded; versions counted once. Slot-filled 7,345 unique studies; pattern match 69 unique studies (all years; keyword matches, main text: parametric vocoder 40, neural vocoder 20, Griffin-Lim 1). At the target's time (first public before 2020-08; [concurrent] 2020-08 to 2021-08): 24 earlier decoders in the setting, 8 with source text available; vocoder design checked in their method sections: parametric vocoder 8 of 8, neural vocoder 0 of 8 (confirmed); 16 have no source text available. Cross-signal prior with the same design: [[4]](#ref-4) (2018-11). Read in full: [[4]](#ref-4), [[2]](#ref-2), [[3]](#ref-3), target. Known-item recall 1.0.
- M02 speech-latent-target. Inclusion rule: studies that synthesize speech from a non-acoustic signal (articulography, ultrasound, video, EMG, neural recordings) and supervise the encoder with paired speech, by direct spectral regression or by matching the latent of a speech encoder or autoencoder unused at test time; acoustic-input conversion, recognition-only studies and self-generated targets excluded; versions counted once. Slot-filled 31 unique studies; pattern match 40 unique studies (all years; keyword matches, main text: direct spectral regression 10, deep feature loss 4, speech-autoencoder latent 3). At the target's time (first public before 2020-08): 7 earlier studies included after an include decision for every dated candidate (confirmed): speech-autoencoder latent 3 [[5]](#ref-5) [[6]](#ref-6) [[7]](#ref-7), direct spectral regression 3, deep feature loss 0, design unresolved 1 (no source text available). The target's 44-entry reference list (References 1-44) does not cite the three latent-target studies. Read in full: [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), target. Known-item recall 1.0.
- M12 listener-intelligibility-test (topic table). Inclusion rule: studies that evaluate speech synthesized from non-acoustic signals with human listeners who transcribe or identify words or sentences; naturalness-, preference- or MOS-only ratings, ASR-only scoring and acoustic-input conversion excluded. Slot-filled 6,960 unique studies; pattern match 79 unique studies (keyword matches). Usual design: crowd workers, 15 (pattern match). Design counts: crowd workers 15, closed-set identification 13, open transcription 10. Prior to the target (first public before 2020-08): 16 unique studies (confirmed). Read in full for this review: [[2]](#ref-2), [[3]](#ref-3). Known-item recall 1.0.

## References

Numbered by first citation. BibTeX in the same order and keys: [ema2s-an-end-to-end-multimodal-articulatory-to-speech-system.bib](ema2s-an-end-to-end-multimodal-articulatory-to-speech-system.bib).

1. <a id="ref-1"></a>Chen, Y., Hung, K., Chuang, S., Sherman, J., Huang, W., Lu, X., et al. “EMA2S: An End-to-End Multimodal Articulatory-to-Speech System.” *2021 IEEE International Symposium on Circuits and Systems (ISCAS)*, 2021, 1-5. doi:[10.1109/ISCAS51556.2021.9401485](https://doi.org/10.1109/ISCAS51556.2021.9401485). arXiv:[2102.03786](https://arxiv.org/abs/2102.03786). Versions: arXiv v1 (7 Feb 2021) and v2 (9 Jun 2021), same text. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ema2s-an-end-to-end-multimodal-articulatory-to-speech-system) [wiki: arxiv-2102.03786](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2102.03786/article.md)
2. <a id="ref-2"></a>Taguchi, F., Kaburagi, T. “Articulatory-to-Speech Conversion Using Bi-directional Long Short-term Memory.” *Interspeech*, 2018. doi:[10.21437/Interspeech.2018-999](https://doi.org/10.21437/Interspeech.2018-999). [wiki: isca-taguchi18_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-taguchi18_interspeech/article.md)
3. <a id="ref-3"></a>Wu, P., Watanabe, S., Goldstein, L., Black, A. W., Anumanchipalli, G. K. “Deep Speech Synthesis from Articulatory Representations.” *Interspeech 2022*, 2022, 779-783. doi:[10.21437/Interspeech.2022-10892](https://doi.org/10.21437/Interspeech.2022-10892). arXiv:[2209.06337](https://arxiv.org/abs/2209.06337). [later] [wiki: arxiv-2209.06337](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.06337/article.md)
4. <a id="ref-4"></a>Angrick, M., Herff, C., Mugler, E., Tate, M. C., Slutzky, M. W., Krusienski, D. J., et al. “Speech Synthesis from ECoG using Densely Connected 3D Convolutional Neural Networks.” *Journal of Neural Engineering*, 2019, 16(3), 036019. doi:[10.1088/1741-2552/ab0c59](https://doi.org/10.1088/1741-2552/ab0c59). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks) [wiki: doi-10.1088-1741-2552-ab0c59](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1088-1741-2552-ab0c59/article.md) [wiki: pmc-6822609-3dcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6822609-3dcnn/article.md) [wiki: doi-10.1101-478644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-478644/article.md)
5. <a id="ref-5"></a>Akbari, H., Arora, H., Cao, L., Mesgarani, N. “Lip2AudSpec: Speech Reconstruction from Silent Lip Movements Video.” *arXiv preprint*, 2017. arXiv:[1710.09798](https://arxiv.org/abs/1710.09798). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip2audspec-speech-reconstruction-from-silent-lip-movements-video) [wiki: arxiv-1710.09798](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.09798/article.md)
6. <a id="ref-6"></a>Akbari, H., Khalighinejad, B., Herrero, J. L., Mehta, A. D., Mesgarani, N. “Towards reconstructing intelligible speech from the human auditory cortex.” *Scientific Reports*, 2019, 9, 874. doi:[10.1038/s41598-018-37359-z](https://doi.org/10.1038/s41598-018-37359-z). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-reconstructing-intelligible-speech-from-the-human-auditory-cortex) [wiki: doi-10.1038-s41598-018-37359-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-018-37359-z/article.md)
7. <a id="ref-7"></a>Uttam, S., Kumar, Y., Sahrawat, D., Aggarwal, M., Shah, R. R., Mahata, D., et al. “Hush-Hush Speak: Speech Reconstruction Using Silent Videos.” *Interspeech 2019*, 2019, 136-140. doi:[10.21437/Interspeech.2019-3269](https://doi.org/10.21437/Interspeech.2019-3269). [wiki: isca-uttam19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uttam19_interspeech/article.md) [wiki: isca-uttam19-hushhush](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uttam19-hushhush/article.md)
8. <a id="ref-8"></a>Wu, P., Yu, B., Scheck, K., Black, A. W., Krishnapriyan, A. S., Chen, I. Y., et al. “Deep Speech Synthesis from Multimodal Articulatory Representations.” *arXiv preprint*, 2024. arXiv:[2412.13387](https://arxiv.org/abs/2412.13387). [later] [wiki: arxiv-2412.13387](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2412.13387/article.md)

# TaLNet: Voice Reconstruction from Tongue and Lip Articulation with Transfer Learning from Text-to-Speech Synthesis

Jing-Xuan Zhang, Korin Richmond, Zhen-Hua Ling, Li-Rong Dai. Proceedings of the AAAI Conference on Artificial Intelligence 35(16), 2021. [doi:10.1609/aaai.v35i16.17693](https://doi.org/10.1609/aaai.v35i16.17693)

## Verdict

TaLNet [[1]](#ref-1) gave the first multi-speaker result for open-vocabulary voice reconstruction from ultrasound and lip video on the 75 TaL80 speakers: 36.5% ASR WER (Table 1) against 53.5% for the [concurrent] corpus baseline from the same group on the same split and recognizer [[2]](#ref-2), a 17.0-point or 32% relative drop<!--calc-->; no later paper reports that split and recognizer, and under its own protocol the [later] work of Zheng et al. lowers a speaker-independent TaLNet re-run from 26.890% to 17.309% vocalized WER [[3]](#ref-3). The gain comes from the training recipe (M03): transferring a decoder trained on 460 hours of LibriTTS, which is ahead, because none of the 35 earlier neural articulatory- or video-to-speech systems trains its speech generator on an external speech corpus (Appendix). The Tacotron 2 style decoder (M06) is standard: Lip2Wav [[4]](#ref-4) used it for lip video earlier, and without transfer it does not beat a BLSTM (55.9% against 53.6% WER, Table 1). The main overreach: transfer helps only with scheduled sampling; without it, transfer gives 54.3% (Table 3). The silent-speech result (77.3% WER, Table 4) does not support the word "promising".

## Against the field, component by component

### M03 Training: decoder transferred from a text-to-speech model

**Usual approach:** Before the target, 31 of 35 neural systems that generate speech from video, ultrasound, EMG or articulography trained the speech generator only on the paired corpus; 2 pre-trained an audio autoencoder on that corpus's own speech, Lip2AudSpec on the GRID audio of its four speakers [[5]](#ref-5) and Hush-Hush Speak [[6]](#ref-6) (Appendix). Lip2Wav adapts the Tacotron 2 decoder but trains it end to end on paired video [[4]](#ref-4). TaLNet instead trains a multi-speaker Tacotron 2 on 460 hours from 1150 LibriTTS speakers and moves its decoder into the articulatory model.

**State of the art:** As of 2026 no study applies decoder transfer to TaL80 under the same split and recognizer. Zainkó et al. (2021, [concurrent]) adapt a pre-trained Tacotron2 to ultrasound and cite TaLNet [[7]](#ref-7); Kefalas et al. (2023, [later]) ablate audio-only pre-training for video on GRID [[8]](#ref-8); LipSound2 (2021, [later]) pre-trains on audio-visual data [[9]](#ref-9).

TaLNet* is label-matched: same TaL data, stages and fine-tuning, differing only in decoder initialization (Table 1). The gain repeats over five training-set sizes in Table 2, from 62.6% to 41.1% WER with one training speaker and from 33.7% to 17.5% with 75, although all of Table 2 is scored on one test speaker (Sec. Varying the Number of Speakers). Csapó et al. (2020, [concurrent]) transfer only a vocoder [[10]](#ref-10). Verdict: ahead, by design and by result over the label-matched baseline.

### M06 Processing: autoregressive decoder with forced attention

**Usual approach:** 10 of 16 earlier ultrasound-to-speech studies regress acoustic features frame-wise or over a fixed window with a DNN or CNN, and 6 use statistical mapping or recognition followed by synthesis; none predicts frames autoregressively (Appendix). TaLNet keeps the Tacotron 2 decoder with a fixed one-to-one attention and decays teacher forcing.

**State of the art:** As of 2026 no study reports TaL80 WER with the same recognizer and split.

Lip2Wav already conditioned a Tacotron 2 decoder on video and decayed teacher forcing during training [[4]](#ref-4); the paper cites it only as a single-speaker model (Sec. Introduction). The architecture alone adds nothing measurable: TaLNet* reaches 55.9% WER against 53.6% for the BLSTM decoder (Table 1), which reproduces the [concurrent] corpus baseline of 53.5% [[2]](#ref-2). The authors state that forced attention was needed for the transferred decoder to converge (Eq. 9), so the change serves M03. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Audible read speech, 75 TaL80 speakers | Recorded production | – | standard |
| M02 Training-only supervision | Parallel mel spectrograms of the same takes | Paired audio targets | – | standard |
| M03 Training and adaptation | Decoder transferred from LibriTTS Tacotron 2; per-speaker fine-tuning | Generator trained on paired corpus only (31) | – | ahead |
| M04 Use-time action | Audible articulation; silent side test | Production condition | – | standard |
| M05 Sensors | Ultrasound tongue plus lip video | Ultrasound with lip video | – | standard |
| M06 Processing and decoding | 3D CNN encoders, Tacotron 2 decoder, forced attention | Frame-wise neural regression (10) | – | standard |
| M07 Lexicon and LM | None | Lexicon or LM | – | not applicable |
| M08 Output | Mel spectrogram, Parallel WaveGAN | Vocoder features or waveform | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | Speaker's own audible recording | Paired recording | – | standard |
| M12 Evaluation | MCD, STOI, ASR WER, MUSHRA; no test or repeats | Objective scores plus listening test | – | standard |
| M13 Device and cost | Laboratory ultrasound and camera | Device constraints | – | not reported |

## Where the claims outrun the evidence

- The abstract credits transfer learning, but Table 3 shows transfer without scheduled sampling at 54.3% WER, level with TaLNet* at 55.9%; the 19.4-point gain over TaLNet* needs both, and TaLNet* without scheduled sampling is not reported<!--calc-->.
- "Significantly outperformed all baselines" (Abstract) rests on no statistical test; the MUSHRA section states the outcome from Fig. 5 alone, with 20 listeners.
- The DNN and BLSTM baselines use STRAIGHT mel-cepstra and F0, TaLNet mel spectrograms and Parallel WaveGAN, so the "over 30%" WER reduction over the BLSTM in Table 1 (31.9%) mixes vocoder and model<!--calc-->; against TaLNet*, which shares the vocoder, it is 34.7%<!--calc-->.
- All test speakers are training speakers, fine-tuned on in Stage 4 (Fig. 2), so "multi-speaker" means pooled training, not unseen speakers.
- The silent test model never saw silent articulation, as the authors state; 77.3% WER against 34.4% audible on the same sentences (Table 4) is a failure case, and the number of silent utterances is not given.

## What the field needs next

- M03: a factorial ablation of transfer and scheduled sampling, varying TTS corpus size, over repeated runs.
- M03/M12: transfer tested on held-out TaL80 speakers without fine-tuning.
- M04: silent-mode training data or adaptation, which the [later] work of Zheng et al. began [[3]](#ref-3) (59.960% to 43.114% silent WER under its protocol).

## Questions for the authors

- What data trained the Parallel WaveGAN vocoder, and does it include TaL speakers?
- Were the DNN and BLSTM baselines fine-tuned per speaker, and which vocoder produced their waveforms?
- What is the WER of TaLNet* trained with teacher forcing only?
- How many silent utterances and speakers enter Table 4?

## Appendix: literature search

- M03 audio-only-decoder-pretraining. Inclusion rule: neural systems that generate speech from a measured articulatory or visual signal (video, ultrasound, EMG, EMA, PMA), first public 2015-01 to 2020-07 (prior to the target's 2021-02), from the speech-synthesis topic tables plus every such decoder the target cites; recognition-then-TTS cascades, talking heads, audio-input enhancement, inversion and reviews excluded; earlier statistical systems excluded because they have no neural generator; versions merged. Design labels (confirmed, unique studies): 35 prior studies; generator trained on the paired corpus only 31; audio autoencoder on the corpus's own speech 2 [[5]](#ref-5), [[6]](#ref-6); decoder or vocoder from an external speech corpus 0; no source text 2. [concurrent] (2020-08 to 2021-08): 5 studies, one with the same design [[7]](#ref-7). Topic table: 30 unique studies by pattern match, 1526 slot-filled. Whole-collection keyword search for TTS or Tacotron pre-training and transfer: every match first public before 2021-08 checked; no prior with the same design. Known-item recall 0.67 (this review's run). Deciding priors read: [[5]](#ref-5), [[6]](#ref-6), [[4]](#ref-4), [[7]](#ref-7); also read for the topic: [[9]](#ref-9), [[8]](#ref-8).
- M06 ultrasound-to-speech-network-architecture. Inclusion rule: ultrasound-to-acoustic mapping studies, with or without lip video, first public before 2020-08, labelled by mapping design. Design labels (confirmed, unique studies): 16 prior; frame-wise or fixed-window neural regression 10; statistical mapping or recognition then synthesis 6; autoregressive sequence decoder 0; cross-signal prior [[4]](#ref-4). Topic table: 51 unique studies by pattern match, fully connected DNN in 37; known-item recall 1.0 (topic table). Also read: [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, J., Richmond, K., Ling, Z., Dai, L. “TaLNet: Voice Reconstruction from Tongue and Lip Articulation with Transfer Learning from Text-to-Speech Synthesis.” *Proceedings of the AAAI Conference on Artificial Intelligence (AAAI-21)*, 2021, 35(16), 14402-14410. doi:[10.1609/aaai.v35i16.17693](https://doi.org/10.1609/aaai.v35i16.17693). Target. [wiki: doi-10.1609-aaai.v35i16.17693](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v35i16.17693/article.md)
2. <a id="ref-2"></a>Ribeiro, M. S., Sanger, J., Zhang, J., Eshky, A., Wrench, A., Richmond, K., et al. “TaL: A Synchronised Multi-Speaker Corpus of Ultrasound Tongue Imaging, Audio, and Lip Videos.” *2021 IEEE Spoken Language Technology Workshop (SLT)*, 2021, 1109-1116. doi:[10.1109/SLT48900.2021.9383619](https://doi.org/10.1109/SLT48900.2021.9383619). arXiv:[2011.09804](https://arxiv.org/abs/2011.09804). Concurrent; same corpus, split and recognizer; BLSTM baseline. [concurrent] [wiki: arxiv-2011.09804](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.09804/article.md) [wiki: doi-10.1109-slt48900.2021.9383619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt48900.2021.9383619/article.md)
3. <a id="ref-3"></a>Zheng, R., Ai, Y., Ling, Z. “Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training.” *arXiv preprint*, 2023. doi:[10.48550/arXiv.2304.05574](https://doi.org/10.48550/arXiv.2304.05574). arXiv:[2304.05574](https://arxiv.org/abs/2304.05574). Later; re-runs TaLNet on TaL. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-reconstruction-from-silent-tongue-and-lip-articulation-by-pseudo-target-generation-and-domain-adversarial-training) [wiki: arxiv-2304.05574](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2304.05574/article.md)
4. <a id="ref-4"></a>Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. “Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2020, 13793-13802. doi:[10.1109/CVPR42600.2020.01381](https://doi.org/10.1109/CVPR42600.2020.01381). arXiv:[2005.08209](https://arxiv.org/abs/2005.08209). Prior; deciding prior for M03 and M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis) [wiki: cvf-prajwal20-lip2wav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-prajwal20-lip2wav/article.md) [wiki: arxiv-2005.08209](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.08209/article.md)
5. <a id="ref-5"></a>Akbari, H., Arora, H., Cao, L., Mesgarani, N. “Lip2AudSpec: Speech Reconstruction from Silent Lip Movements Video.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 2516-2520. doi:[10.1109/ICASSP.2018.8461856](https://doi.org/10.1109/ICASSP.2018.8461856). arXiv:[1710.09798](https://arxiv.org/abs/1710.09798). Prior; deciding prior for M03. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip2audspec-speech-reconstruction-from-silent-lip-movements-video) [wiki: arxiv-1710.09798](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.09798/article.md)
6. <a id="ref-6"></a>Uttam, S., Kumar, Y., Sahrawat, D., Aggarwal, M., Shah, R. R., Mahata, D., et al. “Hush-Hush Speak: Speech Reconstruction Using Silent Videos.” *Proc. Interspeech 2019*, 2019, 136-140. doi:[10.21437/Interspeech.2019-3269](https://doi.org/10.21437/Interspeech.2019-3269). Prior; deciding prior for M03. [wiki: isca-uttam19-hushhush](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uttam19-hushhush/article.md) [wiki: isca-uttam19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uttam19_interspeech/article.md)
7. <a id="ref-7"></a>Zainkó, C., Tóth, L., Shandiz, A. H., Gosztolya, G., Markó, A., Németh, G., et al. “Adaptation of Tacotron2-based Text-To-Speech for Articulatory-to-Acoustic Mapping using Ultrasound Tongue Imaging.” *Proc. 11th ISCA Speech Synthesis Workshop (SSW 11)*, 2021, 54-59. doi:[10.21437/SSW.2021-10](https://doi.org/10.21437/SSW.2021-10). arXiv:[2107.12051](https://arxiv.org/abs/2107.12051). Concurrent; same design, cites the target. [concurrent] [wiki: arxiv-2107.12051](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.12051/article.md)
8. <a id="ref-8"></a>Kefalas, T., Panagakis, Y., Pantic, M. “Large-scale unsupervised audio pre-training for video-to-speech synthesis.” *arXiv preprint*, 2023. doi:[10.48550/arXiv.2306.15464](https://doi.org/10.48550/arXiv.2306.15464). arXiv:[2306.15464](https://arxiv.org/abs/2306.15464). Later; audio-only decoder pre-training ablated on GRID. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-unsupervised-audio-pre-training-for-video-to-speech-synthesis) [wiki: arxiv-2306.15464-v2apretrain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.15464-v2apretrain/article.md)
9. <a id="ref-9"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35(2), 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). Later; audio-visual pre-training. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipsound2-self-supervised-pre-training-for-lip-to-speech-reconstruction-and-lip-reading) [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md) [wiki: doi-10.1109-tnnls.2022.3191677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnnls.2022.3191677/article.md)
10. <a id="ref-10"></a>Csapó, T. G., Zainkó, C., Tóth, L., Gosztolya, G., Markó, A. “Ultrasound-Based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis.” *Proc. Interspeech 2020*, 2020, 2727-2731. doi:[10.21437/Interspeech.2020-1031](https://doi.org/10.21437/Interspeech.2020-1031). arXiv:[2008.03152](https://arxiv.org/abs/2008.03152). Concurrent; external vocoder only. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis) [wiki: isca-csapo20b-uswaveglow](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20b-uswaveglow/article.md) [wiki: arxiv-2008.03152](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.03152/article.md)

# TaLNet: Voice Reconstruction from Tongue and Lip Articulation with Transfer Learning from Text-to-Speech Synthesis

Jing-Xuan Zhang, Korin Richmond, Zhen-Hua Ling, Li-Rong Dai. Proceedings of the AAAI Conference on Artificial Intelligence 35(16), 2021. [doi:10.1609/aaai.v35i16.17693](https://doi.org/10.1609/aaai.v35i16.17693)


**Section:** [Ultrasound & tongue imaging](../../README.md#ultrasound--tongue-imaging)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Audible read speech, 75 TaL80 speakers | Recorded production |  | ● Standard (Corpus recording.) |
| M02 Teacher signal | Parallel mel spectrograms of the same takes | Paired audio targets |  | ● Standard (Corpus audio.) |
| M03 Train / calibrate | Decoder transferred from LibriTTS Tacotron 2; per-speaker fine-tuning | Generator trained on paired corpus only | 31 of 35 | ▲ Ahead (External-corpus decoder transfer.) |
| M04 Use-time act | Audible articulation; silent side test | Production condition |  | ● Standard (Silent test untrained.) |
| M05 Sensing | Ultrasound tongue plus lip video | Ultrasound with lip video |  | ● Standard (As in the TaL corpus.) |
| M06 Decoding | 3D CNN encoders, Tacotron 2 decoder, forced attention | Frame-wise neural regression | 10 of 16 | ● Standard (Prior in lip-to-speech.) |
| M07 Runtime aids | None | Lexicon or LM |  | – Not applicable (Direct synthesis.) |
| M08 Output | Mel spectrogram, Parallel WaveGAN | Vocoder features or waveform |  | ● Standard (Vocoder data not stated.) |
| M09 Confirmation | None | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | Speaker's own audible recording | Paired recording |  | ● Standard (Audible reference.) |
| M12 Evaluation | MCD, STOI, ASR WER, MUSHRA; no test or repeats | Objective scores plus listening test |  | ● Standard (No significance test.) |
| M13 Hardware & limits | Laboratory ultrasound and camera | Device constraints |  | ✕ Not reported (Cost and latency not given.) |

</details>

## Verdict

TaLNet [[1]](#ref-1) gave the first result beyond the [concurrent] corpus baseline for multi-speaker voice reconstruction from ultrasound and lip video on the 75 TaL80 speakers: 36.5% ASR WER (Table 1) against 53.5% for that baseline from the same group on the same split and recognizer [[2]](#ref-2), a 17.0-point or 32% relative drop<!--calc-->; no later paper reports that split and recognizer, and under its own protocol the [later] work of Zheng et al. lowers a TaLNet re-run without per-speaker fine-tuning from 26.890% to 17.309% vocalized WER (one test utterance per speaker, commercial recognizer) [[3]](#ref-3). The gain comes from the training recipe (M03): transferring a decoder trained on 460 hours of LibriTTS, which is ahead, because none of the 35 earlier neural articulatory- or video-to-speech systems transfers an acoustic decoder trained on an external speech corpus (Appendix); an external vocoder appears earlier only in brain-to-speech work [[4]](#ref-4). The Tacotron 2 style decoder (M06) is standard: Lip2Wav [[5]](#ref-5) and LipSound [[6]](#ref-6) used such decoders for lip video earlier. The main overreach: the 19.4-point gain needs both transfer and scheduled sampling, since removing either brings WER back to baseline level (55.9% and 54.3%, Tables 1 and 3), and the model with neither is not reported<!--calc-->. The silent-speech result (77.3% WER, Table 4) does not support the word "promising".

## Against the field, component by component

### M03 Training: decoder transferred from a text-to-speech model

**Usual approach:** Before the target, 31 of 35 neural systems that generate speech from video, ultrasound, EMG or articulography trained the speech generator only on the paired corpus; 2 pre-trained an audio autoencoder on that corpus's own speech, Lip2AudSpec on the GRID audio of its four speakers [[7]](#ref-7) and Hush-Hush Speak [[8]](#ref-8) (Appendix). Lip2Wav adapts the Tacotron 2 decoder but trains it end to end on paired video [[5]](#ref-5). TaLNet instead trains a multi-speaker Tacotron 2 on 460 hours from 1150 LibriTTS speakers and moves its decoder into the articulatory model.

**State of the art:** As of 2026 no study applies decoder transfer to TaL80 under the same split and recognizer. Zainkó et al. (2021, [concurrent]) adapt a pre-trained Tacotron2 to ultrasound and cite TaLNet [[9]](#ref-9); Kefalas et al. (2023, [later]) ablate audio-only pre-training for video on GRID [[10]](#ref-10); LipSound2 (2021, [later]) pre-trains on audio-visual data [[11]](#ref-11).

TaLNet* is label-matched: same TaL data, stages and fine-tuning, differing only in decoder initialization (Table 1). The gain repeats over five training-set sizes in Table 2, from 62.6% to 41.1% WER with one training speaker and from 33.7% to 17.5% with 75, although all of Table 2 is scored on one test speaker (Sec. Varying the Number of Speakers). Csapó et al. (2020, [concurrent]) transfer only a vocoder [[12]](#ref-12). Verdict: ahead, by design and by result over the label-matched baseline.

### M06 Processing: autoregressive decoder with forced attention

**Usual approach:** 10 of 16 earlier ultrasound-to-speech studies regress acoustic features frame-wise or over a fixed window with a DNN or CNN, and 6 use statistical mapping or recognition followed by synthesis; none predicts frames autoregressively (Appendix).

**State of the art:** As of 2026 no study reports TaL80 WER with the same recognizer and split.

Lip2Wav already conditioned a Tacotron 2 decoder on video and decayed teacher forcing [[5]](#ref-5), and LipSound used a Tacotron2-like attention decoder [[6]](#ref-6); the paper cites it only as a single-speaker model (Sec. Introduction). Without transfer the sequence decoder does not beat the BLSTM (55.9% against 53.6% WER, Table 1), though the two also differ in vocoder; the BLSTM reproduces the [concurrent] corpus baseline of 53.5% [[2]](#ref-2). The authors state forced attention was needed for the transferred decoder to converge (Eq. 9). Verdict: standard.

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

- The abstract credits transfer learning, but transfer without scheduled sampling scores 54.3% WER (Table 3), level with TaLNet* at 55.9%.
- "Speech reconstructed using our proposed method significantly outperformed all baselines (DNN, BLSTM and without transfer learning) in terms of both naturalness and intelligibility" (Abstract) rests on no statistical test; the MUSHRA section states the outcome from Fig. 5 alone, with 20 listeners.
- The DNN and BLSTM baselines use STRAIGHT mel-cepstra and F0, TaLNet mel spectrograms and Parallel WaveGAN, so the "over 30%" WER reduction over the BLSTM in Table 1 (31.9%) mixes vocoder and model<!--calc-->; against TaLNet*, which shares the vocoder, it is 34.7%<!--calc-->.
- All test speakers are training speakers, fine-tuned on in Stage 4 (Fig. 2), so "multi-speaker" means pooled training, not unseen speakers.
- The silent model never saw silent articulation, as the authors state; 77.3% against 34.4% audible WER (Table 4) is a failure case.

## What the field needs next

- M03: a factorial ablation of transfer and scheduled sampling, varying TTS corpus size, over repeated runs.
- M03/M12: transfer tested on held-out TaL80 speakers without fine-tuning.
- M04: silent-mode training, which Zheng et al. began [[3]](#ref-3) (59.960% to 43.114% silent WER).

## Questions for the authors

- What data trained the Parallel WaveGAN vocoder, and does it include TaL speakers?
- Were the DNN and BLSTM baselines fine-tuned per speaker, and which vocoder produced their waveforms?
- What is the WER of TaLNet* trained with teacher forcing only?
- How many silent utterances and speakers enter Table 4?

## Appendix: literature search

- M03 audio-only-decoder-pretraining. Inclusion rule: neural systems that generate speech from a measured articulatory or visual signal (video, ultrasound, EMG, EMA, PMA), first public 2015-01 to 2020-07 (prior to the target's 2021-02), from the speech-synthesis topic tables plus every such decoder the target cites; recognition-then-TTS cascades, talking heads, audio-input enhancement, inversion and reviews excluded; earlier statistical systems excluded because they have no neural generator; versions merged. Brain-to-speech systems are outside this boundary, which follows the target's setting of signals measured at the articulators or face; there, Angrick et al. 2019 [[4]](#ref-4) train a vocoder on an external corpus but transfer no acoustic decoder. The conference date 2021-02 is used; under the online date 2021-05, Csapó et al. 2020 (external vocoder only) and Gaddy and Klein 2020 (paired only) would become prior, and no prior would transfer an acoustic decoder. Design labels (confirmed, unique studies): 35 prior studies; generator trained on the paired corpus only 31; audio autoencoder on the corpus's own speech 2 [[7]](#ref-7), [[8]](#ref-8); decoder or vocoder from an external speech corpus 0; no source text 2. [concurrent] (2020-08 to 2021-08): 6 studies, one with the same design [[9]](#ref-9). Topic table: 30 unique studies by pattern match, 1526 slot-filled. Whole-collection keyword search for TTS or Tacotron pre-training and transfer: every match first public before 2021-08 checked; no prior with the same design. Known-item recall 0.67 (this review's run). Deciding priors read: [[7]](#ref-7), [[8]](#ref-8), [[5]](#ref-5), [[9]](#ref-9), [[4]](#ref-4); also read for the topic: [[11]](#ref-11), [[10]](#ref-10).
- M06 ultrasound-to-speech-network-architecture. Inclusion rule: ultrasound-to-acoustic mapping studies, with or without lip video, first public before 2020-08, labelled by mapping design. Design labels (confirmed, unique studies): 16 prior; frame-wise or fixed-window neural regression 10; statistical mapping or recognition then synthesis 6; autoregressive sequence decoder 0; cross-signal priors 2 [[5]](#ref-5), [[6]](#ref-6). Topic table: 51 unique studies by pattern match, fully connected DNN in 37; known-item recall 1.0 (topic table). Also read: [[2]](#ref-2).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, J., Richmond, K., Ling, Z., Dai, L. “TaLNet: Voice Reconstruction from Tongue and Lip Articulation with Transfer Learning from Text-to-Speech Synthesis.” *Proceedings of the AAAI Conference on Artificial Intelligence (AAAI-21)*, 2021, 35(16), 14402-14410. doi:[10.1609/aaai.v35i16.17693](https://doi.org/10.1609/aaai.v35i16.17693). Target. [wiki: doi-10.1609-aaai.v35i16.17693](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v35i16.17693/article.md)
2. <a id="ref-2"></a>Ribeiro, M. S., Sanger, J., Zhang, J., Eshky, A., Wrench, A., Richmond, K., et al. “TaL: A Synchronised Multi-Speaker Corpus of Ultrasound Tongue Imaging, Audio, and Lip Videos.” *2021 IEEE Spoken Language Technology Workshop (SLT)*, 2021, 1109-1116. doi:[10.1109/SLT48900.2021.9383619](https://doi.org/10.1109/SLT48900.2021.9383619). arXiv:[2011.09804](https://arxiv.org/abs/2011.09804). Concurrent; same corpus, split and recognizer; BLSTM baseline. [concurrent] [wiki: arxiv-2011.09804](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.09804/article.md) [wiki: doi-10.1109-slt48900.2021.9383619](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-slt48900.2021.9383619/article.md)
3. <a id="ref-3"></a>Zheng, R., Ai, Y., Ling, Z. “Speech Reconstruction from Silent Tongue and Lip Articulation By Pseudo Target Generation and Domain Adversarial Training.” *arXiv preprint*, 2023. doi:[10.48550/arXiv.2304.05574](https://doi.org/10.48550/arXiv.2304.05574). arXiv:[2304.05574](https://arxiv.org/abs/2304.05574). Later; re-runs TaLNet on TaL. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-reconstruction-from-silent-tongue-and-lip-articulation-by-pseudo-target-generation-and-domain-adversarial-training) [wiki: arxiv-2304.05574](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2304.05574/article.md)
4. <a id="ref-4"></a>Angrick, M., Herff, C., Mugler, E., Tate, M. C., Slutzky, M. W., Krusienski, D. J., et al. “Speech synthesis from ECoG using densely connected 3D convolutional neural networks.” *Journal of Neural Engineering*, 2019, 16(3), 036019. doi:[10.1088/1741-2552/ab0c59](https://doi.org/10.1088/1741-2552/ab0c59). Prior; external-corpus vocoder in brain-to-speech. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-synthesis-from-ecog-using-densely-connected-3d-convolutional-neural-networks) [wiki: doi-10.1101-478644](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1101-478644/article.md) [wiki: pmc-6822609-3dcnn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-6822609-3dcnn/article.md)
5. <a id="ref-5"></a>Prajwal, K. R., Mukhopadhyay, R., Namboodiri, V. P., Jawahar, C. “Learning Individual Speaking Styles for Accurate Lip to Speech Synthesis.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2020, 13793-13802. doi:[10.1109/CVPR42600.2020.01381](https://doi.org/10.1109/CVPR42600.2020.01381). arXiv:[2005.08209](https://arxiv.org/abs/2005.08209). Prior; deciding prior for M03 and M06. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-individual-speaking-styles-for-accurate-lip-to-speech-synthesis) [wiki: arxiv-2005.08209](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.08209/article.md) [wiki: cvf-prajwal20-lip2wav](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-prajwal20-lip2wav/article.md)
6. <a id="ref-6"></a>Qu, L., Weber, C., Wermter, S. “LipSound: Neural Mel-Spectrogram Reconstruction for Lip Reading.” *Proc. Interspeech 2019*, 2019, 2768-2772. doi:[10.21437/Interspeech.2019-1393](https://doi.org/10.21437/Interspeech.2019-1393). Prior; cross-signal sequence decoder for M06. [wiki: isca-qu19-lipsound](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-qu19-lipsound/article.md) [wiki: isca-qu19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-qu19_interspeech/article.md)
7. <a id="ref-7"></a>Akbari, H., Arora, H., Cao, L., Mesgarani, N. “Lip2AudSpec: Speech Reconstruction from Silent Lip Movements Video.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2018, 2516-2520. doi:[10.1109/ICASSP.2018.8461856](https://doi.org/10.1109/ICASSP.2018.8461856). arXiv:[1710.09798](https://arxiv.org/abs/1710.09798). Prior; deciding prior for M03. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip2audspec-speech-reconstruction-from-silent-lip-movements-video) [wiki: arxiv-1710.09798](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1710.09798/article.md)
8. <a id="ref-8"></a>Uttam, S., Kumar, Y., Sahrawat, D., Aggarwal, M., Shah, R. R., Mahata, D., et al. “Hush-Hush Speak: Speech Reconstruction Using Silent Videos.” *Proc. Interspeech 2019*, 2019, 136-140. doi:[10.21437/Interspeech.2019-3269](https://doi.org/10.21437/Interspeech.2019-3269). Prior; deciding prior for M03. [wiki: isca-uttam19-hushhush](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uttam19-hushhush/article.md) [wiki: isca-uttam19_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-uttam19_interspeech/article.md)
9. <a id="ref-9"></a>Zainkó, C., Tóth, L., Shandiz, A. H., Gosztolya, G., Markó, A., Németh, G., et al. “Adaptation of Tacotron2-based Text-To-Speech for Articulatory-to-Acoustic Mapping using Ultrasound Tongue Imaging.” *Proc. 11th ISCA Speech Synthesis Workshop (SSW 11)*, 2021, 54-59. doi:[10.21437/SSW.2021-10](https://doi.org/10.21437/SSW.2021-10). arXiv:[2107.12051](https://arxiv.org/abs/2107.12051). Concurrent; same design, cites the target. [concurrent] [wiki: arxiv-2107.12051](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2107.12051/article.md)
10. <a id="ref-10"></a>Kefalas, T., Panagakis, Y., Pantic, M. “Large-scale unsupervised audio pre-training for video-to-speech synthesis.” *arXiv preprint*, 2023. doi:[10.48550/arXiv.2306.15464](https://doi.org/10.48550/arXiv.2306.15464). arXiv:[2306.15464](https://arxiv.org/abs/2306.15464). Later; audio-only decoder pre-training ablated on GRID. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/large-scale-unsupervised-audio-pre-training-for-video-to-speech-synthesis) [wiki: arxiv-2306.15464-v2apretrain](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2306.15464-v2apretrain/article.md)
11. <a id="ref-11"></a>Qu, L., Weber, C., Wermter, S. “LipSound2: Self-Supervised Pre-Training for Lip-to-Speech Reconstruction and Lip Reading.” *IEEE Transactions on Neural Networks and Learning Systems*, 2024, 35(2), 2772-2782. doi:[10.1109/TNNLS.2022.3191677](https://doi.org/10.1109/TNNLS.2022.3191677). arXiv:[2112.04748](https://arxiv.org/abs/2112.04748). Later; audio-visual pre-training. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipsound2-self-supervised-pre-training-for-lip-to-speech-reconstruction-and-lip-reading) [wiki: arxiv-2112.04748](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2112.04748/article.md) [wiki: doi-10.1109-tnnls.2022.3191677](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnnls.2022.3191677/article.md)
12. <a id="ref-12"></a>Csapó, T. G., Zainkó, C., Tóth, L., Gosztolya, G., Markó, A. “Ultrasound-Based Articulatory-to-Acoustic Mapping with WaveGlow Speech Synthesis.” *Proc. Interspeech 2020*, 2020, 2727-2731. doi:[10.21437/Interspeech.2020-1031](https://doi.org/10.21437/Interspeech.2020-1031). arXiv:[2008.03152](https://arxiv.org/abs/2008.03152). Concurrent; external vocoder only. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/ultrasound-based-articulatory-to-acoustic-mapping-with-waveglow-speech-synthesis) [wiki: isca-csapo20b-uswaveglow](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-csapo20b-uswaveglow/article.md) [wiki: arxiv-2008.03152](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2008.03152/article.md)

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
- [`components/M03/audio-only-decoder-pretraining.csv`](../../components/M03/audio-only-decoder-pretraining.csv): M03 topic "audio-only-decoder-pretraining", every candidate paper with its decision (1526 slot-filled, 30 pattern match, usual design in 9, 3 read in full)
- [`components/M06/ultrasound-to-speech-network-architecture.csv`](../../components/M06/ultrasound-to-speech-network-architecture.csv): M06 topic "ultrasound-to-speech-network-architecture", every candidate paper with its decision (7345 slot-filled, 51 pattern match, usual design in 37, 4 read in full)


## More reviews in Ultrasound & tongue imaging

- [Convolutional Neural Network-Based Age Estimation Using B-Mode Ultrasound Tongue Image](../convolutional-neural-network-based-age-estimation-using-b-mode-ultrasound-tongue-image/) (2021). Age output from tongue ultrasound is new but unproven: the random frame split shares children between training and validation, so speaker identity can explain the gain.
- [Improving Neural Silent Speech Interface Models by Adversarial Training](../improving-neural-silent-speech-interface-models-by-adversarial-training/) (2021). Standard on the adversarial loss: it predates the paper in video-to-speech and its gains are small, with no variance reported; behind on evaluation: no listening test.
- [Neural Speaker Embeddings for Ultrasound-based Silent Speech Interfaces](../neural-speaker-embeddings-for-ultrasound-based-silent-speech-interfaces/) (2021). Standard on embedding conditioning (2.4% relative MSE gain on seen speakers); behind on speaker recognition, which never separates speaker from recording session.
- [Silent versus modal multi-speaker speech recognition from ultrasound and video](../silent-versus-modal-multi-speaker-speech-recognition-from-ultrasound-and-video/) (2021). First multi-speaker test of silent against modal sentences from ultrasound and lips: 70% vs 40% WER on 81 speakers, all seen in training; later work reaches 47% silent; adaptation gains are small.
- [Speech Synthesis from Text and Ultrasound Tongue Image-based Articulatory Input](../speech-synthesis-from-text-and-ultrasound-tongue-image-based-articulatory-input/) (2021). Text+ultrasound input to DNN-TTS is standard: test MCD falls 0.015-0.229 dB on 8 speakers; BAP, voicing worsen on test, F0 correlation improves; no listening test.
- [Voice Activity Detection for Ultrasound-based Silent Speech Interfaces using Convolutional Neural Networks](../voice-activity-detection-for-ultrasound-based-silent-speech-interfaces-using-convolutional-neural-networks/) (2021). Frame-wise ultrasound CNN VAD and audio-VAD labels are standard; one-speaker file-split test is behind held-out-speaker VAD work; 85% is 11 points over majority.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

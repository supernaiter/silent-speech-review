# Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers

Yash Sonkar, Yasaswi Kilaru, Sudheera Yelimeli, Neil Shah, Vineet Gandhi. Interspeech 2026, pp. 6856-6860, 2026. [doi:10.21437/Interspeech.2026-3023](https://doi.org/10.21437/Interspeech.2026-3023)


**Section:** [Other sensors](../../README.md#other-sensors)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | TaL read sentences | Read sentences, audible speech |  | ● Standard (Corpus protocol.) |
| M02 Teacher signal | Mel spectrograms of parallel audio | Parallel audio as the training target |  | ● Standard (Corpus protocol.) |
| M03 Train / calibrate | 77-speaker pre-training, per-speaker fine-tuning | Multi-speaker pre-training, per-speaker fine-tuning |  | ● Standard (No WER before fine-tuning.) |
| M04 Use-time act | Utterance types not stated | Audible read speech |  | ✕ Not reported (The abstract frames the result as silent speech synthesis.) |
| M05 Sensing | Ultrasound scanlines as a 64x64 wedge | Midsagittal ultrasound scanlines |  | ● Standard (Lip video in the corpus is not used.) |
| M06 Decoding | 3D convolution plus six-layer self-attention encoder | Learned temporal layer over frames, of 34 prior | 14 of 34 | ▲ Ahead (Transferred from video-to-speech synthesis; absent from 39 earlier ultrasound studies.) |
| M07 Runtime aids | None | None |  | – Not applicable (Direct acoustic mapping without lexicon or language model.) |
| M08 Output | Mel spectrogram, HiFi-GAN | Mel or vocoder features, neural vocoder |  | ● Standard (As in the Conformer study.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | WER reference text not stated | Prompt text or transcript |  | ✕ Not reported (Not stated.) |
| M12 Evaluation | Whisper WER, no natural-speech reference | Recognizer WER with natural reference, of 6 recognizer-scored | 5 of 6 | ▼ Behind (Three of six baselines collapsed.) |
| M13 Hardware & limits | Real-time claimed from 19.17M parameters | Latency on stated hardware |  | ✕ Not reported (No latency.) |

</details>

## Verdict

Tongue2Speech's 15.93% WER [[1]](#ref-1) is the lowest tongue-only figure for the TaL1 speaker, against 27.9% from the TaL corpus paper on the same days [[2]](#ref-2), but the two share no measure (ESPnet there, Whisper Medium on an unstated partition here); the 31.64% multi-speaker figure likewise uses another split than the earlier 56.5% [[2]](#ref-2). No later study reports lower values. The changed component, a 3D convolutional front end feeding a six-layer self-attention encoder, is transferred from video-to-speech synthesis [[3]](#ref-3) and is ahead as the first such encoder made to work on ultrasound: none of 39 earlier ultrasound-to-speech studies uses it (Appendix). "Outperforming six strong baselines" (Abstract) overreaches: three of the six, both re-implementations and the authors' own 3D-CNN, sit at 99.1-99.3% WER (Table 1), so only three baselines produce intelligible speech. Evaluation is behind the best comparable work: 5 of 6 earlier recognizer-scored studies report the recognizer's error on natural speech, the target does not (Appendix). 

## Against the field, component by component

### M06 Processing: temporal model over ultrasound frames

**Usual approach:** 14 of 34 earlier ultrasound-to-speech studies with source text learn a temporal layer over frames, mostly 3D convolution with or without a recurrent layer [[2]](#ref-2), [[4]](#ref-4); the rest map single frames or fixed windows.

**State of the art:** 27.9% WER on tongue-only TaL1 from 3D-CNN plus BLSTM (2021) [[2]](#ref-2); the target's 15.93% (2026) uses another recognizer.

The one earlier self-attention model over ultrasound frames "matched the performance of the baseline" [[5]](#ref-5). The encoder itself is the 3D-stem plus conformer design of video-to-speech synthesis [[3]](#ref-3); within ultrasound-to-speech it is absent from all 39 earlier studies (Appendix), and its lead over the authors' recurrent variant holds on all five sessions (smallest 0.65 points, Day 3) and on TaL80 (1.59 points), one run each<!--calc-->, so it is ahead as a first working transfer. Still, the skip variant (24.15% against 15.93%, Table 1) also "uses a three-stage 3D convolutional encoder" (Sec. 5), so the lead is not a one-change ablation.

### M12 Evaluation: recognizer scoring and baselines

**Usual approach:** 6 of 39 earlier ultrasound-to-speech studies score synthesized speech with a recognizer, and 5 of those 6 report its error on the natural recordings, for example 0.5% on TaL1 [[2]](#ref-2), 3.55% [[4]](#ref-4) and 4.110% [[6]](#ref-6) on TaL80. Tongue2Speech gives no natural-speech value (Sec. 6).

**State of the art:** the TaL corpus protocol (2021), with a recognizer "not trained on audio data from the target speakers", remains the most fully specified on this corpus [[2]](#ref-2).

The paper calls multi-speaker WER assessment "scarce" (Sec. 1), yet earlier TaL work already did it [[2]](#ref-2), [[4]](#ref-4), [[6]](#ref-6). The missing ceiling undoes the claim that WERs "of 16% in single-speaker and 31% in multi-speaker evaluations" demonstrate "natural sounding and intelligible U2S" (Sec. 1): without Whisper Medium's WER on the natural test audio, neither figure can be read against natural speech, nor 15.93% against 27.9% with its 0.5% ceiling [[2]](#ref-2). Verdict: behind the best comparable work.

Table 1 also undoes "outperforming six strong baselines". Conformer-U2S and STN-CNN, re-implemented without code (Sec. 5), reach 99.26% and 99.08% WER, and the authors' own 3D-CNN gives 99.26%, identical to Conformer-U2S on all five days (Table 1); the authors group the three as failures of weak temporal aggregation (Sec. 6.1). Identical per-day WERs from different networks suggest degenerate output, which may lie in the shared training or scoring pipeline rather than in the architectures.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | TaL read sentences | Read sentences, audible speech | – | standard |
| M02 Training-only supervision | Mel spectrograms of parallel audio | Parallel audio as the training target | – | standard |
| M03 Training and adaptation | 77-speaker pre-training, per-speaker fine-tuning | Multi-speaker pre-training, per-speaker fine-tuning | – | standard |
| M04 Use-time action | Utterance types not stated | Audible read speech | – | not reported |
| M05 Sensors | Ultrasound scanlines as a 64x64 wedge | Midsagittal ultrasound scanlines | – | standard |
| M06 Processing and decoding | 3D convolution plus six-layer self-attention encoder | Learned temporal layer over frames, of 34 prior (14) | 27.9% WER, TaL1 tongue only, ESPnet ASR (2021) [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Mel spectrogram, HiFi-GAN | Mel or vocoder features, neural vocoder | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | WER reference text not stated | Prompt text or transcript | – | not reported |
| M12 Evaluation | Whisper WER, no natural-speech reference | Recognizer WER with natural reference, of 6 recognizer-scored (5) | 27.9% WER; 0.5% natural, TaL1 (2021) [[2]](#ref-2) | behind |
| M13 Device and cost | Real-time claimed from 19.17M parameters | Latency on stated hardware | – | not reported |

## Where the claims outrun the evidence

- Personalization: "speaker-specific fine tuning significantly restores intelligibility for unseen users" (Sec. 1) rests on post-fine-tuning WER of 27.62-46.07% for speakers 78-81 (Table 2), with no WER before fine-tuning; the authors concede zero-shot performance "remains challenging" (Sec. 1). Personalization also has more precedent than "relatively little attention" (Sec. 2) suggests: earlier work fine-tuned multi-speaker models per speaker [[2]](#ref-2), [[4]](#ref-4) and adapted them to new speakers [[7]](#ref-7).
- Real time: "enabling real-time applications" rests on 19.17M parameters (Sec. 1), with no latency figure or statement of attention causality (Sec. 4).
- Silent speech: the abstract points "toward practical silent speech synthesis", but the TaL utterance types used are not named (Sec. 3).

## What the field needs next

- M12: one fixed recognizer for TaL1 synthesis with its natural-audio WER.
- M06: BiLSTM against Transformer on the same 3D front end, with repeated runs.

## Questions for the authors

1. How were TaL1 sessions split into training and test data for Table 1?
2. What WER does Whisper Medium give on the natural test audio, and is the reference the prompt or a transcript?
3. Which TaL utterance types were used, and were shared prompts kept out of the TaL80 test split, given the 95/5 utterance-level split over 81 pooled speakers (Sec. 6.2)?
4. What WER does the 77-speaker model give on speakers 78-81 before fine-tuning?
5. Is the attention causal, and what is the latency on which hardware?
6. Why do 3D-CNN and Conformer-U2S give identical WERs on every day of Table 1?

## Appendix: literature search

**M06, ultrasound-to-speech-temporal-self-attention.** Inclusion rule: studies that map ultrasound tongue images (with or without lip video) to acoustic features or speech with a trained model; prior = first public before 2026-03, [concurrent] 2026-03 to 2027-03; design compared: how the mapping network integrates the frame sequence (learned temporal layer over frames: 3D convolution, ConvLSTM or convolution plus recurrent layer; self-attention over frames). Spatial transformer networks and cross-attention decoders aligned to another sequence do not count as self-attention; recognition-only, enhancement, inversion and reviews excluded; versions counted once. Counts: 7,345 unique studies slot-filled for M06; 51 unique studies by keyword matches (all years, upper bound). Population: 39 prior unique studies, 34 with source text and 5 without (target references 13, 18 and 19, an SSW 2025 study [[8]](#ref-8) and an ACM Multimedia 2024 tongue-and-lip study, both found by title search), plus 1 [concurrent] [[9]](#ref-9); 22 candidates excluded, the target among them. Learned temporal layer over frames: 14 of 34 (confirmed; 3D convolution in 12, 1D temporal convolution in 1, Conformer in 1). Self-attention over frames: 1 of 39 [[5]](#ref-5). 3D convolution feeding a multi-layer self-attention encoder: 0 of 39. The boundary is ultrasound input because ultrasound frames differ from lip video in geometry, frame rate and speaker dependence; across signals the design precedes the target in video-to-speech synthesis [[3]](#ref-3) and lip reading. Whole-collection keyword search for self-attention, Transformer encoder, Conformer or multi-head attention together with ultrasound, tongue and a synthesis term: 11 records, all checked (the Conformer study in three versions, the [concurrent] study, one enhancement study in two versions, four reviews, the target). Known-item recall: 1.0 (9 of 9 cited studies in the collection). Deciding priors read: [[5]](#ref-5), [[2]](#ref-2), [[3]](#ref-3); also read: [[7]](#ref-7).

**M12, ultrasound-to-speech-output-evaluation.** Inclusion rule: the same 39 prior studies; design compared: recognizer scoring of the synthesized speech (WER, CER or phone error) and, if present, the recognizer's error on the natural recordings of the same test set; listener tests are a separate design. Counts: 51 unique studies by keyword matches (all years, upper bound). Recognizer scoring confirmed in 6 of 39 (the ACM Multimedia 2024 study not classified): SottoVoce 2019, TaL 2021, TaLNet 2021, Zheng 2023, the Mandarin study and the SSW 2025 study. Natural-speech reference reported in 5 of the 6 [[10]](#ref-10), [[2]](#ref-2), [[4]](#ref-4), [[6]](#ref-6), [[11]](#ref-11). Known-item recall: 1.0 over the 9 cited studies of this population; the topic table's own seed set gives 0.57. Read: [[2]](#ref-2) (deciding prior).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Sonkar, Y., Kilaru, Y., Yelimeli, S., Shah, N., Gandhi, V. “Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers.” *Proc. Interspeech 2026*, 2026, 6856-6860. doi:[10.21437/Interspeech.2026-3023](https://doi.org/10.21437/Interspeech.2026-3023). Target. Proceedings paper. [wiki: isca-sonkar26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sonkar26_interspeech/article.md)
2. <a id="ref-2"></a>Ribeiro, M. S., Sanger, J., Zhang, J., Eshky, A., Wrench, A., Richmond, K., et al. “TaL: A Synchronised Multi-Speaker Corpus of Ultrasound Tongue Imaging, Audio, and Lip Videos.” *Proc. IEEE Spoken Language Technology Workshop (SLT 2021)*, 2021, 1109-1116. doi:[10.1109/SLT48900.2021.9383619](https://doi.org/10.1109/SLT48900.2021.9383619). arXiv:[2011.09804](https://arxiv.org/abs/2011.09804). Prior; best earlier tongue-only TaL1 synthesis WER and recognizer reference on natural speech (M06, M12); cited by the target as [25]. [wiki: arxiv-2011.09804](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.09804/article.md)
3. <a id="ref-3"></a>Mira, R., Haliassos, A., Petridis, S., Schuller, B. W., Pantic, M. “SVTS: Scalable Video-to-Speech Synthesis.” *Proc. Interspeech 2022*, 2022, 1836-1840. doi:[10.21437/Interspeech.2022-10770](https://doi.org/10.21437/Interspeech.2022-10770). arXiv:[2205.02058](https://arxiv.org/abs/2205.02058). Prior, cross-signal; 3D convolutional stem feeding a conformer for video-to-speech (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/svts-scalable-video-to-speech-synthesis) [wiki: arxiv-2205.02058](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2205.02058/article.md)
4. <a id="ref-4"></a>Zhang, J., Richmond, K., Ling, Z., Dai, L. “TaLNet: Voice Reconstruction from Tongue and Lip Articulation with Transfer Learning from Text-to-Speech Synthesis.” *Proc. AAAI Conference on Artificial Intelligence*, 2021, 35(16), 14402-14410. doi:[10.1609/aaai.v35i16.17693](https://doi.org/10.1609/aaai.v35i16.17693). Prior; 75-speaker TaL80 synthesis scored by ASR, per-speaker fine-tuning (M03, M12). [wiki: doi-10.1609-aaai.v35i16.17693](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v35i16.17693/article.md)
5. <a id="ref-5"></a>Ibrahimov, I., Zainkó, C., Gosztolya, G. “Conformer-based Ultrasound-to-Speech Conversion.” *Proc. Interspeech 2025*, 2025, 5578-5582. doi:[10.21437/Interspeech.2025-2147](https://doi.org/10.21437/Interspeech.2025-2147). arXiv:[2506.03831](https://arxiv.org/abs/2506.03831). Prior; the one earlier self-attention model over ultrasound frames (M06); re-implemented by the target as Conformer-U2S. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/conformer-based-ultrasound-to-speech-conversion) [wiki: isca-ibrahimov25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ibrahimov25_interspeech/article.md) [wiki: isca-ibrahimov25-usconformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ibrahimov25-usconformer/article.md) [wiki: arxiv-2506.03831](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.03831/article.md)
6. <a id="ref-6"></a>Zheng, R., Ai, Y., Ling, Z. “Speech Reconstruction from Silent Tongue and Lip Articulation by Pseudo Target Generation and Domain Adversarial Training.” *Proc. IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP 2023)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096920](https://doi.org/10.1109/ICASSP49357.2023.10096920). arXiv:[2304.05574](https://arxiv.org/abs/2304.05574). Prior; ASR scoring of speech reconstructed from silent TaL articulation (M04, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-reconstruction-from-silent-tongue-and-lip-articulation-by-pseudo-target-generation-and-domain-adversarial-training) [wiki: arxiv-2304.05574](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2304.05574/article.md)
7. <a id="ref-7"></a>Tóth, L., Shandiz, A. H., Gosztolya, G., Csapó, T. G. “Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks.” *Proc. Interspeech 2023*, 2023, 1169-1173. doi:[10.21437/Interspeech.2023-1607](https://doi.org/10.21437/Interspeech.2023-1607). arXiv:[2305.19130](https://arxiv.org/abs/2305.19130). Prior; adaptation of a multi-speaker network to a new speaker (M03); re-implemented by the target as STN-CNN. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptation-of-tongue-ultrasound-based-silent-speech-interfaces-using-spatial-transformer-networks) [wiki: arxiv-2305.19130](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.19130/article.md) [wiki: isca-toth23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth23_interspeech/article.md)
8. <a id="ref-8"></a>Gosztolya, G., Ibrahimov, I., Zainkó, C. “How Silent Are Silent Speech Interfaces? Speech Reconstruction From Whispered and Silent Ultrasound Tongue Images.” *Proc. 13th ISCA Speech Synthesis Workshop (SSW 2025)*, 2025, 157-162. doi:[10.21437/SSW.2025-24](https://doi.org/10.21437/SSW.2025-24). Prior; phone-level ASR scoring of synthesized speech (M12); not cited by the target.
9. <a id="ref-9"></a>Ibrahimov, I., Gosztolya, G., Zainkó, C. “On the Role of the Tongue Region in Ultrasound-to-Acoustic Mapping.” *Proc. Interspeech 2026*, 2026. <https://www.isca-archive.org/interspeech_2026/ibrahimov26_interspeech.pdf> Concurrent; same conference; cross-attention gating, no recognizer scoring (M06). [concurrent] [wiki: isca-ibrahimov26-tongueroi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ibrahimov26-tongueroi/article.md)
10. <a id="ref-10"></a>Kimura, N., Kono, M., Rekimoto, J. “SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks.” *Proc. CHI Conference on Human Factors in Computing Systems*, 2019. doi:[10.1145/3290605.3300376](https://doi.org/10.1145/3290605.3300376). Prior; recognizer scoring with a natural-speech reference (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sottovoce) [wiki: doi-10.1145-3290605.3300376](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3290605.3300376/article.md) [wiki: arxiv-2303.01758](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.01758/article.md) [wiki: sottovoce](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/sottovoce/article.md)
11. <a id="ref-11"></a>Li, F., Shen, F., Ma, D., Zhou, J., Zhang, S., Wang, L., et al. “End-to-End Mandarin Speech Reconstruction Based on Ultrasound Tongue Images Using Deep Learning.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2025, 33, 140-149. doi:[10.1109/TNSRE.2024.3520498](https://doi.org/10.1109/TNSRE.2024.3520498). Prior; ASR scoring of reconstructed and original speech (M12). [wiki: doi-10.1109-tnsre.2024.3520498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2024.3520498/article.md)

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
- [`components/M06/ultrasound-to-speech-temporal-self-attention.csv`](../../components/M06/ultrasound-to-speech-temporal-self-attention.csv): M06 topic "ultrasound-to-speech-temporal-self-attention", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)
- [`components/M12/ultrasound-to-speech-output-evaluation.csv`](../../components/M12/ultrasound-to-speech-output-evaluation.csv): M12 topic "ultrasound-to-speech-output-evaluation", every candidate paper with its decision (6960 slot-filled, 51 pattern match, usual design in 21, 3 read in full)


## More reviews in Other sensors

- [An in-sensor communication electronic textile for imperceptible and ultrarobust silent speech](../an-in-sensor-communication-electronic-textile-for-imperceptible-and-ultrarobust-silent-speech/) (2026). No shared benchmark with earlier neck-worn or radio-frequency speech sensors (98.7% on five phrases); its surface-wave textile is new, but no aphasic user was tested.
- [Metric-Based Few-Shot Learning Framework for User-Defined Vocabulary Registration in Electromyography-Based Silent Speech Interfaces](../metric-based-few-shot-learning-framework-for-user-defined-vocabulary-registration-in-electromyograph/) (2026). First EMG-speech result for enrolling unseen silent words from one example (82.85%, 20 words); the scheme existed on lip video since 2017, and the best setup still trains on each new user.
- [Optimal sensor set for MEG-based spontaneous and intended speech decoding toward practical communication](../optimal-sensor-set-for-meg-based-spontaneous-and-intended-speech-decoding-toward-practical-commu/) (2026). Below the best matched result on its own data (64.9% vs 67.19%, uncued intended yes/no). The 7-8-sensor gain is a selection-curve peak with no independent held-out score; no movement control.
- [Personalizing Myoelectric Silent Speech Interfaces via Cross-Speaker Training and Voice Timbre Control](../personalizing-myoelectric-silent-speech-interfaces-via-cross-speaker-training-and-voice-timbre-contr/) (2026). First causal silent-EMG voice synthesis with a selectable voice (32 ms, 17 speakers); silent-speech error rates stay at 60.1-68.6% and the cross-speaker gain is set against from-scratch models.
- [Speaker-Independent Speech Synthesis from Real-time MRI Articulatory Data](../speaker-independent-speech-synthesis-from-real-time-mri-articulatory-data/) (2026). No earlier match: speech decoded from the MRI of four held-out speakers reaches 4.5-11.1% dWER on read speech, but the speaker path is never ablated and voice similarity barely separates gender.
- [UltraUNet: Real-Time Ultrasound Tongue Segmentation for Diverse Linguistic and Imaging Conditions](../ultraunet-real-time-ultrasound-tongue-segmentation-for-diverse-linguistic-and-imaging-conditions/) (2026). No shared yardstick: Dice 0.855 ties the authors' own U-Net (0.853) within spread; 250 fps follows 287 fps in 2022; annotator agreement never measured; widest one-source cross-corpus test.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

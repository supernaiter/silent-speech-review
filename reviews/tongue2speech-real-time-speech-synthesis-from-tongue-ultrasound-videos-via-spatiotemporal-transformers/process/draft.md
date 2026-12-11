# Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers

Yash Sonkar, Yasaswi Kilaru, Sudheera Yelimeli, Neil Shah, Vineet Gandhi. Interspeech 2026, pp. 6856-6860, 2026. [doi:10.21437/Interspeech.2026-3023](https://doi.org/10.21437/Interspeech.2026-3023)

## Verdict

Tongue2Speech's 15.93% WER [[1]](#ref-1) is the lowest tongue-only figure reported for the TaL1 speaker, against 27.9% for the 3D-CNN plus BLSTM of the TaL corpus paper on the same days [[2]](#ref-2), but the two share no measure (ESPnet there, Whisper Medium on an unstated partition here); no later study reports a lower value. The changed component, a 3D convolutional front end feeding a six-layer self-attention encoder, is ahead by design: none of 38 earlier ultrasound-to-speech studies uses it (Appendix). "Outperforming six strong baselines" (Abstract) overreaches: both external baselines are re-implementations near 99% WER (Table 1), so the working comparisons are the authors' own variants. Evaluation is behind the best comparable work: 4 of 6 earlier recognizer-scored studies report the recognizer's error on natural speech, the target does not (Appendix). Personalization lacks a before-fine-tuning WER and "real-time" a latency figure (Sec. 6.2, Sec. 4).

## Against the field, component by component

### M06 Processing: temporal model over ultrasound frames

**Usual approach:** 13 of 34 earlier ultrasound-to-speech studies with source text learn a temporal layer over frames, mostly 3D convolution with or without a recurrent layer [[2]](#ref-2), [[3]](#ref-3); the rest map single frames or fixed windows. Tongue2Speech puts a six-layer Transformer encoder on per-frame 3D-convolutional embeddings (Sec. 4).

**State of the art:** the best earlier tongue-only TaL1 result was 27.9% WER from 3D-CNN plus BLSTM (2021) [[2]](#ref-2); the target's 15.93% (2026) is lower under another recognizer.

The one earlier self-attention model over ultrasound frames (2025), trained per speaker on four TaL80 speakers, "matched the performance of the baseline" [[4]](#ref-4). A 3D front end feeding a multi-layer self-attention stack is absent from all 38 earlier studies (Appendix), so the design is ahead. The support is narrower: against the authors' variants with the same data, loss and vocoder, it gives 15.93% versus 24.15% (3D-CNN+BiLSTM with skip connections) and 36.46% (plain 3D-CNN+BiLSTM) (Table 1), but the skip variant also "uses a three-stage 3D convolutional encoder" (Sec. 5), so the 8-point lead is not a one-change ablation.

### M12 Evaluation: recognizer scoring and baselines

**Usual approach:** 6 of 38 earlier ultrasound-to-speech studies score synthesized speech with a recognizer, and 4 of those 6 report its error on the natural recordings, for example 0.5% on TaL1 [[2]](#ref-2) and 3.55% on TaL80 [[3]](#ref-3). Tongue2Speech gives no natural-speech value (Sec. 6).

**State of the art:** the TaL corpus protocol (2021), a recognizer "not trained on audio data from the target speakers" with 0.5% on natural TaL1 speech, remains the most fully specified on this corpus [[2]](#ref-2).

The paper calls multi-speaker WER assessment "scarce" (Sec. 1), yet its own corpus reference scored TaL synthesis by ASR [[2]](#ref-2), as did TaLNet on 75 speakers [[3]](#ref-3) and two further earlier studies [[5]](#ref-5), [[6]](#ref-6). Without Whisper Medium's WER on the natural test audio, 15.93% cannot be set against 27.9% with its 0.5% ceiling [[2]](#ref-2): behind the best comparable work.

This also undoes "outperforming six strong baselines". Conformer-U2S and STN-CNN were re-implemented without code (Sec. 5) and reach 99.26% and 99.08% WER, which the authors attribute to the architectures (Sec. 6.1). The Conformer source reports synthesis on par with a 2D-CNN on single-session TaL80 speakers [[4]](#ref-4), so a collapse on a multi-session speaker with more data points to the re-implementation. The authors themselves note that re-implemented MSE "may differ due to variations in normalization procedures" (Sec. 5).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | TaL read sentences | Read sentences, audible speech | – | standard |
| M02 Training-only supervision | Mel spectrograms of parallel audio | Parallel audio as the training target | – | standard |
| M03 Training and adaptation | 77-speaker pre-training, per-speaker fine-tuning | Multi-speaker pre-training, per-speaker fine-tuning | – | standard |
| M04 Use-time action | Utterance types not stated | Audible read speech | – | not reported |
| M05 Sensors | Ultrasound scanlines as a 64x64 wedge | Midsagittal ultrasound scanlines | – | standard |
| M06 Processing and decoding | 3D convolution plus six-layer self-attention encoder | Learned temporal layer over frames, of 34 prior (13) | 27.9% WER, TaL1 tongue only, ESPnet ASR (2021) [[2]](#ref-2) | ahead |
| M07 Lexicon and LM | None | None | – | not applicable |
| M08 Output | Mel spectrogram, HiFi-GAN | Mel or vocoder features, neural vocoder | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | WER reference text not stated | Prompt text or transcript | – | not reported |
| M12 Evaluation | Whisper WER, no natural-speech reference | Recognizer WER with natural reference, of 6 recognizer-scored (4) | 27.9% WER; 0.5% natural, TaL1 (2021) [[2]](#ref-2) | behind |
| M13 Device and cost | Real-time claimed from 19.17M parameters | Latency on stated hardware | – | not reported |

## Where the claims outrun the evidence

- Personalization: "speaker-specific fine tuning significantly restores intelligibility for unseen users" (Sec. 1) rests on post-fine-tuning WER of 27.62-46.07% for speakers 78-81 (Table 2), with no WER before fine-tuning; the authors concede zero-shot performance "remains challenging" (Sec. 1). Nor is personalization neglected (Sec. 2): earlier work fine-tuned multi-speaker models per speaker [[2]](#ref-2), [[3]](#ref-3) and adapted them to new speakers [[7]](#ref-7).
- Multi-speaker split: the 31.64% comes from a 95/5 utterance-level split over 81 pooled speakers (Sec. 6.2), so test speakers are training speakers.
- Real time: "enabling real-time applications" rests on 19.17M parameters (Sec. 1); no latency is reported and attention causality is not stated (Sec. 4).
- Silent speech: the abstract points "toward practical silent speech synthesis", but the TaL utterance types used are not named (Sec. 3); silent TaL articulation was addressed earlier [[5]](#ref-5).

## What the field needs next

- M12: one fixed recognizer for TaL1 synthesis with its natural-audio WER, so 15.93% and 27.9% become comparable.
- M06: BiLSTM against Transformer on the same 3D front end, with repeated runs.
- M03: held-out-speaker WER before and after fine-tuning.

## Questions for the authors

1. How were TaL1 sessions split into training and test data for Table 1?
2. What WER does Whisper Medium give on the natural test audio, and is the reference the prompt or a transcript?
3. Which TaL utterance types were used, and were shared prompts excluded from the TaL80 test split?
4. What WER does the 77-speaker model give on speakers 78-81 before fine-tuning?
5. Is the attention causal, and what is the latency on which hardware?

## Appendix: literature search

**M06, ultrasound-to-speech-temporal-self-attention.** Inclusion rule: studies that map ultrasound tongue images (with or without lip video) to acoustic features or speech with a trained model; prior = first public before 2026-03, [concurrent] 2026-03 to 2027-03; design compared: how the mapping network integrates the frame sequence (learned temporal layer over frames: 3D convolution, ConvLSTM or convolution plus recurrent layer; self-attention over frames). Spatial transformer networks and cross-attention decoders aligned to another sequence do not count as self-attention; recognition-only, enhancement, inversion and reviews excluded; versions counted once. Counts: 7,345 unique studies slot-filled for M06; 51 unique studies by keyword matches (all years, upper bound). Population: 38 prior unique studies, 34 with source text and 4 without (target references 13, 18 and 19, and an SSW 2025 study found by title search [[6]](#ref-6)), plus 1 [concurrent] [[8]](#ref-8); 22 candidates excluded, the target among them. Learned temporal layer over frames: 13 of 34 (confirmed). Self-attention over frames: 1 of 38 [[4]](#ref-4). 3D convolution feeding a multi-layer self-attention encoder: 0 of 38. Whole-collection keyword search for self-attention, Transformer encoder, Conformer or multi-head attention together with ultrasound, tongue and a synthesis term: 11 records, all checked (the Conformer study in three versions, the [concurrent] study, one enhancement study in two versions, four reviews, the target). Known-item recall: 1.0 (9 of 9 cited studies in the collection). Deciding priors read: [[4]](#ref-4), [[2]](#ref-2); also read: [[7]](#ref-7).

**M12, ultrasound-to-speech-output-evaluation.** Inclusion rule: the same 38 prior studies; design compared: recognizer scoring of the synthesized speech (WER, CER or phone error) and, if present, the recognizer's error on the natural recordings of the same test set; listener tests are a separate design. Counts: 51 unique studies by keyword matches (all years, upper bound). Recognizer scoring confirmed in 6 of 38: SottoVoce 2019, TaL 2021, TaLNet 2021, Zheng 2023, the Mandarin study and the SSW 2025 study. Natural-speech reference reported in 4 of the 6 [[9]](#ref-9), [[2]](#ref-2), [[3]](#ref-3), [[10]](#ref-10). Known-item recall: 1.0 over the 9 cited studies of this population; the topic table's own seed set gives 0.57. Read: [[2]](#ref-2) (deciding prior).

## References

Numbered by first citation. BibTeX in the same order and keys: [tongue2speech-real-time-speech-synthesis-from-tongue-ultrasound-videos-via-spatiotemporal-transformers.bib](tongue2speech-real-time-speech-synthesis-from-tongue-ultrasound-videos-via-spatiotemporal-transformers.bib).

1. <a id="ref-1"></a>Sonkar, Y., Kilaru, Y., Yelimeli, S., Shah, N., Gandhi, V. “Tongue2Speech: Real-Time Speech Synthesis from Tongue Ultrasound Videos via Spatiotemporal Transformers.” *Proc. Interspeech 2026*, 2026, 6856-6860. doi:[10.21437/Interspeech.2026-3023](https://doi.org/10.21437/Interspeech.2026-3023). Target. Proceedings paper; no preprint found. [wiki: isca-sonkar26_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-sonkar26_interspeech/article.md)
2. <a id="ref-2"></a>Ribeiro, M. S., Sanger, J., Zhang, J., Eshky, A., Wrench, A., Richmond, K., et al. “TaL: A Synchronised Multi-Speaker Corpus of Ultrasound Tongue Imaging, Audio, and Lip Videos.” *Proc. IEEE Spoken Language Technology Workshop (SLT 2021)*, 2021, 1109-1116. doi:[10.1109/SLT48900.2021.9383619](https://doi.org/10.1109/SLT48900.2021.9383619). arXiv:[2011.09804](https://arxiv.org/abs/2011.09804). Prior; best earlier tongue-only TaL1 synthesis WER and recognizer reference on natural speech (M06, M12); cited by the target as [25]. [wiki: arxiv-2011.09804](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.09804/article.md)
3. <a id="ref-3"></a>Zhang, J., Richmond, K., Ling, Z., Dai, L. “TaLNet: Voice Reconstruction from Tongue and Lip Articulation with Transfer Learning from Text-to-Speech Synthesis.” *Proc. AAAI Conference on Artificial Intelligence*, 2021, 35(16), 14402-14410. doi:[10.1609/aaai.v35i16.17693](https://doi.org/10.1609/aaai.v35i16.17693). Prior; 75-speaker TaL80 synthesis scored by ASR, per-speaker fine-tuning (M03, M12). [wiki: doi-10.1609-aaai.v35i16.17693](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v35i16.17693/article.md)
4. <a id="ref-4"></a>Ibrahimov, I., Zainkó, C., Gosztolya, G. “Conformer-based Ultrasound-to-Speech Conversion.” *Proc. Interspeech 2025*, 2025, 5578-5582. doi:[10.21437/Interspeech.2025-2147](https://doi.org/10.21437/Interspeech.2025-2147). arXiv:[2506.03831](https://arxiv.org/abs/2506.03831). Prior; the one earlier self-attention model over ultrasound frames (M06); re-implemented by the target as Conformer-U2S. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/conformer-based-ultrasound-to-speech-conversion) [wiki: isca-ibrahimov25_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ibrahimov25_interspeech/article.md) [wiki: isca-ibrahimov25-usconformer](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ibrahimov25-usconformer/article.md) [wiki: arxiv-2506.03831](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.03831/article.md)
5. <a id="ref-5"></a>Zheng, R., Ai, Y., Ling, Z. “Speech Reconstruction from Silent Tongue and Lip Articulation by Pseudo Target Generation and Domain Adversarial Training.” *arXiv preprint*, 2023. arXiv:[2304.05574](https://arxiv.org/abs/2304.05574). Prior; ASR scoring of speech reconstructed from silent TaL articulation (M04, M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/speech-reconstruction-from-silent-tongue-and-lip-articulation-by-pseudo-target-generation-and-domain-adversarial-training) [wiki: arxiv-2304.05574](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2304.05574/article.md)
6. <a id="ref-6"></a>Gosztolya, G., Ibrahimov, I., Zainkó, C. “How Silent Are Silent Speech Interfaces? Speech Reconstruction From Whispered and Silent Ultrasound Tongue Images.” *Proc. 13th ISCA Speech Synthesis Workshop (SSW 2025)*, 2025. doi:[10.21437/SSW.2025-24](https://doi.org/10.21437/SSW.2025-24). Prior; phone-level ASR scoring of synthesized speech (M12); not cited by the target.
7. <a id="ref-7"></a>Tóth, L., Shandiz, A. H., Gosztolya, G., Csapó, T. G. “Adaptation of Tongue Ultrasound-Based Silent Speech Interfaces Using Spatial Transformer Networks.” *Proc. Interspeech 2023*, 2023, 1169-1173. doi:[10.21437/Interspeech.2023-1607](https://doi.org/10.21437/Interspeech.2023-1607). arXiv:[2305.19130](https://arxiv.org/abs/2305.19130). Prior; adaptation of a multi-speaker network to a new speaker (M03); re-implemented by the target as STN-CNN. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/adaptation-of-tongue-ultrasound-based-silent-speech-interfaces-using-spatial-transformer-networks) [wiki: arxiv-2305.19130](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2305.19130/article.md) [wiki: isca-toth23_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-toth23_interspeech/article.md)
8. <a id="ref-8"></a>Ibrahimov, I., Gosztolya, G., Zainkó, C. “On the Role of the Tongue Region in Ultrasound-to-Acoustic Mapping.” *Proc. Interspeech 2026*, 2026. <https://www.isca-archive.org/interspeech_2026/ibrahimov26_interspeech.pdf> Concurrent; same conference; cross-attention gating, no recognizer scoring (M06). [concurrent] [wiki: isca-ibrahimov26-tongueroi](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ibrahimov26-tongueroi/article.md)
9. <a id="ref-9"></a>Kimura, N., Kono, M., Rekimoto, J. “SottoVoce: An Ultrasound Imaging-Based Silent Speech Interaction Using Deep Neural Networks.” *Proc. CHI Conference on Human Factors in Computing Systems*, 2019. doi:[10.1145/3290605.3300376](https://doi.org/10.1145/3290605.3300376). Prior; recognizer scoring with a natural-speech reference (M12). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/sottovoce) [wiki: doi-10.1145-3290605.3300376](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1145-3290605.3300376/article.md) [wiki: arxiv-2303.01758](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.01758/article.md) [wiki: sottovoce](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/sottovoce/article.md)
10. <a id="ref-10"></a>Li, F., Shen, F., Ma, D., Zhou, J., Zhang, S., Wang, L., et al. “End-to-End Mandarin Speech Reconstruction Based on Ultrasound Tongue Images Using Deep Learning.” *IEEE Transactions on Neural Systems and Rehabilitation Engineering*, 2025, 33, 140-149. doi:[10.1109/TNSRE.2024.3520498](https://doi.org/10.1109/TNSRE.2024.3520498). Prior; ASR scoring of reconstructed and original speech (M12). [wiki: doi-10.1109-tnsre.2024.3520498](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-tnsre.2024.3520498/article.md)

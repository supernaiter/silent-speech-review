# Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning

Xinmeng Xu, Haoran Xie, S. Joe Qin, Lin Li, Xiaohui Tao, Fu Lee Wang. arXiv preprint, 2026. [arXiv:2605.01673](https://arxiv.org/abs/2605.01673)

## Verdict

On audio-visual speech recognition averaged over clean audio and added noise at 10 to −5 dB, DPC-Net's 4.6% (LRS2) and 3.9% (LRS3) WER [[1]](#ref-1) were level with the best prior result, AD-AVSR's 4.8% and 4.0% [[2]](#ref-2), and no later result on this protocol has passed them; on clean audio its 2.3% and 2.0% remain well behind the 1.5% and 0.9% that Auto-AVSR reached with 3,448 hours of training data [[3]](#ref-3). The one component it changes is fusion: per input it picks one intermediate fusion stage and corrects it with support from all stages, which none of 229 earlier AVSR decoders does (Appendix), so the design is ahead. In its own pipeline the module carries most of the result (9.5% to 4.6% on LRS2, Table VIII); against the one re-trained competitor, AV-RelScore, it gains 22% relative on LRS2 but 7% on LRS3<!--calc-->. The claim of the lowest average WER on both corpora is weaker than it reads: the LRS3 lead over AD-AVSR is 0.1 points against a copied row, below the 0.12 to 0.13 point spread the authors measured at one LRS2 condition (Table VII). The training data, noise type and AVSR backbone are not stated, and the bracket citations do not match the reference list (Sec. V).

## Against the field, component by component

### M06 Processing: choice of fusion stage

**Usual approach:** AVSR decoders fuse audio and video at fixed positions; 3 of 229 earlier decoders fuse at several fixed encoder layers, as MLCA-AVSR does [[4]](#ref-4), and none chooses the fusion stage per input (0 of 229, Appendix). Earlier robustness designs adapt differently: AV-RelScore weights each stream per time step [[5]](#ref-5), and AD-AVSR prunes weakly correlated audio-visual feature pairs [[2]](#ref-2). DPC-Net scores every stage, corrects the worst one at inference and leaves the Conformer, CTC branch and decoder unchanged (Sec. V-A).

**State of the art:** on the averaged noise protocol the best prior system is AD-AVSR (2025) at 4.8% (LRS2) and 4.0% (LRS3) [[2]](#ref-2); DPC-Net is 0.2 and 0.1 points lower, 4% and 3% relative<!--calc-->, and no [concurrent] or [later] decoder reports this protocol (Appendix). On clean audio the gap reverses: 2.3% and 2.0% against 1.5% and 0.9% for Auto-AVSR (2023) [[3]](#ref-3), with a stated training budget the target lacks.

The internal evidence is consistent: generic cross-attention in place of DPC-Net gives 8.2% on LRS2 against 4.6% (Table VIII), and perturbing the selected stage of a frozen model raises WER by 0.54 points while completing it recovers 0.36 (Sec. VII-B). The label-matched external comparison is AV-RelScore re-trained under the same split, optimizer and schedule (Sec. V-B): 5.9% against 4.6% on LRS2 and 4.2% against 3.9% on LRS3 (Table V). The verdict is ahead by design: none of the three deciding priors selects a stage, no speech decoder in any signal does (Appendix), and the result repeats on two corpora and over five runs at one LRS2 condition. The authors note that degraded video makes local audio-visual agreement a less stable cue (Sec. VI-A), the term the stage score relies on.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS2 and LRS3 speech | Voiced speech | – | standard |
| M02 Training-only supervision | CTC and attention losses of the backbone | Transcribed speech | – | standard |
| M03 Training and adaptation | Backbone recipe; training data and noise not stated | Supervised training on transcribed audio-visual speech | – | not reported |
| M04 Use-time action | Voiced speech, face visible | Voiced speech | – | standard |
| M05 Sensors | Microphone and face video | Camera plus microphone | – | standard |
| M06 Processing and decoding | Per-input choice of one fusion stage, gated correction from all stages | Fusion at fixed positions, 229 of 229 prior (229) | [[2]](#ref-2) 4.8% LRS2, 4.0% LRS3 average WER (2025) | ahead |
| M07 Lexicon and LM | Transformer decoder; beam and language model not stated | Varies | – | not reported |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | LRS2 and LRS3 transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Clean and four SNRs, noise type unstated; copied baselines except one; five runs at one condition | Stated SNRs, one value per condition | – | standard |
| M13 Device and cost | Offline; no code; reference list misaligned | Offline benchmark | – | standard |

## Where the claims outrun the evidence

- "DPC-Net achieves the lowest average WER on both LRS2 and LRS3" (§VI-C) holds on LRS2 but not convincingly on LRS3: 3.9% against 4.0%, a tie on clean audio (2.0% each) and a loss at 5 dB (3.3% against 3.2%) (Table V). The only AVSR spread is 0.12 to 0.13 points at LRS2 −5 dB (Table VII).
- The AD-AVSR rows in Table V carry no dagger, so by Sec. V-B they are copied from [[2]](#ref-2), whose Table 1 they match; yet Table VII gives AD-AVSR a five-run mean (9.44 ± 0.13). Either Table V should show the re-trained values or Table VII compares against a different system (Tables V and VII).
- The copied rows need not share one noise protocol: AD-AVSR adds random noise [[2]](#ref-2), AV-RelScore babble noise [[5]](#ref-5), and DPC-Net names no noise type (Sec. V-A), so leads of 0.1 to 0.2 points rest on an unmatched noise source (Table V).
- The stripped backbone (9.5% on LRS2 without both components, §VII-A) has twice the WER of the AD-AVSR row (4.8%, Table V), so the ablation measures repair of a weak encoder, not gain on a strong one.
- Table VI lists AD-AVSR under noise plus blur (5.1% against 4.9%) but not under occlusion, where its paper reports 5.0% [[2]](#ref-2); DPC-Net's 4.8% still leads.
- Bracket citations do not match the reference list: AV-Hubert is cited as reference 62, listed as an event-localization network (Table V); Adam as reference 45, listed as AV-CrossNet (Sec. V-B); the AVSR backbone as reference 43, listed as a speech-enhancement paper (§V-A).

## What the field needs next

- M06: re-train AD-AVSR under the target's pipeline, as done for AV-RelScore, and report LRS3 over several seeds.
- M06: insert stage selection into a strong pre-trained AVSR encoder near 1% clean WER [[3]](#ref-3) to test whether it adds beyond repairing a weak backbone.
- M12: state the noise source and use a published protocol, such as babble noise at −5 to 15 dB [[5]](#ref-5).

## Questions for the authors

- Which AVSR backbone, training data and pre-training were used, and how many fusion stages does the AVSR encoder have?
- Which noise type was added at test and at training time, and at which SNRs during training?
- Were the AD-AVSR values in Table VII obtained by re-training, and if so why does Table V list the copied values?
- What beam size and language model does decoding use, and which data selected the early-stopping checkpoint?

## Appendix: literature search

- Topic: M06 avsr-fusion-stage-selection.
- Inclusion rule: AVSR decoders (audio plus lip or face video, recognising text) classified by where audio and visual streams are fused inside the encoder. Input-dependent selection of one intermediate fusion stage at inference is the target design; fusion at several fixed stages and all-layer feature aggregation are recorded separately; per-time-step reliability weighting, pruning of feature pairs and offline choice of one layer are not stage selection. Surveys, datasets without a decoder, separation or enhancement without recognition and perception studies are excluded; versions merged; the target and its aliases excluded.
- Counts: slot-filled 7,345 unique studies; keyword matches on the AVSR terms 349 unique studies. Filtered AVSR population 274 unique studies: 229 prior (before 2025-11), 39 [concurrent] (2025-11 to 2026-11), 6 date unresolved, 0 [later]; AV-HuBERT (arXiv:2201.02184) added.
- Usual design: fusion at fixed encoder positions, no input-dependent choice of stage, 229 of 229 prior (keyword matches, classified). Stage-selection terms: 0 prior matches; 1 [concurrent] match, adaptive layer normalisation, not a use. Fusion at several fixed encoder stages: 10 prior matches, 3 uses (MLCA-AVSR [[4]](#ref-4); arXiv:1810.03414; Interspeech 2025 AVWhisper-LoRA), 7 reference entries or other senses. All-layer feature aggregation: 2 prior matches, 1 use (foundation-model layer aggregation as input, no stage correction). Unclassified prior matches: 0.
- Whole collection, all signal types: 7,386 unique studies searched for stage-selection wording; 7 matches besides the target, all classified, 0 per-input fusion-stage selection (offline layer choices in fMRI-to-text and whispered-speech conversion, neuroscience layer choice, screening and corpus stages).
- State of the art on the matched protocol: AD-AVSR, 4.8% LRS2 and 4.0% LRS3 average WER [[2]](#ref-2); clean-audio reference 1.5% and 0.9% with 3,448 h [[3]](#ref-3).
- Papers read in full: [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[3]](#ref-3).
- Known-item recall: 1.0 (12 of 12 AVSR decoders the target compares against that are in the collection; 11 of 12 before adding AV-HuBERT).

## References

Numbered by first citation. BibTeX in the same order and keys: [delayed-commitment-for-representation-readiness-in-stage-wise-audio-visual-learning.bib](delayed-commitment-for-representation-readiness-in-stage-wise-audio-visual-learning.bib).

1. <a id="ref-1"></a>Xu, X., Xie, H., Qin, S. J., Li, L., Tao, X., Wang, F. L. “Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning.” *arXiv preprint arXiv:2605.01673*, 2026. arXiv:[2605.01673](https://arxiv.org/abs/2605.01673). Target; arXiv v1, 3 May 2026. [wiki: arxiv-2605-01673-dpcnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605-01673-dpcnet/article.md) [wiki: arxiv-2605.01673](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.01673/article.md) [wiki: arxiv-2605.01673-dpcnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.01673-dpcnet/article.md)
2. <a id="ref-2"></a>Xue, J., Liu, X., Wu, X., Yin, X., Huang, D., Yu, F. “AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition.” *Proceedings of the 1st International Workshop and Challenge on Subtle Visual Computing (SVC '25), ACM Multimedia 2025*, 2025, 3-11. doi:[10.1145/3728425.3759905](https://doi.org/10.1145/3728425.3759905). arXiv:[2508.07608](https://arxiv.org/abs/2508.07608). Prior; best earlier result on the averaged LRS2/LRS3 noise protocol; threshold-based pruning of audio-visual pairs. [wiki: arxiv-2508.07608](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.07608/article.md)
3. <a id="ref-3"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior; best clean-audio LRS2 and LRS3 audio-visual WER with 3,448 h of training data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
4. <a id="ref-4"></a>Wang, H., Guo, P., Zhou, P., Xie, L. “MLCA-AVSR: Multi-Layer Cross Attention Fusion Based Audio-Visual Speech Recognition.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 8150-8154. doi:[10.1109/ICASSP48485.2024.10446769](https://doi.org/10.1109/ICASSP48485.2024.10446769). arXiv:[2401.03424](https://arxiv.org/abs/2401.03424). Prior; cross-attention fusion at several fixed intermediate encoder layers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition) [wiki: arxiv-2401.03424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.03424/article.md)
5. <a id="ref-5"></a>Hong, J., Kim, M., Choi, J., Ro, Y. M. “Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring.” *2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18783-18794. doi:[10.1109/CVPR52729.2023.01801](https://doi.org/10.1109/CVPR52729.2023.01801). arXiv:[2303.08536](https://arxiv.org/abs/2303.08536). Prior; per-time-step reliability scores per stream (AV-RelScore); babble noise protocol. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling) [wiki: arxiv-2303.08536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.08536/article.md) [wiki: cvf-hong23-avrelscore](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-avrelscore/article.md) [wiki: cvf-hong23-watchlisten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-watchlisten/article.md) [wiki: cvf-hong23-wol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-wol/article.md) [wiki: doi-10.1109-cvpr52729.2023.01801](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-cvpr52729.2023.01801/article.md)

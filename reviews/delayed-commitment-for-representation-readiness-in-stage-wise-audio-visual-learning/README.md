# Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning

Xinmeng Xu, Haoran Xie, S. Joe Qin, Lin Li, Xiaohui Tao, Fu Lee Wang. arXiv preprint, 2026. [arXiv:2605.01673](https://arxiv.org/abs/2605.01673)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced LRS2 and LRS3 speech | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | CTC and attention losses of the backbone | Transcribed speech |  | ● Standard (Unchanged; no auxiliary loss added.) |
| M03 Train / calibrate | Backbone recipe; training data and noise not stated | Supervised training on transcribed audio-visual speech |  | ✕ Not reported (Training data, pre-training and training noise not stated (Sec. V-B).) |
| M04 Use-time act | Voiced speech, face visible | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | Microphone and face video | Camera plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Per-input choice of one fusion stage, gated correction from all stages | Fusion at fixed positions; no per-input stage choice in 229 prior | 229 of 229 | ▲ Ahead (First per-input choice and correction of one fusion stage in AVSR; nearest prior gates every decoder layer per token [@lim2025routergated]; 9.5% to 4.6% on LRS2 in its own pipeline; 5.9% to 4.6% against re-trained AV-RelScore.) |
| M07 Runtime aids | Transformer decoder; beam and language model not stated | Varies |  | ✕ Not reported (Beam size, language model and checkpoint-selection data not stated.) |
| M08 Output | Text | Text |  | ● Standard (Unchanged.) |
| M09 Confirmation | None (offline) | None offline |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None (offline) | None offline |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRS2 and LRS3 transcripts | Corpus transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | Clean and four SNRs, noise type unstated; copied baselines except one; five runs at one condition | Stated SNRs, one value per condition |  | ● Standard (Leads of 0.1 point over copied rows on both corpora, against a 0.12 to 0.13 point spread at one LRS2 condition; copied rows mix noise protocols.) |
| M13 Hardware & limits | Offline; no code; reference list misaligned | Offline benchmark |  | ● Standard (Bracket citations do not match the reference list, so the AVSR backbone cannot be identified.) |

</details>

## Verdict

On audio-visual speech recognition averaged over clean audio and added noise at 10 to −5 dB, without large-scale pre-training, DPC-Net's 4.6% (LRS2) and 3.9% (LRS3) WER [[1]](#ref-1) were level with the best prior results, AVEC's 4.7% on LRS2 [[2]](#ref-2) and AD-AVSR's 4.0% on LRS3 [[3]](#ref-3), leads of 0.1 point that nothing later has overturned; systems built on far more data stay well ahead, at 1.4% and 0.76% on clean audio [[4]](#ref-4) and 5.6% on LRS3 babble noise at −7.5 dB [[5]](#ref-5). The one component it changes is fusion: per input it picks one intermediate fusion stage and corrects it with support from all stages, which no earlier AVSR decoder does (Appendix), so the design is ahead in AVSR. In its own pipeline the module carries most of the result (9.5% to 4.6% on LRS2, Table VIII); against the one re-trained competitor, AV-RelScore, it gains 22% relative on LRS2 but 7% on LRS3<!--calc-->. The claim of the lowest average WER on both corpora rests on those 0.1-point leads over copied rows, below the 0.12 to 0.13 point spread the authors measured at one LRS2 condition (Table VII). The training data, noise type and AVSR backbone are not stated, and the bracket citations do not match the reference list (Sec. V).

## Against the field, component by component

### M06 Processing: choice of fusion stage

**Usual approach:** AVSR decoders fuse audio and video at fixed positions. A minority fuse at several layers: MLCA-AVSR at fixed encoder layers [[6]](#ref-6), Whisper-Flamingo with gated cross-attention in every decoder block [[4]](#ref-4). The nearest input-dependent design, router-gated fusion, scales cross-attention in every decoder layer with token-level reliability gates [[7]](#ref-7); AV-RelScore weights each stream per time step [[8]](#ref-8), and AD-AVSR prunes weakly correlated audio-visual pairs [[3]](#ref-3). None of the 229 earlier AVSR decoders chooses one stage per input (Appendix).

**State of the art:** on the averaged noise protocol the best prior values are AVEC (2023) at 4.7% on LRS2 [[2]](#ref-2) and AD-AVSR (2025) at 4.0% on LRS3 [[3]](#ref-3); DPC-Net is 0.1 point lower on each, about 2% and 2.5% relative<!--calc-->. [Concurrent] Purification Before Fusion averages 4.2% on LRS3 babble noise over the same five conditions [[9]](#ref-9)<!--calc-->. On clean audio the gap reverses: 2.3% and 2.0% against 1.4% and 0.76% for Whisper-Flamingo (2024), fine-tuned from a large pre-trained recognizer [[4]](#ref-4).

The internal evidence is consistent: generic cross-attention in place of DPC-Net gives 8.2% on LRS2 against 4.6% (Table VIII), and perturbing the selected stage of a frozen model raises WER by 0.54 points while completing it recovers 0.36 (Sec. VII-B). The label-matched external comparison is AV-RelScore re-trained under the same split, optimizer and schedule (Sec. V-B): 5.9% against 4.6% on LRS2 and 4.2% against 3.9% on LRS3 (Table V). The verdict is ahead by design within AVSR: none of the deciding priors read selects a single stage (Appendix), and the result repeats on two corpora and over five runs at one LRS2 condition. Per-input gating of fusion depth is not a new principle, so the credit is for the first per-input choice and correction of one fusion stage in AVSR (Appendix).

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced LRS2 and LRS3 speech | Voiced speech | – | standard |
| M02 Training-only supervision | CTC and attention losses of the backbone | Transcribed speech | – | standard |
| M03 Training and adaptation | Backbone recipe; training data and noise not stated | Supervised training on transcribed audio-visual speech | – | not reported |
| M04 Use-time action | Voiced speech, face visible | Voiced speech | – | standard |
| M05 Sensors | Microphone and face video | Camera plus microphone | – | standard |
| M06 Processing and decoding | Per-input choice of one fusion stage, gated correction from all stages | Fusion at fixed positions; no per-input stage choice in 229 prior (229) | [[2]](#ref-2) 4.7% LRS2 (2023); [[3]](#ref-3) 4.0% LRS3 (2025), average WER | ahead |
| M07 Lexicon and LM | Transformer decoder; beam and language model not stated | Varies | – | not reported |
| M08 Output | Text | Text | – | standard |
| M09 Confirmation | None (offline) | None offline | – | not applicable |
| M10 Correction | None (offline) | None offline | – | not applicable |
| M11 Reference construction | LRS2 and LRS3 transcripts | Corpus transcripts | – | standard |
| M12 Evaluation | Clean and four SNRs, noise type unstated; copied baselines except one; five runs at one condition | Stated SNRs, one value per condition | – | standard |
| M13 Device and cost | Offline; no code; reference list misaligned | Offline benchmark | – | standard |

## Where the claims outrun the evidence

- "DPC-Net achieves the lowest average WER on both LRS2 and LRS3" (§VI-C) rests on 0.1-point leads: 4.6% against AVEC's 4.7% and 3.9% against AD-AVSR's 4.0%, with a tie on clean LRS3 (2.0% each) and a loss at 5 dB (3.3% against 3.2%) (Table V). The only AVSR spread is 0.12 to 0.13 points at LRS2 −5 dB (Table VII).
- The AD-AVSR rows in Table V carry no dagger, so by Sec. V-B they are copied from [[3]](#ref-3); yet Table VII gives AD-AVSR a five-run mean (9.44 ± 0.13). One of the two tables does not show the system it names (Tables V and VII).
- The copied rows mix noise protocols: AVEC tests NoiseX babble [[2]](#ref-2), AV-RelScore babble [[8]](#ref-8), AD-AVSR trains with unspecified random noise and names no test noise [[3]](#ref-3), and DPC-Net names no noise type (§V-A). The AVEC row also takes AVEC's 15 dB value as 10 dB (2.8% against its 2.9%) [[2]](#ref-2). Leads of 0.1 point do not carry a ranking across such rows.
- The stripped backbone (9.5% on LRS2 without both components, §VII-A) has about twice the WER of the AD-AVSR row (4.8%, Table V)<!--calc-->, so the ablation measures repair of a weak encoder.
- Bracket citations do not match the reference list: AV-Hubert is cited as reference 62, listed as an event-localization network (Table V); Adam as reference 45, listed as AV-CrossNet (Sec. V-B); the AVSR backbone as reference 43, listed as a speech-enhancement paper (§V-A).

## What the field needs next

- M06: re-train AD-AVSR and AVEC under the target's pipeline, as done for AV-RelScore, and report LRS3 over several seeds.
- M06: add stage selection to a pre-trained AVSR model near 1% clean WER [[4]](#ref-4) to test it beyond a weak backbone.
- M12: state the noise source and use a published protocol, such as babble noise at −5 to 15 dB [[8]](#ref-8).

## Questions for the authors

- Which AVSR backbone, training data and pre-training were used, and how many fusion stages does the AVSR encoder have?
- Which noise type was added at test and at training time, and at which SNRs during training?
- Were the AD-AVSR values in Table VII obtained by re-training, and if so why does Table V list the copied values?

## Appendix: literature search

- Topic: M06 avsr-fusion-stage-selection.
- Inclusion rule: AVSR decoders (audio plus lip or face video, recognising text) classified by where audio and visual streams are fused. Input-dependent selection of one intermediate fusion stage at inference is the target design; fusion at several fixed stages and all-layer feature aggregation are recorded separately; per-time-step or token-level reliability gating, pruning of feature pairs and offline choice of one layer are not stage selection. Surveys, datasets without a decoder, separation or enhancement without recognition and perception studies are excluded; versions merged; the target and its aliases excluded.
- Counts: slot-filled 7,345 unique studies; keyword matches on the AVSR terms 349 unique studies. Filtered AVSR population 274 unique studies: 229 prior (before 2025-11), 39 [concurrent] (2025-11 to 2026-11), 6 date unresolved, 0 [later]; AV-HuBERT (arXiv:2201.02184) added.
- Stage selection: 0 of 229 prior studies match stage-selection wording; 1 [concurrent] match, adaptive layer normalisation, not a use. Multi-stage fusion wording: 10 prior matches, 3 uses (MLCA-AVSR [[6]](#ref-6); arXiv:1810.03414; Interspeech 2025 AVWhisper-LoRA), 7 reference entries or other senses; a lower bound, since two priors read fuse in every decoder layer without that wording [[4]](#ref-4), [[7]](#ref-7). All-layer feature aggregation: 2 prior matches, 1 use. Unclassified matches: 0.
- Whole collection, all signal types: 7,386 unique studies searched for stage-selection wording; 7 matches besides the target, all classified, 0 per-input fusion-stage selection (offline layer choices in fMRI-to-text and whispered-speech conversion, neuroscience layer choice, screening and corpus stages).
- State of the art on the matched protocol: AVEC 4.7% LRS2 [[2]](#ref-2), AD-AVSR 4.0% LRS3 [[3]](#ref-3); [concurrent] 4.2% LRS3 [[9]](#ref-9); clean audio 1.4% and 0.76% [[4]](#ref-4); LRS3 babble at −7.5 dB 5.6% with 3,448 h [[5]](#ref-5).
- Papers read in full: [[3]](#ref-3), [[6]](#ref-6), [[8]](#ref-8), [[5]](#ref-5), [[2]](#ref-2), [[4]](#ref-4), [[7]](#ref-7), [[9]](#ref-9).
- Known-item recall: 1.0 (12 of 12 AVSR decoders the target compares against that are in the collection; 11 of 12 before adding AV-HuBERT).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Xu, X., Xie, H., Qin, S. J., Li, L., Tao, X., Wang, F. L. “Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning.” *arXiv preprint arXiv:2605.01673*, 2026. arXiv:[2605.01673](https://arxiv.org/abs/2605.01673). Target; arXiv v1, 3 May 2026. [wiki: arxiv-2605-01673-dpcnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605-01673-dpcnet/article.md) [wiki: arxiv-2605.01673](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.01673/article.md) [wiki: arxiv-2605.01673-dpcnet](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2605.01673-dpcnet/article.md)
2. <a id="ref-2"></a>Burchi, M., Timofte, R. “Audio-Visual Efficient Conformer for Robust Speech Recognition.” *2023 IEEE/CVF Winter Conference on Applications of Computer Vision (WACV)*, 2023, 2257-2266. doi:[10.1109/WACV56688.2023.00229](https://doi.org/10.1109/WACV56688.2023.00229). arXiv:[2301.01456](https://arxiv.org/abs/2301.01456). Prior; best earlier LRS2 value on the averaged noise protocol as tabulated by the target (4.7%); NoiseX babble noise. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/audio-visual-efficient-conformer-for-robust-speech-recognition) [wiki: arxiv-2301.01456](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.01456/article.md) [wiki: cvf-burchi23-avec](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-burchi23-avec/article.md)
3. <a id="ref-3"></a>Xue, J., Liu, X., Wu, X., Yin, X., Huang, D., Yu, F. “AD-AVSR: Asymmetric Dual-stream Enhancement for Robust Audio-Visual Speech Recognition.” *Proceedings of the 1st International Workshop and Challenge on Subtle Visual Computing (SVC '25), ACM Multimedia 2025*, 2025, 3-11. doi:[10.1145/3728425.3759905](https://doi.org/10.1145/3728425.3759905). arXiv:[2508.07608](https://arxiv.org/abs/2508.07608). Prior; best earlier result on the averaged LRS2/LRS3 noise protocol; threshold-based pruning of audio-visual pairs. [wiki: arxiv-2508.07608](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.07608/article.md)
4. <a id="ref-4"></a>Rouditchenko, A., Gong, Y., Thomas, S., Karlinsky, L., Kuehne, H., Feris, R., et al. “Whisper-Flamingo: Integrating Visual Features into Whisper for Audio-Visual Speech Recognition and Translation.” *Interspeech 2024*, 2024, 2420-2424. doi:[10.21437/Interspeech.2024-322](https://doi.org/10.21437/Interspeech.2024-322). arXiv:[2406.10082](https://arxiv.org/abs/2406.10082). Prior; best clean LRS2 and LRS3 audio-visual WER (1.4%, 0.76%); gated cross-attention at every decoder block. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/whisper-flamingo-integrating-visual-features-into-whisper-for-audio-visual-speech-recognition-and-tr) [wiki: arxiv-2406.10082](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10082/article.md) [wiki: in24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-whisperflamingo/article.md) [wiki: isca-rouditchenko24-whisperflamingo](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24-whisperflamingo/article.md) [wiki: isca-rouditchenko24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-rouditchenko24_interspeech/article.md)
5. <a id="ref-5"></a>Ma, P., Haliassos, A., Fernandez-Lopez, A., Chen, H., Petridis, S., Pantic, M. “Auto-AVSR: Audio-Visual Speech Recognition with Automatic Labels.” *ICASSP 2023 - 2023 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2023, 1-5. doi:[10.1109/ICASSP49357.2023.10096889](https://doi.org/10.1109/ICASSP49357.2023.10096889). arXiv:[2303.14307](https://arxiv.org/abs/2303.14307). Prior; best clean-audio LRS2 and LRS3 audio-visual WER with 3,448 h of training data. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/auto-avsr-audio-visual-speech-recognition-with-automatic-labels) [wiki: arxiv-2303.14307](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.14307/article.md)
6. <a id="ref-6"></a>Wang, H., Guo, P., Zhou, P., Xie, L. “MLCA-AVSR: Multi-Layer Cross Attention Fusion Based Audio-Visual Speech Recognition.” *ICASSP 2024 - 2024 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 8150-8154. doi:[10.1109/ICASSP48485.2024.10446769](https://doi.org/10.1109/ICASSP48485.2024.10446769). arXiv:[2401.03424](https://arxiv.org/abs/2401.03424). Prior; cross-attention fusion at several fixed intermediate encoder layers. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition) [wiki: arxiv-2401.03424](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2401.03424/article.md)
7. <a id="ref-7"></a>Lim, D., Kim, Y., Kim, D., Yang, D., Chang, J. “Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion.” *2025 IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025, 1-7. doi:[10.1109/ASRU65441.2025.11434748](https://doi.org/10.1109/ASRU65441.2025.11434748). arXiv:[2508.18734](https://arxiv.org/abs/2508.18734). Prior; input-dependent token-level gates on cross-attention in every decoder layer; no single stage chosen. [wiki: arxiv-2508.18734](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.18734/article.md)
8. <a id="ref-8"></a>Hong, J., Kim, M., Choi, J., Ro, Y. M. “Watch or Listen: Robust Audio-Visual Speech Recognition with Visual Corruption Modeling and Reliability Scoring.” *2023 IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2023, 18783-18794. doi:[10.1109/CVPR52729.2023.01801](https://doi.org/10.1109/CVPR52729.2023.01801). arXiv:[2303.08536](https://arxiv.org/abs/2303.08536). Prior; per-time-step reliability scores per stream (AV-RelScore); babble noise protocol. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/watch-or-listen-robust-audio-visual-speech-recognition-with-visual-corruption-modeling) [wiki: arxiv-2303.08536](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2303.08536/article.md) [wiki: cvf-hong23-avrelscore](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-avrelscore/article.md) [wiki: cvf-hong23-watchlisten](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-watchlisten/article.md) [wiki: cvf-hong23-wol](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-hong23-wol/article.md) [wiki: doi-10.1109-cvpr52729.2023.01801](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1109-cvpr52729.2023.01801/article.md)
9. <a id="ref-9"></a>Wu, L., Zhang, X., Yuan, H., Zhang, Y., Zheng, C., Xie, L., et al. “Purification Before Fusion: Toward Mask-Free Speech Enhancement for Robust Audio-Visual Speech Recognition.” *ICASSP 2026 - 2026 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2026, 17932-17936. doi:[10.1109/ICASSP55912.2026.11460922](https://doi.org/10.1109/ICASSP55912.2026.11460922). arXiv:[2601.12436](https://arxiv.org/abs/2601.12436). [Concurrent]; LRS3 babble-noise WER over the same five conditions. [concurrent] [wiki: arxiv-2601.12436](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2601.12436/article.md)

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
- [`components/M06/avsr-fusion-stage-selection.csv`](../../components/M06/avsr-fusion-stage-selection.csv): M06 topic "avsr-fusion-stage-selection", every candidate paper with its decision (7345 slot-filled, 349 pattern match, usual design in 229, 8 read in full)


## More reviews in Lip & face video

- [A Deep Learning Framework for Visual Speech Recognition Using 3D Convolutional Networks and Attention Mechanisms](../a-deep-learning-framework-for-visual-speech-recognition-using-3d-convolutional-networks-and-attentio/) (2026). 3.0% GRID error on unseen speakers, below the best earlier unadapted 5.059%, but on three unnamed speakers of its own split; the attention design is familiar and its gain not isolated.
- [A First Exploration of Neuromorphic OT-CFM for Multi-Speaker VSR](../lipsflow-a-first-exploration-of-neuromorphic-ot-cfm-for-multi-speaker-vsr/) (2026). Event input and a two-step OT-CFM decoder are standard; the DVS-Lip evaluation is behind: WER on an isolated-word set with no split details or seeds, and baselines that do not match their sources.
- [A Transfer Learning Framework for Cross-Lingual Visual Speech Recognition with Script-Aware Transliteration](../a-transfer-learning-framework-for-cross-lingual-visual-speech-recognition-with-script-aware-translit/) (2026). On LRW-AR, 79.77% word accuracy trails the 85.85% (83.45% video-only) earlier result on the same split, as the authors note; the scratch baseline sits below all earlier systems there.
- [Adaptive AVSR: Integrating Speaker and Environmental Embeddings for Robust Audio-Visual Speech Recognition](../adaptive-avsr-integrating-speaker-and-environmental-embeddings-for-robust-audio-visual-speech-recogn/) (2026). Below the best noisy LRS3 results at publication (7.1% vs 1.9% word error at 0 dB babble); each embedding cuts mean error by under 4%, and the speaker gain appears to be noise information.
- [Assessing True Generalisability of Audio-Visual Speech Recognisers](../assessing-true-generalisability-of-audio-visual-speech-recognisers/) (2026). First audio-visual test set matched to LRS3 (best model 0.95% to 14.0% WER); the drop is real, but its causes (overfitting, duration) are not isolated and Auto-AVSR may overlap the test videos.
- [Attention-Guided Reliability Scaling for Contrastive Decoding in Robust Audio-Visual Speech Recognition](../attention-guided-reliability-scaling-for-contrastive-decoding-in-robust-audio-visual-speech-recognit/) (2026). Below the best on clean LRS3 (0.82% WER against 0.72% earlier on the same data). Contrasting with an audio-only prediction is new for AVSR; the titled per-token scaling does not beat a fixed weight.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

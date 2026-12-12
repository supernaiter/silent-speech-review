# AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition

Zehua Liu, Xiaolou Li, Chen Chen, Li Guo, Lantian Li, Dong Wang. ICCIP 2025 (ACM), 2025; arXiv 2024. [doi:10.1145/3784833.3784842](https://doi.org/10.1145/3784833.3784842) · [arXiv:2410.16438](https://arxiv.org/abs/2410.16438)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRS2; CNVSRC.Single (one speaker) | Voiced-speech corpora |  | ● Standard (Unchanged.) |
| M02 Teacher signal | 200 HuBERT units as attention bank; per-frame cross-entropy on aligned units | Discrete audio-unit prediction among 26 designs | 9 of 26 | ● Standard (Per-frame supervision of memory addressing from the paired audio was shown in 2021 [@kim2021mab]; the loss is isolated only on a 69 h subset.) |
| M03 Train / calibrate | Curriculum: clips under 4 s, then all | Supervised benchmark training |  | ● Standard (Recipe of the CNVSRC 2023 baseline [@chen2024cnvsrc].) |
| M04 Use-time act | Voiced speech video | Voiced speech |  | ● Standard (Unchanged.) |
| M05 Sensing | 96x96 lip crop (RetinaFace, FAN alignment) | Mouth crop |  | ● Standard (Auto-AVSR preprocessing.) |
| M06 Decoding | ResNet-18 + Conformer, cross-attention to units; CTC/attention | CNN front end + Conformer, CTC/attention |  | ● Standard (Cross-attention as in AKVSR plus positional encoding, not ablated alone.) |
| M07 Runtime aids | External LM not stated | External LM in sentence decoding |  | ✕ Not reported (Table 2 mixes a with-LM row (Ma) and a without-LM row (Ahn).) |
| M08 Output | Transcript (English words; Mandarin characters) | Transcript |  | ● Standard (Unchanged.) |
| M09 Confirmation | Offline output | No confirmation step |  | – Not applicable (Offline benchmark.) |
| M10 Correction | Offline output | No correction loop |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | Dataset transcripts | Dataset transcripts |  | ● Standard (Unchanged.) |
| M12 Evaluation | One value per system; ablation on a 69 h subset | One WER per system, no run spread, among 56 prior LRS2 decoders | 53 of 56 | ✕ Not reported (A 0.5-point lead over SyncVSR is within its stated spread.) |
| M13 Hardware & limits | Code released; compute not stated | Offline benchmark studies |  | ✕ Not reported (Parameter count and training cost absent.) |

</details>

## Verdict

AlignVSR's 30.2% LRS2 word error rate [[1]](#ref-1) was a new best among systems that use no video beyond LRS2's 223 labelled hours, 3.4 points below the ten-run mean of Ma et al. (33.6%) [[2]](#ref-2), level with the [concurrent] SyncVSR (30.7% without, 28.9% with a language model) [[3]](#ref-3), and 2.1 points behind the [later] GLip (28.1%) today [[4]](#ref-4)<!--calc-->. The paper's "223h" framing (Table 2) leaves out systems with the same labels plus unlabelled video, such as RAVEn-Large at 23.2% [[5]](#ref-5), while its own units come from a pre-trained HuBERT model (Sec. 2.2.1). The changed component, training-only supervision from audio, is standard: supervising each frame's attention over an audio memory with the time-aligned audio is the 2021 bridging loss of Kim et al. [[6]](#ref-6), one of 26 earlier transfer designs (Appendix), and the global stage follows AKVSR [[7]](#ref-7). The lead over Ma et al. is not credited to that loss: the only isolating ablation is a 69-hour subset (Table 1), with no full-data row without the loss, and the systems also differ in HuBERT pre-training, curriculum and an unstated language-model condition. Best performance over SyncVSR (Sec. 4.2) rests on 0.5 points from one run, inside SyncVSR's stated standard deviation, and Table 2 omits SyncVSR's 28.9% language-model row while quoting Ma et al.'s best run, which uses one<!--calc-->.

## Against the field, component by component

### M02 Training-only supervision: frame-level alignment to an audio-unit bank

**Usual approach:** of 26 prior studies training a video-only model on paired-audio targets (Appendix), 9 predict discrete audio units, 7 continuous features, 6 distil and 4 recall an audio memory. AKVSR's frames attend to a 200-slot HuBERT memory trained by the task loss alone [[7]](#ref-7); MVM adds reconstruction and contrastive losses [[8]](#ref-8); neither supervises the addressing with aligned audio. AlignVSR adds cross-entropy between each frame's attention and the units of its aligned audio (Sec. 2.2.2).

**State of the art:** LRS2 data only, GLip 28.1% WER with a vq-wav2vec unit stage (2025) [[4]](#ref-4) [later]; [concurrent] SyncVSR 30.7% without a language model [[3]](#ref-3).

Kim et al. match the visual addressing at each temporal step to the audio's addressing with a KL loss (Sec. 3.4) [[6]](#ref-6), for word-level lip reading; AlignVSR imposes it with one-hot unit labels, for sentences, without citing it. As the attention is a softmax over 200 unit keys, the loss is per-frame unit classification, as in the [concurrent] SyncVSR, whose loss moves LRS2 WER from 43.2% to 30.7% (Table 4) [[3]](#ref-3); the authors call their soft-alignment account of the edge over SyncVSR a "conjecture" (Sec. 4.2). On the LRS2 subset the loss takes WER from 64.30% to 45.63%, against 2.45 points for adding the bank (Table 1)<!--calc-->. Verdict: standard. That ablation isolates the loss only at 69 hours, one run each; no full-data comparison separates it from the other differences behind the lead over Ma et al.

### M12 Evaluation: run spread and the comparison table

**Usual approach:** 53 of 56 earlier LRS2 decoders report one error rate per system without training-run spread (Appendix). AlignVSR reports one value.

**State of the art:** Ma et al. report ten runs of an LRS2-only model, 33.6% ±0.5 (2022) [[2]](#ref-2); the [concurrent] SyncVSR averages three seeds (2024) [[3]](#ref-3).

The missing spread undoes "our proposed method achieves the best performance" (Sec. 4.2) against SyncVSR: the gap is 0.5 points, and SyncVSR's three-seed scores have a standard deviation below 0.5 (Table 3) [[3]](#ref-3). Table 2 also mixes conditions: Ma et al.'s 32.9% is a best run with an external language model, Ahn et al.'s 30.7% a row without, and the paper states neither for itself. The alignment weight is 6.5 for LRS2 and 3.5 for CNVSRC.Single (Sec. 3.4), and Sec. 3.1 labels LRS2's 29-hour train split "validation" although Table 2's 223 hours include it; the data that chose α, β, γ is not stated. Verdict: not reported.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRS2; CNVSRC.Single (one speaker) | Voiced-speech corpora | – | standard |
| M02 Training-only supervision | 200 HuBERT units as attention bank; per-frame cross-entropy on aligned units | Discrete audio-unit prediction among 26 designs (9) | [[4]](#ref-4) LRS2-only 28.1% WER (2025) | standard |
| M03 Training and adaptation | Curriculum: clips under 4 s, then all | Supervised benchmark training | – | standard |
| M04 Use-time action | Voiced speech video | Voiced speech | – | standard |
| M05 Sensors | 96x96 lip crop (RetinaFace, FAN alignment) | Mouth crop | – | standard |
| M06 Processing and decoding | ResNet-18 + Conformer, cross-attention to units; CTC/attention | CNN front end + Conformer, CTC/attention | – | standard |
| M07 Lexicon and LM | External LM not stated | External LM in sentence decoding | – | not reported |
| M08 Output | Transcript (English words; Mandarin characters) | Transcript | – | standard |
| M09 Confirmation | Offline output | No confirmation step | – | not applicable |
| M10 Correction | Offline output | No correction loop | – | not applicable |
| M11 Reference construction | Dataset transcripts | Dataset transcripts | – | standard |
| M12 Evaluation | One value per system; ablation on a 69 h subset | One WER per system, no run spread, among 56 prior LRS2 decoders (53) | [[2]](#ref-2) ten runs, ±0.5 (2022) | not reported |
| M13 Device and cost | Code released; compute not stated | Offline benchmark studies | – | not reported |

## Where the claims outrun the evidence

- "Consistently outperforms the AKVSR benchmark" (Sec. 5): no AKVSR system is run (Sec. 4.1).
- "Overwhelming improvements" (Sec. 4.1): one run each, and 2.06 CER points on CNVSRC.Single (Table 1)<!--calc-->.
- CNVSRC.Single (46.06%, Table 1) gets no outside reference point. Challenge systems trained with the 252-hour CN-CVS corpus reached 38.09% [[9]](#ref-9) and 34.76% [[10]](#ref-10) [concurrent] in 2023 and 30.47% in 2024 [[11]](#ref-11) [concurrent], on other data and test sets.
- Sec. 2.2.2 says one video frame corresponds to three audio frames, but indices a2i−2 to a2i over 2T−1 audio frames give two per frame with shared boundaries, and a0 is undefined.

## What the field needs next

- M02: one backbone and data set comparing AKVSR attention, the 2021 KL bridging loss, hard-unit cross-entropy and a SyncVSR-style head, with seeds.
- M12 and M07: full-data ablations with spread, the language-model condition per row, and held-out tuning.

## Questions for the authors

- Does Table 2 use an external language model?
- Which HuBERT checkpoint gives the units, and on which audio is the unit-bank ASR trained?
- Which data chose α, β, γ?
- Does the CNVSRC.Single result use all 83 hours and the challenge eval set?
- Why does the alignment loss give 18.67 WER points on LRS2 but 2.06 CER points on CNVSRC.Single (Table 1)<!--calc-->?

## Appendix: literature search

- **M02, audio-knowledge-transfer-to-video.** Inclusion rule: lip-reading and video-to-speech studies that take only lip or face video at test and use paired audio or a speech model in training (published rule), dated against 2024-10 (prior before 2024-04, [concurrent] 2024-04 to 2025-04), bounded to targets computed from the paired audio by a quantizer, encoder or recognizer; mel-spectrogram or waveform reconstruction alone excluded. Counts: 31 slot-filled, 54 unique studies by keyword matches, all 54 classified (0 unclassified), plus 10 added from earlier dated entries and the target's citations. Prior population: 26 studies, one design each: discrete audio-unit prediction 9, continuous feature or latent prediction 7, distillation 6, audio memory recall 4. Same design as the target (each frame's attention over an audio memory supervised by the time-aligned audio): 1, Kim et al. 2021 [[6]](#ref-6); MVM, MTLAM and AKVSR train the addressing with task, reconstruction or contrastive losses only. Per-frame cross-entropy on discrete units: 3 prior, all video-to-speech. [Concurrent] included: 4, among them SyncVSR. Known-item recall on the target's 4 cited audio-transfer priors: 2 of 4 (0.5) by keyword matches, 4 of 4 (1.0) in the classified population. Read: [[6]](#ref-6), [[7]](#ref-7), [[8]](#ref-8), [[3]](#ref-3), [[4]](#ref-4).
- **M12, lrs2-visual-only-sentence-evaluation.** Inclusion rule: published rule (visual-only WER or CER on the LRS2 test set) dated against 2024-10 over the decoder records among the 127 unique studies found by keyword matches (6,960 slot-filled), versions merged by real title, the target excluded; classified by spread over training runs, test-set intervals only, or one value per system. Population: 56 prior decoders, 14 [concurrent], 34 [later], 10 undated or date unresolved. Prior designs: one value per system 53, training-run spread 2 (Ma et al. ten runs; five trials in arXiv:2012.07467), test-set intervals only 1. Known-item recall on the 6 LRS2 decoders the target cites: 1.0. Read: [[2]](#ref-2), [[3]](#ref-3), [[4]](#ref-4), [[5]](#ref-5); CNVSRC.Single passages: [[10]](#ref-10), [[9]](#ref-9), [[11]](#ref-11).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Liu, Z., Li, X., Chen, C., Guo, L., Li, L., Wang, D. “AlignVSR: Audio-Visual Cross-Modal Alignment for Visual Speech Recognition.” *Proceedings of the 2025 11th International Conference on Communication and Information Processing (ICCIP 2025)*, 2025, 161-165. doi:[10.1145/3784833.3784842](https://doi.org/10.1145/3784833.3784842). arXiv:[2410.16438](https://arxiv.org/abs/2410.16438). Target. [wiki: arxiv-2410-16438-alignvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410-16438-alignvsr/article.md) [wiki: arxiv-2410.16438](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2410.16438/article.md)
2. <a id="ref-2"></a>Ma, P., Petridis, S., Pantic, M. “Visual speech recognition for multiple languages in the wild.” *Nature Machine Intelligence*, 2022, 4(11), 930-939. doi:[10.1038/s42256-022-00550-z](https://doi.org/10.1038/s42256-022-00550-z). arXiv:[2202.13084](https://arxiv.org/abs/2202.13084). Prior; best earlier LRS2-only result, ten-run spread. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/visual-speech-recognition-for-multiple-languages-in-the-wild) [wiki: arxiv-2202.13084](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2202.13084/article.md) [wiki: doi-10.1038-s42256-022-00550-z](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s42256-022-00550-z/article.md)
3. <a id="ref-3"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Concurrent; per-frame audio-token loss; LRS2-only 30.7 / 28.9. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
4. <a id="ref-4"></a>Wang, T., Yang, S., Shan, S., Chen, X. “GLip: A Global-Local Integrated Progressive Framework for Robust Visual Speech Recognition.” *arXiv preprint*, 2025. doi:[10.48550/arXiv.2509.16031](https://doi.org/10.48550/arXiv.2509.16031). arXiv:[2509.16031](https://arxiv.org/abs/2509.16031). Later; best LRS2-only WER. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/glip-a-global-local-integrated-progressive-framework-for-robust-visual-speech-recognition) [wiki: arxiv-2509-16031-glip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509-16031-glip/article.md) [wiki: arxiv-2509.16031](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.16031/article.md)
5. <a id="ref-5"></a>Haliassos, A., Ma, P., Mira, R., Petridis, S., Pantic, M. “Jointly Learning Visual and Auditory Speech Representations from Raw Data.” *International Conference on Learning Representations (ICLR)*, 2023. arXiv:[2212.06246](https://arxiv.org/abs/2212.06246). Prior; 223 h labelled plus unlabelled video. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/jointly-learning-visual-and-auditory-speech-representations-from-raw-data) [wiki: arxiv-2212.06246](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2212.06246/article.md)
6. <a id="ref-6"></a>Kim, M., Hong, J., Park, S. J., Ro, Y. M. “Multi-modality Associative Bridging through Memory: Speech Sound Recollected from Face Video.” *IEEE/CVF International Conference on Computer Vision (ICCV)*, 2021. doi:[10.1109/ICCV48922.2021.00036](https://doi.org/10.1109/ICCV48922.2021.00036). arXiv:[2204.01265](https://arxiv.org/abs/2204.01265). Prior; per-step KL bridging loss on memory addressing. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-modality-associative-bridging-through-memory-speech-sound-recollected-from-face-video) [wiki: arxiv-2204.01265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01265/article.md) [wiki: cvf-kim21-mabm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim21-mabm/article.md)
7. <a id="ref-7"></a>Yeo, J. H., Kim, M., Choi, J., Kim, D. H., Ro, Y. M. “AKVSR: Audio Knowledge Empowered Visual Speech Recognition by Compressing Audio Knowledge of a Pretrained Model.” *IEEE Transactions on Multimedia*, 2024. doi:[10.1109/TMM.2024.3352388](https://doi.org/10.1109/TMM.2024.3352388). arXiv:[2308.07593](https://arxiv.org/abs/2308.07593). Prior; 200-unit HuBERT memory via cross-attention. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/akvsr-audio-knowledge-empowered-visual-speech-recognition-by-compressing-audio-knowledge-of-a-pretrained-model) [wiki: arxiv-2308.07593](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2308.07593/article.md)
8. <a id="ref-8"></a>Kim, M., Yeo, J. H., Ro, Y. M. “Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading.” *AAAI Conference on Artificial Intelligence*, 2022. doi:[10.1609/aaai.v36i1.20003](https://doi.org/10.1609/aaai.v36i1.20003). arXiv:[2204.01725](https://arxiv.org/abs/2204.01725). Prior; memory addressing trained by the task loss. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading) [wiki: arxiv-2204.01725](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01725/article.md)
9. <a id="ref-9"></a>Li, S., Lei, C., Ma, B., Zhang, B., Pan, F. “The GUA-Speech System Description for CNVSRC Challenge 2023.” *arXiv preprint*, 2023. arXiv:[2312.07254](https://arxiv.org/abs/2312.07254). Prior; CNVSRC.Single 38.09% CER. [wiki: arxiv-2312.07254](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2312.07254/article.md)
10. <a id="ref-10"></a>Chen, C., Liu, Z., Li, X., Li, L., Wang, D. “CNVSRC 2023: The First Chinese Continuous Visual Speech Recognition Challenge.” *Interspeech 2024*, 2024. doi:[10.21437/Interspeech.2024-2509](https://doi.org/10.21437/Interspeech.2024-2509). arXiv:[2406.10313](https://arxiv.org/abs/2406.10313). Concurrent; same group; CNVSRC.Single baseline and leaderboard. [concurrent] [wiki: arxiv-2406.10313](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.10313/article.md) [wiki: isca-chen24y-cnvsrc](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-chen24y-cnvsrc/article.md)
11. <a id="ref-11"></a>Wang, H., Xie, L. “The NPU-ASLP System Description for Visual Speech Recognition in CNVSRC 2024.” *arXiv preprint*, 2024. arXiv:[2408.02369](https://arxiv.org/abs/2408.02369). Concurrent; CNVSRC.Single 30.47% CER. [concurrent] [wiki: arxiv-2408.02369](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.02369/article.md)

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
- [`components/M02/audio-knowledge-transfer-to-video.csv`](../../components/M02/audio-knowledge-transfer-to-video.csv): M02 topic "audio-knowledge-transfer-to-video", every candidate paper with its decision (31 slot-filled, 54 pattern match, usual design in 40, 8 read in full)
- [`components/M12/lrs2-visual-only-sentence-evaluation.csv`](../../components/M12/lrs2-visual-only-sentence-evaluation.csv): M12 topic "lrs2-visual-only-sentence-evaluation", every candidate paper with its decision (6960 slot-filled, 127 pattern match, usual design in 4, 7 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adapter-Based Multi-Agent AVSR Extension for Pre-Trained ASR Models](../adapter-based-multi-agent-avsr-extension-for-pre-trained-asr-models/) (2025). Behind the best noisy results at publication (6.4% against 4.0% word error, 0 dB babble); first noise-specific adapter switching in AVSR, but its gain is not separated from extra stored parameters.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Analysis of Lip Reading of Assamese Digits using Deep Learning](../analysis-of-lip-reading-of-assamese-digits-using-deep-learning/) (2025). Its 83% on self-recorded Assamese digits shares no measure with earlier work (closest: 88.2% on English digits); augmentation before the data split leaves generalization untested.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

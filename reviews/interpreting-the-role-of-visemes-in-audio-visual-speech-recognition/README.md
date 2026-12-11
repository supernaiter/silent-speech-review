# Interpreting the Role of Visemes in Audio-Visual Speech Recognition

Aristeidis Papadopoulos, Naomi Harte. IEEE ASRU 2025 (arXiv preprint, September 2025). [doi:10.1109/ASRU65441.2025.11434749](https://doi.org/10.1109/ASRU65441.2025.11434749) · [arXiv:2509.16023](https://arxiv.org/abs/2509.16023)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced TED speech (LRS3) | Voiced speech |  | ● Standard (Unchanged.) |
| M02 Teacher signal | Transcripts for fine-tuning; forced-aligned viseme labels for probes | Text labels |  | ● Standard (Probe labels derive from audio alignments.) |
| M03 Train / calibrate | Released AV-HuBERT Base, fine-tuned on 433 h LRS3; probes on the fine-tuning set | Released checkpoint |  | ● Standard (No pre-trained or video-only checkpoint probed.) |
| M04 Use-time act | Voiced speech; babble at -5 dB | Voiced speech |  | ● Standard (One noise type and level.) |
| M05 Sensing | Mouth video plus microphone | Camera plus microphone |  | ● Standard (Unchanged.) |
| M06 Decoding | Per-layer 200-unit probes for 14 visemes under three inputs; t-SNE of layer features | Unit-labelled 2-D projection of one layer, 9 of 11 prior | 9 of 11 | ● Standard (Trained viseme probe without prior; per-layer, per-input phone scores existed (u-HuBERT, AV-HuBERT). One checkpoint, corpus, mapping and run.) |
| M07 Runtime aids | No decoding; probes read encoder layers | Decoder language model |  | – Not applicable (Analysis study.) |
| M08 Output | 14 viseme classes | Text |  | ● Standard (Probe output.) |
| M09 Confirmation | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M10 Correction | None (offline) | Mostly absent |  | – Not applicable (Offline study.) |
| M11 Eval reference | Montreal Forced Aligner phones mapped with Lee's table | Corpus transcripts |  | ● Standard (Single mapping; the authors name this limitation.) |
| M12 Evaluation | Video only, clean and noisy audio-visual; no audio-only input, no control probes, no repeated runs | One input per model, 9 of 11 prior | 9 of 11 | ● Standard (Missing audio-only input leaves audio refinement unseparated from audio carrying the labels.) |
| M13 Hardware & limits | Offline analysis | Offline study |  | – Not applicable (Offline analysis.) |

</details>

## Verdict

No shared measure ranks this paper: its headline numbers, last-layer probe accuracies for 14 visemes in one AV-HuBERT Base model on LRS3 (69.45% video only, 84.82% with babble at -5 dB, 93.3% clean audio-visual, §V-B) [[1]](#ref-1), have no earlier counterpart, the closest prior scoring phone content per layer under audio, visual and audio-visual input with cluster PNMI rather than a probe [[2]](#ref-2); today the authors' viseme-guided fine-tuning, built on it, cuts LRS3 WER at -10 dB speech noise from 13.59% to 6.60% [[3]](#ref-3). The changed component is the analysis of the trained model (M06), and what is new is only the trained viseme probe: none of 11 earlier unit-level analyses of visual or audio-visual recognisers used a probe, but 3 compared layers (Appendix). It is standard, not ahead: one checkpoint, corpus, mapping and probe run, and the claim that "this work is the first to provide a comprehensive analysis of how the visual modality is encoded in the representations of an AVSR model" (§I) overlooks four uncited priors [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2), [[6]](#ref-6) and the layer-wise phone-cluster analysis in AV-HuBERT itself, which it cites [[7]](#ref-7). That audio refines visual representations, rather than supplying the phone identity that defines the labels, is untested without audio-only input (§IV-A); and the "under-represented" ER has 739 frames against 1095 for F (Fig. 1).

## Against the field, component by component

### M06 Processing: analysis of learned representations by speech unit

**Usual approach:** 9 of 11 earlier unit-level analyses of visual or audio-visual recognisers project one layer's features into two dimensions; 4 add a number (Fisher ratio, purity or NMI, PNMI, silhouette), 3 compare layers, and none trains a probing classifier (Appendix). The paper trains a 200-unit probe per layer and reports per-viseme F1 under three inputs (§IV-C).

**State of the art:** in 2025 the [concurrent] study of Wang, Liu and Bell probed pre-trained AV-HuBERT and HuBERT with linear phone classifiers across layers and time, finding phone information in AV-HuBERT only about 20 ms before HuBERT [[8]](#ref-8); no later study reports viseme probe accuracies.

The probe is new for visual speech; its message is not. AV-HuBERT's own paper scored feature clusters against forced-aligned phones per layer and found audio-visual clusters better than audio-only ones (NMI 44.2% against 39.7%) [[7]](#ref-7); u-HuBERT reported PNMI of layer-wise clusters per input modality [[2]](#ref-2); averaged per-phoneme visual AV-HuBERT embeddings were scored by silhouette against lip-shape groups [[4]](#ref-4) or clustered into visemes [[5]](#ref-5); and per-phoneme distances at layers 0, 4, 8 and 12 showed audio more phoneme-discriminative than video [[6]](#ref-6). Verdict: standard. Only the probe lacks a prior (Appendix); it is shown once, and the authors note that results depend on the phoneme-to-viseme mapping (§VI).

### M12 Evaluation: input conditions and controls

**Usual approach:** 2 of the 11 earlier studies feed audio-only and visual-only input to the same model [[2]](#ref-2), [[6]](#ref-6); the rest analyse one input per model.

**State of the art:** in u-HuBERT (2022), PNMI of k-means clusters in the pre-trained model is 43.60 for audio-visual, 43.72 for audio-only and 38.01 for visual-only features (Table 1) [[2]](#ref-2), suggesting audio-visual features carry no more phone information than audio; [concurrent] Wang et al. also test against an audio-only model [[8]](#ref-8).

The labels are forced-aligned phones mapped to visemes (§IV-A), so any input carrying the phones raises viseme accuracy. Clean audio adds 23.85 points over video alone<!--calc-->. The larger gains for low-visibility visemes stand; that they come from refining visual clusters (§VI) rather than from audio alone does not. Verdict: standard; two earlier studies are too few for behind.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced TED speech (LRS3) | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts for fine-tuning; forced-aligned viseme labels for probes | Text labels | – | standard |
| M03 Training and adaptation | Released AV-HuBERT Base, fine-tuned on 433 h LRS3; probes on the fine-tuning set | Released checkpoint | – | standard |
| M04 Use-time action | Voiced speech; babble at -5 dB | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus microphone | Camera plus microphone | – | standard |
| M06 Processing and decoding | Per-layer 200-unit probes for 14 visemes under three inputs; t-SNE of layer features | Unit-labelled 2-D projection of one layer, 9 of 11 prior (9) | – | standard |
| M07 Lexicon and LM | No decoding; probes read encoder layers | Decoder language model | – | not applicable |
| M08 Output | 14 viseme classes | Text | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | Montreal Forced Aligner phones mapped with Lee's table | Corpus transcripts | – | standard |
| M12 Evaluation | Video only, clean and noisy audio-visual; no audio-only input, no control probes, no repeated runs | One input per model, 9 of 11 prior (9) | – | standard |
| M13 Device and cost | Offline analysis | Offline study | – | not applicable |

## Where the claims outrun the evidence

- "Audio boosts ... when a viseme is under-represented ... as is the case with viseme ER" (§V-B): ER has 67% of F's frame count<!--calc-->, and CH (607) and UH (673) are rarer still, so frequency and visibility are not varied separately (Fig. 1).
- "[O]ur results do not indicate layer-specific sensitivity" (§V-B) is set against ASR studies, but only the fine-tuned checkpoint is probed (§III); in the reviewer's inference the pre-trained one would show whether fine-tuning flattens the profile.
- t-SNE plots were picked from three runs partly as "visually appealing" (§IV-B); only layer 11 and no noisy-input plot is shown (§V-A).
- "[F]our out of seven vowel classes improve more than 30%" (§V-B): absolute or relative F1 is not stated, and no per-viseme table is given.
- Earlier AVSR-model analyses "only used the audio modality" (§II-A) holds for the work cited, not for [[7]](#ref-7), [[2]](#ref-2) or [[6]](#ref-6).

## What the field needs next

- M12: an audio-only condition and control probes (random and pre-trained checkpoints, shuffled labels) over seeds.
- M06: the same probes on pre-trained, AVSR-fine-tuned and video-only-fine-tuned AV-HuBERT [[8]](#ref-8).
- M06: frequency-matched viseme subsets, to test rarity and visibility apart.

## Questions for the authors

- Are the 739 and 6100 counts frames (Fig. 1) or averaged viseme segments (§V-B), and how many segments train and test each probe?
- Which split served the early-stopping validation loss, and does it share speakers with the probe training data?
- What do the probes give with audio-only input and with the pre-trained checkpoint?

## Appendix: literature search

- Setting: visual or audio-visual speech recognisers (lip reading, VSR, AVSR, cued speech). Target first public 2025-09 (arXiv v1); prior before 2025-03, [concurrent] 2025-03 to 2026-03, [later] after 2026-03.
- M06, visual-speech-unit-representation-analysis (new topic table). Inclusion rule: recognisers whose paper analyses the trained model's learned representations against speech units (phones, visemes, consonant classes, word-model states) by unit-labelled projection or clustering, a cluster or separability score, probing classifiers or layer-wise comparison. Excluded: projections labelled by speaker, emotion, modality, data source or authenticity; synthesis, separation, voice-activity and deepfake models; viseme clustering of classifier confusions or hand-crafted features; dimensionality reduction as a feature step; terms in reference lists. Versions merged by title. Slot-filled for M06: 7,345 unique studies; pattern match 46 unique studies in the study records, 295 further records by main-text keywords, and 23 more by cluster-score keywords (PNMI, purity, normalised mutual information; 26 hits, 2 in visual speech); 366 candidates, each with a decision: 18 records included (14 unique studies: 11 prior, 2 [concurrent], 0 [later], the target), 348 excluded (274 outside visual speech recognition). Prior design labels, denominator 11: unit-labelled two-dimensional projection 9; numeric unit score 4; layer-wise comparison 3; audio-only and visual-only input to one model 2; probing classifier 0. All 30 recall-sample records carry a decision; none adds a probing classifier on a visual or audio-visual recogniser.
- Works the target cites that are in the collection: 13 decoders and datasets. AV-HuBERT [[7]](#ref-7) is included; the other 12 (including Whisper-Flamingo, XLAVS-R, VATLM, RAVEn, AV-data2vec, LRS3 and the same group's 2025 study of the visual contribution) do not analyse representations by speech unit. Same-group earlier work analyses attention alignment or behaviour, not unit content.
- Read: [[7]](#ref-7), [[2]](#ref-2), [[4]](#ref-4), [[5]](#ref-5), [[6]](#ref-6) (prior); [[8]](#ref-8) ([concurrent]); [[3]](#ref-3) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Papadopoulos, A., Harte, N. “Interpreting the Role of Visemes in Audio-Visual Speech Recognition.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025. doi:[10.1109/ASRU65441.2025.11434749](https://doi.org/10.1109/ASRU65441.2025.11434749). arXiv:[2509.16023](https://arxiv.org/abs/2509.16023). Target. Values from arXiv v1 (19 Sep 2025). [wiki: arxiv-2509-16023-visemes](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509-16023-visemes/article.md) [wiki: arxiv-2509.16023](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.16023/article.md)
2. <a id="ref-2"></a>Hsu, W., Shi, B. “A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2022. arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). Prior, not cited by the target; PNMI of k-means clusters for audio-visual, audio-only and visual-only input to one model, overall and per layer (M06, M12). [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
3. <a id="ref-3"></a>Papadopoulos, A., Jain, R., Harte, N. “VisG AV-HuBERT: Viseme-Guided AV-HuBERT.” *arXiv preprint*, 2026. arXiv:[2604.00982](https://arxiv.org/abs/2604.00982). Same group; auxiliary viseme classification in AV-HuBERT fine-tuning, building on the target (M06). [later] [wiki: arxiv-2604.00982-visg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.00982-visg/article.md) [wiki: arxiv-2604-00982-visg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604-00982-visg/article.md) [wiki: arxiv-2604.00982](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.00982/article.md)
4. <a id="ref-4"></a>Peymanfard, J., Saeedi, V., Mohammadi, M. R., Zeinali, H., Mozayani, N. “Leveraging Visemes for Better Visual Speech Representation and Lip Reading.” *arXiv preprint*, 2023. arXiv:[2307.10157](https://arxiv.org/abs/2307.10157). Prior, not cited by the target; per-phoneme visual AV-HuBERT embeddings, t-SNE and silhouette against viseme groups (M06). [wiki: arxiv-2307.10157](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.10157/article.md)
5. <a id="ref-5"></a>Peymanfard, J., Heydarian, S., Lashini, A., Zeinali, H., Mohammadi, M. R., Mozayani, N. “A Multi-Purpose Audio-Visual Corpus for Multi-Modal Persian Speech Recognition: the Arman-AV Dataset.” *Expert Systems with Applications*, 2024, 238, 121648. doi:[10.1016/j.eswa.2023.121648](https://doi.org/10.1016/j.eswa.2023.121648). arXiv:[2301.10180](https://arxiv.org/abs/2301.10180). Prior; AV-HuBERT phoneme embeddings projected and clustered into Persian visemes (M06). [wiki: arxiv-2301.10180](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.10180/article.md)
6. <a id="ref-6"></a>Zhang, J., Wan, G., Gao, J., Ling, Z. “Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models.” *Pattern Recognition*, 2025, 162, 111432. doi:[10.1016/j.patcog.2025.111432](https://doi.org/10.1016/j.patcog.2025.111432). arXiv:[2502.05766](https://arxiv.org/abs/2502.05766). Prior, not cited by the target; layer-wise per-phoneme audio and visual representations (M06). [wiki: arxiv-2502.05766](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.05766/article.md)
7. <a id="ref-7"></a>Shi, B., Hsu, W., Lakhotia, K., Mohamed, A. “Learning Audio-Visual Speech Representation by Masked Multimodal Cluster Prediction.” *International Conference on Learning Representations (ICLR)*, 2022. arXiv:[2201.02184](https://arxiv.org/abs/2201.02184). Prior, cited by the target as its ref. 1; cluster purity and NMI against phones per target modality and per layer (M06). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-audio-visual-speech-representation-by-masked-multimodal-cluster-prediction) [wiki: arxiv-2201.02184](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2201.02184/article.md)
8. <a id="ref-8"></a>Wang, Y., Liu, O. D., Bell, P. “The Role of Audio-Visual Integration in the Time Course of Phonetic Encoding in Self-Supervised Speech Models.” *Interspeech 2025*, 2025, 2730-2734. doi:[10.21437/Interspeech.2025-1913](https://doi.org/10.21437/Interspeech.2025-1913). arXiv:[2506.20361](https://arxiv.org/abs/2506.20361). Linear probes of phone identity over time and layers in pre-trained AV-HuBERT against HuBERT (M06). [concurrent] [wiki: isca-wang25w_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang25w_interspeech/article.md) [wiki: isca-wang25w-avintegration](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang25w-avintegration/article.md)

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
- [`components/M06/visual-speech-unit-representation-analysis.csv`](../../components/M06/visual-speech-unit-representation-analysis.csv): M06 topic "visual-speech-unit-representation-analysis", every candidate paper with its decision (0 confirmed, 0 candidates read, 0 unread)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

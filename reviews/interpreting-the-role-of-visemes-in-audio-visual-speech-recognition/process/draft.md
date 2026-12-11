# Interpreting the Role of Visemes in Audio-Visual Speech Recognition

Aristeidis Papadopoulos, Naomi Harte. IEEE ASRU 2025 (arXiv preprint, September 2025). [doi:10.1109/ASRU65441.2025.11434749](https://doi.org/10.1109/ASRU65441.2025.11434749) · [arXiv:2509.16023](https://arxiv.org/abs/2509.16023)

## Verdict

No shared measure ranks this paper: its headline numbers, last-layer probe accuracies for 14 visemes in one AV-HuBERT Base model on LRS3 (69.45% video only, 84.82% with babble at -5 dB, 93.3% clean audio-visual, §V-B) [[1]](#ref-1), have no earlier counterpart, the closest prior comparing per-phoneme audio and visual representations by layer without an accuracy [[2]](#ref-2); today the authors' viseme-guided fine-tuning, built on it, cuts LRS3 WER at -10 dB speech noise from 13.59% to 6.60% [[3]](#ref-3). The changed component is the analysis of the trained model (M06): per-viseme probes at every layer under three inputs, a design none of 10 earlier unit-level analyses of visual or audio-visual recognisers used (Appendix). It is standard, not ahead: one checkpoint, corpus, mapping and probe run, and "the first to provide a comprehensive analysis" (§I) ignores three uncited priors on viseme structure and modality differences in such features [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2). The main conclusion, that audio refines visual representations of ambiguous or rare visemes, is not separated from audio carrying the phone identity that defines the labels, since no audio-only input is tested (§IV-A); and the "under-represented" ER has 739 frames against 1095 for F (Fig. 1).

## Against the field, component by component

### M06 Processing: analysis of learned representations by speech unit

**Usual approach:** 9 of 10 earlier unit-level analyses of visual or audio-visual recognisers project one layer's features into two dimensions and colour them by phone, viseme or word-model state; 3 add a number (Fisher ratio, phone purity, silhouette), 1 compares layers [[2]](#ref-2), and none trains a probing classifier (Appendix). The paper trains a 200-unit probe per layer and reports per-viseme F1 under three inputs (§IV-C).

**State of the art:** in 2025 the [concurrent] study of Wang, Liu and Bell probed pre-trained AV-HuBERT and HuBERT with linear phone classifiers across layers and time, finding phone information in AV-HuBERT only about 20 ms before HuBERT [[6]](#ref-6); no later study reports viseme probe accuracies.

The probe is new for visual speech; its message is not. Averaged per-phoneme visual AV-HuBERT embeddings were projected with t-SNE and scored by silhouette against lip-shape groups in 2023 [[4]](#ref-4), AV-HuBERT phoneme embeddings were clustered into visemes [[7]](#ref-7), and per-phoneme distances at layers 0 to 12 showed audio representations more phoneme-discriminative than visual ones [[2]](#ref-2); the paper cites none of the three. Verdict: standard. The design has no prior (Appendix), but it is shown once, and the authors note that results depend on the phoneme-to-viseme mapping (§VI).

### M12 Evaluation: input conditions and controls

**Usual approach:** 2 of the 10 earlier studies feed audio-only and visual-only input to the same model [[5]](#ref-5), [[2]](#ref-2); the rest analyse one input.

**State of the art:** in u-HuBERT (2022), phone purity of clusters is 43.60 for audio-visual, 43.72 for audio-only and 38.01 for visual-only features (Table 1) [[5]](#ref-5), so the audio-visual features carry no more phone information than audio alone<!--calc-->; [concurrent] Wang et al. likewise test against an audio-only model [[6]](#ref-6).

The labels are forced-aligned phones mapped to visemes (§IV-A), so any input carrying the phones raises viseme accuracy. Clean audio adds 23.85 points over video alone<!--calc-->, but without an audio-only probe this cannot be credited to audio "refining" visual clusters (§VI) rather than replacing them. Verdict: standard; two earlier studies are too few to call the omission behind the field, but it decides the conclusion.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced TED speech (LRS3) | Voiced speech | – | standard |
| M02 Training-only supervision | Transcripts for fine-tuning; forced-aligned viseme labels for probes | Text labels | – | standard |
| M03 Training and adaptation | Released AV-HuBERT Base, fine-tuned on 433 h LRS3; probes on the fine-tuning set | Released checkpoint | – | standard |
| M04 Use-time action | Voiced speech; babble at -5 dB | Voiced speech | – | standard |
| M05 Sensors | Mouth video plus microphone | Camera plus microphone | – | standard |
| M06 Processing and decoding | Per-layer 200-unit probes for 14 visemes under three inputs; t-SNE of layer features | Unit-labelled 2-D projection of one layer, 9 of 10 prior (9) | [concurrent] layer-wise linear phone probes, AV-HuBERT against HuBERT [[6]](#ref-6) | standard |
| M07 Lexicon and LM | No decoding; probes read encoder layers | Decoder language model | – | not applicable |
| M08 Output | 14 viseme classes | Text | – | standard |
| M09 Confirmation | None (offline) | Mostly absent | – | not applicable |
| M10 Correction | None (offline) | Mostly absent | – | not applicable |
| M11 Reference construction | Montreal Forced Aligner phones mapped with Lee's table | Corpus transcripts | – | standard |
| M12 Evaluation | Video only, clean and noisy audio-visual; no audio-only input, no control probes, no repeated runs | One input condition, 8 of 10 prior (8) | Audio-only, visual-only and audio-visual phone purity in one model [[5]](#ref-5) | standard |
| M13 Device and cost | Offline analysis | Offline study | – | not applicable |

## Where the claims outrun the evidence

- "Audio boosts ... when a viseme is under-represented ... as is the case with viseme ER" (§V-B): ER has 67% of F's frame count<!--calc-->, and CH (607) and UH (673) are rarer still, so frequency and visibility are not varied separately (Fig. 1).
- "[O]ur results do not indicate layer-specific sensitivity" (§V-B) is set against ASR studies, but only the fine-tuned checkpoint is probed (§III); in the reviewer's inference the pre-trained one would show whether fine-tuning flattens the profile.
- The t-SNE plots were chosen from three runs partly as "visually appealing" (§IV-B); only layer 11 is shown and no noisy-input plot (§V-A).
- "[F]our out of seven vowel classes improve more than 30%" (§V-B): absolute or relative F1 is not stated, and no per-viseme table is given.
- Earlier AVSR-model analyses "only used the audio modality" (§II-A) holds for the work cited, not for [[5]](#ref-5) or [[2]](#ref-2).

## What the field needs next

- M12: an audio-only condition and control probes (randomly initialised and pre-trained checkpoints, shuffled labels), with probe runs repeated over seeds.
- M06: the same probes on pre-trained, AVSR-fine-tuned and video-only-fine-tuned AV-HuBERT [[6]](#ref-6).
- M06: frequency-matched viseme subsets, so that rarity and visibility are tested apart.

## Questions for the authors

- Are the 739 and 6100 counts frames (Fig. 1) or averaged viseme segments (§V-B), and how many segments train and test each probe?
- Which split served the early-stopping validation loss, and were LRS3 test speakers excluded from probe training?
- What do the probes give with audio-only input and with the pre-trained checkpoint?

## Appendix: literature search

- Setting: visual or audio-visual speech recognisers (lip reading, VSR, AVSR, cued speech). Target first public 2025-09 (arXiv v1); prior before 2025-03, [concurrent] 2025-03 to 2026-03, [later] after 2026-03.
- M06, visual-speech-unit-representation-analysis (new topic table). Inclusion rule: recognisers whose paper analyses the trained model's learned representations against speech units (phones, visemes, consonant classes, word-model states) by unit-labelled projection or clustering, a cluster or separability score, probing classifiers or layer-wise comparison. Excluded: projections labelled by speaker, emotion, modality, data source or authenticity; synthesis, separation, voice-activity and deepfake models; viseme clustering of classifier confusions or hand-crafted features; dimensionality reduction as a feature step; terms in reference lists. Versions merged by title. Slot-filled for M06: 7,345 unique studies; pattern match 46 unique studies in the study records and 295 further records by main-text keywords; 343 candidates, each with a decision: 17 records included (13 unique studies: 10 prior, 2 [concurrent], 0 [later], the target), 326 excluded (252 outside visual speech recognition). Prior design labels, denominator 10: unit-labelled two-dimensional projection 9; numeric unit score 3; layer-wise comparison 1; audio-only and visual-only input to one model 2; probing classifier 0; per-unit probing across layers and input conditions 0. All 30 recall-sample records carry a decision; none adds a probing classifier on a visual or audio-visual recogniser.
- Works the target cites that are in the collection (13: decoders and datasets, including AV-HuBERT, its robust and speaker-embedding variants, Whisper-Flamingo, XLAVS-R, VATLM, RAVEn, AV-data2vec, LRS3 and the same group's 2025 study of the visual contribution): none analyses representations by speech unit; all excluded. Same-group earlier work analyses attention alignment or behaviour, not unit content.
- Read: [[4]](#ref-4), [[5]](#ref-5), [[2]](#ref-2), [[7]](#ref-7) (prior); [[6]](#ref-6) ([concurrent], state of the art); [[3]](#ref-3) ([later]).

## References

Numbered by first citation. BibTeX in the same order and keys: [interpreting-the-role-of-visemes-in-audio-visual-speech-recognition.bib](interpreting-the-role-of-visemes-in-audio-visual-speech-recognition.bib).

1. <a id="ref-1"></a>Papadopoulos, A., Harte, N. “Interpreting the Role of Visemes in Audio-Visual Speech Recognition.” *IEEE Automatic Speech Recognition and Understanding Workshop (ASRU)*, 2025. doi:[10.1109/ASRU65441.2025.11434749](https://doi.org/10.1109/ASRU65441.2025.11434749). arXiv:[2509.16023](https://arxiv.org/abs/2509.16023). Target. Values from arXiv v1 (19 Sep 2025). [wiki: arxiv-2509-16023-visemes](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509-16023-visemes/article.md) [wiki: arxiv-2509.16023](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2509.16023/article.md)
2. <a id="ref-2"></a>Zhang, J., Wan, G., Gao, J., Ling, Z. “Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models.” *Pattern Recognition*, 2025, 162, 111432. doi:[10.1016/j.patcog.2025.111432](https://doi.org/10.1016/j.patcog.2025.111432). arXiv:[2502.05766](https://arxiv.org/abs/2502.05766). Prior, not cited by the target; layer-wise per-phoneme audio and visual representations (M06). [wiki: arxiv-2502.05766](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2502.05766/article.md)
3. <a id="ref-3"></a>Papadopoulos, A., Jain, R., Harte, N. “VisG AV-HuBERT: Viseme-Guided AV-HuBERT.” *arXiv preprint*, 2026. arXiv:[2604.00982](https://arxiv.org/abs/2604.00982). Same group; auxiliary viseme classification in AV-HuBERT fine-tuning, building on the target (M06). [later] [wiki: arxiv-2604.00982-visg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.00982-visg/article.md) [wiki: arxiv-2604-00982-visg](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604-00982-visg/article.md) [wiki: arxiv-2604.00982](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2604.00982/article.md)
4. <a id="ref-4"></a>Peymanfard, J., Saeedi, V., Mohammadi, M. R., Zeinali, H., Mozayani, N. “Leveraging Visemes for Better Visual Speech Representation and Lip Reading.” *arXiv preprint*, 2023. arXiv:[2307.10157](https://arxiv.org/abs/2307.10157). Prior, not cited by the target; per-phoneme visual AV-HuBERT embeddings, t-SNE and silhouette against viseme groups (M06). [wiki: arxiv-2307.10157](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2307.10157/article.md)
5. <a id="ref-5"></a>Hsu, W., Shi, B. “A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2022. arXiv:[2207.07036](https://arxiv.org/abs/2207.07036). Prior, not cited by the target; phone purity of clusters for audio-visual, audio-only and visual-only features of one model (M06, M12). [wiki: arxiv-2207.07036](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.07036/article.md)
6. <a id="ref-6"></a>Wang, Y., Liu, O. D., Bell, P. “The Role of Audio-Visual Integration in the Time Course of Phonetic Encoding in Self-Supervised Speech Models.” *Interspeech 2025*, 2025, 2730-2734. doi:[10.21437/Interspeech.2025-1913](https://doi.org/10.21437/Interspeech.2025-1913). arXiv:[2506.20361](https://arxiv.org/abs/2506.20361). Linear probes of phone identity over time and layers in pre-trained AV-HuBERT against HuBERT (M06). [concurrent] [wiki: isca-wang25w_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang25w_interspeech/article.md) [wiki: isca-wang25w-avintegration](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-wang25w-avintegration/article.md)
7. <a id="ref-7"></a>Peymanfard, J., Heydarian, S., Lashini, A., Zeinali, H., Mohammadi, M. R., Mozayani, N. “A Multi-Purpose Audio-Visual Corpus for Multi-Modal Persian Speech Recognition: the Arman-AV Dataset.” *Expert Systems with Applications*, 2024, 238, 121648. doi:[10.1016/j.eswa.2023.121648](https://doi.org/10.1016/j.eswa.2023.121648). arXiv:[2301.10180](https://arxiv.org/abs/2301.10180). Prior; AV-HuBERT phoneme embeddings projected and clustered into Persian visemes (M06). [wiki: arxiv-2301.10180](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2301.10180/article.md)

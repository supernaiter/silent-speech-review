# Lip-Listening: Mixing Senses to Understand Lips using Cross Modality Knowledge Distillation for Word-Based Models

Hadeel Mabrouk, Omar Abugabal, Nourhan Sakr, Hesham M. Eraqi. arXiv preprint, 2022. [arXiv:2207.05692](https://arxiv.org/abs/2207.05692)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Voiced broadcast word clips (LRW); no participant action | Recorded speech corpora |  | ● Standard (Public benchmark.) |
| M02 Teacher signal | Paired audio as a separately trained audio-word teacher; sequence-vector and frame-level hidden-state distillation | Distillation from an audio or audio-visual teacher; of 7 prior | 3 of 7 | ● Standard (Design already applied to LRW by Ren et al.; 0.24-point lead over the best prior figure is below the paper's 0.58-point re-run gap.) |
| M03 Train / calibrate | End-to-end training on LRW with the Feng et al. recipe (mixup, label smoothing, cosine schedule); teacher trained first on LRW audio | Per-corpus supervised training |  | ● Standard (Recipe of [@feng2020pains].) |
| M04 Use-time act | Voiced speech; video only at test | Voiced articulation |  | ● Standard (No audio at test.) |
| M05 Sensing | Grey-scale 88x88 mouth crops with a word-boundary indicator | Mouth crops |  | ● Standard (Input of [@feng2020pains].) |
| M06 Decoding | SE-ResNet-18 + three-layer BiGRU; fixed 7-point Gaussian window maps audio to video frames for distillation | Learned alignment [@zhao2020hearing] or a fixed frame-rate mapping (no count) |  | ● Standard (Only window widths 3 and 2 compared; no comparison with learned alignment.) |
| M07 Runtime aids | None (word classification) | None |  | – Not applicable (Closed word set.) |
| M08 Output | Word class (500) | Word class |  | ● Standard (Benchmark vocabulary.) |
| M09 Confirmation | None (offline) | None |  | – Not applicable (Offline benchmark.) |
| M10 Correction | None (offline) | None |  | – Not applicable (Offline benchmark.) |
| M11 Eval reference | LRW benchmark splits | Benchmark splits |  | ● Standard (Standard test set.) |
| M12 Evaluation | Top-1 on LRW; no repeated runs, seeds or spread reported | One number per system |  | ● Standard (Sub-point leads stated without spread.) |
| M13 Hardware & limits | Not addressed; about 2.7 h per epoch on two GPUs | Not addressed |  | ✕ Not reported (No inference cost.) |

</details>

## Verdict

The paper's 88.64% LRW top-1 (one model, word-boundary input, LRW video only) [[1]](#ref-1) was level with the best prior result at publication: 0.24 points above Feng et al.'s 88.4% [[2]](#ref-2) from one run, while the authors' own re-run of Feng et al.'s model fell 0.58 points short of that figure; SyncVSR now reaches 95.0% on LRW video with audio tokens from a pretrained vq-wav2vec quantizer [[3]](#ref-3), 6.4 points higher<!--calc-->. The same 88.64% was already disclosed in the group's August 2021 preprint, which credits the distillation to this paper, then under review [[4]](#ref-4). Distilling an audio teacher into a word-level lip reader (M02) is standard: Ren et al. had distilled an audio-visual master into an LRW lip reader [[5]](#ref-5), MABM had used LRW audio in training [[6]](#ref-6), and LiRA [[7]](#ref-7) and Perfect Match [[8]](#ref-8) had pre-trained on paired audio before LRW, so the claim to be the first word-based model to use audio (Sec. 1, Sec. 6) does not hold (Appendix). The fixed Gaussian alignment (M06) is standard, tested only against a narrower Gaussian and never against the learned alignment it replaces [[9]](#ref-9), and "a new benchmark" set "by a noticeable margin" is not supported.

## Against the field, component by component

### M02 Training-only supervision: audio-teacher distillation for word-level lip reading

**Usual approach:** Of 7 earlier studies that move paired audio into a video-only lip reader (Appendix), 3 distil an audio or audio-visual teacher [[9]](#ref-9), [[10]](#ref-10), [[5]](#ref-5), 2 recall audio from a memory [[6]](#ref-6), 1 predicts audio features in pre-training [[7]](#ref-7) and 1 pre-trains by audio-visual matching [[8]](#ref-8); at least four of the seven report LRW word accuracy. The paper takes the distillation route of Zhao et al., sequence-level and frame-level feature losses with their weights 2 and 10 (Sec. 4.2), and applies it to Feng et al.'s word-level model [[2]](#ref-2).

**State of the art:** Under the paper's condition (LRW, word boundaries, LRW video only), SyncVSR (2024) [later] reaches 95.0 ± 0.0% over three runs with vq-wav2vec audio-token targets [[3]](#ref-3), 6.4 points above the paper<!--calc-->. Without audio or outside data, Ma et al. [concurrent] reached 92.8% with one self-distilled model (92.1% without self-distillation) [[11]](#ref-11).

The in-paper gain is label-matched (same clips, labels and recipe): 87.82% re-run baseline, 88.25% with sequence-level distillation, 88.64% with both terms (Table 3), 6.7% less error<!--calc-->. The authors' re-run of Feng et al. with a different batch size, learning rate and GPU count fell 0.58 points short of the published figure (Sec. 5.3), so the 0.24-point lead over the published figure lies within the variation the authors report for this very model<!--calc-->.

The other LRW studies with audio in training differ in condition (LiRA 88.1% and MABM 85.4%, both without a boundary input [[7]](#ref-7), [[6]](#ref-6); Ren et al. 88.2%, 11.8% word error, trained on LRW only without boundaries [[5]](#ref-5)), and the paper's reference list omits all three<!--calc-->. Verdict: standard. Ren et al. had applied audio-teacher distillation to LRW, and the lead stays within the paper's reproduction gap.

Zhao et al. learn the audio-video alignment from encoder hidden states [[9]](#ref-9); the paper fixes it as a 7-point Gaussian window over 139 audio and 29 video steps (Sec. 4.2). Its only test is width: STD 3 gives 88.64%, STD 2 88.14% (Sec. 5.3), below the 88.25% of sequence-level distillation alone (Table 3), so the frame-level term adds 0.39 points at one width and removes 0.11 at the other, both below the 0.58-point reproduction gap; the Gaussian alignment has no demonstrated benefit<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Voiced broadcast word clips (LRW); no participant action | Recorded speech corpora | – | standard |
| M02 Training-only supervision | Paired audio as a separately trained audio-word teacher; sequence-vector and frame-level hidden-state distillation | Distillation from an audio or audio-visual teacher; of 7 prior (3) | [[3]](#ref-3) [later] 95.0% LRW with word boundaries | standard |
| M03 Training and adaptation | End-to-end training on LRW with the Feng et al. recipe (mixup, label smoothing, cosine schedule); teacher trained first on LRW audio | Per-corpus supervised training | – | standard |
| M04 Use-time action | Voiced speech; video only at test | Voiced articulation | – | standard |
| M05 Sensors | Grey-scale 88x88 mouth crops with a word-boundary indicator | Mouth crops | – | standard |
| M06 Processing and decoding | SE-ResNet-18 + three-layer BiGRU; fixed 7-point Gaussian window maps audio to video frames for distillation | Learned alignment [[9]](#ref-9) or a fixed frame-rate mapping (no count) | – | standard |
| M07 Lexicon and LM | None (word classification) | None | – | not applicable |
| M08 Output | Word class (500) | Word class | – | standard |
| M09 Confirmation | None (offline) | None | – | not applicable |
| M10 Correction | None (offline) | None | – | not applicable |
| M11 Reference construction | LRW benchmark splits | Benchmark splits | – | standard |
| M12 Evaluation | Top-1 on LRW; no repeated runs, seeds or spread reported | One number per system | [[3]](#ref-3) [later] 95.0 ± 0.0% LRW, three runs | standard |
| M13 Device and cost | Not addressed; about 2.7 h per epoch on two GPUs | Not addressed | – | not reported |

## Where the claims outrun the evidence

- Sec. 1 and Sec. 6 claim priority for word-level lip reading with audio in training, yet at least four earlier studies report LRW word accuracy with audio used in training (Appendix), from Perfect Match in 2018 [[8]](#ref-8) to Ren et al. [[5]](#ref-5).
- "Setting a new benchmark" (Abstract) "by a noticeable margin" (Sec. 6) rests on 88.6 against 88.5 and 88.4 in Table 1. The 88.5% entry is a model ensemble whose best single student scored 87.9% [[12]](#ref-12), and Table 1 does not mark which entries use word boundaries; the margin over the best matched single model is 0.24 points with no repeated runs reported, below the 0.58-point re-run gap in Sec. 5.3<!--calc-->.
- Sec. 5.3 states gains of 0.4% and 0.84%, while Table 3 gives 0.43 and 0.82 points<!--calc-->.

## What the field needs next

- M02: audio-word teacher distillation against per-frame audio-token targets [[3]](#ref-3) on one backbone and recipe.
- M06: the Gaussian window against learned alignment [[9]](#ref-9) and plain pooling of about 4.8 audio frames per video frame (Sec. 4.2).
- M12: three or more seeds for the re-run baseline and the distilled model before claiming sub-point leads on LRW.

## Questions for the authors

- Is the 88.64% here the same trained model as the Baseline + KD result in arXiv 2108.03543, Table 2?
- How many runs and seeds lie behind each Table 3 row, and was model selection done on the LRW validation or test set?
- Which teacher, the 86.23% or the 97.56% model of Table 2, was distilled, and for how many epochs was the student trained?
- Why are Ren et al., LiRA, MABM and Perfect Match, LRW studies with audio in training, not compared?

## Appendix: literature search

**M02 / audio knowledge transfer to video.** Inclusion rule: lip-reading and video-to-speech studies with video-only input at test that use paired audio or a speech model during training (distillation from an audio or audio-visual teacher, prediction of audio features or units, or audio recalled from a memory); audio-visual models needing audio at test, mel-spectrogram reconstruction alone and self-distillation between video models are excluded; versions count once; one design per study. Counts: 31 unique studies slot-filled, 54 unique studies by pattern match; all 54 classified plus 13 added outside the keyword set, 0 unclassified. Dated against 2022-06 (prior before 2021-12, [concurrent] 2021-12 to 2022-12, [later] after 2022-12): 7 prior studies, of which distillation from an audio or audio-visual teacher 3 [[9]](#ref-9), [[10]](#ref-10), [[5]](#ref-5), audio memory recall 2 (MABM [[6]](#ref-6) and CroMM-VSR), continuous audio-feature prediction 1 [[7]](#ref-7), audio-visual matching pre-training 1 [[8]](#ref-8) (added outside the keyword set); 10 [concurrent] studies included. The group's August 2021 preprint [[4]](#ref-4) reports this paper's distillation and credits it to this paper, so it is excluded from the design count. Usual design: distillation, 3 of 7 (pattern match, each study classified). Prior studies reporting LRW word accuracy: at least 4 of 7 [[5]](#ref-5), [[7]](#ref-7), [[6]](#ref-6), [[8]](#ref-8). Known-item recall of the audio-transfer studies the target cites that are in the collection: 2 of 2 (1.0). Papers read for this topic: [[2]](#ref-2), [[4]](#ref-4), [[8]](#ref-8), [[5]](#ref-5), [[7]](#ref-7), [[6]](#ref-6), [[9]](#ref-9), [[12]](#ref-12), [[3]](#ref-3), [[11]](#ref-11); [[3]](#ref-3) is [later] and [[11]](#ref-11) [concurrent].

**Standing (LRW, one model, word-boundary input, LRW video only).** Earlier: Feng et al. 88.4% [[2]](#ref-2); without boundaries Ren et al. 88.2% (LRW only) [[5]](#ref-5), LiRA 88.1% [[7]](#ref-7) and the Ma et al. ensemble 88.5% (single model 87.9%) [[12]](#ref-12)<!--calc-->. [Concurrent]: Ma et al. 92.8% (92.1% without self-distillation) [[11]](#ref-11). Later: SyncVSR 95.0 ± 0.0% (93.2 ± 0.1% without boundaries) [[3]](#ref-3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Mabrouk, H., Abugabal, O., Sakr, N., Eraqi, H. M. “Lip-Listening: Mixing Senses to Understand Lips using Cross Modality Knowledge Distillation for Word-Based Models.” *arXiv preprint*, 2022. arXiv:[2207.05692](https://arxiv.org/abs/2207.05692). [wiki: arxiv-2207.05692](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2207.05692/article.md)
2. <a id="ref-2"></a>Feng, D., Yang, S., Shan, S., Chen, X. “Learn an Effective Lip Reading Model without Pains.” *arXiv preprint*, 2020. arXiv:[2011.07557](https://arxiv.org/abs/2011.07557). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learn-an-effective-lip-reading-model-without-pains) [wiki: arxiv-2011.07557](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.07557/article.md)
3. <a id="ref-3"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
4. <a id="ref-4"></a>Elashmawy, S., Ramsis, M., Eraqi, H. M., Eldeshnawy, F., Mabrouk, H., Abugabal, O., et al. “Spatio-Temporal Attention Mechanism and Knowledge Distillation for Lip Reading.” *arXiv preprint*, 2021. arXiv:[2108.03543](https://arxiv.org/abs/2108.03543). [wiki: arxiv-2108.03543](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2108.03543/article.md)
5. <a id="ref-5"></a>Ren, S., Du, Y., Lv, J., Han, G., He, S. “Learning from the Master: Distilling Cross-modal Advanced Knowledge for Lip Reading.” *IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2021. <https://openaccess.thecvf.com/content/CVPR2021/papers/Ren_Learning_From_the_Master_Distilling_Cross-Modal_Advanced_Knowledge_for_Lip_CVPR_2021_paper.pdf> [wiki: cvf-ren21-master-kd](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-ren21-master-kd/article.md) [wiki: cvpr21-ren](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvpr21-ren/article.md)
6. <a id="ref-6"></a>Kim, M., Hong, J., Park, S. J., Ro, Y. M. “Multi-modality Associative Bridging through Memory: Speech Sound Recollected from Face Video.” *Proceedings of the IEEE/CVF International Conference on Computer Vision (ICCV)*, 2021. doi:[10.1109/ICCV48922.2021.00036](https://doi.org/10.1109/ICCV48922.2021.00036). arXiv:[2204.01265](https://arxiv.org/abs/2204.01265). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-modality-associative-bridging-through-memory-speech-sound-recollected-from-face-video) [wiki: cvf-kim21-mabm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-kim21-mabm/article.md) [wiki: arxiv-2204.01265](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2204.01265/article.md)
7. <a id="ref-7"></a>Ma, P., Mira, R., Petridis, S., Schuller, B. W., Pantic, M. “LiRA: Learning Visual Speech Representations from Audio through Self-supervision.” *Interspeech*, 2021, 3011-3015. doi:[10.21437/Interspeech.2021-1360](https://doi.org/10.21437/Interspeech.2021-1360). arXiv:[2106.09171](https://arxiv.org/abs/2106.09171). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lira-learning-visual-speech-representations-from-audio-through-self-supervision) [wiki: isca-ma21c-lira](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma21c-lira/article.md) [wiki: arxiv-2106.09171](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2106.09171/article.md) [wiki: isca-ma21c_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ma21c_interspeech/article.md)
8. <a id="ref-8"></a>Chung, S., Chung, J. S., Kang, H. “Perfect Match: Improved Cross-modal Embeddings for Audio-visual Synchronisation.” *ICASSP 2019 - 2019 IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2019, 3965-3969. doi:[10.1109/ICASSP.2019.8682524](https://doi.org/10.1109/ICASSP.2019.8682524). arXiv:[1809.08001](https://arxiv.org/abs/1809.08001). [wiki: arxiv-1809.08001](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1809.08001/article.md)
9. <a id="ref-9"></a>Zhao, Y., Xu, R., Wang, X., Hou, P., Tang, H., Song, M. “Hearing Lips: Improving Lip Reading by Distilling Speech Recognizers.” *Proceedings of the AAAI Conference on Artificial Intelligence*, 2020, 34(04), 6917-6924. doi:[10.1609/aaai.v34i04.6174](https://doi.org/10.1609/aaai.v34i04.6174). arXiv:[1911.11502](https://arxiv.org/abs/1911.11502). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/hearing-lips-improving-lip-reading-by-distilling-speech-recognizers) [wiki: arxiv-1911.11502](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.11502/article.md) [wiki: doi-10.1609-aaai.v34i04.6174](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1609-aaai.v34i04.6174/article.md)
10. <a id="ref-10"></a>Afouras, T., Chung, J. S., Zisserman, A. “ASR is all you need: cross-modal distillation for lip reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2020. arXiv:[1911.12747](https://arxiv.org/abs/1911.12747). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/asr-is-all-you-need-cross-modal-distillation-for-lip-reading) [wiki: arxiv-1911.12747](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1911.12747/article.md)
11. <a id="ref-11"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
12. <a id="ref-12"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-practical-lipreading-with-distilled-and-efficient-models) [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)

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


## More reviews in Lip & face video

- [A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer](../a-single-self-supervised-model-for-many-speech-modalities-enables-zero-shot-modality-transfer/) (2022). One model at 1.2/1.4/27.2% LRS3 WER in 2022: level on audio-visual and audio, 0.3 behind the best video result; first to read video from audio-only labels.
- [DAVIS: Driver's Audio-Visual Speech Recognition](../davis-driver-s-audio-visual-speech-recognition/) (2022). Reports no accuracy, so it has no standing; the group's own later system reaches 98.65% on the same 62 car commands, and DAVIS's context-weighted fusion of lips and audio is never tested.
- [Decoding lip language using triboelectric sensors with deep learning](../decoding-lip-language-using-triboelectric-sensors-with-deep-learning/) (2022). Triboelectric mouth sensors and a prototype head are standard; a shuffled split with one described participant and no spread reported is behind.
- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory and multi-head, multi-depth addressing are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [End-to-End Lip-Reading Open Cloud-Based Speech Architecture](../end-to-end-lip-reading-open-cloud-based-speech-architecture/) (2022). No shared benchmark: 90-95% word accuracy on its own 20-command kiosk test vs 75-94% for the cloud recogniser alone; its audio baseline is not limited to the 20 words, so the lip gain is not isolated.
- [End-to-End Multi-Talker Audio-Visual ASR Using an Active Speaker Attention Module](../end-to-end-multi-talker-audio-visual-asr-using-an-active-speaker-attention-module/) (2022). Level with the group's 2021 design on new encoders (14.1% vs 14.5% WER); the encoder swap, not the attention module, carries most of the gain. Face attribution is never scored.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

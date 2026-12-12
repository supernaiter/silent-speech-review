# Learning the Relative Dynamic Features for Word-Level Lipreading

Hao Li, Nurbiya Yadikar, Yali Zhu, Mutallip Mamut, Kurban Ubul. Sensors 22(10), 3732, 2022. [doi:10.3390/s22103732](https://doi.org/10.3390/s22103732)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | LRW and LRW-1000 broadcast word clips | Public word-level benchmarks |  | ● Standard |
| M02 Teacher signal | Word class labels | Word labels only |  | ● Standard |
| M03 Train / calibrate | Supervised from scratch, recipe of Feng et al. | Supervised training |  | ● Standard |
| M04 Use-time act | Voiced speech, video only | Voiced speech video |  | ● Standard |
| M05 Sensing | Landmark-aligned 88x88 lip crops | Mouth crops from broadcast video |  | ● Standard |
| M06 Decoding | Two ResNet-18 streams at a 1:3 frame ratio, TSM and SE, BiGRU | One visual stream over the lip frames | 36 of 41 | ● Standard (Two-rate streams predate it; 3.58 points behind a concurrent single stream.) |
| M07 Runtime aids | Closed 500 / 1000-word sets; word-boundary input at test | Closed-set word classification |  | ● Standard (Table 8 mixes boundary settings.) |
| M08 Output | One word class per clip | Word class |  | ● Standard |
| M09 Confirmation | None | None in offline studies |  | – Not applicable |
| M10 Correction | None | None in offline studies |  | – Not applicable |
| M11 Eval reference | Corpus word labels | Corpus word labels |  | ● Standard |
| M12 Evaluation | Top-1 accuracy, one value per row | Top-1 word accuracy, one value per system |  | ✕ Not reported (0.12-point LRW lead, no spread.) |
| M13 Hardware & limits | Offline GPU; no size or cost figures | Offline GPU inference |  | ✕ Not reported (Efficiency claimed without figures.) |

</details>

## Verdict

At publication its 88.52% on LRW and 58.17% on LRW-1000 [[1]](#ref-1) were level with the best earlier results, the 88.4% and 55.7% of the single-stream recipe it reuses with the same word-boundary input [[2]](#ref-2), while a [concurrent] single-stream model with the same boundary input reached 92.1% on LRW from video alone [[3]](#ref-3); today LRW stands at 95.0% with boundary input and audio-token training targets [[4]](#ref-4) and LRW-1000 at 59.41% [[5]](#ref-5). The one changed component, a SlowFast-style front end with two ResNet-18 streams at a 1:3 frame ratio (M06), is standard: 5 of 41 earlier LRW / LRW-1000 decoders ran two visual streams, two of them at two temporal rates [[6]](#ref-6), [[7]](#ref-7) (Appendix). The paper does not isolate what the second stream adds: its best single-stream row reaches 84.14% (Table 4), about four points below the recipe it copies, so the 4.38-point gap to the two-stream model measures a weak baseline<!--calc-->. The "new state-of-the-art" (Abstract) rests on a 0.12-point LRW lead with no run count, about the ±0.1-point three-seed spread a later system reports [[4]](#ref-4), and on an LRW-1000 gain with no ablation (Sec. 3.3)<!--calc-->.

## Against the field, component by component

### M06 Visual front end: two streams at two frame rates

**Usual approach:** one visual stream. 36 of 41 earlier LRW / LRW-1000 decoders run a single front end over the lip frames, typically a 3D convolution before a ResNet-18 trunk [[2]](#ref-2) (Appendix). The paper adds a low-capacity stream on dense frames to a high-capacity stream on sparse frames (Sec. 2.1; Sec. 2.4.1).

**State of the art:** on LRW, 95.0% with boundary input and audio-token targets (2024) [[4]](#ref-4), 6.48 points above the paper<!--calc-->; on LRW-1000 with boundary input and video only, 59.41% (2025) [[5]](#ref-5), 1.24 points above<!--calc-->. In the paper's own month a single-stream ResNet-18 with a temporal-convolution back end, trained from scratch with the same boundary input, reached 92.1% on LRW [[3]](#ref-3) [concurrent].

The five earlier two-stream decoders include a frame and optical-flow pair [[8]](#ref-8), a learned deformation-flow stream [[9]](#ref-9) and a 2D with a 3D branch on the same frames [[10]](#ref-10); stacking flow with frames in one network had given no gain [[11]](#ref-11). Two sampled the same frames at two temporal rates: SpotFast replaced the SlowFast slow pathway with a word-window pathway and reached 84.4% on LRW [[6]](#ref-6), and a contrastive pre-training model kept two visual encoders at "two different sampling rates" and reached 89.2% on LRW after self-supervised pre-training on unlabelled video, without boundary input [[7]](#ref-7). The authors cite SpotFast, saying their "focus is completely different" (Sec. 3.3.4), but the two-rate idea is shared and the second precedent is uncited. None of the 10 [concurrent] decoders runs two visual streams (Appendix).

The frame ratio moves accuracy by up to 1.46 points (Table 6)<!--calc-->, but missing is a gain over a recipe-matched single stream: with the same alignment, mixup, label smoothing, cosine schedule and word boundaries, one SE-ResNet-18 stream reached 88.4% [[2]](#ref-2), 0.12 points lower<!--calc-->, and the authors' own uncited single-stream CE-TSM [[12]](#ref-12) is listed at 88.6% by [concurrent] work, boundary use not stated [[13]](#ref-13). Verdict: standard; the result is level with earlier single-stream systems and 3.58 points behind a [concurrent] one<!--calc-->.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW and LRW-1000 broadcast word clips | Public word-level benchmarks | – | standard |
| M02 Training-only supervision | Word class labels | Word labels only | – | standard |
| M03 Training and adaptation | Supervised from scratch, recipe of Feng et al. | Supervised training | – | standard |
| M04 Use-time action | Voiced speech, video only | Voiced speech video | – | standard |
| M05 Sensors | Landmark-aligned 88x88 lip crops | Mouth crops from broadcast video | – | standard |
| M06 Processing and decoding | Two ResNet-18 streams at a 1:3 frame ratio, TSM and SE, BiGRU | One visual stream over the lip frames (36) | LRW 95.0% [[4]](#ref-4); LRW-1000 59.41% [[5]](#ref-5) | standard |
| M07 Lexicon and LM | Closed 500 / 1000-word sets; word-boundary input at test | Closed-set word classification | – | standard |
| M08 Output | One word class per clip | Word class | – | standard |
| M09 Confirmation | None | None in offline studies | – | not applicable |
| M10 Correction | None | None in offline studies | – | not applicable |
| M11 Reference construction | Corpus word labels | Corpus word labels | – | standard |
| M12 Evaluation | Top-1 accuracy, one value per row | Top-1 word accuracy, one value per system | – | not reported |
| M13 Device and cost | Offline GPU; no size or cost figures | Offline GPU inference | – | not reported |

## Where the claims outrun the evidence

- **State of the art (Abstract; Sec. 3.3.4).** On LRW the lead over the matched prior is 88.52% against 88.40% (Table 8), one value per row (Sec. 3.3), while a later system reports ±0.1 points over three seeds [[4]](#ref-4); the authors' CE-TSM, absent from the 26 references, is listed higher [[13]](#ref-13), and a [concurrent] single stream reached 92.1% [[3]](#ref-3).
- **Table 8 mixes inputs.** The paper uses word boundaries at test (Sec. 3.2.1), as SE-ResNet does, but sets MS-TCN (85.30%) and the group's TSM (86.23%) beside it without stating their boundary use. In SE-ResNet boundaries alone lift LRW from 85.0% to 88.4% and LRW-1000 from 48.0% to 55.7% [[2]](#ref-2).
- **Baselines (Abstract; Tables 3-5).** The "about 8%" gain matches the step from the unadapted 3D SlowFast port (80.66%, Table 5) or from a plain 2D ResNet-18 (80.34%, Table 3), both weaker than the authors' own 3D ResNet-18 (83.14%, Table 3). Sec. 3.3 says the ablations follow the settings of Sec. 3.2, yet the best single-stream row sits 4.26 points below the 88.4% of that recipe [[2]](#ref-2)<!--calc-->; either they were trained differently or the recipe was not reproduced, and in both cases the second stream is not measured.
- **LRW-1000.** The 2.4-point gain over SE-ResNet (Sec. 3.3.4) has no ablation: all of Tables 3-7 are on LRW, and the Fig. 8 baseline is unnamed. CE-TSM is listed at 57.8% [[13]](#ref-13), with its boundary use not stated. The authors concede it "is not ideal" (Sec. 3.3.5).
- **Stream roles.** Sec. 4 gives the dynamic stream "a larger sampling interval" and lower capacity, the reverse of Sec. 2.1 and Sec. 2.4.1.
- **Efficiency.** The model is called efficient (Abstract; Sec. 1) with no parameter count.

## What the field needs next

1. M06: a recipe-matched single-stream against two-stream comparison on both datasets, over several seeds, with CE-TSM and the [concurrent] DC-TCN recipe [[3]](#ref-3) as single-stream arms.
2. M07: results without word-boundary input.
3. M13: parameter count and FLOPs against one ResNet-18 stream.

## Questions for the authors

- How does the model relate to your CE-TSM (CCBR 2021), and why is it not cited?
- Were the single-stream rows of Tables 3-4 trained with word boundaries, mixup, label smoothing and 30 epochs?

## Appendix: literature search

**M06, topic word-lipreading-visual-frontend.** Inclusion rule of the topic table: studies whose records name the English LRW or the Mandarin LRW-1000 / CAS-VSR-W1K benchmark, classified by the visual front end their text names. Topic counts: slot-filled 7,345 unique studies; pattern match 156 unique studies naming LRW or LRW-1000; usual design over all years, 3D convolution with a ResNet trunk, 106 of 156 (pattern match, upper bound).

For this review: the LRW / LRW-1000 word-level decoder subset (100 of a shared population of 610 lip-reading, VSR and AVSR decoders) dated against 2022-05: prior before 2021-11, [concurrent] 2021-11 to 2022-11. Prior: 42 records, 41 unique studies (two reports of Weng and Kitani merged); [concurrent]: 10, including [[3]](#ref-3), added from later citations; the target's three records excluded. Each prior and [concurrent] study classified by the number of parallel visual streams its own decoder runs, after a keyword scan of main texts (two-stream, dual-stream, multi-stream, SlowFast, SpotFast, optical flow, deformation flow, frame difference) with every hit read at the matching passage; audio-visual designs with one stream per modality count as one visual stream. Result (confirmed, unique studies): one visual stream 36 of 41, counting optical flow stacked as input channels of one network as one stream [[11]](#ref-11); two visual streams 5 of 41 [[8]](#ref-8), [[10]](#ref-10), [[9]](#ref-9), [[6]](#ref-6), [[7]](#ref-7); two temporal rates of the same frames 2 of 41 [[6]](#ref-6), [[7]](#ref-7); [concurrent] two visual streams 0 of 10. Every LRW or LRW-1000 decoder the target cites with source text is in the prior set; known-item recall 9 of 9 (1.0). The same authors' CE-TSM [[12]](#ref-12) has no source text in the collection; its figures are those listed by [[13]](#ref-13).

Papers read in full or at the deciding passage: [[2]](#ref-2) (prior, standing), [[6]](#ref-6) and [[7]](#ref-7) (prior, two-rate design), [[3]](#ref-3) ([concurrent], standing), [[13]](#ref-13) ([concurrent], CE-TSM figures), [[4]](#ref-4) and [[5]](#ref-5) (state of the art).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Li, H., Yadikar, N., Zhu, Y., Mamut, M., Ubul, K. “Learning the Relative Dynamic Features for Word-Level Lipreading.” *Sensors*, 2022, 22(10), 3732. doi:[10.3390/s22103732](https://doi.org/10.3390/s22103732). Target. Sensors 22(10), 3732, published 13 May 2022. [wiki: doi-10.3390-s22103732](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22103732/article.md) [wiki: pmc-9147953-reldyn-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9147953-reldyn-lipread/article.md) [wiki: pmc-9147953-reldyn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9147953-reldyn/article.md)
2. <a id="ref-2"></a>Feng, D., Yang, S., Shan, S., Chen, X. “Learn an Effective Lip Reading Model without Pains.” *arXiv preprint*, 2020. arXiv:[2011.07557](https://arxiv.org/abs/2011.07557). Prior; SE-ResNet-18 with BiGRU, word boundaries; cited by the target as [26]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learn-an-effective-lip-reading-model-without-pains) [wiki: arxiv-2011.07557](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.07557/article.md)
3. <a id="ref-3"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Concurrent; ResNet-18 + DC-TCN from scratch, 92.1% on LRW with word boundaries, video only. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
4. <a id="ref-4"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Proc. Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Later; LRW 93.2% without and 95.0% with word boundaries, audio-token targets in training, three seeds. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
5. <a id="ref-5"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *Neurocomputing*, 2025, 639, 130289. doi:[10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289). arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). Later; LRW-1000 59.41% with word boundaries, video only. [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer) [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)
6. <a id="ref-6"></a>Wiriyathammabhum, P. “SpotFast Networks with Memory Augmented Lateral Transformers for Lipreading.” *Neural Information Processing (ICONIP 2020), Communications in Computer and Information Science*, 2020, 554-561. doi:[10.1007/978-3-030-63820-7_63](https://doi.org/10.1007/978-3-030-63820-7_63). arXiv:[2005.10903](https://arxiv.org/abs/2005.10903). Prior; SlowFast variant with spot and fast pathways, 84.4% on LRW; cited by the target as [25]. [wiki: arxiv-2005.10903](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2005.10903/article.md)
7. <a id="ref-7"></a>Ma, S., Zeng, Z., McDuff, D., Song, Y. “Contrastive Learning of Global-Local Video Representations.” *Advances in Neural Information Processing Systems (NeurIPS)*, 2021. arXiv:[2104.05418](https://arxiv.org/abs/2104.05418). Prior; two visual encoders at two sampling rates, fine-tuned on LRW; not cited by the target. [wiki: arxiv-2104.05418](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2104.05418/article.md)
8. <a id="ref-8"></a>Weng, X., Kitani, K. “Learning Spatio-Temporal Features with Two-Stream Deep 3D CNNs for Lipreading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1905.02540](https://doi.org/10.48550/arXiv.1905.02540). arXiv:[1905.02540](https://arxiv.org/abs/1905.02540). Prior; frame and optical-flow I3D streams; cited by the target as [8]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learning-spatio-temporal-features-with-two-stream-deep-3d-cnns-for-lipreading) [wiki: arxiv-1905.02540](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1905.02540/article.md)
9. <a id="ref-9"></a>Xiao, J., Yang, S., Zhang, Y., Shan, S., Chen, X. “Deformation Flow Based Two-Stream Network for Lip Reading.” *2020 15th IEEE International Conference on Automatic Face and Gesture Recognition (FG 2020)*, 2020, 364-370. doi:[10.1109/FG47880.2020.00132](https://doi.org/10.1109/FG47880.2020.00132). arXiv:[2003.05709](https://arxiv.org/abs/2003.05709). Prior; frames plus deformation-flow stream; cited by the target as [24]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/deformation-flow-based-two-stream-network-for-lip-reading) [wiki: arxiv-2003.05709](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2003.05709/article.md)
10. <a id="ref-10"></a>Wang, C. “Multi-Grained Spatio-temporal Modeling for Lip-reading.” *British Machine Vision Conference (BMVC)*, 2019. doi:[10.48550/arXiv.1908.11618](https://doi.org/10.48550/arXiv.1908.11618). arXiv:[1908.11618](https://arxiv.org/abs/1908.11618). Prior; parallel 2D and 3D branches; cited by the target as [22]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-grained-spatio-temporal-modeling-for-lip-reading) [wiki: arxiv-1908.11618](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1908.11618/article.md)
11. <a id="ref-11"></a>Stafylakis, T., Khan, M. H., Tzimiropoulos, G. “Pushing the boundaries of audiovisual word recognition using Residual Networks and LSTMs.” *Computer Vision and Image Understanding*, 2018, 176-177, 22-32. doi:[10.1016/j.cviu.2018.10.003](https://doi.org/10.1016/j.cviu.2018.10.003). arXiv:[1811.01194](https://arxiv.org/abs/1811.01194). Prior; optical flow stacked with frames in one network; word-boundary input; cited by the target as [7]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/pushing-the-boundaries-of-audiovisual-word-recognition-using-residual-networks-and-lstms) [wiki: arxiv-1811.01194](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-1811.01194/article.md)
12. <a id="ref-12"></a>Li, H., Mamut, M., Yadikar, N., Zhu, Y., Ubul, K. “Channel Enhanced Temporal-Shift Module for Efficient Lipreading.” *Biometric Recognition (CCBR 2021), Lecture Notes in Computer Science*, 2021, 474-482. doi:[10.1007/978-3-030-86608-2_52](https://doi.org/10.1007/978-3-030-86608-2_52). Prior, same authors; not cited by the target; LRW and LRW-1000 figures as listed by Haq et al. 2022.
13. <a id="ref-13"></a>Haq, M. A., Ruan, S., Cai, W., Li, L. P. “Using Lip Reading Recognition to Predict Daily Mandarin Conversation.” *IEEE Access*, 2022, 10, 53481-53489. doi:[10.1109/ACCESS.2022.3175867](https://doi.org/10.1109/ACCESS.2022.3175867). Concurrent; lists the CE-TSM figures. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/using-lip-reading-recognition-to-predict-daily-mandarin-conversation) [wiki: ieee-9777678-dmclr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/ieee-9777678-dmclr/article.md)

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
- [`components/M06/word-lipreading-visual-frontend.csv`](../../components/M06/word-lipreading-visual-frontend.csv): M06 topic "word-lipreading-visual-frontend", every candidate paper with its decision (7345 slot-filled, 156 pattern match, usual design in 106, 6 read in full)


## More reviews in Lip & face video

- [A Single Self-Supervised Model for Many Speech Modalities Enables Zero-Shot Modality Transfer](../a-single-self-supervised-model-for-many-speech-modalities-enables-zero-shot-modality-transfer/) (2022). One model at 1.2/1.4/27.2% LRS3 WER in 2022: level on audio-visual and audio, 0.3 behind the best video result; first to read video from audio-only labels.
- [DAVIS: Driver's Audio-Visual Speech Recognition](../davis-driver-s-audio-visual-speech-recognition/) (2022). Reports no accuracy, so it has no standing; the group's own later system reaches 98.65% on the same 62 car commands, and DAVIS's context-weighted fusion of lips and audio is never tested.
- [Decoding lip language using triboelectric sensors with deep learning](../decoding-lip-language-using-triboelectric-sensors-with-deep-learning/) (2022). Triboelectric mouth sensors and a prototype head are standard; a shuffled split with one described participant and no spread reported is behind.
- [Distinguishing Homophenes Using Multi-Head Visual-Audio Memory for Lip Reading](../distinguishing-homophenes-using-multi-head-visual-audio-memory-for-lip-reading/) (2022). Audio memory and multi-head, multi-depth addressing are standard: the memory is the same group's ICCV design, head and depth gains are single LRW runs, and the LRW SOTA margin is 0.1.
- [End-to-End Lip-Reading Open Cloud-Based Speech Architecture](../end-to-end-lip-reading-open-cloud-based-speech-architecture/) (2022). No shared benchmark: 90-95% word accuracy on its own 20-command kiosk test vs 75-94% for the cloud recogniser alone; its audio baseline is not limited to the 20 words, so the lip gain is not isolated.
- [End-to-End Sentence-Level Multi-View Lipreading Architecture with Spatial Attention Module Integrated Multiple CNNs and Cascaded Local Self-Attention-CTC](../end-to-end-sentence-level-multi-view-lipreading-architecture-with-spatial-attention-module-integrate/) (2022). Claims the best OuluVS2 ten-phrase result, but its 97.55% is a character-level score set against earlier phrase accuracies (best 93.6% frontal); every new block had a lip-reading precedent.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

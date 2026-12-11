# SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer

Young-Hu Park, Rae-Hong Park, Hyung-Min Park. Neurocomputing 639, 130289, 2025. [doi:10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289) · [arXiv:2505.04394](https://arxiv.org/abs/2505.04394)


**Section:** [Lip & face video](../../README.md#lip--face-video)

## Figures

### This paper in the 13 components, against the field

<picture><source media="(prefers-color-scheme: dark)" srcset="figures/components-dark.svg"><img alt="This paper in the 13 components, against the field" src="figures/components-light.svg"></picture>

Verdicts compare the paper's choice for each component with common practice across 8,995 ledger entries on any sensor (silent speech, brain-to-text, lip reading).

<details><summary>Data</summary>

| Component | This paper | Common practice | Papers with this practice | Verdict |
| --- | --- | --- | --- | --- |
| M01 Training-time act | Benchmark speech video | Benchmark speech video |  | ● Standard (Benchmark corpora as released.) |
| M02 Teacher signal | Word labels; CTC for sentences | Word labels only |  | ● Standard (No auxiliary training targets.) |
| M03 Train / calibrate | From scratch; LRS2/LRS3 validation sets in training | Train split only |  | ● Standard (Sentence models train on the validation sets (Sec. 4.3).) |
| M04 Use-time act | Pre-cut clips; causal encoder variant | Pre-cut clips, offline |  | ● Standard (Streaming encoder scored with the DC-TCN recipe; no causal back end named.) |
| M05 Sensing | Grayscale 88x88 mouth crops | Grayscale mouth crops |  | ● Standard (Benchmark preprocessing.) |
| M06 Decoding | Stride-1 3D stem + small Swin | 3D convolution + ResNet-18 | 41 of 50 | ▲ Ahead (59.41% LRW-1000 with boundaries against 58.17% before; gains repeat on four benchmarks.) |
| M07 Runtime aids | Word boundaries in headline results | Word boundaries common |  | ● Standard (LRW clips carry the speech interval (Sec. 4.1); LRW-1000 test-time source not stated.) |
| M08 Output | Word class; sentence text | Word class |  | ● Standard (Benchmark outputs.) |
| M09 Confirmation | None | None |  | – Not applicable (Offline study.) |
| M10 Correction | None | None |  | – Not applicable (Offline study.) |
| M11 Eval reference | Benchmark labels | Benchmark labels |  | ● Standard (Test partitions not named.) |
| M12 Evaluation | One value per row; retrained baselines | One value, no run spread | 50 of 50 | ● Standard (All four retrained baselines below their sources.) |
| M13 Hardware & limits | FLOPs, parameters, GPU timing | No FLOPs reported | 45 of 50 | ● Standard (FLOPs on LRW only; timing without protocol.) |

</details>

## Verdict

On LRW-1000 with word boundaries and video-only training, SwinLip's 59.41% [[1]](#ref-1) was the best result when it appeared, 1.24 points above Li et al.'s uncited 58.17% [[2]](#ref-2), and today trails InfoSyncNet's 60.72% [[3]](#ref-3) by 1.31<!--calc-->. On LRW, without distillation or audio, it is level with the best single models: 90.67% against 90.4% [[4]](#ref-4) without boundaries and 92.43% against 92.4% [[5]](#ref-5) with them; a self-distilled single model already reached 92.8% with boundaries [[4]](#ref-4). The visual encoder (M06) is ahead on the LRW-1000 result and, on LRW, matches ResNet-18 systems at 3.40 instead of 10.67 GFLOPs (Table 7); cost reporting (M13) is standard. The strongest overreach is the size of the gain over ResNet-18: all four retrained baselines score below their sources, and against the published values the gains are 0.27, 0.09, 0.33 and 3.71 points<!--calc-->.

## Against the field, component by component

### M06 Processing: windowed-attention visual encoder

**Usual approach:** A 3D-convolution stem with a ResNet-18 trunk, named in 41 of the 50 earlier LRW and LRW-1000 word-level decoders with source text (Appendix), as in [[4]](#ref-4). Windowed self-attention appears in none of the 58 earlier decoders and a transformer front end in one, 3DCvT [[6]](#ref-6), which the authors credit and judge no more accurate than CNNs and not cheaper (Sec. 1).

**State of the art:** InfoSyncNet [[3]](#ref-3) [later] (2025), a ResNet front end with boundaries: 60.72% on LRW-1000 and 91.98% on LRW, 1.31 points above SwinLip and 0.45 below it<!--calc-->.

Among the 58 earlier decoders (Appendix), the best LRW-1000 result with boundaries and video-only training is Li et al.'s 58.17% [[2]](#ref-2), above the 57.5% of 3DCvT that the paper's Table 10 lists as best. The gain repeats: SwinLip beats its matched ResNet-18 baseline on LRW, LRW-1000, LRS2 and LRS3 (Tables 2-4), one run each, and on LRW-1000 moves from 55.16% to 59.41% with the same back end, data and boundaries (Table 3). The 1.24-point lead is about eleven times the 0.11-point three-run spread TD3Net [[7]](#ref-7) [later] reports for its own model in this condition<!--calc-->. Table 8 places the accuracy in windowed attention: an off-the-shelf Swin-T on the same stem reaches 90.56% on LRW at 5.53 GFLOPs, and the reconfiguration cuts the cost. No earlier lip-reading decoder uses a Swin Transformer (Appendix); FA-GAN [[8]](#ref-8) used one to encode lip video for speech synthesis, and ST3D [[9]](#ref-9) [concurrent] pairs Swin with 3D convolution (91.8% LRW, 56.1% LRW-1000). Verdict: ahead, by matched result on LRW-1000.

### M13 Cost: FLOPs and parameters, GPU timing

**Usual approach:** No FLOPs in 45 of the 50 earlier decoders with source text (Appendix); among the 5 with FLOPs, Ma et al. reach 85.3% on LRW at 1.26 GFLOPs with distillation, 84.4% without [[10]](#ref-10).

**State of the art:** Panagos et al. [[11]](#ref-11) [later] (2025) reach 88.1% on LRW at 2.0 GFLOPs for the whole model; SwinLip gives 2.57 points more for 1.4 GFLOPs more<!--calc-->.

Encoder GFLOPs fall from 9.2 to 1.92, 79% less<!--calc-->, while whole-model parameters rise from 52.55 M to 53.84 M (Table 7). The RTX 3090Ti timing (Fig. 3) gives no batch size, precision or repeats. Verdict: standard.

### M12 Evaluation: retrained baselines

**Usual approach:** One top-1 value per system, no spread over runs, in all 50 earlier decoders with source text (Appendix).

**State of the art:** TD3Net [[7]](#ref-7) [later] (2025) reports three-run means in the headline condition, 59.20 ± 0.11% on LRW-1000 with boundaries.

Every retrained baseline scores below its source: by 0.88 and 0.45 points on LRW [[4]](#ref-4), the first at stride 2 (footnote 1), and by 2.30 and 0.54 on LRW-1000 [[12]](#ref-12)<!--calc-->. Against the published values the gains are 0.27, 0.33, 0.09 and 3.71 points<!--calc-->. The LRW-1000 gain without boundaries, 0.09, is inside the 0.07 to 0.11-point three-run spreads TD3Net reports on that benchmark [[7]](#ref-7), so "consistently improved in all the experimental cases" (Sec. 5.1) is not shown for that row. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Benchmark speech video | Benchmark speech video | – | standard |
| M02 Training-only supervision | Word labels; CTC for sentences | Word labels only | – | standard |
| M03 Training and adaptation | From scratch; LRS2/LRS3 validation sets in training | Train split only | – | standard |
| M04 Use-time action | Pre-cut clips; causal encoder variant | Pre-cut clips, offline | – | standard |
| M05 Sensors | Grayscale 88x88 mouth crops | Grayscale mouth crops | – | standard |
| M06 Processing and decoding | Stride-1 3D stem + small Swin | 3D convolution + ResNet-18 (41) | 60.72% LRW-1000 with boundaries [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | Word boundaries in headline results | Word boundaries common | – | standard |
| M08 Output | Word class; sentence text | Word class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Benchmark labels | Benchmark labels | – | standard |
| M12 Evaluation | One value per row; retrained baselines | One value, no run spread (50) | 59.20 ± 0.11% LRW-1000 with boundaries over three runs [[7]](#ref-7) | standard |
| M13 Device and cost | FLOPs, parameters, GPU timing | No FLOPs reported (45) | 88.1% LRW at 2.0 GFLOPs [[11]](#ref-11) | standard |

## Where the claims outrun the evidence

- "surpassing all previous works" on LRW-1000 (Sec. 5.4): Table 10 omits 58.17% [[2]](#ref-2); the lead is 1.24 points, not 1.91<!--calc-->.
- The LRW comparison leaves out distillation by design (Sec. 5.4), and the 92.43% with boundaries is 0.37 points under the self-distilled single model of [[4]](#ref-4)<!--calc-->.
- The streaming encoder (Sec. 3.3) is scored at 90.30% with the DC-TCN recipe of [[4]](#ref-4); no causal back-end variant [[13]](#ref-13) is named and no delay is reported.
- Sentence models train on the LRS2 and LRS3 validation sets (Sec. 4.3) for visual-only gains of 0.09 and 0.51 WER points (Table 4).

## What the field needs next

- M06: SwinLip against ResNet-18 under the published recipes of [[4]](#ref-4) and [[12]](#ref-12), three seeds each, with and without boundaries.
- M13: latency and memory on a named edge device with batch size, precision and repeats.
- M04: the causal encoder with a causal back end, with algorithmic delay and online accuracy.

## Questions for the authors

- Why was the LRW baseline run at stride 2, and what does it score at stride 1?
- Are LRW-1000 word boundaries at test time taken from the annotation, as Sec. 4.1 describes for LRW?
- How many runs stand behind each row, and with which seeds?
- With the LRS2 and LRS3 validation sets in training, which data chose checkpoints and which test sets were scored?

## Appendix: literature search

Target first public 2024-12-14 (SSRN preprint; arXiv v1 May 2025; Neurocomputing 2025). Prior: first public before 2024-06-14; [concurrent]: 2024-06-14 to 2025-06-14; [later]: after; the day decides where a month straddles a boundary (SyncVSR 2024-06-18 [concurrent]; TD3Net 2025-06-19 and InfoSyncNet 2025-06-30 [later]), else the month from the arXiv id, earliest version or venue issue; year-only records settled by publisher date. One population serves all topics.

Population (inclusion rule): word-level lip-reading decoders (visual-only or audio-visual) reporting top-1 accuracy on English LRW or Mandarin LRW-1000 (CAS-VSR-W1K), merged by real title, plus every decoder the target cites; sentence-level systems using LRW only for pre-training, keyword spotting, synthesis, enhancement, forgery detection, other-language corpora, datasets without a decoder and surveys excluded; works without source text decided on the citing paper's description. Candidates: keyword matches on LRW, lip reading in the wild, LRW-1000 or CAS-VSR-W1K in titles and component records, main-text LRW matches of the earlier word-level population, and the target reference list: 249 unique studies, every one decided: 86 included (58 prior, 50 of them with source text; 11 [concurrent]; 16 [later]; the target), 163 excluded. Known-item recall: 13 of 13 word-level decoders the target cites that have a record in the collection (1.0).

- M06, topic word-lipreading-window-attention-visual-encoder (new topic). Inclusion rule: the population above, classified by visual front end. Counts: slot-filled 7,345 unique studies in the collection; keyword matches 249 unique studies. Prior design: 3D convolution and a ResNet trunk named in 41 of 50 with source text (keyword matches); windowed (Swin-type) attention 0 of 58; transformer front end 1 of 58 ([[6]](#ref-6), described by the target); vision-transformer keyword hits 2, both related-work mentions. [concurrent]: Swin front end 1 of 11 [[9]](#ref-9). Whole-collection search for swin, shifted window or video swin: 72 records, 34 of them on lip reading or audio-visual speech; before 2024-06-14 none is a lip-reading decoder with a Swin encoder, one is a Swin lip-video encoder for synthesis [[8]](#ref-8), three name Swin for other tasks or in references, each read at the matching passage. LRW-1000 values of 56% or more scanned in every included study with source text: best prior with boundaries and video-only training 58.17% [[2]](#ref-2); [concurrent] 58.2% with audio-token targets [[14]](#ref-14); [later] 59.20 ± 0.11% [[7]](#ref-7) and 60.72% [[3]](#ref-3). Read: [[2]](#ref-2), [[12]](#ref-12), [[3]](#ref-3), [[7]](#ref-7), [[8]](#ref-8), [[9]](#ref-9). Known-item recall 1.0.
- M13, topic word-lipreading-encoder-compute-reporting (new topic). Inclusion rule: the population above, classified by reported inference cost (FLOPs or multiply-adds, parameters, latency). Counts: slot-filled 6,075 unique studies in the collection; keyword matches 249 unique studies. Prior: FLOPs in 5 of 50 with source text, so 45 report none; parameter wording 14, latency or run-time wording 8 (mentions included). [concurrent]: FLOPs 1 of 11. Read: [[10]](#ref-10), [[11]](#ref-11). Known-item recall 1.0.
- M12, topic word-lipreading-baseline-and-run-spread (new topic). Inclusion rule: the population above, classified by whether accuracy carries a spread over runs or seeds; normalisation, augmentation and synchronisation statistics excluded. Counts: slot-filled 6,960 unique studies in the collection; keyword matches 249 unique studies. Prior: spread keywords in 7 of 50 with source text, each read at the matching sentence, none a run spread, so 50 of 50 report one value per system. [concurrent]: three-seed means [[14]](#ref-14); [later]: three-run means [[7]](#ref-7). Read: [[4]](#ref-4), [[12]](#ref-12), [[7]](#ref-7), [[14]](#ref-14). Known-item recall 1.0.
- Target references: 20 are LRW or LRW-1000 word-level decoders (included, among them [[4]](#ref-4), [[12]](#ref-12), [[6]](#ref-6), [[5]](#ref-5), [[13]](#ref-13), [[10]](#ref-10)); the rest (sentence-level systems, corpora, image models, optimisers, surveys) are excluded. Merged as versions: two records of one hierarchical pyramidal convolution study; excluded on reading: one sentence-level record (Lip2Text).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *Neurocomputing*, 2025, 639, 130289. doi:[10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289). arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). Target. [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)
2. <a id="ref-2"></a>Li, H., Yadikar, N., Zhu, Y., Mamut, M., Ubul, K. “Learning the Relative Dynamic Features for Word-Level Lipreading.” *Sensors*, 2022, 22(10), 3732. doi:[10.3390/s22103732](https://doi.org/10.3390/s22103732). Prior; best earlier LRW-1000 result with word boundaries and video-only training, not cited by the target. [wiki: doi-10.3390-s22103732](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22103732/article.md) [wiki: pmc-9147953-reldyn-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9147953-reldyn-lipread/article.md)
3. <a id="ref-3"></a>Xue, J., Liu, X., Wu, X., Yu, F., Wang, J. “InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech Recognition.” *International Joint Conference on Neural Networks (IJCNN)*, 2025, 1-8. doi:[10.1109/IJCNN64981.2025.11228396](https://doi.org/10.1109/IJCNN64981.2025.11228396). arXiv:[2508.02460](https://arxiv.org/abs/2508.02460). Later; best LRW-1000 result today. [concurrent] [wiki: arxiv-2508.02460](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.02460/article.md)
4. <a id="ref-4"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Prior; source of the LRW baseline recipe. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
5. <a id="ref-5"></a>Xiang, Y., Mamut, M., Yadikar, N., Ibrahim, G., Ubul, K. “The Collaboration of 3D Convolutions and CRO-TSM in Lipreading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 4890-4894. doi:[10.1109/ICASSP48485.2024.10446453](https://doi.org/10.1109/ICASSP48485.2024.10446453). Prior; LRW value as listed by the target (Table 9).
6. <a id="ref-6"></a>Wang, H., Pu, G., Chen, T. “A Lip Reading Method Based on 3D Convolutional Vision Transformer.” *IEEE Access*, 2022, 10, 77205-77212. doi:[10.1109/ACCESS.2022.3193231](https://doi.org/10.1109/ACCESS.2022.3193231). Prior; transformer visual front end, value as listed by the target (Table 10).
7. <a id="ref-7"></a>Lee, B. H., Shin, W., Han, S. W. “TD3Net: A Temporal Densely Connected Multi-Dilated Convolutional Network for Lipreading.” *arXiv preprint*, 2025. arXiv:[2506.16073](https://arxiv.org/abs/2506.16073). Later; three-run spread on LRW-1000 with word boundaries. [concurrent] [wiki: arxiv-2506.16073](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.16073/article.md)
8. <a id="ref-8"></a>Yang, Q., Bai, Y., Liu, F., Zhang, W. “Integrated visual transformer and flash attention for lip-to-speech generation GAN.” *Scientific Reports*, 2024, 14, 4525. doi:[10.1038/s41598-024-55248-6](https://doi.org/10.1038/s41598-024-55248-6). Prior; Swin Transformer lip-video encoder for lip-to-speech synthesis. [wiki: doi-10.1038-s41598-024-55248-6](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.1038-s41598-024-55248-6/article.md) [wiki: pmc-10894270-liptospeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10894270-liptospeech/article.md) [wiki: pmc-10894270-fagan-lts](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-10894270-fagan-lts/article.md)
9. <a id="ref-9"></a>Zhang, X., Hu, Y., Liu, X., Gu, Y., Li, T., Yin, J., et al. “A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model.” *Sensors*, 2025, 25(8), 2366. doi:[10.3390/s25082366](https://doi.org/10.3390/s25082366). Concurrent; Swin Transformer with 3D convolution for word-level lip reading. [concurrent] [wiki: doi-10.3390-s25082366](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25082366/article.md) [wiki: mdpi-s25082366_ptm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-s25082366_ptm/article.md) [wiki: pmc-12031098-ptmst3d](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031098-ptmst3d/article.md) [wiki: pmc-12031098-st3d-ptm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031098-st3d-ptm/article.md)
10. <a id="ref-10"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). Prior; lightweight lip reader with FLOPs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-practical-lipreading-with-distilled-and-efficient-models) [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)
11. <a id="ref-11"></a>Panagos, I. I., Sfikas, G., Nikou, C. “Designing Practical Models for Isolated Word Visual Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2508.17894](https://arxiv.org/abs/2508.17894). Later; low-cost LRW word lip reader. [later] [wiki: arxiv-2508.17894](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.17894/article.md)
12. <a id="ref-12"></a>Feng, D., Yang, S., Shan, S., Chen, X. “Learn an Effective Lip Reading Model without Pains.” *arXiv preprint*, 2020. arXiv:[2011.07557](https://arxiv.org/abs/2011.07557). Prior; source of the LRW-1000 baseline recipe. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learn-an-effective-lip-reading-model-without-pains) [wiki: arxiv-2011.07557](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.07557/article.md)
13. <a id="ref-13"></a>Ma, P., Wang, Y., Shen, J., Petridis, S., Pantic, M. “Lip-reading with Densely Connected Temporal Convolutional Networks.” *IEEE Winter Conference on Applications of Computer Vision (WACV)*, 2021, 2856-2865. doi:[10.1109/WACV48630.2021.00290](https://doi.org/10.1109/WACV48630.2021.00290). arXiv:[2009.14233](https://arxiv.org/abs/2009.14233). Prior; DC-TCN back end, defined in causal and non-causal variants. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-with-densely-connected-temporal-convolutional-networks) [wiki: arxiv-2009.14233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.14233/article.md) [wiki: cvf-ma21-dctcn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-ma21-dctcn/article.md)
14. <a id="ref-14"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Concurrent; audio-token targets in training, seed spread reported. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)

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
- [`components/M06/word-lipreading-window-attention-visual-encoder.csv`](../../components/M06/word-lipreading-window-attention-visual-encoder.csv): M06 topic "word-lipreading-window-attention-visual-encoder", every candidate paper with its decision (7345 slot-filled, 249 pattern match, usual design in 41, 6 read in full)
- [`components/M12/word-lipreading-baseline-and-run-spread.csv`](../../components/M12/word-lipreading-baseline-and-run-spread.csv): M12 topic "word-lipreading-baseline-and-run-spread", every candidate paper with its decision (6960 slot-filled, 249 pattern match, usual design in 50, 5 read in full)
- [`components/M13/word-lipreading-encoder-compute-reporting.csv`](../../components/M13/word-lipreading-encoder-compute-reporting.csv): M13 topic "word-lipreading-encoder-compute-reporting", every candidate paper with its decision (6075 slot-filled, 249 pattern match, usual design in 45, 3 read in full)


## More reviews in Lip & face video

- [A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model](../a-novel-approach-for-visual-speech-recognition-using-the-partition-time-masking-and-swin-transformer-3d-convolutional-model/) (2025). Below the best when published (91.8% on LRW vs 92.8%; 56.1% on LRW-1000 vs 58.17%). The Swin front end is new for word lip reading, but no matched comparison shows a gain over ResNet-18.
- [Adaptive Audio-Visual Speech Recognition via Matryoshka-Based Multimodal LLMs](../adaptive-audio-visual-speech-recognition-via-matryoshka-based-multimodal-llms/) (2025). One LLM serving several AV token rates is standard: a 2020 VSR model already served several frame rates; LoRA layouts have no consistent winner, and no spread is reported.
- [Advancing NAM-to-Speech Conversion with Novel Methods and the MultiNAM Dataset](../advancing-nam-to-speech-conversion-with-novel-methods-and-the-multinam-dataset/) (2025). Video-derived training target (training supervision, new) and a NAM-video corpus are standard: Diff-NAM loses to the unchanged pooled NAM-plus-text target; split and recognizer unstated.
- [Audio-Visual Representation Learning via Knowledge Distillation from Speech Foundation Models](../audio-visual-representation-learning-via-knowledge-distillation-from-speech-foundation-models/) (2025). Best lip reader on LRS3 with 433 h of unlabelled video and 30 h of labels (33.2% vs 40.5% WER); the gain comes from outside speech models and falls behind self-training with more video.
- [Cocktail-Party Audio-Visual Speech Recognition](../cocktail-party-audio-visual-speech-recognition/) (2025). Silent-face <unk> training, interferer and dialog augmentation and a recorded test are standard; the 67% gain is the fixed-chunk column, set by silent-face time.
- [CoGenAV: Versatile Audio-Visual Representation Learning via Contrastive-Generative Synchronization](../cogenav-versatile-audio-visual-representation-learning-via-contrastive-generative-synchronization/) (2025). Clean LRS2 audio-visual WER 1.27% was level with the best earlier result (1.4%); lip reading (22.0%, revised 20.5%) trailed RAVEn, and the noisy result is not compared with earlier systems.

---

Part of the [Silent Speech Interface Review](https://github.com/supernaiter/silent-speech-review). Found an error? [Open an issue](https://github.com/supernaiter/silent-speech-review/issues/new?template=correction.yml).

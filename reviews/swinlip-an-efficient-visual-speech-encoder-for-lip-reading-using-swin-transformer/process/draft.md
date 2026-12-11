# SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer

Young-Hu Park, Rae-Hong Park, Hyung-Min Park. Neurocomputing 639, 130289, 2025. [doi:10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289) · [arXiv:2505.04394](https://arxiv.org/abs/2505.04394)

## Verdict

On LRW-1000 with word boundaries and video-only training, SwinLip's 59.41% [[1]](#ref-1) was the best result when it appeared, 1.24 points above Li et al.'s uncited 58.17% [[2]](#ref-2), and today trails InfoSyncNet's 60.72% [[3]](#ref-3) by 1.31<!--calc-->; on LRW it is level with the best single models trained on LRW alone, 90.67% against 90.4% [[4]](#ref-4) without boundaries and 92.43% against 92.4% [[5]](#ref-5) with them. The visual encoder (M06) is ahead on that result and, on LRW, matches the strongest ResNet-18 system at 3.40 instead of 10.67 GFLOPs (Table 7); cost reporting (M13) is standard. The strongest overreach is the gain over ResNet-18: both no-boundary baselines are retrained below their sources (89.52% against 90.4%, 45.70% against 48.0%), and against the published values the gains shrink from 1.15 to 0.27 and from 2.39 to 0.09 points<!--calc-->. The streaming variant is an encoder scored with a non-causal back end [[6]](#ref-6), so no streaming recognition is shown.

## Against the field, component by component

### M06 Processing: windowed-attention visual encoder

**Usual approach:** A 3D-convolution stem with a ResNet-18 trunk, named in 42 of the 52 earlier LRW and LRW-1000 word-level decoders with source text (Appendix), as in [[4]](#ref-4). Windowed self-attention appears in none of the 60 earlier decoders and a transformer front end in one, 3DCvT [[7]](#ref-7), which the authors credit and judge no more accurate than CNNs and not cheaper (Sec. 1).

**State of the art:** InfoSyncNet [[3]](#ref-3) [concurrent] (2025), a ResNet front end with boundaries: 60.72% on LRW-1000 and 91.98% on LRW, 1.31 points above SwinLip and 0.45 below it<!--calc-->.

Among the 60 earlier decoders (Appendix), the best LRW-1000 result with boundaries and video-only training is Li et al.'s 58.17% [[2]](#ref-2), above the 57.5% of 3DCvT that the paper's Table 10 lists as best. The 1.24-point lead exceeds the three-seed spread reported on this benchmark, 58.2 ± 0.0 [[8]](#ref-8) [concurrent]<!--calc-->. Inside the paper the comparison is label-matched (same Bi-GRU back end, data and boundaries): 55.16% to 59.41% (Table 3), still 3.71 points above the published 55.7% of that back end [[9]](#ref-9)<!--calc-->. In Table 8 an off-the-shelf Swin-T on the same stem reaches 90.56% on LRW at 5.53 GFLOPs: windowed attention carries the accuracy, the reconfiguration the cost. The claim to be the first Swin lip reader (Sec. 1) holds against prior work, 0 of 60 (Appendix); ST3D [[10]](#ref-10) [concurrent] pairs Swin with 3D convolution (91.8% LRW, 56.1% LRW-1000). Verdict: ahead, by matched result on LRW-1000.

### M13 Cost: FLOPs and parameters, GPU timing

**Usual approach:** No FLOPs in 47 of the 52 earlier decoders with source text (Appendix); among the 5 with FLOPs, Ma et al. reach 85.3% on LRW at 1.26 GFLOPs [[11]](#ref-11).

**State of the art:** A [later] (2025) MobileNetV4 and TCN model reaches 88.1% on LRW at 2.0 GFLOPs for the whole model [[12]](#ref-12); SwinLip gives 2.57 points more for 1.4 GFLOPs more<!--calc-->.

Encoder GFLOPs fall from 9.2 to 1.92, 79% less<!--calc-->, while whole-model parameters rise from 52.55 M to 53.84 M (Table 7). Fig. 3 times encoders on an RTX 3090Ti without batch size, precision or repeats; LRW-1000 cost is not given. Verdict: standard.

### M12 Evaluation: retrained baselines

**Usual approach:** One top-1 value per system, no spread over runs, in all 52 earlier decoders with source text (Appendix).

**State of the art:** SyncVSR [[8]](#ref-8) [concurrent] (2024) reports means over three seeds, 93.2 ± 0.1% on LRW.

The LRW baseline gives 89.52%, run at stride 2 (footnote 1), against 90.4% in its source [[4]](#ref-4); the LRW-1000 baseline gives 45.70% against 48.0% [[9]](#ref-9). These gaps of 0.88 and 2.30 points exceed the no-boundary gains over the published numbers<!--calc-->, so "consistently improved" (Sec. 5.1, Table 2) does not hold for the no-boundary rows; the boundary rows survive. Verdict: standard.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Benchmark speech video | Benchmark speech video | – | standard |
| M02 Training-only supervision | Word labels; CTC for sentences | Word labels only | – | standard |
| M03 Training and adaptation | From scratch; LRS2/LRS3 validation sets in training | Train split only | – | standard |
| M04 Use-time action | Pre-cut clips; causal encoder variant | Pre-cut clips, offline | – | standard |
| M05 Sensors | Grayscale 88x88 mouth crops | Grayscale mouth crops | – | standard |
| M06 Processing and decoding | Stride-1 3D stem + small Swin | 3D convolution + ResNet-18 (42) | 60.72% LRW-1000 with boundaries [[3]](#ref-3) | ahead |
| M07 Lexicon and LM | Word boundaries in headline results | Word boundaries common | – | standard |
| M08 Output | Word class; sentence text | Word class | – | standard |
| M09 Confirmation | None | None | – | not applicable |
| M10 Correction | None | None | – | not applicable |
| M11 Reference construction | Benchmark labels | Benchmark labels | – | standard |
| M12 Evaluation | One value per row; retrained baselines | One value, no run spread (52) | 93.2 ± 0.1% LRW over three seeds [[8]](#ref-8) | standard |
| M13 Device and cost | FLOPs, parameters, GPU timing | No FLOPs reported (47) | 88.1% LRW at 2.0 GFLOPs [[12]](#ref-12) | standard |

## Where the claims outrun the evidence

- "surpassing all previous works" on LRW-1000 (Sec. 5.4): Table 10 omits 58.17% [[2]](#ref-2); the lead is 1.24 points, not 1.91<!--calc-->.
- "approximately 1/3 fewer FLOPs" (Sec. 5.2.3) understates Table 7, where the whole model needs about a third of the baseline FLOPs<!--calc-->.
- The streaming encoder (Sec. 3.3) is scored at 90.30% with DC-TCN, whose convolution sees every time step [[6]](#ref-6); no delay is reported.
- Word boundaries drive the headline results, but Table 2 and Table 3 do not say where they come from at test time.
- Sentence models train on the LRS2 and LRS3 validation sets (Sec. 4.3); visual-only gains are 0.09 and 0.51 WER points (Table 4).

## What the field needs next

- M06: SwinLip against ResNet-18 under the published recipes of [[4]](#ref-4) and [[9]](#ref-9), three seeds each, with and without boundaries.
- M13: latency and memory on a named edge device with batch size, precision and repeats.
- M04: the causal encoder with a causal back end, with algorithmic delay and online accuracy.

## Questions for the authors

- Why was the LRW baseline run at stride 2, and what does it score at stride 1?
- Are word boundaries at test time taken from the dataset annotation or predicted?
- How many runs stand behind each row, and with which seeds?
- With the LRS2 and LRS3 validation sets in training, which data chose checkpoints and which test sets were scored?

## Appendix: literature search

Target first public 2024-12 (SSRN preprint, 14 Dec 2024; arXiv v1 May 2025; Neurocomputing 2025). Prior: first public before 2024-06; [concurrent]: 2024-06 to 2025-06; [later]: after; month from the arXiv id, the earliest version or the venue issue; year-only records settled by publisher date. One population serves all topics.

Population (inclusion rule): word-level lip-reading decoders (visual-only or audio-visual) reporting top-1 accuracy on English LRW or Mandarin LRW-1000 (CAS-VSR-W1K), merged by real title, plus every decoder the target cites; sentence-level systems using LRW only for pre-training, keyword spotting, synthesis, enhancement, forgery detection, other-language corpora, datasets without a decoder and surveys excluded; works without source text decided on the citing paper's description. Candidates: keyword matches on LRW, lip reading in the wild, LRW-1000 or CAS-VSR-W1K in titles and component records, main-text LRW matches of the earlier word-level population, and the target reference list: 250 unique studies, every one decided: 88 included (60 prior, 52 of them with source text; 13 [concurrent]; 14 [later]; the target), 162 excluded. Known-item recall: 13 of 13 word-level decoders the target cites that have a record in the collection (1.0).

- M06, topic word-lipreading-window-attention-visual-encoder (new topic). Inclusion rule: the population above, classified by visual front end. Counts: slot-filled 7,345 unique studies in the collection; keyword matches 250 unique studies. Prior design: 3D convolution and a ResNet trunk named in 42 of 52 with source text (keyword matches); windowed (Swin-type) attention 0 of 60; transformer front end 1 of 60 ([[7]](#ref-7), described by the target); vision-transformer keyword hits 2, both related-work mentions. [concurrent]: Swin front end 1 of 13 [[10]](#ref-10). LRW-1000 values of 56% or more scanned in every included study with source text: best prior with boundaries and video-only training 58.17% [[2]](#ref-2); [concurrent] 58.2% with audio-token targets [[8]](#ref-8), 60.72% [[3]](#ref-3). Read: [[2]](#ref-2), [[9]](#ref-9), [[3]](#ref-3), [[10]](#ref-10). Known-item recall 1.0.
- M13, topic word-lipreading-encoder-compute-reporting (new topic). Inclusion rule: the population above, classified by reported inference cost (FLOPs or multiply-adds, parameters, latency). Counts: slot-filled 6,075 unique studies in the collection; keyword matches 250 unique studies. Prior: FLOPs in 5 of 52 with source text, so 47 report none; parameter wording 14, latency or run-time wording 9 (mentions included). [concurrent]: FLOPs 2 of 13. Read: [[11]](#ref-11), [[12]](#ref-12). Known-item recall 1.0.
- M12, topic word-lipreading-baseline-and-run-spread (new topic). Inclusion rule: the population above, classified by whether accuracy carries a spread over runs or seeds; normalisation, augmentation and synchronisation statistics excluded. Counts: slot-filled 6,960 unique studies in the collection; keyword matches 250 unique studies. Prior: spread keywords in 7 of 52 with source text, each read at the matching sentence, none a run spread, so 52 of 52 report one value per system. [concurrent]: three-seed means [[8]](#ref-8). Read: [[4]](#ref-4), [[9]](#ref-9), [[8]](#ref-8). Known-item recall 1.0.
- Target references: 20 are LRW or LRW-1000 word-level decoders (included, among them [[4]](#ref-4), [[9]](#ref-9), [[7]](#ref-7), [[5]](#ref-5), [[6]](#ref-6), [[11]](#ref-11)); the rest (sentence-level systems, corpora, image models, optimisers, surveys) are excluded.

## References

Numbered by first citation. BibTeX in the same order and keys: [swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer.bib](swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer.bib).

1. <a id="ref-1"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *Neurocomputing*, 2025, 639, 130289. doi:[10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289). arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). Target. [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)
2. <a id="ref-2"></a>Li, H., Yadikar, N., Zhu, Y., Mamut, M., Ubul, K. “Learning the Relative Dynamic Features for Word-Level Lipreading.” *Sensors*, 2022, 22(10), 3732. doi:[10.3390/s22103732](https://doi.org/10.3390/s22103732). Prior; best earlier LRW-1000 result with word boundaries and video-only training, not cited by the target. [wiki: doi-10.3390-s22103732](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22103732/article.md) [wiki: pmc-9147953-reldyn-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9147953-reldyn-lipread/article.md)
3. <a id="ref-3"></a>Xue, J., Liu, X., Wu, X., Yu, F., Wang, J. “InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech Recognition.” *International Joint Conference on Neural Networks (IJCNN)*, 2025, 1-8. doi:[10.1109/IJCNN64981.2025.11228396](https://doi.org/10.1109/IJCNN64981.2025.11228396). arXiv:[2508.02460](https://arxiv.org/abs/2508.02460). Concurrent; best LRW-1000 result today. [concurrent] [wiki: arxiv-2508.02460](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.02460/article.md)
4. <a id="ref-4"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Prior; source of the LRW baseline recipe. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
5. <a id="ref-5"></a>Xiang, Y., Mamut, M., Yadikar, N., Ibrahim, G., Ubul, K. “The Collaboration of 3D Convolutions and CRO-TSM in Lipreading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2024, 4890-4894. doi:[10.1109/ICASSP48485.2024.10446453](https://doi.org/10.1109/ICASSP48485.2024.10446453). Prior; LRW value as listed by the target (Table 9).
6. <a id="ref-6"></a>Ma, P., Wang, Y., Shen, J., Petridis, S., Pantic, M. “Lip-reading with Densely Connected Temporal Convolutional Networks.” *IEEE Winter Conference on Applications of Computer Vision (WACV)*, 2021, 2856-2865. doi:[10.1109/WACV48630.2021.00290](https://doi.org/10.1109/WACV48630.2021.00290). arXiv:[2009.14233](https://arxiv.org/abs/2009.14233). Prior; the DC-TCN back end, non-causal. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-with-densely-connected-temporal-convolutional-networks) [wiki: arxiv-2009.14233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.14233/article.md) [wiki: cvf-ma21-dctcn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-ma21-dctcn/article.md)
7. <a id="ref-7"></a>Wang, H., Pu, G., Chen, T. “A Lip Reading Method Based on 3D Convolutional Vision Transformer.” *IEEE Access*, 2022, 10, 77205-77212. doi:[10.1109/ACCESS.2022.3193231](https://doi.org/10.1109/ACCESS.2022.3193231). Prior; transformer visual front end, value as listed by the target (Table 10).
8. <a id="ref-8"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Concurrent; audio-token targets in training, seed spread reported. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
9. <a id="ref-9"></a>Feng, D., Yang, S., Shan, S., Chen, X. “Learn an Effective Lip Reading Model without Pains.” *arXiv preprint*, 2020. arXiv:[2011.07557](https://arxiv.org/abs/2011.07557). Prior; source of the LRW-1000 baseline recipe. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/learn-an-effective-lip-reading-model-without-pains) [wiki: arxiv-2011.07557](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2011.07557/article.md)
10. <a id="ref-10"></a>Zhang, X., Hu, Y., Liu, X., Gu, Y., Li, T., Yin, J., et al. “A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model.” *Sensors*, 2025, 25(8), 2366. doi:[10.3390/s25082366](https://doi.org/10.3390/s25082366). Concurrent; Swin Transformer with 3D convolution for word-level lip reading. [concurrent] [wiki: doi-10.3390-s25082366](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s25082366/article.md) [wiki: mdpi-s25082366_ptm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/mdpi-s25082366_ptm/article.md) [wiki: pmc-12031098-ptmst3d](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031098-ptmst3d/article.md) [wiki: pmc-12031098-st3d-ptm](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-12031098-st3d-ptm/article.md)
11. <a id="ref-11"></a>Ma, P., Martinez, B., Petridis, S., Pantic, M. “Towards Practical Lipreading with Distilled and Efficient Models.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2021, 7608-7612. doi:[10.1109/ICASSP39728.2021.9415063](https://doi.org/10.1109/ICASSP39728.2021.9415063). arXiv:[2007.06504](https://arxiv.org/abs/2007.06504). Prior; lightweight lip reader with FLOPs. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/towards-practical-lipreading-with-distilled-and-efficient-models) [wiki: arxiv-2007.06504](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2007.06504/article.md)
12. <a id="ref-12"></a>Panagos, I. I., Sfikas, G., Nikou, C. “Designing Practical Models for Isolated Word Visual Speech Recognition.” *arXiv preprint*, 2025. arXiv:[2508.17894](https://arxiv.org/abs/2508.17894). Later; low-cost LRW word lip reader. [later] [wiki: arxiv-2508.17894](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.17894/article.md)

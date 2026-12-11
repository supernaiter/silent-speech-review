# TD3Net: A temporal densely connected multi-dilated convolutional network for lipreading

Byung Hoon Lee, Wooseok Shin, Sung Won Han. Journal of Visual Communication and Image Representation 111, 104540, 2025. [doi:10.1016/j.jvcir.2025.104540](https://doi.org/10.1016/j.jvcir.2025.104540) · [arXiv:2506.16073](https://arxiv.org/abs/2506.16073)

## Verdict

On LRW without word boundaries the single model of [[1]](#ref-1) at 89.54% stood 0.86 points below the 90.4% of an earlier ResNet-18 + DC-TCN trained on LRW alone [[2]](#ref-2) and 3.66 points below the 93.2% of [[3]](#ref-3), which adds audio-token targets; on LRW-1000 with boundaries its 59.20% topped every earlier value (58.2% [[3]](#ref-3)), and [concurrent] [[4]](#ref-4) now reports 60.7%<!--calc-->. The one changed component, the temporal back end, is ahead: none of 82 earlier LRW / LRW-1000 decoders gives each skip-connected input its own dilation (Appendix), and under the training recipe of [[5]](#ref-5) it beats that back end by 1.62 points over three runs (Table 2)<!--calc-->. The claim to beat all existing methods under single inference (§4.3) fails against that 90.4%, which the paper cites but leaves out of Table 1, and the back-end lead was never measured with time masking. The causal, real-time suitability argued in §5.3 is untested, and the released back end reads future frames.

## Against the field, component by component

### M06 Processing: per-input dilation in a dense temporal back end

**Usual approach:** 13 of 82 earlier LRW / LRW-1000 decoders use an MS-TCN [[6]](#ref-6) or DC-TCN [[5]](#ref-5) back end, each layer applying one dilation to its whole input; none of the 82 gives each skip-connected input its own dilation (Appendix). TD3Net sets each input's dilation by its depth (Eq. 2) and nests dense blocks.

**State of the art:** [[3]](#ref-3) (2024, prior): 93.2% LRW without boundaries (95.0% with), Transformer back end, vq-wav2vec audio-token targets, three seeds; without audio targets, DC-TCN reached 90.4% [[2]](#ref-2). Both stay above TD3Net's 89.54% today; neither is a back-end comparison.

DC-TCN uses "identical dilation rates" across its branches (§3.2 of [[5]](#ref-5)); per-input dilation comes from D3Net [[7]](#ref-7), which the authors credit (§2.3). What is new is its use as a 1-D lip-reading back end, and there it pays. With front end and recipe fixed, TD3Net-Best reaches 89.54% against 87.92% for re-implemented DC-TCN and 86.90% for MS-TCN (Table 2), with 21% fewer back-end parameters (31.89 M against 40.55 M) and 35% fewer GFLOPs (1.92 against 2.94)<!--calc-->. The re-implemented DC-TCN sits 0.44 points below its published 88.36%; against that figure the lead is 1.18 points, thirteen times the largest standard deviation in Table 2<!--calc-->. At equal size, per-input dilation adds 0.74 points over a single dilation inside the same nested structure (88.62% to 89.36%, Table 7), cutting error from 11.38% to 10.64%, 6.5% relative<!--calc-->. The authors report the limit themselves: the multi-dilated block alone scores below Dense-TCN (87.18% against 87.62%, Table 6) and fails to converge without dense links between blocks (§5.2.1).

Verdict: ahead, a design new among lip-reading back ends that wins a matched three-run comparison far beyond its spread; the comparison exists only on LRW and without time masking.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | LRW and LRW-1000 broadcast word clips | As in the benchmarks | – | standard |
| M02 Training-only supervision | Word labels only | Word labels | – | standard |
| M03 Training and adaptation | From scratch; AdamW, cosine schedule, crop, flip, mixup; no time masking | Recipe of [[5]](#ref-5) | – | standard |
| M04 Use-time action | Overt speech video, visual only | As in LRW | – | standard |
| M05 Sensors | Grey-scale mouth crop, 96x96, random 88x88 crop | As in [[6]](#ref-6) | – | standard |
| M06 Processing and decoding | Dense temporal back end with a separate dilation for each skip-connected input, nested dense blocks | MS-TCN or DC-TCN back end, one dilation per layer (13) | [[3]](#ref-3) (2024): 93.2% LRW, not a back-end test | ahead |
| M07 Lexicon and LM | Word-boundary input in one variant only | As in [[2]](#ref-2) | – | standard |
| M08 Output | One of 500 or 1000 words | As in the benchmarks | – | standard |
| M09 Confirmation | Offline | Offline | – | not applicable |
| M10 Correction | Offline | Offline | – | not applicable |
| M11 Reference construction | Benchmark labels and official splits | As in the benchmarks | – | standard |
| M12 Evaluation | Mean and SD of three runs; grid and checkpoint scored on the test split | One value per system | – | standard |
| M13 Device and cost | Back-end parameters, FLOPs and test-set throughput; causal use claimed | Parameters or FLOPs where reported | – | not reported |

## Where the claims outrun the evidence

- **"Outperforms all existing methods" (§4.3).** Table 1 omits the 90.4% single model of [[2]](#ref-2), which the paper cites; it shares the ResNet-18 front end and LRW-only data, and reached 92.1% with boundaries against TD3Net's 91.41% (Table 1). TD3Net's EfficientNetV2-S variant (89.86%) is also lower.
- **Recipe confound.** In [[2]](#ref-2) time masking is "the most important augmentation" (Abstract); TD3Net's recipe has cropping, flipping and mixup (§4.2). Whether the 1.62-point lead survives the recipe that put DC-TCN above TD3Net is untested.
- **"First study to utilize D3Net in the time dimension" (§1, §2.3).** The paper itself describes D3Net as built for audio source separation in the short-time Fourier transform domain (§1), where a 2-D convolution already spans time frames; the supported claim is first use as a 1-D temporal back end.
- **Causal and real-time use (§5.3).** No causal-mode accuracy or per-clip latency is reported; Table 2 times the whole test set at batch 32. The released multi-dilated layers pad symmetrically (lipreading/modules/td3net.py, line 313), so outputs read future frames, and the classifier averages over the whole clip (§3.1).
- **Selection on test data (§5.1, Tables 3–5).** The grid is scored on the LRW test set, and the released trainer keeps the best-on-test checkpoint (lipreading/train.py, line 82). The back-end ranking survives, since 16 of the 17 configurations exceed 87.92% and their median is 89.06%, but the headline 89.54% is the grid maximum<!--calc-->.

## What the field needs next

- **M06 with M03:** rerun TD3Net and DC-TCN under the time-masking recipe of [[2]](#ref-2) on the same front end, and repeat the matched back-end comparison on LRW-1000.
- **M06 with M13:** a causal variant (left-only padding, no pooling over future frames) with its accuracy loss and per-clip latency.
- **M06 at sentence level:** the authors restrict the study to isolated words (§6); the multi-dilated Conformer module proposed in §5.3 needs an LRS2 / LRS3 test.
- **M12:** select hyperparameters and checkpoints on the LRW validation split.

## Questions for the authors

- Do Tables 1–7 report the last epoch or the best-on-test checkpoint kept by the released trainer?
- Why is the 90.4% single model of your reference 5 missing from Table 1?
- Is the EfficientNetV2-S front end initialised from ImageNet weights?
- What accuracy does a causally padded TD3Net reach?
- Which LRW-1000 release was used, and where do test-time word boundaries come from?

## Appendix: literature search

**M06 / word-lipreading-back-end-dilation-design.** Inclusion rule: word-level lip-reading decoders evaluated on LRW or LRW-1000 / CAS-VSR-W1K in the shared lip-reading population (decoders named in title or component records; surveys, datasets, perception, synthesis and other non-decoder titles removed; versions merged by real title; target excluded), dated against the target's first public month 2025-06 (prior before 2024-12, [concurrent] 2024-12 to 2025-12, [later] after), plus the four LRW decoders the target cites that are outside the collection (listed in its Table 1). Classified by whether the system's own back end is an MS-TCN or DC-TCN, and by dilation design (one dilation per layer, or one per skip-connected input).
- Counts: slot-filled 7,345 unique studies; keyword match on the benchmark names 156 unique studies. Shared lip-reading population 610 unique decoders (prior 419, [concurrent] 61, [later] 81, date unresolved 49); LRW / LRW-1000 subset 100 (prior 78, [concurrent] 15, [later] 7), prior 82 with the four cited decoders.
- Design counts (confirmed: every multi-scale-TCN, dense-TCN and dilation keyword hit of the 78 classified at the matching passage as used or mentioned; main text only): MS-TCN back end 10, DC-TCN back end 3, together 13 of 82 (a lower bound for temporal convolution, since generic TCN hits were not classified); per-input dilation 0 of 82. The four cited decoders use Transformer + TCN, BiGRU, BiLSTM and BiLSTM + Transformer back ends (target Table 1).
- Per-input dilation terms over the whole collection (7,388 unique studies): 2 unique hits, the target and one 2026 lip-reading paper that describes a multi-dilation temporal network in related work; prior 0, [concurrent] 0.
- Usual design: temporal back end with one dilation per layer (MS-TCN or DC-TCN), 13 of 82 prior, confirmed.
- State of the art: [[3]](#ref-3) 93.2% (95.0% with boundaries); without audio targets or external data [[2]](#ref-2) 90.4%; LRW-1000 with boundaries [[8]](#ref-8) 58.17% prior, [[9]](#ref-9) 59.41% and [[4]](#ref-4) 60.7% [concurrent].
- Papers read (design and results sections): [[5]](#ref-5), [[6]](#ref-6), [[2]](#ref-2), [[3]](#ref-3); at the matching passage: [[9]](#ref-9), [[4]](#ref-4). Known-item recall 8 of 8.

## References

Numbered by first citation. BibTeX in the same order and keys: [td3net-a-temporal-densely-connected-multi-dilated-convolutional-network-for-lipreading.bib](td3net-a-temporal-densely-connected-multi-dilated-convolutional-network-for-lipreading.bib).

1. <a id="ref-1"></a>Lee, B. H., Shin, W., Han, S. W. “TD3Net: A temporal densely connected multi-dilated convolutional network for lipreading.” *Journal of Visual Communication and Image Representation*, 2025, 111, 104540. doi:[10.1016/j.jvcir.2025.104540](https://doi.org/10.1016/j.jvcir.2025.104540). arXiv:[2506.16073](https://arxiv.org/abs/2506.16073). Target. [wiki: arxiv-2506.16073](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2506.16073/article.md)
2. <a id="ref-2"></a>Ma, P., Wang, Y., Petridis, S., Shen, J., Pantic, M. “Training Strategies for Improved Lip-Reading.” *IEEE International Conference on Acoustics, Speech and Signal Processing (ICASSP)*, 2022, 8472-8476. doi:[10.1109/ICASSP43922.2022.9746706](https://doi.org/10.1109/ICASSP43922.2022.9746706). arXiv:[2209.01383](https://arxiv.org/abs/2209.01383). Prior; best earlier LRW single model without audio targets or external data; cited by the target as [5]. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/training-strategies-for-improved-lip-reading) [wiki: arxiv-2209.01383](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2209.01383/article.md)
3. <a id="ref-3"></a>Ahn, Y. J., Park, J., Park, S., Choi, J., Kim, K. “SyncVSR: Data-Efficient Visual Speech Recognition with End-to-End Crossmodal Audio Token Synchronization.” *Interspeech 2024*, 2024, 867-871. doi:[10.21437/Interspeech.2024-432](https://doi.org/10.21437/Interspeech.2024-432). arXiv:[2406.12233](https://arxiv.org/abs/2406.12233). Prior; best LRW result, with audio-token targets in training; three seeds. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/syncvsr-data-efficient-visual-speech-recognition-with-end-to-end-crossmodal-audio-token-synchronizat) [wiki: arxiv-2406.12233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2406.12233/article.md) [wiki: in24-syncvsr](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/in24-syncvsr/article.md) [wiki: isca-ahn24_interspeech](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/isca-ahn24_interspeech/article.md)
4. <a id="ref-4"></a>Xue, J., Liu, X., Wu, X., Yu, F., Wang, J. “InfoSyncNet: Information Synchronization Temporal Convolutional Network for Visual Speech Recognition.” *International Joint Conference on Neural Networks (IJCNN)*, 2025, 1-8. doi:[10.1109/IJCNN64981.2025.11228396](https://doi.org/10.1109/IJCNN64981.2025.11228396). arXiv:[2508.02460](https://arxiv.org/abs/2508.02460). Concurrent; best LRW-1000 value today, with word boundaries. [concurrent] [wiki: arxiv-2508.02460](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2508.02460/article.md)
5. <a id="ref-5"></a>Ma, P., Wang, Y., Shen, J., Petridis, S., Pantic, M. “Lip-reading with Densely Connected Temporal Convolutional Networks.” *Proc. IEEE/CVF WACV 2021*, 2021, 2856-2865. doi:[10.1109/WACV48630.2021.00290](https://doi.org/10.1109/WACV48630.2021.00290). arXiv:[2009.14233](https://arxiv.org/abs/2009.14233). Prior; dense temporal back end with one dilation per layer, the closest earlier design. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lip-reading-with-densely-connected-temporal-convolutional-networks) [wiki: cvf-ma21-dctcn](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-ma21-dctcn/article.md) [wiki: arxiv-2009.14233](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2009.14233/article.md)
6. <a id="ref-6"></a>Martinez, B., Ma, P., Petridis, S., Pantic, M. “Lipreading Using Temporal Convolutional Networks.” *Proc. IEEE ICASSP 2020*, 2020, 6319-6323. doi:[10.1109/ICASSP40776.2020.9053841](https://doi.org/10.1109/ICASSP40776.2020.9053841). arXiv:[2001.08702](https://arxiv.org/abs/2001.08702). Prior; multi-scale TCN back end. [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/lipreading-using-temporal-convolutional-networks) [wiki: arxiv-2001.08702](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2001.08702/article.md)
7. <a id="ref-7"></a>Takahashi, N., Mitsufuji, Y. “Densely Connected Multi-Dilated Convolutional Networks for Dense Prediction Tasks.” *Proc. IEEE/CVF CVPR 2021*, 2021, 993-1002. doi:[10.1109/CVPR46437.2021.00105](https://doi.org/10.1109/CVPR46437.2021.00105). arXiv:[2011.11844](https://arxiv.org/abs/2011.11844). Prior; the multi-dilated dense block that the target adapts, for image segmentation and audio source separation.
8. <a id="ref-8"></a>Li, H., Yadikar, N., Zhu, Y., Mamut, M., Ubul, K. “Learning the Relative Dynamic Features for Word-Level Lipreading.” *Sensors*, 2022, 22(10), 3732. doi:[10.3390/s22103732](https://doi.org/10.3390/s22103732). Prior; best earlier LRW-1000 value with word boundaries without audio targets. [wiki: doi-10.3390-s22103732](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3390-s22103732/article.md) [wiki: pmc-9147953-reldyn-lipread](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9147953-reldyn-lipread/article.md)
9. <a id="ref-9"></a>Park, Y., Park, R., Park, H. “SwinLip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer.” *Neurocomputing*, 2025, 639, 130289. doi:[10.1016/j.neucom.2025.130289](https://doi.org/10.1016/j.neucom.2025.130289). arXiv:[2505.04394](https://arxiv.org/abs/2505.04394). Concurrent; LRW-1000 with word boundaries. [concurrent] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer) [wiki: arxiv-2505.04394](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2505.04394/article.md)

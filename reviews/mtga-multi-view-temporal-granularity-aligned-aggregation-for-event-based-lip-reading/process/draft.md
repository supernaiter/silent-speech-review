# MTGA: Multi-View Temporal Granularity Aligned Aggregation for Event-Based Lip-Reading

Wenhao Zhang, Jun Wang, Yong Luo, Lei Yu, Wei Yu, Zheng He, Jialie Shen. Proc. AAAI Conference on Artificial Intelligence, 2025 (arXiv preprint April 2024). [doi:10.1609/aaai.v39i10.33104](https://doi.org/10.1609/aaai.v39i10.33104) · [arXiv:2404.11979](https://arxiv.org/abs/2404.11979)

## Verdict

In April 2024 MTGA's 75.08% DVS-Lip word accuracy [[1]](#ref-1) was the best on the benchmark, 2.98 points above the best earlier result, MSTP at 72.10% [[2]](#ref-2)<!--calc-->; two months later a single-view ResNet-18 and Bi-GRU trained with stronger augmentation matched it at 75.1% [[3]](#ref-3), and today EventLip's 79.85% [[4]](#ref-4) is 4.77 points ahead<!--calc-->. Its one changed component, the event representation and fusion (M06), is ahead by design: none of the 4 earlier event-camera lip readers with source text fuses a non-frame view of the events with event frames (Appendix). The claim to be the first event lip reader that combines multiple views (Sec. 1) is broader than that, because MSTP already fused two frame-rate branches [[2]](#ref-2) and Kanamaru et al. fused an event camera with a frame camera [[5]](#ref-5) (Appendix). The main weakness is evaluation: the first version chose the checkpoint by test accuracy (v1 Sec. 4.2), and between versions the frame-only branch fell from 73.38% to 71.71% while the full model stayed at 75.08%, so the gain credited to the voxel graph moved from 1.70 to 3.37 points (v1 Table 2; Table 3). The design is new; that it, rather than training, beats MSTP is not shown.

## Against the field, component by component

### M06 Processing: a voxel-graph view fused with event frames

**Usual approach:** all 4 earlier event-camera lip readers with source text represent the events only as frames or stacked histograms [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7); 2 of them combine two streams, MSTP two frame rates through message passing between branches [[2]](#ref-2) and Kanamaru et al. an event camera and a frame camera by late fusion [[5]](#ref-5) (Appendix). MTGA adds a per-segment voxel-graph view of the same events and fuses it with the frame features at every segment.

**State of the art:** EventLip [[4]](#ref-4), 79.85% DVS-Lip accuracy (2025, as reported in its abstract), 4.77 points above MTGA<!--calc-->; the [later] triplane network [[8]](#ref-8) again fuses several projections of the event stream.

Earlier, non-frame views ran on DVS-Lip only as stand-alone baselines: MSTP lists a 3D graph network at 32.04% and point clouds at 42.15% [[2]](#ref-2). MTGA's voxel-graph branch alone reaches 70.03% (Table 3), and per-segment fusion beats fixed-weight (71.26%) and attention fusion (72.51%) of the same branches (Table 4). No earlier event lip reader has this design (Appendix), so the verdict is ahead. Position encoding and self-attention after the Bi-GRU add 1.52 points (Table 5) and are standard.

How much the second view carries is unsettled: the fused model is 1.70 points above the frame branch in the first version and 3.37 in the AAAI version, with the change unexplained. The [concurrent] SGRU reaches 75.1% with one frame view and the ResNet-18 and Bi-GRU it lists at 70.7% for MSTP, changing augmentation and training settings [[3]](#ref-3). Training recipe moves this benchmark as much as the second view<!--calc-->.

### M12 Evaluation: checkpoint selection and the MSTP comparison

**Usual approach:** both earlier DVS-Lip studies with source text report word accuracy on the official speaker-disjoint split from one run, with no validation split named [[2]](#ref-2), [[7]](#ref-7) (Appendix). MTGA matches, but its first version states that the 80-epoch run was stopped at the parameters with the highest test accuracy (v1 Sec. 4.2); the AAAI version drops the implementation details and names no other rule.

**State of the art:** EventLip [[4]](#ref-4), 79.85% (2025).

This undoes the main comparison. "Significantly outperform the state-of-the-arts" (Sec. 1) rests on 2.98 points over MSTP<!--calc-->, whose 72.10% is copied from its paper (Table 1 against [[2]](#ref-2) Table 2); MSTP trained for 80 epochs and states no selection rule. A test-picked peak is not matched with a reported final value. The number of time bins was also swept on the test set, giving 71.18% to 75.08% across 30 to 120 bins (v1 Fig. 4), a 3.90-point range larger than the lead over MSTP<!--calc-->. Verdict: standard; the protocol matches the field, the claim outruns it.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Word classification on DVS-Lip | Supervised corpus training | – | standard |
| M02 Training-only supervision | Word labels only | Word labels | – | standard |
| M03 Training and adaptation | Cross-entropy, Adam, random crop, 80 epochs | One network, cross-entropy, crop augmentation | – | standard |
| M04 Use-time action | Spoken isolated words | Overt speech | – | standard |
| M05 Sensors | DAVIS346 events (DVS-Lip) | DVS-Lip camera events | – | standard |
| M06 Processing and decoding | Event frames fused per segment with a voxel graph list; Bi-GRU and self-attention | Event frames or histograms only (4 of 4 earlier) | 79.85% DVS-Lip accuracy [[4]](#ref-4) | ahead |
| M07 Lexicon and LM | None | No language model | – | not applicable |
| M08 Output | One of 100 words | Word class | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | DVS-Lip word labels | Corpus labels | – | standard |
| M12 Evaluation | Overall accuracy, official split, one run; checkpoint chosen on test (v1) | Word accuracy, official split, one run (2 of 2 earlier) | 79.85% DVS-Lip accuracy [[4]](#ref-4) | standard |
| M13 Device and cost | RTX3090 GPU server; no deployment hardware | Offline lab system | – | standard |

## Where the claims outrun the evidence

- The multi-view priority claim (Sec. 1) ignores MSTP's two-branch fusion [[2]](#ref-2) and the event-plus-frame-camera fusion of Kanamaru et al. [[5]](#ref-5); only the non-frame view is new (Appendix).
- "Broad applicability" rests on DVS128-Gait-Day with both models stopped at 10 epochs, 95.42% against 90.28% (Table 2), and no published gait result compared.
- The frame-only branch falls from 73.38% (v1 Table 2) to 71.71% (Table 3) with the full model unchanged. At 73.38% it already exceeded MSTP's 72.10% (Table 1), so part of the lead over MSTP did not need the voxel graph.

## What the field needs next

- M06: frame-plus-graph fusion against one frame branch trained with the same augmentation as SGRU [[3]](#ref-3), on one recipe and several seeds.
- M12: a validation split drawn from the training speakers, with MSTP re-run under the same selection rule.
- M13: latency and operations of building per-segment voxel graphs, since event cameras are argued for low-power use.

## Questions for the authors

- Which checkpoint-selection rule and data produced the 75.08% in the AAAI version?
- Why did the frame-only branch change from 73.38% to 71.71% between versions while the full model stayed at 75.08%?
- What is the seed-to-seed spread of the full model and the frame branch?
- Were AGCN and GET trained by the authors with the same epochs and selection rule as MTGA?

## Appendix: literature search

**M06 event-lip-temporal-aggregation.** Inclusion rule: decoders that recognise speech from lip event streams recorded by an event camera, visual-only or audio-visual; event-camera face studies without speech recognition, speech enhancement, frame-video lip readers that only cite event work, and reviews are excluded; versions count once. For this review the design compared is which event representations are combined. Candidates: 11 unique studies by keyword matches in the main-text records and 14 further records by keyword matches in the paper texts, all decided, plus 1 known item (LIPSFUS); slot-filled base 7,345. Earlier than the target (before 2023-10): 4 decoders with source text [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7), all read at the passages that define their input; one more earlier system outside the collection (Li et al. 2019, ISCAS) also uses event frames only. [Concurrent]: SGRU [[3]](#ref-3) and an audio-visual spiking network [[9]](#ref-9). Usual design (confirmed, per-study labels): frames or histograms alone, 4 of 4; two streams combined, 2 of 4; a non-frame event view fused with frames, 0 of 4. Of the event works the target cites, MSTP is the one lip reader; the rest are non-speech recognisers, excluded. Known-item recall 0.83 (5 of 6; LIPSFUS missed).

**M12 dvs-lip-benchmark.** Inclusion rule: studies reporting a recognition result on DVS-Lip (100 isolated words, 40 speakers, speaker-disjoint 30/10 split); other event datasets excluded unless DVS-Lip is also reported; versions count once. Keyword matches: 6 unique studies (pattern match tier); slot-filled base 6,960. Earlier than the target with source text: 2 [[2]](#ref-2), [[7]](#ref-7), both word accuracy on the official split from one run with no validation split named (confirmed). [Concurrent]: SGRU at 75.3% [[3]](#ref-3). EventLip's 79.85% is from its abstract [[4]](#ref-4). Known-item recall 1.0 (3 of 3).

## References

Numbered by first citation. BibTeX in the same order and keys: [mtga-multi-view-temporal-granularity-aligned-aggregation-for-event-based-lip-reading.bib](mtga-multi-view-temporal-granularity-aligned-aggregation-for-event-based-lip-reading.bib).

1. <a id="ref-1"></a>Zhang, W., Wang, J., Luo, Y., Yu, L., Yu, W., He, Z., et al. “MTGA: Multi-View Temporal Granularity Aligned Aggregation for Event-Based Lip-Reading.” *Proc. AAAI Conference on Artificial Intelligence*, 2025, 39(10), 10176–10184. doi:[10.1609/aaai.v39i10.33104](https://doi.org/10.1609/aaai.v39i10.33104). arXiv:[2404.11979](https://arxiv.org/abs/2404.11979). [wiki: arxiv-2404.11979](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2404.11979/article.md)
2. <a id="ref-2"></a>Tan, G., Wang, Y., Han, H., Cao, Y., Wu, F., Zha, Z. “Multi-grained Spatio-Temporal Features Perceived Network for Event-based Lip-Reading.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2022, 20062–20071. doi:[10.1109/CVPR52688.2022.01946](https://doi.org/10.1109/CVPR52688.2022.01946). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-grained-spatio-temporal-features-perceived-network-for-event-based-lip-reading) [wiki: cvf-tan22-dvs-lip-mstp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-tan22-dvs-lip-mstp/article.md) [wiki: cvf22-tan_eventlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf22-tan_eventlip/article.md)
3. <a id="ref-3"></a>Dampfhoffer, M., Mesquida, T. “Neuromorphic Lip-Reading with Signed Spiking Gated Recurrent Units.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)*, 2024, 2141–2151. doi:[10.1109/CVPRW63382.2024.00219](https://doi.org/10.1109/CVPRW63382.2024.00219). [concurrent] [wiki: cea-4613773-sgrulip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cea-4613773-sgrulip/article.md)
4. <a id="ref-4"></a>Zhang, X., Sun, J., Zhang, C., Yue, X., Xiao, T., Cai, S., et al. “EventLip: Enhancing Event-Based Lip Reading via Frequency-Aware Spatiotemporal Hypergraph Modeling.” *Proc. 33rd ACM International Conference on Multimedia*, 2025. doi:[10.1145/3746027.3755404](https://doi.org/10.1145/3746027.3755404). [later]
5. <a id="ref-5"></a>Kanamaru, T., Arakane, T., Saitoh, T. “Isolated single sound lip-reading using a frame-based camera and event-based camera.” *Frontiers in Artificial Intelligence*, 2023, 5, 1070964. doi:[10.3389/frai.2022.1070964](https://doi.org/10.3389/frai.2022.1070964). [wiki: doi-10.3389-frai.2022.1070964](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-frai.2022.1070964/article.md) [wiki: pmc-9874941-eventcam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9874941-eventcam/article.md)
6. <a id="ref-6"></a>Rios-Navarro, A., Piñero-Fuentes, E., Canas-Moreno, S., Javed, A., Harkin, J., Linares-Barranco, A. “LIPSFUS: A neuromorphic dataset for audio-visual sensory fusion of lip reading.” *arXiv preprint*, 2023. arXiv:[2304.01080](https://arxiv.org/abs/2304.01080). [wiki: arxiv-2304.01080](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2304.01080/article.md)
7. <a id="ref-7"></a>Bulzomi, H., Schweiker, M., Gruel, A., Martinet, J. “End-to-end Neuromorphic Lip Reading.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)*, 2023. doi:[10.1109/CVPRW59228.2023.00431](https://doi.org/10.1109/CVPRW59228.2023.00431). [wiki: hal-4183135-neurolip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/hal-4183135-neurolip/article.md)
8. <a id="ref-8"></a>Ju, H., Zheng, Z., Zheng, X., Chen, W., Wang, L., Wang, D., et al. “Event-based Lip Reading with Triplane Fusion Network.” *ACM Transactions on Multimedia Computing, Communications and Applications*, 2026. doi:[10.1145/3787856](https://doi.org/10.1145/3787856). [later]
9. <a id="ref-9"></a>Liu, Q., Wang, J., Wang, Y., Yang, X., Pan, G., Li, H. “Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition.” *arXiv preprint*, 2024. arXiv:[2408.16564](https://arxiv.org/abs/2408.16564). [concurrent] [wiki: arxiv-2408.16564](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.16564/article.md)

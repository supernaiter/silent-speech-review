# MTGA: Multi-View Temporal Granularity Aligned Aggregation for Event-Based Lip-Reading

Wenhao Zhang, Jun Wang, Yong Luo, Lei Yu, Wei Yu, Zheng He, Jialie Shen. Proc. AAAI Conference on Artificial Intelligence, 2025 (arXiv preprint April 2024). [doi:10.1609/aaai.v39i10.33104](https://doi.org/10.1609/aaai.v39i10.33104) · [arXiv:2404.11979](https://arxiv.org/abs/2404.11979)

## Verdict

In April 2024 MTGA's 75.08% DVS-Lip word accuracy [[1]](#ref-1) was the best on the benchmark, 2.98 points above the best earlier result, MSTP at 72.10% [[2]](#ref-2)<!--calc-->; two months later a single-view ResNet-18 and Bi-GRU trained with stronger augmentation matched it at 75.1% (75.3% spiking) [[3]](#ref-3), and today EventLip reports 79.85% in its abstract [[4]](#ref-4), 4.77 points ahead<!--calc-->. Its one changed component, the event representation and fusion (M06), is ahead by design: none of the 6 earlier event-camera lip readers fuses a non-frame view of the events with event frames (Appendix). The claim to be the first event lip reader that combines multiple views (Sec. 1) is broader than that, because MSTP already fused two frame-rate branches [[2]](#ref-2) and Kanamaru et al. fused an event camera with a frame camera [[5]](#ref-5) (Appendix). The main weakness is evaluation: the first version kept the checkpoint with the highest test accuracy (v1 Sec. 4.2), and between versions the frame-only branch fell from 73.38% to 71.71% while the full model stayed at 75.08%, so the gain credited to the voxel graph moved from 1.70 to 3.37 points (v1 Table 2; Table 3).

## Against the field, component by component

### M06 Processing: a voxel-graph view fused with event frames

**Usual approach:** 5 of the 6 earlier event-camera lip readers represent the events only as frames or stacked histograms [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7); RN-Net encodes them with per-pixel reservoir states instead [[8]](#ref-8). 2 of the 6 combine two streams, MSTP two frame rates through message passing between branches [[2]](#ref-2) and Kanamaru et al. an event camera and a frame camera by late fusion [[5]](#ref-5) (Appendix). MTGA fuses a per-segment voxel-graph view with the frames at every segment.

**State of the art:** EventLip [[4]](#ref-4), 79.85% DVS-Lip accuracy (2025, as reported in its abstract), 4.77 points above MTGA<!--calc-->; the best entry of a later comparison table that omits EventLip is 77.49% [[9]](#ref-9).

Non-frame views alone reach 67.5% (RN-Net [[8]](#ref-8)) and, in MTGA's own Table 1, 67.74% (point-voxel graphs) and 69.80% (group tokens). MTGA's voxel-graph branch alone, 70.03% (Table 3), is level with them, so the gain is in the fusion: per-segment fusion beats fixed-weight (71.26%) and attention fusion (72.51%) of the same branches (Table 4). No earlier event lip reader fuses the two (Appendix), so the verdict is ahead by design; the fusion gain recurs on both test subsets (Acc1 and Acc2, Tables 3–4) and on DVS128-Gait-Day (Table 2), with no repeated runs. Position encoding and self-attention after the Bi-GRU add 1.52 points (Table 5) and are standard.

How much the second view carries is unsettled (1.70 or 3.37 points, by version). Two [concurrent] frame-only systems land level with MTGA: SGRU at 75.1% with a non-spiking ResNet-18 and Bi-GRU on one frame view and 75.3% with its spiking version [[3]](#ref-3), and MSTP++ at 75.06% with mixup [[10]](#ref-10), as listed in [[9]](#ref-9). Training recipe moves this benchmark as much as the second view<!--calc-->.

### M12 Evaluation: checkpoint selection and the MSTP comparison

**Usual approach:** the 3 earlier DVS-Lip studies report word accuracy on the official speaker-disjoint split from one run, with no validation split named [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8) (Appendix). MTGA matches, but its first version states that over 80 epochs it kept the parameters with the highest test accuracy (v1 Sec. 4.2); the AAAI version names no rule.

**State of the art:** – (as of 2026 no DVS-Lip study states selection on held-out data).

This weakens the lead over MSTP and undoes the paper's attribution of that lead to the voxel graph (Experimental Results): in the first version the frame branch alone, 73.38%, already beats MSTP's 72.10% (v1 Table 2). "Significantly outperform the state-of-the-arts" (Sec. 1) rests on 2.98 points over MSTP<!--calc-->, whose 72.10% is copied from its paper (Table 1 against [[2]](#ref-2) Table 2), and a test-picked peak is compared with a value whose selection rule MSTP does not state. The number of time bins was also chosen from test accuracy (71.18% to 75.08% across 30 to 120 bins, v1 Fig. 4). Verdict: standard; the protocol matches the field.

## The 13 components

| Component | This paper | Usual approach (count) | State of the art | Verdict |
|---|---|---|---|---|
| M01 Training-time action | Word classification on DVS-Lip | Supervised corpus training | – | standard |
| M02 Training-only supervision | Word labels only | Word labels | – | standard |
| M03 Training and adaptation | Cross-entropy, Adam, random crop, 80 epochs | One network, cross-entropy, crop augmentation | – | standard |
| M04 Use-time action | Spoken isolated words | Overt speech | – | standard |
| M05 Sensors | DAVIS346 events (DVS-Lip) | DVS-Lip camera events | – | standard |
| M06 Processing and decoding | Event frames fused per segment with a voxel graph list; Bi-GRU and self-attention | Event frames or histograms only (5 of 6 earlier) | 79.85% DVS-Lip accuracy [[4]](#ref-4) | ahead |
| M07 Lexicon and LM | None | No language model | – | not applicable |
| M08 Output | One of 100 words | Word class | – | standard |
| M09 Confirmation | None | Mostly absent | – | not applicable |
| M10 Correction | None | Mostly absent | – | not applicable |
| M11 Reference construction | DVS-Lip word labels | Corpus labels | – | standard |
| M12 Evaluation | Overall accuracy, official split, one run; checkpoint chosen on test (v1) | Word accuracy, official split, one run (3 of 3 earlier) | – | standard |
| M13 Device and cost | RTX3090 GPU server; no deployment hardware | Offline lab system | – | standard |

## Where the claims outrun the evidence

- The multi-view priority claim (Sec. 1) ignores MSTP's two-branch fusion [[2]](#ref-2) and the event-plus-frame-camera fusion of Kanamaru et al. [[5]](#ref-5); only the non-frame view is new (Appendix).
- "Broad applicability" rests on DVS128-Gait-Day with both models stopped at 10 epochs, 95.42% against 90.28% (Table 2), and no published gait result compared.
- The frame-only branch falls from 73.38% (v1 Table 2) to 71.71% (Table 3) between versions with the full model unchanged, and neither version explains it.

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

**M06 event-lip-temporal-aggregation.** Inclusion rule: decoders that recognise speech from lip event streams recorded by an event camera, visual-only or audio-visual; event-camera face studies without speech recognition, speech enhancement, frame-video lip readers that only cite event work, and reviews are excluded; versions count once. For this review the design compared is which event representations are combined. Candidates: 11 unique studies by keyword matches in the main-text records and 14 further records by keyword matches in the paper texts, all decided, plus 1 known item (LIPSFUS); slot-filled base 7,345. Earlier than the target (before 2023-10): 6 decoders, 4 in the collection [[2]](#ref-2), [[5]](#ref-5), [[6]](#ref-6), [[7]](#ref-7) and 2 outside it, RN-Net [[8]](#ref-8) and Li et al. 2019 (ISCAS), all read at the passages that define their input; an earlier audio-visual DVS recogniser with a liquid state machine (ICONIP 2022) is unclassified. [Concurrent]: SGRU [[3]](#ref-3), MSTP++ [[10]](#ref-10) and an audio-visual spiking network [[11]](#ref-11). Usual design (confirmed, per-study labels): frames or histograms alone, 5 of 6; a non-frame event view alone, 1 of 6; two streams combined, 2 of 6; a non-frame event view fused with frames, 0 of 6. Of the event works the target cites, MSTP is the one lip reader; the rest are non-speech recognisers, excluded. Known-item recall 0.83 (5 of 6; LIPSFUS missed).

**M12 dvs-lip-benchmark.** Inclusion rule: studies reporting a recognition result on DVS-Lip (100 isolated words, 40 speakers, speaker-disjoint 30/10 split); other event datasets excluded unless DVS-Lip is also reported; versions count once. Keyword matches: 6 unique studies (pattern match tier); slot-filled base 6,960. Earlier than the target: 3 [[2]](#ref-2), [[7]](#ref-7), [[8]](#ref-8) (RN-Net outside the collection), all word accuracy on the official split from one run with no validation split named (confirmed). [Concurrent]: SGRU at 75.3% [[3]](#ref-3) and MSTP++ at 75.06% [[10]](#ref-10). EventLip's 79.85% is from its abstract [[4]](#ref-4). Known-item recall 1.0 (3 of 3).

## References

Numbered by first citation. BibTeX in the same order and keys: [refs.bib](refs.bib).

1. <a id="ref-1"></a>Zhang, W., Wang, J., Luo, Y., Yu, L., Yu, W., He, Z., et al. “MTGA: Multi-View Temporal Granularity Aligned Aggregation for Event-Based Lip-Reading.” *Proc. AAAI Conference on Artificial Intelligence*, 2025, 39(10), 10176–10184. doi:[10.1609/aaai.v39i10.33104](https://doi.org/10.1609/aaai.v39i10.33104). arXiv:[2404.11979](https://arxiv.org/abs/2404.11979). [wiki: arxiv-2404.11979](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2404.11979/article.md)
2. <a id="ref-2"></a>Tan, G., Wang, Y., Han, H., Cao, Y., Wu, F., Zha, Z. “Multi-grained Spatio-Temporal Features Perceived Network for Event-based Lip-Reading.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition (CVPR)*, 2022, 20062–20071. doi:[10.1109/CVPR52688.2022.01946](https://doi.org/10.1109/CVPR52688.2022.01946). [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/multi-grained-spatio-temporal-features-perceived-network-for-event-based-lip-reading) [wiki: cvf-tan22-dvs-lip-mstp](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf-tan22-dvs-lip-mstp/article.md) [wiki: cvf22-tan_eventlip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cvf22-tan_eventlip/article.md)
3. <a id="ref-3"></a>Dampfhoffer, M., Mesquida, T. “Neuromorphic Lip-Reading with Signed Spiking Gated Recurrent Units.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)*, 2024, 2141–2151. doi:[10.1109/CVPRW63382.2024.00219](https://doi.org/10.1109/CVPRW63382.2024.00219). [concurrent] [wiki: cea-4613773-sgrulip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/cea-4613773-sgrulip/article.md)
4. <a id="ref-4"></a>Zhang, X., Sun, J., Zhang, C., Yue, X., Xiao, T., Cai, S., et al. “EventLip: Enhancing Event-Based Lip Reading via Frequency-Aware Spatiotemporal Hypergraph Modeling.” *Proc. 33rd ACM International Conference on Multimedia*, 2025, 8263–8272. doi:[10.1145/3746027.3755404](https://doi.org/10.1145/3746027.3755404). [later]
5. <a id="ref-5"></a>Kanamaru, T., Arakane, T., Saitoh, T. “Isolated single sound lip-reading using a frame-based camera and event-based camera.” *Frontiers in Artificial Intelligence*, 2023, 5, 1070964. doi:[10.3389/frai.2022.1070964](https://doi.org/10.3389/frai.2022.1070964). [wiki: doi-10.3389-frai.2022.1070964](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/doi-10.3389-frai.2022.1070964/article.md) [wiki: pmc-9874941-eventcam](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/pmc-9874941-eventcam/article.md)
6. <a id="ref-6"></a>Rios-Navarro, A., Piñero-Fuentes, E., Canas-Moreno, S., Javed, A., Harkin, J., Linares-Barranco, A. “LIPSFUS: A neuromorphic dataset for audio-visual sensory fusion of lip reading.” *arXiv preprint*, 2023. arXiv:[2304.01080](https://arxiv.org/abs/2304.01080). [wiki: arxiv-2304.01080](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2304.01080/article.md)
7. <a id="ref-7"></a>Bulzomi, H., Schweiker, M., Gruel, A., Martinet, J. “End-to-end Neuromorphic Lip Reading.” *Proc. IEEE/CVF Conference on Computer Vision and Pattern Recognition Workshops (CVPRW)*, 2023, 4101–4108. doi:[10.1109/CVPRW59228.2023.00431](https://doi.org/10.1109/CVPRW59228.2023.00431). [wiki: hal-4183135-neurolip](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/hal-4183135-neurolip/article.md)
8. <a id="ref-8"></a>Yoo, S., Lee, E. Y., Wang, Z., Wang, X., Lu, W. D. “RN-Net: Reservoir Nodes-Enabled Neuromorphic Vision Sensing Network.” *arXiv preprint*, 2023. arXiv:[2303.10770](https://arxiv.org/abs/2303.10770). first version (March 2023) titled "Retina Net: Reservoir-Enabled Time Integrated Attention Network for Event-based Video Processing"
9. <a id="ref-9"></a>Zheng, J., Ren, H., Wu, X. “TVTA: Trajectory-Aware Viseme-Guided Temporal Aggregation for Event-Based Lip Reading.” *arXiv preprint*, 2026. arXiv:[2607.08236](https://arxiv.org/abs/2607.08236). [later] [review](https://github.com/supernaiter/silent-speech-review/tree/main/reviews/tvta-trajectory-aware-viseme-guided-temporal-aggregation-for-event-based-lip-reading) [wiki: arxiv-2607-08236-tvta](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607-08236-tvta/article.md) [wiki: arxiv-2607.08236](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.08236/article.md) [wiki: arxiv-2607.08236-tvta](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2607.08236-tvta/article.md)
10. <a id="ref-10"></a>Tan, G., Wan, Z., Wang, Y., Cao, Y., Zha, Z. “Tackling Event-Based Lip-Reading by Exploring Multigrained Spatiotemporal Clues.” *IEEE Transactions on Neural Networks and Learning Systems*, 2025, 36(5), 8279–8291. doi:[10.1109/TNNLS.2024.3440495](https://doi.org/10.1109/TNNLS.2024.3440495). early access 2024-08 [concurrent]
11. <a id="ref-11"></a>Liu, Q., Wang, J., Wang, Y., Yang, X., Pan, G., Li, H. “Human-Inspired Computing for Robust and Efficient Audio-Visual Speech Recognition.” *arXiv preprint*, 2024. arXiv:[2408.16564](https://arxiv.org/abs/2408.16564). [concurrent] [wiki: arxiv-2408.16564](https://github.com/supernaiter/deep-research-wiki-for-silent-speech/blob/main/papers/arxiv-2408.16564/article.md)

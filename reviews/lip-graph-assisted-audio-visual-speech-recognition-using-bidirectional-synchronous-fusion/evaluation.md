Evaluator: a language model separate from the writer

# Evaluation: Lip Graph Assisted Audio-Visual Speech Recognition Using Bidirectional Synchronous Fusion (isca-liu20r-lipgraph)

Scope checked: review .md, verdict.json, slots.json, extra.json; target text (ISCA archive version, Interspeech 2020, first public 2020-10); Martinez et al. arXiv 2001.08702 v1 (Sec. 5.4, Tables 1-2); Petridis et al. 2018 (arXiv 1802.06424); SyncVSR (arXiv 2406.12233, Table 2); NestLipGNN (Table 3); Pouthier et al. 2023; Ryumin et al. 2023; three ICPR 2020 papers from the target's own lab (publisher PDFs from the lab page); DOIs of all references.

## Points confirmed

- Standing against Martinez et al. [2]: same benchmark (LRW, 500 words), same metric (word accuracy), babble noise at -5 dB and clean audio, and the same baseline lineage (Martinez Sec. 5.4: "The audio-only and audio-visual models are based on [15]", i.e. Petridis 2018, which uses NOISEX babble). Values match the text: error 6.53% at -5 dB, 1.04% clean, 2.92% at 0 dB (97.08% > every Table 3 row at 0 dB). arXiv v1 is January 2020, nine months before the target (October 2020): prior. Martinez uses word boundaries only for training-time variable-length cropping, not at test, so "no word boundaries" holds for both. "below the best" is correct.
- "Today": no later LRW audio-visual result under babble at -5 dB above 93.47% was found (searches of the collection and the web); the best later clean value found remains below 98.96%. The concurrent same-group result (finding 4) is 93.10% / 98.91%, also below. The "today" figure stands.
- Lip-landmark graph novelty: no lip reader feeding a graph over lip or face landmarks to the recognizer before October 2020 was found, neither in the collection (all 201 records with graph-network terms checked by year) nor by web search; the earliest is ASST-GCN (IEEE TMM, early access 2021). The target's own "first end-to-end model" claim (Sec. 2.2.2) holds against prior work.
- Arithmetic: 6.49, 0.10, 0.96, 0.74, 0.22, 0.98, 0.30 range and 0.74 below [2] all check against Tables 2-3. Petridis 2018 values 97.7 / 82.0 / 98.0 confirmed. 92.3 ± 0.2 over 5 runs (NestLipGNN Table 3), ±0.1 (SyncVSR Table 2), 62.7 (Pouthier), 49.3 (SyncVSR Table 2), 98.76 (Ryumin) confirmed.
- All DOIs resolve to the stated titles; venues and years correct. Body length 6,860 characters; no banned or pipeline words before the Appendix; `short` has no slot codes; no M12 section.

## Findings

1. **Major. Bidirectional attention: concurrent near-identical designs are missing and the Appendix statement about them is false.**
   Text at fault (Appendix): "[concurrent] 2, none included" and "In the wider AVSR fusion topic table, the other five decoders with attention in both directions date from 2023 to 2025".
   Evidence: (a) Liu, H., Wang, Y., Yang, B. "Mutual Alignment between Audiovisual Features for End-to-End Audiovisual Speech Recognition", ICPR 2020 (held January 2021), doi:10.1109/ICPR48806.2021.9412349 — the target's own lab, LRW 500 words, babble noise -5 to 20 dB, "Mutual Iterative Attention": A' = FFN(MultiHead(V, A)), V' = FFN(MultiHead(A', V)) (Eq. 5), i.e. audio attends to video, then video attends to the updated audio, then concatenation and a 2-layer BGRU — the same two-step sequence as the target's Eqs. 4-5. AV MIA reaches 87.17% at -5 dB (Table I). (b) Lee, Y.-H. et al. "Audio-Visual Speech Recognition Based on Dual Cross-Modality Attentions with the Transformer Model", Applied Sciences 10(20):7263, October 2020, doi:10.3390/app10207263 — audio-queried video context plus video-queried audio context, LRS2/LRS3. Both are [concurrent], so the `ahead` by design against prior work survives, but the review presents the design as unmatched until 2023. (c) Outside speech recognition, crossmodal attention in both directions between modality pairs was already published in the Multimodal Transformer (Tsai et al., ACL 2019).
   Fix: in the M06 fusion section add one sentence: "The same two-step mutual attention appeared concurrently from the authors' own lab on LRW [Liu, Wang, Yang, ICPR 2020] [concurrent] and on LRS2/LRS3 [Lee et al. 2020] [concurrent]; two-way crossmodal attention already existed for multimodal language analysis (Tsai et al. 2019)." Correct the Appendix counts ([concurrent] included ≥ 2 with two-way attention) and delete or correct "date from 2023 to 2025". Keep `ahead` scoped to "speech recognizers, prior work".

2. **Major. State-of-the-art line for landmark-only systems omits a higher value in a paper the review already cites.**
   Text at fault: "landmark-only graphs reach 62.7% with 478 face points (2023) [[10]] [later], against this paper's 49.3 [[11]] [later]" and, in the Verdict, "Later lip graphs became strong only beside pixels [[6]]".
   Evidence: SyncVSR Table 2 ("Landmark-based VSR evaluated on a word-level task ... trained from scratch on the LRW") lists, next to the 49.3 the review cites, "SyncVSR Pointcloud 11M 75.1 ± 0.1" and "SyncVSR(WB) Pointcloud 11M 80.3 ± 0.0". The same table labels Pouthier et al. [10] "Pointcloud" too, so the review's boundary already admits SyncVSR's landmark-only model. 75.1% (no word boundaries, MediaPipe landmarks, audio-token synchronization as training-only supervision) is 12.4 points above 62.7.
   Fix: "landmark-only systems reach 75.1 ± 0.1% on LRW without word boundaries (2024) [[11]] [later], with audio-token supervision in training; the best without audio supervision is 62.7% (2023) [[10]]". Rewrite the Verdict's last sentence (e.g. "Later landmark-only systems reached 75.1% [[11]], and landmark graphs beside pixels 92.3% [[6]]") and update the "needs next" landmark item, the topic `state_of_the_art`, and the Appendix classification of [[11]] (currently "landmark features without a graph"; state it as a landmark-only point-cloud system).

3. **Major. Both `ahead` verdicts do not state how the repetition requirement is met.**
   Text at fault: "Verdict: ahead by design, with a gain not separated from run spread." and "Verdict: ahead by design, with no result advantage over prior work."
   Evidence: the strict rules for this run require repetition across seeds, subjects or datasets for `ahead` and say a single-condition study must state which form of repetition is used; the writer lessons add that a novel component shown once is `standard`. The target reports one dataset (LRW), one run per row (Tables 1-3) and no per-speaker breakdown; the review itself says the graph gain is inside run spread.
   Fix: either state explicitly what repetition supports the design verdict (e.g. the lip graph's advantage over uniform and shape graphs and over the pseudo-image ResNet is consistent across the three graph variants of Table 1, and the two-way block leads both one-way blocks at -5, 0, 5, 10, 15 and 20 dB in Table 3), or downgrade the slot to `standard` with the design difference stated in the note. Say in the text which yardstick is used.

4. **Minor. Concurrent same-lab matched LRW audio-visual results are missing; they strengthen the weak-baseline argument.**
   Text at fault (Appendix): "LRW audio-visual results under babble noise: [[8]], [[2]] and the target only."
   Evidence: Liu, H., Li, W., Yang, B. "Robust Audio-Visual Speech Recognition Based on Hybrid Fusion", ICPR 2020, doi:10.1109/ICPR48806.2021.9412817: 93.10% at -5 dB, 98.91% clean (Tables I-II), same babble protocol. Xu et al. (same lab) "Audio-Visual Speech Recognition Using A Two-Step Feature Fusion Strategy", ICPR 2020, doi:10.1109/ICPR48806.2021.9412454: 92.10% at -5 dB, 98.26% clean, NOISEX babble (Tables III-IV). Both [concurrent] and below Martinez, so the standing does not change. Their Petridis-baseline rows (90.22% and 86.66% at -5 dB; 98.20% and 97.90% clean) against this paper's 86.24% and 98.39% show the same baseline reproduced within one lab varying by about 4 points at -5 dB and 0.5 points clean.
   Fix: list both as [concurrent] in the standing paragraph of the Appendix, and add to the M06 fusion section: "the same lab's reproductions of this baseline at -5 dB range from 86.24% to 90.22% [concurrent], so a 6.49-point gain over the lowest of them overstates the fusion".

5. **Minor. Denominator mislabelled in the lip-graph usual-approach sentence.**
   Text at fault: "none of the 5 earlier landmark-related lip readers builds a graph (Appendix)".
   Evidence: the Appendix splits the 5 into 3 with landmark or shape features (one outside the collection) and 2 pixel-only ([[9]], [[7]]), so two of the five are not landmark-related decoders.
   Fix: "none of the 5 earlier lip readers in this population (3 with landmark or shape features, 2 pixel-only) builds a graph (Appendix)".

6. **Minor. slots.json M06 count inconsistent with its tier.**
   Text at fault: M06 `"matched": null`, `"matched_tier": "confirmed (per-study labels)"`, `field` "... (5 of 5 earlier LRW audio-visual decoders)".
   Evidence: the slot has its own audits with per-study labels, so the count is a design count with a denominator; `matched` null hides it while the field text shows it.
   Fix: set `"matched": 5, "n": 5` for the fusion design count (or drop "(5 of 5 ...)" from `field` if null is kept).

Count: 6 findings (3 major, 3 minor).

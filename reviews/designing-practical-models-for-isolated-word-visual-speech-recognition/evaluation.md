Evaluator: a language model separate from the writer

Evaluation of the review of arXiv:2508.17894 ("Designing Practical Models for Isolated Word Visual Speech Recognition"), 2026-12-11.

Sources checked: the target text (wiki arxiv-2508.17894, v1, 25 Aug 2025, all sections and Tables 1-6); SwinLip (arxiv-2505.04394, Tables 7 and 9); Ma et al. 2022 (arxiv-2209.01383, Tables 1-3); Panagos et al. Feb 2025 (arxiv-2502.04834, Tables II-III); LipGen (arxiv-2501.04204, Table I); Arakane and Saitoh 2023 (MDPI page); Crossref for every DOI and for 10.2139/ssrn.5055344; arXiv API for v1 dates; the work-folder audits; the first author's 2025 University of Ioannina doctoral thesis (olympias.lib.uoi.gr, Chapter 3, Tables 3.2 and 3.4) for the hypercomplex models.

Points confirmed (no change needed):
- Standing "below the best" holds. SwinLip's SSRN posting (Crossref 10.2139/ssrn.5055344, "Swinlip: An Efficient Visual Speech Encoder for Lip Reading Using Swin Transformer", Park, Park and Park, record created 2024-12-14) is about 8 months before 25 Aug 2025, so SwinLip is prior. Its 90.67% (Table 9) has no word boundaries and is video-only, as is Ma et al. 2022's 90.4% ("Ours (w/o S.D., Scratch) 90.4", Table 3; the 91.6% no-boundary row is an ensemble). TD3Net (arXiv 2025-06-19) is correctly [concurrent], and NestLipGNN is correctly [later].
- "Star-V 2.7 vs 3.3": correct. §5.2 says "surpasses the baseline by 2.7%". Table 2 gives TCN 84.8 and Star-V 88.1, which is 3.3.
- "10 M smaller / 15.65x": correct. 24.0 − 14.0 = 10.0 M and 31.3 / 2.0 = 15.65 fit the Table 3 ResNet-18 + Star-V model (90.0%). The 17.7 M Table 1 baseline is 3.7 M larger, and 31.2 / 2.0 = 15.6. The "0.4%" in the same sentence fits the Table 1 baseline (87.7%). The review's reading is right.
- M13 count: FLOPs in 6 of 61 prior decoders that have source text. Spot checks of MS-TCN, DC-TCN, Feng 2020, Ma 2022 and Chen 2021 found no FLOPs, and Arakane 2023 reports parameters only. The count stands.
- M06 count: 8 of 79 lightweight front ends. Arakane 2023 does compare ResNet18, WideResNet18, EfficientNet-b0, ViT and ViViT front ends on LRW (best 87.4%, no word boundaries) and does not cite the target's lineage, so "uncited backbone benchmark" is right. The count changes only through finding 1.
- DOIs: Arakane (10.3390/a16060269), Panagos 2024 PRL (10.1016/j.patrec.2024.09.002), Koumparoulis 2022, Ma 2021, Ma 2022, MobiVSR and SwinLip (Neurocomputing 639, 130289, July 2025) all match their titles. The arXiv ids match their titles.
- English only. No pipeline words appear before the Appendix. `short` has no slot codes. The body is 6,944 characters by the gate's rule, so any fix must be length-neutral.

## Findings

1. **Major: same-group Feb 2025 paper mislabelled [concurrent]; it is prior.**
   - Text at fault: "the authors' own [concurrent] 16.73 M Ghost-module model [5]" (Verdict); "the authors' [concurrent] partial TCN already swapped…" (M06); the reference note "Concurrent (arXiv February 2025)"; the Appendix "Window by month: … prior before 2025-02"; and `verification_status.first_public`.
   - Evidence: arXiv v1 of 2502.04834 is 2025-02-07T11:08Z and the target's v1 is 2025-08-25. The gap is 6 months and 18 days, outside the ±6-month window. The topic table this review reuses for M13 settles dates by the day "where a month straddles a boundary". The review itself dates SwinLip by the day (2024-12-14). Using months only here is inconsistent with both.
   - Consequences:
     - The prior population becomes 80.
     - Lightweight front ends become 9 of 80, and lightweight temporal blocks 3 of 80.
     - The same group's earlier design (image-classification blocks swapped into the TCN: FasterNet and ShuffleNet partial TCN, Table III) becomes a deciding prior for the Star-V step. This strengthens `standard`.
     - "already" then reads correctly.
     - The prior paper also has a smaller compact row the review does not name: "ResNet (Ghost module) + Partial TCN (FasterNet block, k=3) 3.20 12.23 86.48" (Table III).
     - Its own statement "We believe that removing the pooling operations could possibly improve the overall performance" (Sec. IV) makes the target's unpooled design a follow-up to its own prior suggestion.
   - Fix:
     - Relabel [5] as prior (same authors) in the text, references, audits and `verification_status`.
     - Recount the M06 design counts and the Appendix window, setting the cut-off by the day.
     - Name the 86.48% / 12.23 M row in the size comparison.

2. **Major: the size-class claim rests on an unread paper and is contradicted by the authors' own 2024 compact model.**
   - Text at fault: "At its size it is ahead of two compact models: at 14.0 M parameters it is 2.8 points above … [4] and 1.4 above … [5]" (Verdict), and "The size-class lead is not ahead: the authors' own 2024 compact models [10] are left out" (M06). `verification_status` concedes that [10]'s "LRW numbers are unknown".
   - Evidence: the first author's doctoral thesis (Univ. of Ioannina 2025, Chapter 3, which matches the PRL 2024 hypercomplex paper) has a Table 3.2 on the LRW test set, with no word boundaries (only [69] is footnoted as using them) and the same MixUp and variable-length recipe. It lists:
     - "3D conv. + ResNet-18 + DC-TCN, (PH layers, N=4) (ours) 13.8 88.4%"
     - "(PH layers, N=8) 7.4 87.4%"
     - "(PH layers, N=16) 4.8 86.5%"
   - At 13.8 M parameters, the authors' own prior model is 0.3 points above the target's 88.1% at 14.0 M. At 7.4 M it is 0.7 below. So the target does not lead its size class on parameters. Its real gain is FLOPs: the PH layers keep the pooled ResNet-18 + DC-TCN compute of about 10 GFLOPs, against the target's 2.0. Thesis Table 3.4 also reports CPU and GPU running times for these models. That matters for M13: the same group timed its earlier models on hardware, and this paper drops it.
   - Fix:
     - Confirm the PRL 2024 values (Table 2 there), or cite the thesis table as the source.
     - Rewrite the Verdict sentence, for example: "At about 14 M parameters it trails the authors' own 2024 hypercomplex model (88.4% at 13.8 M) and leads it only in FLOPs (2.0 against about 10 G)."
     - In M06, rest `standard` on this read result, not on the omission.
     - Add the 2024 timing to M13.

3. **Minor: the Verdict overstates the Star-V test.**
   - Text at fault: "the Star-V temporal block … is tested only against a plain TCN".
   - Evidence: Table 2 compares Star-V with six blocks (TCN, Linear, FusedMB, Inverted Residual, CIB, UIB). All of them sit inside the plain four-stage TCN skeleton, and none is compared with a multi-scale or dense TCN. The M06 section states this correctly.
   - Fix: "…is tested only inside a plain four-stage TCN, never against a multi-scale or dense TCN."

4. **Minor: the pooling inference ignores the training-recipe confound.**
   - Text at fault: "The unpooled ResNet-18 with a plain TCN reaches 87.7% (Table 1), 2.4 points above the pooled MS-TCN row it is compared with (85.3%, Table 4), so part of the gain credited to block design may be kept resolution".
   - Evidence:
     - 85.3% is Martinez et al. 2020's original recipe. The target adds MixUp and cosine annealing (Sec. 4.2).
     - Ma et al. 2022 Table 1 shows that recipe alone moves the pooled ResNet-18 back ends by several points: MS-TCN reaches 90.0% (with boundaries), and DC-TCN reaches 90.4% without boundaries.
     - The target's own unpooled ResNet-18 + Star-V (90.0%, Table 3) is below that pooled 90.4%.
     - The 2.4-point gap is therefore not evidence for kept resolution.
   - Fix: drop the 2.4-point argument. Keep "no number is given" and, if wanted, cite pooled 90.4% [3] against unpooled 90.0% (Table 3) as the recipe-closer pair, both marked `<!--calc-->`.

5. **Minor: the authors' claims are misquoted.**
   - Text at fault: "The model is neither the smallest LRW lip reader nor 'only about 1.0%' behind the best (§5.3)."
   - Evidence: §5.3 says "our end-to-end model is the smallest one in this comparison" and "it falls behind some of the larger models by only about 1.0% accuracy". Both claims are scoped to Table 4, whose best row is 89.10%.
   - Fix: "Both 'the smallest one in this comparison' and 'only about 1.0%' behind 'some of the larger models' (§5.3) hold only because Table 4 omits [2], [3], [10] and the 9.3 M row of [4]."

6. **Minor: an ambiguous FLOPs anchor.**
   - Text at fault: "against 10.31 for ResNet-18 with MS-TCN in its own Table 4 and 10.67 in SwinLip's count [2]".
   - Evidence: SwinLip's 10.67 GFLOPs is ResNet-18 + DC-TCN in total ("ResNet18 (Baseline) 9.2 (10.67)", Table 7).
   - Fix: "…and 10.67 for ResNet-18 with DC-TCN in SwinLip's count [2]."

7. **Minor: a prior result is cited by the target but left unaddressed in the standing.**
   - Evidence: LipGen (arXiv 2501.04204, January 2025, prior; the target's ref. [15]) reports 92.8% on LRW, and 91.8% for "LipGen w/ LRW" (Table I). It does not state whether word boundaries are used, and its comparison rows are with-boundary values (92.1%, 92.4%).
   - It should not displace SwinLip, but the standing basis should say why it is excluded, as the review does for NestLipGNN.
   - Fix: add one clause to `standing.basis` (JSON only, so body length is unaffected).

8. **Minor: a citation detail needs checking.**
   - Text at fault: NestLipGNN "Computers, Materials & Continua, 2026, 88(1)".
   - Evidence: Crossref for 10.32604/cmc.2026.078089 gives the title, authors and year 2026, but volume 0 and issue 0 (pages 1-10). "88(1)" cannot be confirmed.
   - Fix: check the publisher page, or drop the volume and issue.

9. **Minor: a stale recall figure in the Appendix.**
   - Text at fault: "Known-item recall in the topic table's first use (general lip-reading population): 0.5."
   - Evidence: the writer lessons say known-item recall is this review's own run. That run is already reported (1.0, 9 of 9).
   - Fix: delete the sentence.

10. **Minor: M13 state-of-the-art cell.**
    - Text at fault: the table's M13 cell "FLOPs, parameters and encoder timing [2]".
    - Evidence: the prose names [concurrent] TD3Net as timing the full model over the test set. Finding 2 shows the authors' own 2024 models were timed on CPU and GPU, which is prior.
    - Fix: cite the prior hypercomplex timing, or SwinLip, for the cell, and keep TD3Net in the prose as [concurrent].

Not raised: the `ahead` option at a matched compute budget. At 2.0 GFLOPs the best prior read is Ma 2021 (85.5% at 2.23 G), but SwinLip reaches 90.67% at 3.40 G, and the rules do not treat a cost budget as a task condition. `standard` for M06 is defensible once findings 1 and 2 are applied.

Count: 10 findings (2 major, 8 minor).

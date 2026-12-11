Evaluator: a language model separate from the writer

# Evaluation: Lightweight Operations for Visual Speech Recognition (arxiv-2502.04834)

Sources checked: target v1 text (wiki source, arXiv v1, first public 2025-02-07 per the arXiv API); Ma et al. 2022 (arxiv-2209.01383) Tables 1 and 3; SyncVSR (arxiv-2406.12233) Table 1; MTLAM (arxiv-2305.04542) Tables 1-2 and Sec. 2.4/3.1; SwinLip (arxiv-2505.04394) Tables 2 and 7, Fig. 3; InfoSyncNet (arxiv-2508.02460) Table 4; Ma et al. 2021 (arxiv-2007.06504) Table 3; Martinez et al. 2020 (arxiv-2001.08702); Efficient-GhostNet (doi-10.3390-electronics12051151); MobiVSR (arxiv-1905.03968) Sec. 5; Ryumin 2023 and Saitoh 2011 source texts; Panagos et al. 2508.17894 Table 4; arXiv API dates; Crossref for 12 of 13 DOIs (the HSKDLR DOI resolves through doi.org to fcst.ceaj.org, which returned 403, so its abstract figures were not checked independently).

linkedin.txt: not present in the work dir (the target is an arXiv preprint; no LinkedIn source was supplied).

## Findings

1. **major. The standing misses a stronger earlier result under the stated condition.** Text: "On LRW without word boundaries or outside data, the best model's 89.1% [1] sat 1.3 points below the earlier 90.4% of a recipe study [2] at publication and still does" (Verdict), with the same claim in verdict.json `standing.prior_best` and in `short` ("the best earlier result without outside data (90.4%)").
   Evidence: MTLAM (Yeo/Kim/Ro et al., ICASSP 2023, arXiv 2305.04542, first public 2023-05-08) reports 91.7% LRW top-1 with a ResNet-18 + DC-TCN (Table 2). It uses no word boundaries and no outside data: it is trained jointly on LRW video and LRW's own audio, and at test it reads stored audio features from video alone (Sec. 2.4, 3.1). SyncVSR's Table 1 lists it as "MTLAM [12] DC-TCN 157 [hours] 91.7" in the no-boundary column, the same table the review uses for [3]. Ma et al. 2022's 90.4% is a valid matched comparator only if the condition also excludes audio at training time, and neither the standing nor the Appendix says it does (M04 says only "audio unused").
   Fix: either name MTLAM as the best earlier result (91.7%, 2.6 points ahead of 89.1%<!--calc-->, with "LRW audio used in training only" as the condition), or state "no audio in training" explicitly in the standing condition and mention MTLAM as the stronger result once that restriction is dropped. Update `short`, `standing` and the Appendix standing line to match.

2. **major. "still does" is wrong: concurrent no-boundary, LRW-only results pass 90.4%, and one of them dominates the paper on accuracy and FLOPs.** Text: "...at publication and still does" (Verdict); `standing.today`: "90.4% [@ma2022training] under the same condition".
   Evidence: SwinLip (arXiv 2505.04394, 2025-05-07, [concurrent]) reaches 90.67% on LRW without word boundaries, using a DC-TCN back end and no outside data (Table 2). It costs 3.40 GFLOPs in total (Table 7) and its ResNet-18 + DC-TCN baseline is counted at 10.67 GFLOPs, close to the target's 10.64 for the same pair. InfoSyncNet (arXiv 2508.02460, 2025-08-04, inside the ±6-month window, so [concurrent]) gives 90.73% with the word-boundary indicator removed (Table 4). SwinLip beats the target's best low-cost model (88.62% at 4.49 GFLOPs) on both accuracy and FLOPs, and beats its best overall model (89.1% at 10.01 GFLOPs). The review's "Under 5 GFLOPs" sentence and the M06 state-of-the-art line both leave it out. The writer's audit labels SwinLip "no" for an efficient-operation design, but it was built as a low-FLOP encoder ("SwinLip reduced FLoating point OPerations").
   Fix: rewrite the "today" half of the standing with SwinLip 90.67% (3.40 GFLOPs) and InfoSyncNet 90.73%, both [concurrent]. Add SwinLip to the M06 State of the art line as the concurrent model that beats the paper on both axes, and add both to the reference list.

3. **major. 2508.17894 is [later], not [concurrent].** Text: "the authors' own [concurrent] MobileNetV4 model gives 88.1% at 2.0 GFLOPs [5]" (Verdict, M06); reference 5 is labelled "[concurrent]"; the audit counts arxiv-2508.17894 among the 3 concurrent efficient-operation recognisers.
   Evidence: the arXiv API gives the target's v1 as published 2025-02-07 and 2508.17894 as 2025-08-25. That is more than 6 months later. The Appendix cutoff "[concurrent] 2024-08 to 2025-08" uses month resolution and lets a late-August paper into the window.
   Fix: relabel [5] as [later] in the Verdict, M06 and References. Change the Appendix [concurrent] efficient-operation count from 3 of 54 to 2 (and the [later] counts to match), and state the window as 2024-08-07 to 2025-08-07.

4. **major. The FLOPs-comparability claim is contradicted by the target's own table.** Text: "both papers count 10.31 GFLOPs for ResNet-18 + MS-TCN, so the FLOPs compare<!--calc-->" (M06).
   Evidence: the target does not measure 10.31. Table II quotes it for [10]. Its own torchinfo counts (Table VI) are ResNet-18 8.29 + MS-TCN 1.12 = 9.41 GFLOPs<!--calc--> for the same pair, about 9% below the cited 10.31. The target therefore mixes its own counter with quoted counts in Table II. The review's cross-paper ratios inherit that mismatch: "1.75 times the compute" against HSKDLR (whose counting convention is unknown), and "3.60 against 10.31 GFLOPs, 65.1% fewer" (about 61.7% against the paper's own 9.41<!--calc-->).
   Fix: delete "so the FLOPs compare". Say that the target's own component counts sum to 9.41 GFLOPs for the baseline it quotes at 10.31, so cross-paper FLOPs comparisons carry roughly a 10% uncertainty. Move this into "Where the claims outrun the evidence" as a further internal inconsistency, and soften the 1.75× HSKDLR ratio to "about 1.75 times, under counting conventions that are not shown to match".

5. **minor. The M13 `behind` rests on four earlier works of mixed comparability.** Text: "Four earlier recognisers time inference on named hardware: the three above and [13]".
   Evidence: MobiVSR (LRW, lightweight) is a close comparator, and Ryumin 2023 (LRW, mobile i7) is a reasonable one. Saitoh 2011's 15.4 fps is "frame extraction processing" speed, with recognition reported only as "less than 1s". Kolossa 2010 is a GPU-accelerated audio-visual CHMM. The rule (at least 3, best read and named) is met, but only just. The text also does not say that 1 of the 7 earlier efficient-operation lip readers (MobiVSR) timed inference; that is the more telling yardstick.
   Fix: say "frame extraction at 15.4 fps and recognition under 1 s" for [12], and add the "1 of 7 earlier efficient-design lip readers" figure next to the 4 of 338 figure.

6. **minor. The [concurrent] M13 timing count is wrong.** Text: Appendix "[concurrent] 0 of 54" timed on named hardware.
   Evidence: SwinLip (2505.04394, concurrent) reports inference times "on a system including a GPU of NVIDIA RTX 3090Ti" (Fig. 3 caption, Sec. 5). The keyword expression only accepts CPU/phone/board terms, so it misses this.
   Fix: change the count to 1 of 54 and name SwinLip. This also strengthens the M13 `behind`, because a concurrent lightweight LRW lip reader timed its encoder.

7. **minor. Known studies are dropped from the M06 denominator.** Text: "efficient operations appear in 7 of 338 earlier lip-reading decoders, Ghost modules in 1" (M06 Usual approach).
   Evidence: HSKDLR (Ghost bottlenecks, LRW), Arakane & Saitoh 2023 (EfficientNet-b0, LRW) and Koumparoulis & Potamianos ICASSP 2022 (EfficientNetV2 front end, 89.5% LRW without boundaries per SyncVSR Table 1) are named in the audit as outside the population but left out of the count. Writer lessons require known studies to be counted even when no source text exists. Ghost-module priors are then 2, not 1, and the body text itself cites two Ghost priors ([6], [4]) right after saying "Ghost modules in 1".
   Fix: report efficient-design priors as 10 (7 from the population plus 3 known), with Ghost-module priors as 2. Consider Koumparoulis 2022 (89.5%) as the strongest efficient-design prior before publication on accuracy.

8. **minor. The M12 state-of-the-art cell uses a different condition.** Text: table row M12, "[3] (2024): 93.2 ± 0.1% LRW, three seeds".
   Evidence: SyncVSR uses audio tokens from a codec pretrained outside LRW, which is not the target's condition. State-of-the-art cells are allowed only for the same task and condition.
   Fix: use "–", or name a matched result that reports repeated runs.

9. **minor. The mixup effect is quoted without its condition.** Text: "the new models use mixup (§IV-B), worth 1.1 points on LRW [2]".
   Evidence: Ma et al. 2022's 1.1-point drop was measured on their full DC-TCN recipe with word boundaries and time masking (Table 1, from 92.1%), not on a no-boundary ResNet-18 + MS-TCN.
   Fix: "worth 1.1 points in the recipe study's word-boundary DC-TCN setting [2]".

10. **minor. Same-group earlier work is not named.** Evidence: the target cites its authors' own earlier efficient-VSR papers, SETN 2022 (hypercomplex AVSR compression) and Pattern Recognition Letters 2024 ("Visual speech recognition using compact hypercomplex neural networks", refs [21]-[22]). Neither appears in the review or the Appendix, although the lessons require same-group priors to be counted. The inclusion rule excludes hypercomplex compression, but it should be applied to them explicitly.
    Fix: list both in the Appendix M06 line as same-group priors excluded by the compression boundary.

11. **minor. Process notes remain in the Appendix.** Text: "Known-item recall in this run 0.8 (4 of 5; the topic table's earlier 0.5 was a 2020 cut)"; "Known-item recall in this run 0.5 (MobiVSR's CPU timing not matched by keyword; the topic table's earlier 1.0 covered FLOPs at a 2020 cut)"; "design labels were assigned per study from each keyword passage".
    Evidence: "in this run" and the remarks about earlier table values describe the review process, which writer_lessons ban in Appendix parentheticals.
    Fix: "Known-item recall 0.8 (4 of 5)" and "Known-item recall 0.5 (1 of 2)", with the parentheticals removed.

12. **minor. A citation detail is missing.** Reference 13 (Kolossa et al., Interspeech 2010) has no pages. Crossref gives 2698-2701. The other DOIs and arXiv ids checked match their titles, venues and years. HSKDLR authors and figures could not be checked independently (the publisher page returned 403).
    Fix: add "2698-2701".

Checked and correct: 89.1%, 88.62%/4.49 GFLOPs/44.21 M, 86.67%/3.60, 87.87%/9.76, 87.03%, 81.93%/3.05/5.50 M, 2.23 GFLOPs (Tables II, III, VI); 90.4% no boundaries (Ma 2022, Table 3, "w/o S.D., Scratch"); 93.2 ± 0.1 (SyncVSR); 84.4% at 1.26 and 81.0% at 1.12 GFLOPs without distillation (Ma 2021, Table 3); 88.1% at 2.0 GFLOPs and 14.0 M (2508.17894); the Efficient-GhostNet description (GRU, ten digits, own recordings); MobiVSR Intel i3 timing; Ryumin 0.7 s on i7; the 74.3% figure being the ResNet-18 cut alone (Table VI); the 85.3% baseline trained without mixup; the §V quotes; that the target does not cite HSKDLR or Efficient-GhostNet. The Verdict's HSKDLR arithmetic (1.3 points, 1.75×) is correct as arithmetic (see 4). Body length is 6,955 characters by the gate's measure. English only. No banned vocabulary before the Appendix. `short` has no slot codes.

Count: 12 findings (4 major, 8 minor).

Evaluator: a language model separate from the writer

# Evaluation: TD3Net review (arxiv-2506.16073)

Sources checked:
- The wiki text of the target, which is arXiv v4. I also checked arXiv v1 (19 Jun 2025). Tables 1–7 give the same values in v1. §5.2.1 (the non-convergence remark), Tables 6–7 as numbered now, and the whole of §5.3 (real-time and causal use) were added after v1.
- Ma 2022 (arxiv-2209.01383), SyncVSR (arxiv-2406.12233), SwinLip (arxiv-2505.04394), InfoSyncNet (arxiv-2508.02460) and LipGen (arxiv-2501.04204), all in the wiki.
- The released code at Leebh-kor/TD3Net (main): `lipreading/modules/td3net.py`, `lipreading/train.py`, `lipreading/utils.py`, `lipreading/eval.py`, `main.py` and `lipreading/dataloaders.py`.
- The DOI records and arXiv abstract pages for every reference.

What holds:
- Every DOI and arXiv id matches its title, venue, year and pages.
- The concurrent and prior labels for refs 2–9 are right. The ±6-month window from 19 Jun 2025 runs from 2024-12-19 to 2025-12-19.
- The 90.4% of Ma 2022 is the like-for-like LRW anchor. It is "Ours (w/o S.D., Scratch)": ResNet-18 + DC-TCN, no word boundaries, LRW only, one model.
- The arithmetic checks out for 0.86, 3.66, 21%, 35%, 0.44, 1.18, 0.74 and 6.5%. So does the grid claim: 17 distinct configurations across Tables 3–5, 16 of them above 87.92%, median 89.06%.
- The code claims are correct. `td3net.py:313` pads by `(kernel_size//2) * d` on both sides and nothing trims the output afterwards. `train.py:72/82` scores `dset_loaders['test']` every epoch, and `CheckpointSaver` copies the best-on-test checkpoint to `ckpt.best.pth.tar`.
- M06 `ahead` stands by design. I found no earlier lip-reading back end that gives each input its own dilation, either in the wiki or on the web. It also stands on the matched result: +1.62 points against standard deviations of 0.08–0.13 over three runs. TD3Net-Base, which was fixed before the grid maximum was chosen, also leads, by 1.44 points <!--calc-->.

## Findings

1. **Major. The LRW standing misses a stronger concurrent result without audio, and "today" is wrong.**
   - Text at fault: verdict.json `today`: "90.4% [@ma2022training] without audio targets or external data". The Appendix SOTA line says "without audio targets or external data [[2]] 90.4%". The M06 SOTA paragraph says "without audio targets, DC-TCN reached 90.4% [[2]]".
   - Evidence: SwinLip [9] reports "SwinLip + DC-TCN (Ours) 90.67" on LRW without word boundaries and with no audio (its Table 9). It was first public on 7 May 2025, so it is [concurrent], and the review already cites it for LRW-1000. With word boundaries it reports 92.43%. Its Table 9 also lists CRO-TSM (ICASSP 2024, prior) at 92.4% with boundaries. That value is above the 92.1% the review uses as the boundary anchor in "Where the claims outrun the evidence".
   - Fix:
     - In `today` and in the Appendix SOTA line, add "[concurrent] [9] 90.67% without boundaries or audio".
     - In the M06 SOTA paragraph, say that TD3Net is also below this concurrent visual-only value.
     - In the §4.3 bullet, change the boundary comparison to "the best earlier value with boundaries is 92.4% (CRO-TSM, ICASSP 2024)". This needs a new reference: Xiang et al., ICASSP 2024, pp. 4890–4894.
     - The `below the best` label itself is correct.

2. **Major. The Verdict cites SyncVSR as an earlier with-boundary LRW-1000 value. The writer's own notes say its boundary use is not stated.**
   - Text at fault: "on LRW-1000 with boundaries its 59.20% topped every earlier value (58.2% [[3]](#ref-3))". The same wording is in verdict.json `position` and `basis`.
   - Evidence: SyncVSR Table 1 has a single CAS-VSR-W1K column, with no WB variant. SwinLip files the 58.2% under "auxiliary techniques (audio used)", not under "with Word Boundary". extra.json `open_items` says itself: "the 58.2% of SyncVSR does not state boundary use". The Appendix names a different earlier best, "[[8]] 58.17% prior".
   - Fix: write "its 59.20% topped every earlier boundary value (58.17% [[8]]; SyncVSR's 58.2% uses audio targets and does not state boundary use)".
   - On the question asked: LRW-1000 does not make the paper the best at publication. It leads earlier work by about 1 point <!--calc-->, but two concurrent papers are higher in the same boundary condition: SwinLip at 59.41% (May 2025) and InfoSyncNet at 60.72% with WB, Table 5 (IJCNN, 30 Jun 2025; arXiv Aug 2025). LRW-1000 is also the paper's secondary benchmark. Keep `below the best` for the headline.

3. **Major. An own-arithmetic statement is wrong.**
   - Text at fault: "against that figure the lead is 1.18 points, thirteen times the largest standard deviation in Table 2<!--calc-->".
   - Evidence: the largest standard deviation in Table 2 is 0.13 (MS-TCN), and 1.18 / 0.13 = 9.1. "Thirteen" fits only 1.62 / 0.13 = 12.5.
   - Fix: write "about nine times the largest standard deviation in Table 2 (0.13)", or attach "about twelve times" to the 1.62-point lead.

4. **Major. The usual-approach denominator does not follow the stated inclusion rule, and the "usual approach" is a minority design.**
   - Text at fault: the Appendix says "Inclusion rule: word-level lip-reading decoders evaluated on LRW or LRW-1000". The table cell says "MS-TCN or DC-TCN back end, one dilation per layer (13)". The **Usual approach:** line says "13 of 82".
   - Evidence: the subset was chosen with the regex `\blrw\b|lip reading in the wild|lrw-1000|cas-vsr-w1k` over each paper's text. That is a mention filter, not an evaluation filter. Of the 82 counted as prior:
     - Several mention LRW once and are sentence-level AVSR or other-data papers that do not report LRW results: arxiv-2303.08536 (Watch or Listen), isca-thangthai17-dnnsdt, isca-yang23w-e2eavsr and isca-wu21e (cocktail-party AVSR).
     - Others are AVSR systems on LRS2/LRS3: arxiv-2405.12983, arxiv-2408.16564 and arxiv-2409.00481.
   - Effect: the 82 is inflated and the 13 is a lower bound, so the share is not a design count over the stated population. Even taken at face value, 13 of 82 is a minority, so calling it the "usual approach" overstates it. The design that is actually usual for this slot is "no per-input dilation", at 82 of 82.
   - Fix: either recount over decoders that report LRW or LRW-1000 results, or restate the rule as a mention filter. Then reword the usual approach as "no earlier lip-reading back end assigns per-input dilation (0 of N); the closest family, MS-TCN/DC-TCN with one dilation per layer, appears in at least 13 of N". Apply the same change in slots.json `field`, `matched` and `n`, and in the JSON usual_approach.

5. **Minor. The `short` overstates the LRW-1000 standing.**
   - Text at fault: "best on LRW-1000 with boundaries".
   - Evidence: see finding 2. The concurrent results of 59.41% and 60.7% are higher.
   - Fix: write "above every earlier LRW-1000 result with boundaries, since passed by concurrent work".

6. **Minor. The test-selection point understates what the code shows.**
   - Text at fault: the question "Do Tables 1–7 report the last epoch or the best-on-test checkpoint kept by the released trainer?" and the M12 bullet.
   - Evidence: `main.py` `run_training` calls `Tester` straight after training. `lipreading/eval.py:17` loads `ckpt.best.pth.tar`, the best-on-test checkpoint, and scores it on the test loader. So the released pipeline reports the best-on-test checkpoint.
   - Fix: cite `lipreading/eval.py, line 17` in the bullet. Reword the question as "Were the published tables produced with the released pipeline, which reports the best-on-test checkpoint?"

7. **Minor. The M13 verdict `not reported` does not fit the slot.**
   - Text at fault: "M13 Device and cost | Back-end parameters, FLOPs and test-set throughput; causal use claimed | … | not reported".
   - Evidence: Table 2 reports back-end parameters, GFLOPs and inference time. The cost is reported; only causal-mode accuracy and per-clip latency are missing. This also conflicts with "Usual approach: Parameters or FLOPs where reported".
   - Fix: use `standard`, and keep the unsupported causal claim in the note and in the "claims outrun" bullet.

8. **Minor. The causal claim is from a later version. The text does not say so, and it is worded as a design property.**
   - Text at fault: "The causal, real-time suitability argued in §5.3 is untested".
   - Evidence: §5.3 does not exist in v1 (19 Jun 2025). It first appears in a later version, and v4 states "TD3Net is designed to support causal processing during both training and inference". The released code is non-causal (finding list above, line 313). The model also averages over the whole clip (§3.1, "sequence-wise average pooling").
   - Fix: quote the v4 sentence in full and set it against `td3net.py:313`. A version note is optional.

9. **Minor. The topic key differs between JSON and the Appendix.**
   - Text at fault: `M06/word-lipreading-temporal-backend` in <slug>.json and extra.json, against "M06 / word-lipreading-back-end-dilation-design" in the Appendix and the audit file name.
   - Fix: use one key everywhere.

10. **Minor. The prose body is close to the cap.**
    - Evidence: the raw text from "## Verdict" to the Appendix is 7,159 characters. Without link targets and calc markers it is about 6,940.
    - Fix: when you apply findings 1–4, cut text so the net length does not grow. For example, drop the 21%/35% cost sentence from M06, which the paper already states.

Checked with no finding:
- English only. No banned or pipeline words before the Appendix. "wiki" and "slot-filled" appear only in the Appendix and References.
- State-of-the-art cells use "–" outside M06.
- No M12 section is raised.
- Quotes match the source: "identical dilation rates" is §3.2 of DC-TCN, and "the most important augmentation" is in the Ma 2022 abstract.
- The 2026 mention of a later paper in the Appendix is labelled.

Count: 10 findings (4 major, 6 minor).

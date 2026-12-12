Evaluator: a language model separate from the writer

# Evaluation: On the Importance of Video Action Recognition for Visual Lipreading (arxiv-1903.09616)

Source used: the wiki copy of arXiv:1903.09616v1 (22 Mar 2019). It is the target itself: Weng, single author, Table 1 a-d. Comparator passages were taken from the wiki copies of arxiv-1710.11201, arxiv-1811.01194, arxiv-1802.06424, arxiv-1810.06990, w2594690981-lrw, arxiv-1807.05162, arxiv-2209.01383, isca-martinez04-interspeech, isca-tamura10c and isca-chetty08-avfusion. The published review of arXiv:1905.02540 was read from origin/main.

Checks that passed:
- **Not a duplicate.** The BMVC 2019 paper (Weng and Kitani, arXiv:1905.02540) is a separate study. It has a different title and author list, grayscale input instead of RGB, a Bi-LSTM back end instead of a Bi-GRU, a different re-implemented baseline (78.77% against 74.77%) and a different headline (84.07% against 82.07%).
- **No conflicting verdicts with the BMVC review.** The two reviews disagree on M12, but for a real reason. Here M12 is `behind`, there it is `standard`. The BMVC paper's footnote 2 discloses the published 83.0%, while 1903.09616 never states 83.0% or 82.0% anywhere: not in the Abstract, §1, Table 1 or §8 (checked).
- **Dates are consistent.** D3D (arXiv 1810.06990) is [concurrent] here and prior in the BMVC review. Both labels are correct for their cutoffs (2019-03 here, 2019-05 there).
- **Today's best holds.** 93.2% for SyncVSR, no word boundaries, mean of three seeds, is still the best published visual-only LRW top-1 without word boundaries.
  - Ma et al. 2022 (arXiv 2209.01383) reach 92.1% at best without boundaries (Table 3 there); their 93.4% and 94.1% use word-boundary indicators.
  - InfoSyncNet (arXiv 2508.02460) reports 92.0%.
- **Numbers and arithmetic are correct.** 82.07, 77.52, 77.93, 57.45 and 74.77 match Table 1. The derived figures are right: 0.93, 11.13, 8.23, 4.55, 20.07 and 7.30.
- **Quotes match their sources.** "operate and move along all three dimensions" is in the LRW paper, §3. "commonplace in lipreading" is in V2P, §4.
- **V2P is correctly placed and described.** It is prior (arXiv v1 July 2018), five volumetric convolution layers.
- **The D3D figure is right.** 78.0% appears in the LRW-1000 paper.

## Findings

1. **major. The best prior result is 84.33%, not 83.0%, and it is mislabelled as [concurrent].**
   - Text at fault:
     - Verdict sentence 1: "stood 0.93 points below the 83.0% that [[2]] had published under the same condition (visual only, no word boundaries)".
     - M06 State of the art: "83.0% (2017) [[2]] before the paper, 84.33% (100 minus 15.67% error) for frames only in the [concurrent] window [[11]]".
     - M12: "The best comparable earlier work [[15]] lists that 83.0%" and "Against it 82.07% is no new best".
     - Appendix M12: "Best prior without word boundaries: 83.0% [[2]]; [concurrent]: 84.33% [[11]]".
     - verdict.json `standing.prior_best` "83.0% [@stafylakis2017resnetlstm]", and its `basis`; `short` "below the 83.0% published in 2017".
     - Question 1.
   - Evidence: Stafylakis and Tzimiropoulos, "Deep Word Embeddings for Visual Speech Recognition", arXiv:1710.11201 (Oct 2017). This is prior, it is [[14]] in this review, and it is listed as read in full for M12. Its Table 3 (full 500-word set) gives network N5, which has no word boundaries, at 15.67% top-1 error, i.e. 84.33%. §3.1.3 states: "Even without word boundaries though, our new architecture yields 1.36% absolute improvement over [15]."
   - The CVIU paper [[11]] (arXiv:1811.01194, Table 4, V16 15.67) only repeats this result. So the same 84.33% was published 17 months before the target, under the same condition: visual only, no word boundaries, full LRW test, top-1.
   - Consequences: the standing label `below the best` survives, but the gap is 2.26 points<!--calc-->, not 0.93. The "best comparable earlier work" for M12 is [[14]], not [[15]].
   - Fix:
     - Set `prior_best` to "84.33% [@stafylakis2018wordembeddings]" (key as used for [[14]]) and rewrite `basis` and `short` to "2.26 points below the 84.33% published in 2017".
     - Verdict sentence 1: "stood 2.26 points below the 84.33% (100 minus 15.67% error) that [[14]] had published under the same condition<!--calc-->".
     - M06 State of the art: "84.33% (2017) [[14]] before the paper (first reported there; repeated in [[11]] [concurrent])".
     - M12: name [[14]] as the best comparable earlier work, and keep [[2]]'s 83.0% as the figure of the paper's own baseline source.
     - Appendix: "Best prior without word boundaries: 84.33% [[14]]; 83.0% [[2]]".
     - Question 1: add 84.33%.
     - Update [[14]]'s reference note.
   - Cross-review note for the caller: the published review of arXiv:1905.02540 has the same error. It says "At the time the best published visual-only LRW accuracy without word boundaries was 83.0%" and gives "the margin over the published 83.0% is 1.07". Against 84.33% (prior there too), that paper's 84.07% is 0.26 points below the best earlier result. Fix both reviews so they do not diverge.

2. **minor. The flow-input count conflicts with the published BMVC review.**
   - Text at fault: "optical flow had been the visual input of 8 earlier recognisers (Appendix)" and Appendix "used as the visual input 8 on reading".
   - Evidence: the published BMVC review gives "6 of the 174 prior decoders" with a later cutoff, so its population is larger. The difference comes from the BMVC review's pattern missing the "ﬂ" ligature.
   - This review's 8 is correct. The two added studies use flow as the visual feature:
     - isca-martinez04-interspeech: "an optical ﬂow based image processing algorithm ... streamed into a HMM-based speech recognition system";
     - isca-tamura10c: "mouth movement parameters were calculated from the optical-ﬂow result".
   - Fix: no change needed here. Flag the BMVC review's 6-of-174 count for correction, so readers of both pages do not see a later, larger population with fewer flow users.

3. **minor. The M06 usual-approach count is a mention complement, not a design count.**
   - Text at fault: "141 of 163 earlier lip-reading decoders name no optical flow" (also the table cell "No optical flow named, prior n=163 (141)", tier "pattern match").
   - Evidence: the design in question is flow used as visual input. On reading, 8 of 163 use it and 14 only mention it, so 155 of 163 do not use flow. The 141 counts the 14 mention-only papers (among them V2P, LipNet and [[2]]) as if they belonged to a different design.
   - Fix: "155 of 163 earlier lip-reading decoders do not use optical flow as input (8 do, on reading; Appendix)". In slots.json set M06 matched=155 with a reading tier, or keep 141 and label it explicitly as a mention count in the Appendix.

4. **minor. The EF-3 gap is imprecise.**
   - Text at fault: "about 14 points behind its 2D variants".
   - Evidence: LRW paper, Table 4 (500-class top-1): EF-3 43.9%, EF 57.0%, MT 61.1%. The gaps are 13.1 and 17.2 points<!--calc-->.
   - Fix: "13 to 17 points behind its 2D variants (43.9% against 57.0% and 61.1%, Table 4 there)<!--calc-->".

5. **minor. Too many papers are read in full.**
   - Text at fault: the Appendix "Read in full" lists. Together they name 15 works besides the target: [[2]]-[[16]].
   - Evidence: SKILL.md sets about 8 papers besides the target, and check_review warns above that. Several of these (e.g. [[13]], [[7]]-[[10]]) carry only a count or a listing decision and were read at the matching passage.
   - Fix: list as "read in full" only the deciding priors and the comparators the verdicts rest on: [[2]], [[4]], [[5]], [[6]], [[14]], [[15]], [[16]], [[3]]. List the rest as "read at the matching passage".

Count: 5 findings (1 major, 4 minor).

Evaluator: a language model separate from the writer

Evaluation of the review of "SpotFast Networks with Memory Augmented Lateral Transformers for Lipreading" (arxiv-2005.10903). Checked against the arXiv v1 text (only arXiv version, submitted 21 May 2020), the Springer abstract of the ICONIP 2020 chapter, and the comparator texts for Stafylakis & Tzimiropoulos 2017/2018, Courtney & Sreenivas 2019, Weng & Kitani 2019, Weng 2019, MS-TCN, Kim et al. 2022, Ma et al. 2022 and SyncVSR. I checked the DOIs against Crossref.

## Findings

1. **Major: version mismatch between the paper cited and the paper reviewed.**
   - Text at fault: the bibliographic line cites "Neural Information Processing (ICONIP 2020), CCIS, pp. 554-561", but every analysed statement ("no run removes the memory or the lateral links", "No boundary input", the M07 row "No word-boundary input at test", the questions) comes from arXiv v1. That is a 5-page, ICASSP-format text.
   - Evidence: the ICONIP chapter (doi:10.1007/978-3-030-63820-7_63, 8 pages) has a different abstract. It says: "The spot pathway uses word boundaries information while the fast pathway implicitly models other contexts. Both pathways are fused with dual temporal convolutions ... makes a 3.7% improvement to the SpotFast networks and 16.1% compared to finetuning the original SlowFast networks. The temporal window utilizing word boundaries helps improve the performance up to 12.1% by eliminating visual silences from coarticulations."
   - The published version therefore adds experiments that v1 lacks: a SlowFast fine-tuning baseline and a window/boundary ablation. It may also use word-boundary information.
   - Consequences:
     - (a) The claims "the paper does not show that either carries its result" and "a SlowFast-initialised single pathway ... to measure what the fixed window adds" (field-needs item 2) may be wrong for the ICONIP version.
     - (b) The M07 verdict, and the standing condition "without word boundaries", depend on whether the ICONIP system uses per-clip boundaries. If it does, its prior best is the with-boundary result of 88.08% (11.92% error, [2]) and the standing becomes "below the best".
     - (c) extra.json says "only version" without noting that the proceedings text differs.
   - Fix (either one):
     - Obtain the ICONIP chapter and check its Table 1, its ablations and its boundary use, then revise M06, M07, the Verdict and the Questions.
     - Or state explicitly in the bibliographic line and the JSON that the review assesses arXiv v1. Then drop any claim about the published version, and add to verification_status that the proceedings version adds a SlowFast baseline and a boundary-window ablation. In that case, remove or qualify "no run removes ..." and the field-needs item on the fixed window.

2. **Major: design count error in the usual approach for M06.**
   - Text at fault: "12 of the 16 earlier LRW decoders with source text put a recurrent back end on a single-pathway front end with no memory layer (Appendix) ... and 3 used two front-end pathways". The slots.json M06 has `matched: 12` with field "Recurrent back end, single-pathway front end, no memory layer". audit usual_approach n=12 with arxiv-1905.02540 among its pids.
   - Evidence: the audit design_counts labels show that all three two-pathway decoders (arxiv-1903.09616, arxiv-1905.02540, arxiv-1908.11618) have a recurrent back end. So 12 recurrent includes 3 two-pathway systems, and recurrent on a single pathway is 9 of 16. The sentence's categories (12 + 1 + 1 + 3 = 17) also exceed the denominator.
   - Fix (either one):
     - "9 of the 16 ... put a recurrent back end on a single-pathway front end; 3 more used two pathways, all over every frame, with a recurrent back end".
     - Or redefine the design as "recurrent back end, no memory layer: 12 of 16".
   - Then set `matched` and the field text to match, and drop arxiv-1905.02540 from the single-pathway pids.

3. **Major: `short` (and the standing label) overstates the standing.**
   - Text at fault: verdict.json short: "Level with the best earlier LRW lip-reading result in 2020 (84.4% vs 84.33%)".
   - Evidence:
     - The best earlier visual-only, no-boundary LRW result is 85.2% (Courtney & Sreenivas, arXiv 1904.04817, Table: "ResNet BiConvLSTM yes 85.2%", with LRS2 pretraining). 84.33% is from 2017 (arXiv 1710.11201, N5 15.67% error), not 2020.
     - The "matched" condition excludes Courtney for using extra pretraining data. But SpotFast itself uses external pretraining (Kinetics-400). The paper's own claim is scoped "using only RGB/grayscale", which Courtney also meets.
     - The ±6-month check: MS-TCN (arXiv 2001.08702, Jan 2020, 85.3%) and the other pre-May-2020 results above 84.4% are all [concurrent], so they do not change the prior standing. These are Zhao et al. 2020 (84.41%, arXiv Mar 2020) and Zhang et al. 2020, face cutout (85.02%, arXiv Mar 2020).
   - "Level with the best" therefore holds only under the narrowed condition "no extra labelled speech data", and that condition must be stated wherever the label appears.
   - Fix (either one):
     - Rewrite short as "Level with the best earlier LRW result without extra speech data (84.4% vs 84.33%, 2017) and below 85.2% with LRS2 pretraining; ...".
     - Or set at_publication to "below the best" with prior_best 85.2% and keep 84.33% as the no-extra-speech-data comparison.
   - In the Verdict's first sentence, add the condition after "best earlier matched result" ("without extra labelled speech data").

4. **Minor: logic error about which results are "stronger".**
   - Text at fault: "The claimed new state of the art holds only against a Table 1 that omits both stronger earlier results".
   - Evidence: 84.33% is lower than 84.4%, so it is not stronger, and with it in Table 1 the claim still holds by 0.07 points. Only 85.2% overturns the claim. The "Where the claims outrun the evidence" bullet already says this correctly ("the margin over the first is 0.07 points").
   - Fix: "holds only because Table 1 omits the stronger 85.2% [3] and lists 84.1% instead of the closer 84.33% [2]".

5. **Minor: authors' wording misattributed.**
   - Text at fault: "picks among sizes whose test accuracies differ by at most 0.3 points, which the paper itself calls comparable; window size is not shown to matter."
   - Evidence: Sec. 4.3 says: "The validation and test accuracies are comparable (SpotFast front-end increases the accuracy from 74.6% of ResNet+temporalConv [12].) with the window size of 23 being the best". The likelier reading is that validation and test agree, not that the window sizes are equivalent.
   - Fix: drop "which the paper itself calls comparable", and keep the 0.3-point observation as the reviewer's.

6. **Minor: the comparison baseline for the 3.7-point gain is described incompletely.**
   - Text at fault: "sets a front end trained for 10 epochs against the full system after 35 more".
   - Evidence: the Table 2 rows (80.7%) are SpotFast with the dual temporal-convolution back end (Sec. 3.2), not a bare front end. The 3.7 points therefore also swap the back end (temporal convolution for Transformers), on top of the extra 5 + 30 epochs (Sec. 3.4). The 35-epoch arithmetic is correct.
   - Fix: "sets SpotFast with a temporal-convolution back end after 10 epochs against the full system after 35 more epochs".

7. **Minor: the run-spread proxy is worded as if it were a spread.**
   - Text at fault: "its 0.3-point lead over two-stream I3D equals the spread among its own window sizes (80.4 to 80.7%, Table 2)".
   - Evidence: these are three different configurations, not repeated runs. For a proxy of the LRW run spread, SyncVSR's ±0.1 over three seeds [4] is the matched figure, and it is already used in verdict.json basis.
   - Fix: "a lead no larger than the differences between its own window settings (0.3 points, Table 2), with no repeated runs".

8. **Minor: the "ahead" basis under the strict rules.**
   - Text at fault: "ahead by design (Appendix), since both parts are absent from the 16 earlier decoders".
   - Evidence: rules.txt requires `ahead` to name its form of repetition. The design case rests on absence across 0/16 priors plus the memory-term search (34 matches, none earlier), which is acceptable under rule (a).
   - I found no counterexample. No pre-Nov-2019 LRW decoder with a memory module or a centre-window pathway turns up among the Weng 2019 (1903.09616), Weng & Kitani, Wang 2019, Zhang ICCV 2019, Courtney 2019 and Stafylakis texts. The ResNet-LSTM "frame removal" variant (CVIU V17) uses per-clip boundaries, not a fixed window.
   - Fix: add one clause stating the basis is design absence over 16 priors and the memory-term search, not a result.

9. **Minor: process notes and an off-topic reference in the JSON and the reference list.**
   - Text at fault (refs.json / <slug>.json notes): "Read for this topic table", "read for the region-of-interest topic", "the LipNet the target credits to Chung and Zisserman", "cited by the target as an ECCV paper titled 'Lip reading with CNNs'".
   - Ref [20], Angrick et al. 2019 (ECoG speech synthesis), is cited only as an "earlier read" of an LRW back-end topic table. It has nothing to do with the population.
   - Fix: replace the notes with neutral role labels ("Prior; LRW decoder"). Remove [20] (and any other non-LRW earlier reads) from the Appendix citation list and the references.

10. **Minor: the today's-best line should carry its training condition consistently.**
    - Text at fault: the Verdict says "today SyncVSR reaches 93.2% under the same test condition".
    - Evidence: 93.2 ± 0.1 is correct (SyncVSR Table 1, mean of three seeds, no word boundaries). It is the best no-boundary LRW figure among the checked works: Ma et al. 2022 reach 93.4% only as an ensemble with boundary indicators, and Transcription Alignment reaches 93.1%. But SyncVSR uses audio tokens as training targets, which the M06 section notes and the Verdict omits.
    - Fix: "today SyncVSR reaches 93.2% with no boundary input at test (audio-token targets in training) [4]".

## Checks that passed

- All quoted numbers are confirmed: 84.4, 84.1, 83.7, 80.4–80.7, 74.6, 10/5/30 epochs, 84.33 (15.67% error, N5), 85.2, 84.07, 81.52, 70.85/78.77, 85.3, 86.1/86.9, 93.2 ± 0.1.
- The DOIs checked resolve to the right titles and pages: SpotFast ICONIP 554-561, ICASSP 2018 4974-4978, Interspeech 2024-432 867-871, ICCV 2019 713-722, AAAI 36(1) 1174-1182, AVSP 2017-13.
- The [concurrent] labels for MS-TCN (Jan 2020) and DC-TCN (Sep 2020) and the [later] label for Kim 2022 are right.
- English only; no pipeline words before the Appendix; body about 6,900 characters (within 2,500–7,000).
- The state-of-the-art cells are "–" except M06.
- There is no M12 section, and M12 is raised only as a table note.
- linkedin.txt matches the review on every point: 84.4 vs 84.33, 85.2 with LRS2, 0 of 16 memory or fixed-window priors, 3.7 points with 35 more epochs, and no memory ablation. It carries findings 1 and 3: it presents the paper as ICONIP 2020 while describing v1, and it says "level with the best earlier matched result" without naming the condition.

Count: 10 findings (3 major, 7 minor).

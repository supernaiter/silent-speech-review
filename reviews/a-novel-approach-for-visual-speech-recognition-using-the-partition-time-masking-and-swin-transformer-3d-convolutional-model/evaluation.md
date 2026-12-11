Evaluator: a language model separate from the writer

# Evaluation: A Novel Approach for Visual Speech Recognition Using the Partition-Time Masking and Swin Transformer 3D Convolutional Model (doi-10.3390-s25082366)

Target version: the wiki source is the published Sensors 25(8):2366 article (Europe PMC JATS XML, PMC12031098, CC BY). That is the target itself. Tables 1-6 were taken from the XML.
Gate run by the evaluator: check_review.py gave 0 FAIL, 1 WARN (23 papers read besides the target, budget 8), body 6,903 characters.
No linkedin.txt exists in the work dir, so it was not checked.

Verified correct (no finding): every Table 1-3 value and difference quoted in M03/M06 (0.27, 0.07, 0.05, 0.03, 0.42, 0.31, 0.35, 0.65, 4.62, 0.18, 3.2). The quotes "significantly improves network performance more than the Time Masking method" (Sec. 4.2), "the highest output accuracy of each model" (Sec. 4.3), "surpassing the best existing recognition results" (Sec. 5) and "improves progressively" (Sec. 4.2). The RD/PD label conflict. The Table 1 vs Table 2 tick conflict. Table 3 ending at 91.9%/55.7%. Table 6's 5 of 10. Feng 55.7% (Bi-GRU). Ma 2022 at 92.8% single model, 93.4% ensemble, from scratch with word boundaries, and its 2.4-point drop without time masking (one block replaced by the mean frame). Li 2022 at 58.17% with word boundaries. SyncVSR at 95.0 ± 0.0 on LRW(WB) and 58.2 ± 0.0 on CAS-VSR-W1K. InfoSyncNet at 91.98/60.72 with WB. SwinLip at 59.41 vs a 55.16 ResNet-18 baseline, plus its own "first time" Swin claim. TD3Net at 91.41 ± 0.10 / 59.20 ± 0.11. Burchi uses one mask per second. All 11 DOIs and arXiv ids match their titles, venues and years (Crossref; the SyncVSR DOI resolves to ISCA, pp. 867-871).

## Findings

1. **Major: the word-boundary gain range is wrong, and the arithmetic that M03 and the Verdict rest on leaves out three of the seven with-boundary comparisons.**
   Text at fault (Verdict): "its gains with word boundaries are 0.03 to 0.07 points, inside a 0.1-point run spread". Also M03: "Only DC-TCN without boundaries (+0.42) and ST3D's Table 3 (+0.4) clear a 0.1-point spread". Also the slots.json M03 note "gains with word boundaries 0.03 to 0.07 points".
   Evidence: Table 1 ticks Word Boundary for both Bi-GRU/LRW1000 rows: 55.5% with time masking against 55.7% with RD, so +0.2 with boundaries. Table 3 is cumulative after "+Word Boundary", so PTM vs TM is +0.4 on LRW (91.5 to 91.9) and +0.3 on LRW-1000 (55.4 to 55.7), both with boundaries. The review never mentions the LRW-1000 +0.3. Across the seven with-boundary comparisons the deltas are −0.27, +0.07, +0.05, +0.03, +0.2, +0.4 and +0.3, so three of seven exceed 0.1.
   Fix: in the Verdict, write "with word boundaries its gains range from −0.27 to +0.4 points, one run each; the DC-TCN and MS-TCN gains (0.03 to 0.07) sit inside a 0.1-point spread, the Bi-GRU and ST3D gains (0.2 to 0.4) do not<!--calc-->". In M03, list Bi-GRU +0.2 and Table 3 LRW-1000 +0.3 among the gains that clear the spread. The `standard` verdict can stay, since the design argument (fixed-count multi-mask) carries it, but the numbers must be stated correctly.

2. **Major: the M12 section does not undo the named conclusion as worded.**
   Text at fault: "Gains of 0.03 to 0.07 points sit inside SyncVSR's ±0.1 [4], so the conclusion that Partition-Time Masking 'significantly improves network performance more than the Time Masking method' (Sec. 4.2) fails with word boundaries".
   Evidence: the review's own M03 section concedes the ST3D Table 3 +0.4 with boundaries, and Bi-GRU +0.2 is also with boundaries (finding 1). So "fails with word boundaries" contradicts the review. The spread cited is also not matched to the condition. SyncVSR's ±0.1 is its LRW column *without* word boundaries. Its LRW(WB) and CAS-VSR-W1K spreads are ±0.0. The matched with-boundary spread is TD3Net's ±0.10 (LRW) and ±0.11 (LRW-1000), and TD3Net is concurrent.
   Fix: narrow the claim to what holds. In the DC-TCN and MS-TCN comparisons with boundaries (Tables 1-2) the gain is 0.03-0.07 and turns into a 0.27 loss at the planned 80 epochs. "Significantly" rests on one run per cell with epochs chosen after seeing test results. Cite TD3Net's ±0.10 as the with-boundary spread and label it [concurrent]. If the section cannot undo a named conclusion after that narrowing, fold the selection point into M03 and drop the M12 section, as rule 10 requires.

3. **Major: the standing sentence uses two different conditions, and the prior/today labels are wrong for SyncVSR.**
   Text at fault (Verdict): "With word boundaries and benchmark data only, ... were below the best earlier results, 92.8% ... and 58.17% ..., and today trail 95.0% on LRW with audio-token targets [4] and 60.72% on LRW-1000 [5]". The M03 section and the Appendix make the same split.
   Evidence: SyncVSR (arXiv 2406.12233 v1, 2024-06-18) is a prior result, about ten months before the target's 2025-04-08. Its 95.0% on LRW(WB) and 58.2% on CAS-VSR-W1K were already public at the target's publication date. The review excludes it "at publication" because it trains with audio-token targets, then uses it as the "today" anchor. That compares the target with a different condition. It also implies a later result that is in fact a prior one. The M06 audit labels SyncVSR "concurrent" in `lrw1000_hunt`, which contradicts the review's "prior".
   Fix: pick one condition. (a) If the condition is visual-only training on benchmark data, SyncVSR goes out of both clauses. Today's matched LRW anchor then stays at Ma 2022's 92.8%, since no later matched result above it was found. The LRW-1000 anchor is InfoSyncNet's 60.72% [concurrent]. (b) If audio-token targets are allowed, the best prior at publication was 95.0% on LRW and 58.2% on LRW-1000, both SyncVSR. Write the sentence and verdict.json `standing` (prior_best / today) to match, and correct the audit label.

4. **Minor: the short line overstates the front-end result.**
   Text at fault (verdict.json `short`): "shows no gain over ResNet-18 front ends".
   Evidence: the paper has no matched ResNet-18 run, so the comparison is missing rather than negative. The concurrent SwinLip shows a matched gain (59.41 against 55.16 on LRW-1000).
   Fix: "no matched comparison shows a gain over a ResNet-18 front end".

5. **Minor: the transformer-front-end count misses a prior LRW decoder. The windowed-attention novelty claim does hold.**
   Text at fault (M06 and Appendix): "a transformer front end in one, 3DCvT [6]" and "transformer front end 1 of 64".
   Evidence: Arakane & Saitoh, "Efficient DNN Model for Word Lip-Reading", *Algorithms* 16(6):269, 2023, doi:10.3390/a16060269. It is a prior word-level LRW decoder that tests a ViT per-frame front end with MS-TCN (83.8%) and a ViViT model (72.4%). It is not in the collection. It uses no windowed attention, so "windowed attention in none" survives. Web searches for Swin or video-Swin lip reading before 2025-04 (word-level LRW/LRW-1000 and sentence-level VSR) found no prior Swin lip-reading decoder. SwinLip (SSRN 2024-12, [concurrent]) states it is "the first time" a Swin Transformer has been used for lip reading, and FA-GAN (2024) is synthesis. The M06 `ahead` (by design, against prior work, on two benchmarks and three sizes) stands.
   Fix: change the count to two transformer front ends among 65 prior decoders (3DCvT; Arakane & Saitoh 2023). Add the paper as a reference, or state it in the Appendix as an included decoder with no record in the collection.

6. **Minor: the multi-mask count includes a study the inclusion rule excludes.**
   Text at fault (Appendix M03): "video time masking used in 5 of 56, several masks per clip in 1 of 56 [[10]]". Also M03: "one per second [10]".
   Evidence: Burchi & Timofte (AVEC) use LRW only to pre-train the visual encoder ("We first pre-train the visual encoder on the LRW dataset ... front-end weights are then used as initialization"). They report no LRW top-1 accuracy, and their masking is described for LRS2/LRS3 training. The review's own rule excludes "sentence-level systems using LRW only for pre-training".
   Fix: mark [10] as outside the population, as already done for [11]. Recount to 4 of 55 using video time masking and 0 with several masks per clip, and adjust "No video time masking in 51 of 56" and the denominators in M06/M12 to match. The design point (multi-mask masking predates PTM) still stands on [10] and [11].

7. **Minor: the overclaim bullet leaves out the strongest piece of evidence, a result the target cites itself.**
   Text at fault: "'surpassing the best existing recognition results' on LRW-1000 (Sec. 5): 58.17% [3] and 58.2% [4] came earlier."
   Evidence: the target cites 3DCvT as its ref. [46] (Sec. 2) but leaves it out of Table 4. The M06 audit's `lrw1000_hunt` records 57.5% on LRW-1000 for 3DCvT, which is above 56.1%.
   Fix: after checking 3DCvT's table, add "including 3DCvT's 57.5%, which the authors cite (ref. 46) but leave out of Table 4 [6]".

8. **Minor: pipeline wording before the Appendix.**
   Text at fault: "45 of 56 earlier LRW and LRW-1000 word-level decoders with source text (Appendix)", "51 of 56 earlier decoders with source text", "55 of 56 earlier decoders with source text".
   Evidence: rule 8 asks for counts in plain words before the Appendix, and "source text" is a collection term.
   Fix: "45 of the 56 earlier ... decoders whose papers could be checked (Appendix)", or simply "45 of 56 (Appendix)".

9. **Minor: audit timing labels disagree with the review.**
   Text at fault (M06 audit `lrw1000_hunt`): `"later": {"arxiv-2508.02460": ..., "arxiv-2506.16073": ...}` and `"concurrent": {"arxiv-2406.12233": ...}`.
   Evidence: with the ±6-month window around 2025-04-08, InfoSyncNet (2025-06-30) and TD3Net (2025-06-19) are concurrent, as the review says, and SyncVSR (2024-06-18) is prior.
   Fix: correct the labels under a slug-suffixed key (the published key is append-only).

Count: 9 findings (3 major, 6 minor).

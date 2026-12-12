Evaluator: a language model separate from the writer

# Evaluation: Conformers are All You Need for Visual Speech Recognition (arxiv-2302.10915)

Date: 2026-12-12. Work dir: /home/user/lw/conformers-are-all-you-need-for-visual-speech-recognition/ (local fallback for the mount work dir).
Sources checked: the wiki source text of the target (arXiv v2, 2023-12) and the arXiv v1 abstract page (submitted 2023-02-17; it already reports 12.8%); the wiki source texts of Serdyuk et al. 2022 (arxiv-2201.10439), Ma et al. 2022 (arxiv-2202.13084), Haliassos et al. 2026 (arxiv-2602.19316), Yeo et al. 2026 (arxiv-2605.28456), Auto-AVSR (arxiv-2303.14307), SynthVSR (arxiv-2303.17200), Chang et al. TMLR (arxiv-2312.10088), and the LRS3 tables of three later papers (arxiv-2409.12319, arxiv-2502.05766, arxiv-2510.22961). I checked 15 DOIs against Crossref.

## What holds

- Standing at publication: the 12.8% visual-only LRS3 WER without an external LM was lower than every prior result. The best prior was Serdyuk et al. 2022 at 17.0% (arxiv-2201.10439 Table 1, first public 2022-01, which is prior). The v1 numbers are the same as v2.
- "Today": Yeo et al. 2026 Table 1 lists Chang et al. (2024) at 12.8% as the lowest LRS3 entry. The three later LRS3 tables I checked (Cappellazzo 2024, Zhang 2025, Zhang 2025b) also list 12.8% and nothing lower. Haliassos et al. 2026 report 17.6% for USR 2.0 with public data and no LM, as the review says.
- 12 of 14: the audit has a per-study front-end label for each of the 14 included prior LRS3 visual-only systems with text (9 + 3 + 2). Ren et al. 2021 has no text and is reported as excluded from the count. This is a design count with a denominator, not keyword matches. Known-item recall is 7 of 7 against the target's Table 2.
- Ma et al. 2022 report 32.1 ± 0.3 over ten runs on LRS3 (Table 2). u-HuBERT reports five fine-tuning runs.
- Quotes from the abstract and §5.1 match the source. Table 1 and Table 2 values match (1.9k/s vs 4.2k/s, 0.31B vs 0.57B, 90K vs 100K, 0.9% AV, DER 15.6/18.4).
- All 15 DOIs checked resolve to the stated titles, venues and pages. The body is within 2,500–7,000 characters by the gate's count. I found no banned or pipeline words before the Appendix.

## Findings

1. **Major. The M06 `ahead` rests on a "same recipe" that is not the same.**
   - Text at fault: "Ahead on result: against the best prior system under the same task and recipe (YouTube pre-training, LRS3 fine-tuning, RNN-T, no external language model), 12.8% against 17.0% is a 4.2-point gap". verdict.json `standing.basis` has the same problem: "Same task, test set and decoder family; the prior best used 90k instead of 100k hours".
   - Evidence: in Serdyuk et al. 2022 the 17.0% comes from the lip-reading Table 1 (§4.1). LRS3 fine-tuning is described only in §4.4, "Audio-Visual Recognition on LRS3-TED and Fine-Tuning", for the A/V results in Table 3. Their own conclusion notes "a caveat that we use a different training set". So beyond the 90k vs 100k hours and the 0.31B vs 0.57B models that the Verdict already names, the two sides also differ in LRS3 fine-tuning and in training length. The target's 13.2% reproduction ran 18 days, and the original ViT training length is not given. Rule (b) needs a matched condition, and the review's own Verdict sentence ("also adds 10k private hours and nearly doubles the encoder") contradicts the "same recipe" sentence.
   - Fix: keep `ahead`, but give the basis that is actually supported:
     - (a) design: 0 of 14 earlier LRS3 visual-only systems feed each frame through a single linear projection (Appendix);
     - plus the matched efficiency result from Table 1 (same RNN-T decoder, same TPU hardware and compiler settings: 4.2k vs 1.9k examples/s at similar memory).
     
     State that the 4.2-point WER gap is confounded by data, model size, LRS3 fine-tuning and training length. Add the fine-tuning difference to `standing.basis` and to "Where the claims outrun the evidence".

2. **Major. The 12.8% vs 13.2% comparison is called "matched", and the M12 section says the abstract's WER claim "does not" stand.**
   - Text at fault (M12): "At matched, long training the difference to the ViT Conformer is 0.4 points … The efficiency claim stands; the WER claim against ViT does not." Verdict: "the remaining 0.4-point gap to the long-trained ViT is the paper's only matched WER comparison".
   - Evidence: §5.1 gives the ViT 18 days of training and the LP Conformer 8 days. That is not matched training. The paper also does not say that data or fine-tuning were the same, which is why the review's own question 2 asks. The authors already concede the point themselves (§5.1): they hypothesise "the performance gains come primarily from the increased training efficiency" and call 13.2% "comparable to the 12.8% result". The abstract's "improved WER performance" is literally true against the published 17.0%. What it does not establish is that the front end improves WER at equal training.
   - On the noise argument: with a 0.3-point run SD on each side, the difference of two one-run values has an SD of about 0.42 points<!--calc-->. That SD is borrowed from a different 32%-WER system with an LM (Ma et al. 2022, Table 2). So 0.4 points is within noise, and the right word is "not established", not "does not stand".
   - Fix: drop "matched" in both places. Write it as: "Against the authors' own ViT reproduction, trained 18 rather than 8 days, the gap is 0.4 points, one run each, within the spread expected from two runs<!--calc-->; the abstract's attribution of improved WER to the front end is therefore not established, as the authors' own §5.1 hypothesis already implies." Credit §5.1 explicitly. Keep the M12 section only if it still names this conclusion.

3. **Major. The changed component's size is described wrongly.**
   - Text at fault: "The paper replaces the front end with a 3072x512 linear projection of a 64x64 frame".
   - Evidence: 3072 = 32x32x3<!--calc-->, the AVSR input. The 3072x512 projection is the one profiled in §3.1. For VSR the frame is downsampled to 64x64x3 (§2.1), which is 12,288 inputs, and goes to a 1024-dimensional Conformer (§5). The projection used for the 12.8% result therefore cannot be 3072x512.
   - Fix: "a single linear projection of each 64x64x3 frame (12,288 inputs) into the 1024-dimensional Conformer (§2.1, §5); the 3072x512 projection profiled in §3.1 is the 32x32 AVSR variant".

4. **Minor. The parameter counts are model totals, not encoder sizes.**
   - Text at fault: "nearly doubles the encoder (Tables 1-2)" and "in front of a 0.57B-parameter encoder".
   - Evidence: Table 1 "#PARAMS" is for the whole model (front end, Conformer and RNN-T decoder).
   - Fix: "nearly doubles the model (0.31B to 0.57B parameters, Table 1)" and "in front of a 16-layer 1024-dimensional Conformer, 0.57B parameters for the whole model".

5. **Minor. "adds 10k private hours" is a guess about how the data sets relate.**
   - Evidence: Table 2 gives 90K for ViT 3D and 100K for the LP Conformer. The paper does not say whether the 100k set contains the 90k set. The review's own question 1 asks which version of the YouTube set was used.
   - Fix: "uses 100k rather than 90k hours of private YouTube data".

6. **Minor. The concurrent public-data results are mislabelled for LM use.**
   - Text at fault: "the [concurrent] public-data bests were 16.9% with a language model [13] and 19.1% [14]".
   - Evidence: Auto-AVSR's visual-only models "are incorporated with a transformer-based language model" (arxiv-2303.14307 §3), so 19.1% also uses an LM. SynthVSR reports 18.2% without an LM (arxiv-2303.17200 §4.6).
   - Fix: "16.9% [13] and 19.1% [14], both with a language model; without one, SynthVSR reaches 18.2% [13]".

7. **Minor. The VGG Conformer [5] is probably mislabelled as [concurrent].**
   - Text at fault: the Verdict, "Where the claims outrun" and Ref 5 all say "[concurrent] VGG Conformer", and Ref 5's note says "arXiv posting 2023-12".
   - Evidence: the paper is stamped "Published in Transactions on Machine Learning Research (08/2022)" (arxiv-2312.10088 page 1). TMLR submissions are public on OpenReview (fXorxxbDvO) before acceptance. The target is 2023-02-17, so the first public date is at or before the ±6-month boundary and most likely before it. The target itself cites it as prior work ([1], Table 2). The arXiv date of 2023-12 has no bearing on the label.
   - Fix: label it prior, with first public at or before 2022-08 (TMLR). The point stands unchanged: the 0.9% AV "state of the art" ties a prior result from the same group.

8. **Minor. The 0.3-point run spread is applied to a different operating point without saying so.**
   - Text at fault: "fourteen times the 0.3-point standard deviation Ma et al. measured over ten LRS3 runs [9]".
   - Evidence: the ±0.3 is for a 32.1% WER system decoded with an LM (Ma et al. 2022, Table 2), not a 13–17% RNN-T system.
   - Fix: add "(measured at 32% WER)". The conclusion is unaffected, because the 4.2-point gap is far larger.

9. **Minor. The Appendix lists earlier reads that are off topic for this population.**
   - Text at fault: "Earlier reads of this topic table: [17] … [24], [11], [8]".
   - Evidence: these include two ultrasound-to-speech papers ([19] Ultra2Speech, [20] Csapó 2017) and three word-level or GRID works ([17] LipNet, [18] Stafylakis 2017, [22] LRW-1000). None is an LRS3 visual-only system, so none is in the 14-study population, yet each adds a reference to this review. The phrase also reads as a process note.
   - Fix: drop that sentence and the references it alone brings in, or keep only [11] and [8], which are in the population.

10. **Minor. Ref 12's note wrongly describes [12] as a version of [2].**
    - Text at fault: Ref 12 note, "workshop version of the ViT front end".
    - Evidence: ASRU 2021 "32x32x8 Voxels" (25.9%-class transformer encoder results) and Interspeech 2022 (17.0% with a Conformer) are two separate earlier papers. The Appendix rightly counts them as 2 of the 14 studies, and the note contradicts that.
    - Fix: "Prior; same group; earlier ViT voxel front end (ASRU 2021)".

11. **Minor. `short` overgeneralises the "today" claim.**
    - Text at fault: "still the lowest in 2026".
    - Evidence: the support is one 2026 comparison table [3], plus three later tables I checked that agree. That is fine as evidence, but the body words it more carefully ("a 2026 comparison table still lists it as the lowest").
    - Fix: "still the lowest in recent comparison tables (2026)", or keep the wording and cite more than one later table in the body.

Count: 11 findings (3 major, 8 minor).

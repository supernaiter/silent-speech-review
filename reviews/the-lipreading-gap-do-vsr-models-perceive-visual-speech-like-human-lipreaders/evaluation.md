Evaluator: a language model separate from the writer

# Evaluation: The Lipreading Gap (arxiv-2606-07435-lipgap)

Scope: the review .md, verdict.json, slots.json, the review JSON, extra.json, the M12 audit, and linkedin.txt. Each one was checked against the target text (arXiv v1, wiki source/text.txt), Hilder 2009, Fernandez-Lopez 2017, Ma & Leijon 2009, Krason 2023/2024 and Lin & Harte 2025, along with Crossref and the arXiv API.

Confirmed correct:
- Every Table 3, 5 and 6 number used. Specifically: WER 0.65/0.83, HAS 0.17-0.37, HHAS 0.74, 41% vs 17% at K=3, 94% at full phonemes, mean |rho| 0.35/0.22, and MaFI correlations 0.27-0.29 vs 0.83-0.88.
- The Hilder 2009 numbers: 60 words, 19 viewers, 3.75%/18.42%, and 80.27/91.6 vs 31.6/35.4.
- The Fernandez-Lopez numbers: 44%/20% and 52.20/51.25.
- Lin & Harte's 593 overlapping LRS2 words.
- The "cited as §4.1; it is §4.2" error, which is real (text: "as seen in 4.1").
- The Auto-AVSR S/L hours (1,759/3,291).
- Both MaFI points: it comes from two actresses, and lexical frequency affects MaFI (Krason, Part 1 discussion).

Standing: no stronger matched prior, concurrent or later result was found. I searched the collection for MaFI/informativeness (17 folders, none an item-level human-VSR comparison) and ran a web search for VSR-human item-level agreement (only the target). The "first of its kind" standing holds.

Citations: all DOIs and arXiv ids match their titles. Interspeech 2026-2498 is Jain & Harte, pp. 3217-3226. FG.2017.34, s13428-023-02216-z (vol. 56(5) 4786-4801, online 2023), ICASSP49660.2025.10888423 and Interspeech.2019-1669 (pp. 4135-4139) all resolve correctly. The arXiv first-public dates confirm the prior labels: 2412.17129 is 2024-12-22, 1704.08028 is 2017-04-26, 1807.05162 is 2018-07-13 and 2606.07435 is 2026-06-05.

## Findings

1. **major: the "half the ceiling" comparison is not like-for-like.** The review adopts it in the Verdict, M12, `short` and linkedin.txt.
   - Text at fault: "its rank agreement with them is 0.37 against a human split-half ceiling of 0.74 (Table 6)"; "all four checkpoints lie between 0.17 and 0.37 (Table 6), at most half the ceiling<!--calc-->"; short: "agreement is half the human ceiling".
   - Evidence: HHAS is the Spearman-Brown-corrected correlation between two half-panel means (§6, lines 764-770), which estimates the reliability of the full-panel mean. HAS correlates one binary correct/incorrect per word with that mean, uncorrected (§6, lines 773-776). These are different protocols.
   - First consequence: the highest correlation a noise-free predictor could reach with the panel mean is about sqrt(0.74) ≈ 0.86, not 0.74. This makes 0.37 about 43% of the attainable value.
   - Second consequence: a binary model output against a proportion is further capped by ties.
   - The authors make the "about half" claim themselves (§6: "captures only about half of the word-level rank-order consistency"). The review repeats it as its own finding instead of testing it, although rules.txt forbids comparing across protocols as if like-for-like.
   - Fix: credit "about half" to the authors (§6) and add a bullet under "Where the claims outrun the evidence". The bullet should say that HHAS and HAS are on different footings and that the like-for-like human baseline is a single participant's binary correctness against the rest of the panel. Recompute or drop "at most half" in the Verdict and `short`. Add this baseline to "What the field needs next" and to the questions.

2. **major: the wrong human score is used for the phoneme argument.**
   - Text at fault: "Humans with a viseme score of 0.53 (Table 3) seldom hold three correct phonemes<!--calc-->".
   - Evidence: Table 3 gives human PS 0.71. VS 0.53 is the viseme score, not phonemes. Both are edit-distance similarity scores, not the first three phonemes being correct. Even if phonemes were independent, 0.71³ ≈ 0.36, which is not "seldom". The arithmetic behind the marker does not support the sentence.
   - Fix: "Human phoneme score is 0.71 (Table 3), and no figure gives how often a human guess begins with the first three correct phonemes. The baseline's 41% is therefore compared with a condition humans may not reach, not with what VSR models use." Alternatively, drop the sentence. The main point, that the baseline is handed ground-truth prefixes (§4.1), stands without it.

3. **minor: the authors' own "first" claim is not credited, and the borrowed measure is not named.**
   - Text at fault: "The paper [1] is the first to measure word-by-word agreement ..." (Verdict); "ahead by design" (M12).
   - Evidence: §1 already claims "the first detailed quantitative analysis of human-machine alignment [38] in VSR" and "No prior research has systematically compared human and state-of-the-art transformer-based models directly." HAS is taken from [52], and error consistency from vision (Geirhos 2020, target ref [5]).
   - The `ahead` verdict stands: it is a first for lipreading, and the Appendix count is 0 of 6.
   - Fix: "The authors' claim to the first quantitative human-machine alignment analysis in VSR (§1) holds against the six earlier same-item comparisons (Appendix); the agreement score itself comes from vision [5, 52 of the target]."

4. **minor: two human-machine priors in the target's reference list are not named.**
   - Text at fault: Appendix, "Works the target cites: 33 lip-reading or AVSR works in the collection; 3 included ...".
   - Evidence: target refs [19] Benoit et al. 1996, "Which components of the face do humans and machines best speechread?", and [21] Lan, Harvey & Theobald, ICASSP 2012, "Insights into machine lip reading". The target cites both as human-machine comparisons (§1: "comparative analyses between humans and VSR systems remain limited [16, 17, 18, 19]"). Neither is in the collection, and the review gives neither an include/exclude decision. Benoit 1996 is a same-stimulus human-machine speechreading comparison, aggregate as far as known. Adding it makes the denominator 7, and the verdict does not change.
   - Fix: name both as cited by the target, with a decision. If Benoit is included, report 7 prior same-item comparisons, 0 of them item-level.

5. **minor: Fernandez-Lopez 2017 is overstated as like-for-like and as purely aggregate.**
   - Text at fault: "sentences, where humans decoded 44% of words against 20% for the system at near-level phoneme rates, 52.20% against 51.25%"; "all six earlier studies ... compare aggregate accuracy".
   - Evidence, phoneme rates: arXiv 1704.08028 §IV.D says system phoneme accuracy "is computed at frame level", so the two phoneme rates are not one measure.
   - Evidence, disaggregation: Fig. 6 plots human and system rates per speaker side by side. That is a disaggregated, though not correlated, comparison, and the closest precedent to item-level agreement.
   - Fix: "at phoneme rates of 52.20% and 51.25%, the system's computed per frame [5]". Then add one clause: "[5] also plots both per speaker (Fig. 6) but computes no agreement."

6. **minor: the §7 scaling claim is rebutted with a different measure than the one it rests on.**
   - Text at fault: "'VSR models trained on larger datasets show greater divergence' (§7) conflicts with Table 6: HAS rises from Auto-AVSR-Small (0.30) to Large (0.37)".
   - Evidence: the §7 statement describes the easy/hard MaFI correlation patterns (Fig. 3, lines 1040-1052). The §5.1 statement that "training data volume primarily shapes ..." is about viseme accuracy. HAS is a third measure. Table 6 MaFI correlations for Large and Small are equal (VS 0.29 vs 0.30, PS 0.27 vs 0.27).
   - Fix: "... conflicts with Table 6, where the only data-only pair has higher HAS with more data (0.30 to 0.37) and equal MaFI correlations (0.29-0.30); the claim rests on the clarity-split patterns of Fig. 3 alone."

7. **minor: an authors' caveat is presented as the review's finding.**
   - Text at fault: "Models decode free text for one-word clips (VSP-LLM WER 1.98, Table 3) while humans typed one guess, so WER mixes insertions with recognition."
   - Evidence: §3 says "VSP-LLM's WER > 1.0 reflects a tendency to generate multi-word outputs for single-word inputs", and §8 repeats it.
   - Fix: credit the observation to the authors (§3). Keep as the review's own point only that no system was constrained to one word, which bears on M07.

8. **minor: `<!--calc-->` is misused.**
   - Text at fault: "...should be set against a held-out half of the panel<!--calc-->". The finding 2 sentence also carries the marker.
   - Evidence: neither sentence contains the review's own arithmetic, so the marker hides unchecked claims from the number gate.
   - Fix: remove the marker from non-arithmetic sentences.

9. **minor: a process note in the JSON and empty `en` fields.**
   - Text at fault: verification_status "Independent evaluation pending." (in the review JSON and extra.json); `en.task`, `vocabulary`, `key_result` and `limitations` are empty; `speaker`, `session` and `mode` are "Not stated".
   - Evidence: the "pending" line is process narration (rules.txt). The paper does state what these fields need: two speakers via MaFI (Krason), a 2,189-word isolated-word vocabulary, and an offline evaluation.
   - Fix: delete the pending line after triage and fill the `en` fields from notes.

10. **minor: the body is at the length cap.**
    - Evidence: the Verdict-to-Appendix span is 7,029 characters with comments and 6,985 without. Rule 11 says the cap is not a target, and a gate that counts comments would fail.
    - Fix: trim about 400 characters. For example, merge the §5.3 bullet into the frequency bullet, or shorten the Shillingford sentence in M12.

11. **minor: the "none of six" design count partly rests on works this review did not examine.**
    - Text at fault: Appendix, "Papers read in full: [2], [5], [4], [3], [7]; state of the art at the matching passage: [6]".
    - Evidence: LipNet (1611.01599) and Chung 2017 (1611.05358) are two of the six behind "item-level human-machine correlation 0". They appear only through topic-table entries written for other reviews.
    - Fix: check their human-comparison passages (LipNet §4.2-4.3; Chung Table 5) and list them as read at the matching passage.

12. **minor: linkedin.txt overstates two points.**
    - Text at fault: "its word-by-word agreement with humans is 0.37, half the human split-half ceiling of 0.74"; "That agreement measure is new."
    - Evidence: see findings 1 and 3. The measure is new to lipreading, borrowed from vision.
    - Fix: "0.37, against 0.74 for agreement between two halves of the human panel (not a like-for-like ceiling)" and "That measure is new to lipreading."
    - Everything else in linkedin.txt matches the review and the paper: 2,189 words, four checkpoints, WER 0.65 vs 0.83, six studies from 2009-2018, the ground-truth phoneme prefix, 0.35 vs 0.22, the shared-guesses circularity, and the 2009 HMM result on visemes.

Count: 12 findings (2 major, 10 minor).

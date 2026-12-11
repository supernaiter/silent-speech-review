Evaluator: a language model separate from the writer

Evaluation of margin-regularized-structured-semantic-alignment-for-brain-language-correspondence (target arXiv:2608.16975v1, first public 2026-08-17). Date 2026-12-11.
Sources checked: target text (wiki papers/arxiv-2608.16975/source/sc_text.txt, Table 1, Secs. 1-3.4); d'Ascoli et al. 2025 (pmc-12658044-worddec text: Methods "D-SigLIP", "Accuracy", Introduction); HDND arXiv:2609.24095 (v2 text: Sec. 4.3, Sec. 5.1, Table 2, Table A1; arXiv v1 dated 21 Sep 2026); Neuro2Semantic (isca-shams25_interspeech, Sec. 2.1.1); Jayalath et al. 2025 (Sec. 4, evaluation definition); arXiv abstract pages for refs 3, 6-9, 11; DOIs of refs 2, 4, 5, 6 resolved against the DOI agency.

Verified as correct: every Table 1 value quoted (48.0/48.9, 17.2/17.3, 8.2/10.3, CLIP 4.4 vs 2.3 and 3.2 vs 1.2 top-1); "slightly but consistently" (Sec. 3.2); δ and λ absent; 15-word RSA on SchoffelenRead (Fig. 4(b)); D-SigLIP in its source discards repeated words and rejects all-pairs positives for class imbalance (the target's Sec. 1 even expands it as "duplicated SigLIP", the source as "Deduplicated SigLIP"); Neuro2Semantic quote; HDND Table A1 values 47.19±0.93, 30.19±0.79, 38.07±0.97, 24.67±0.59, 10.78±0.44; prior/[concurrent] labels (HDND v1 2026-09-21 is concurrent; all eight priors are before 2026-02); Neuro2Semantic DOI 10.21437/Interspeech.2025-1010 (correct; the wiki manifest's 2025-2380 is the wrong one); ICASSP 2024 pages 2190-2194; Nat. Mach. Intell. 5, 1097-1107; McGuire at SIGIR '25 (stated on the paper's first page). Body length 6,888 characters before the Appendix; no Japanese; no banned pipeline words before the Appendix.

## Findings

1. **Major — standing is mis-anchored and mislabelled.**
   Text at fault: Verdict sentence 1, "the best figure on these data today is 47.19% participant-averaged balanced top-10 from a [concurrent] decoder [3], a scorer the paper does not say it shares"; verdict.json `standing.at_publication: "level with the best"`, `prior_best: "48.0%, the paper's own run of the D-SigLIP loss"`.
   Evidence: (a) The best prior published result on this task is d'Ascoli et al.'s own pipeline, "up to 37% top-10 accuracy with a retrieval set of 250 words" (Introduction; balanced top-10, Methods "Accuracy"), already in notes.json as d3 but never used; HDND's matched reimplementation of that pipeline gives 38.07% balanced on Armeni (Table A1). A rerun inside the target is not a prior result. (b) 47.19% is below the target's 48.9%, so calling it "the best figure today" while the target reports a higher number is self-contradictory unless the scorers differ, in which case the honest label is "no shared measure", not "level with the best". (c) The review misses the most telling cross-paper fact: the target's own D-SigLIP baseline on Armeni (48.0%) sits about 10 points above the published pipeline at 37-38% balanced, and about 16 points above HDND's token-micro score for the same pipeline (32.10%, HDND Table 2), while on SchoffelenRead the target's baseline sits far below. Baselines that are too strong on one dataset and too weak on the other point to a different scorer, split or candidate set, not just a weak reimplementation.
   Fix: set `at_publication` to "no shared measure"; `prior_best` = d'Ascoli 2025, up to 37% balanced top-10 among 250 words [2] (HDND's matched rerun 38.07% on Armeni [3]); rewrite Verdict sentence 1 as: the paper reports 48.9% top-10 among 250 words on Armeni against 48.0% for its own D-SigLIP run; the published D-SigLIP pipeline reaches 37-38% balanced (32.10% unbalanced in [3]) and the best [concurrent] figure is 47.19% balanced [3]; with the scorer and split unstated, the target's numbers cannot be placed on that scale. Add the Armeni-baseline-too-high point to "Where the claims outrun the evidence" and to the Questions (split, scorer).

2. **Major — the balancing argument has the direction wrong.**
   Text at fault: M02 section, "Balancing gives rare words the weight of frequent ones, which lowers top-k, so the scorer does not explain a baseline at a third of that value<!--calc-->."; also verification_status.open_items ("rests on the direction of the balancing effect").
   Evidence: HDND reports both scorers for the same models and splits. Balanced (Table A1) vs token-micro (Table 2): Armeni BrainAI 38.07 vs 32.10, HDND 47.19 vs 40.85; Schoff-R BrainAI 24.67 vs 18.90, HDND 30.19 vs 24.20. Balanced top-10 is higher, not lower, on these data. The conclusion that the target's SchoffelenRead D-SigLIP baseline is weak still holds (8.2% vs 18.90% unbalanced, less than half), but the stated reason is false and "a third" is the wrong ratio under a like-for-like scorer.
   Fix: replace with: "Under either scorer the published pipeline is far above the target's 8.2%: 24.67% balanced and 18.90% unbalanced top-10 on the same reading data [3]<!--calc-->." Make the same change in the Verdict sentence 3 ("far below the 24.67%" -> "far below the 18.90% unbalanced and 24.67% balanced"), in `short`, and in linkedin.txt. Add notes entries for HDND Table 2 token-micro values.

3. **Major — the Armeni lead is compared with the wrong error term.**
   Text at fault: Verdict, "the Armeni lead is inside the participant-level error of comparable systems"; claims section, "The Armeni top-10 lead of 0.9 points is below the participant standard errors of 0.93 to 0.97 points that the [concurrent] benchmark reports for comparable systems on Armeni [3]<!--calc-->"; standing.basis.
   Evidence: HDND's ±0.93/±0.97 are SEMs of the absolute level across 3 participants for a different pipeline and a balanced scorer (Table A1, Sec. 4.3: "condition-level uncertainty is summarized across participants rather than across random initializations"). They are not the spread of a paired difference between two losses trained on the same participants, which is typically smaller. The comparison cannot show the 0.9-point lead is within noise; it is also 0.9 vs 0.93, a margin the review states as fact. The supportable position is simply that the target gives no spread, so a 0.9-point (1.9% relative<!--calc-->) lead is untested.
   Fix: delete the SEM comparison from the Verdict and from standing.basis; in the claims section write: "Table 1 gives one value per cell with no runs, seeds or test, so a 0.9-point Armeni lead (48.0% to 48.9%) is not shown to exceed run-to-run variation; the only published spread for this task is across participants (about ±1 point for 3 participants [3]), which is not a paired estimate."

4. **Minor — prior denominator drops decoders the target cites.**
   Text at fault: "none of the 8 earlier contrastive decoders from scalp EEG or MEG adds one (Appendix)"; Appendix "Cited by the target but not in the collection and not counted: Feng et al. 2023 and Wang et al. 2024 (contrastive EEG-to-text on ZuCo reading)".
   Evidence: both are contrastive brain-to-text decoders on perceived (read) language from scalp EEG and meet the inclusion rule; the writer lessons say known studies are not dropped for lack of source text but counted as having no source text. Neither is known to use a margin (Feng et al.'s curriculum contrastive learning is InfoNCE-based), so the conclusion is unchanged, but the denominator is.
   Fix: "none of the 10 earlier contrastive decoders from scalp EEG or MEG (8 with source text, 2 cited by the target without it) adds one (Appendix)", and update the Appendix counts; or state the narrower rule explicitly in the Appendix.

5. **Minor — State-of-the-art cell for M02 is not same-condition.**
   Text at fault: slots M02 `sota`: "47.19% balanced top-10, Armeni, 2026 [@li2026hdnd]".
   Evidence: the format rule allows a SOTA cell only for the same task and condition; the review itself says the scorer is not shared, and the value is [concurrent].
   Fix: either "–" or "47.19% balanced top-10, Armeni, 2026 [concurrent] [@li2026hdnd]; scorer differs" — prefer "–" given finding 1.

6. **Minor — table "Usual approach" cell renders a doubled count.**
   Text at fault: "Softmax contrastive (of 8) (5)".
   Fix: set `field` to "Softmax contrastive" so it renders "Softmax contrastive (5 of 8)" or "(5)", with the denominator in the Appendix.

7. **Minor — M12 `not_reported` beside a filled cell.**
   Text at fault: M12 row "Top-1, top-10, median rank | Balanced top-10 | – | not reported".
   Evidence: the metrics are reported; what is missing is the split, runs and balancing. The skill's frequent-error list warns against `not_reported` with a filled cell.
   Fix: choice cell "Top-1, top-10, median rank; split and runs not stated" so the verdict matches the cell.

8. **Minor — inference stated as fact about epoching.**
   Text at fault: "the examples are per-word retrievals from 3-s epochs locked to known word onsets (Sec. 3.1), so word order and length come from stimulus timing".
   Evidence: Sec. 3.1 says only "segmented into 3-second word-level epochs"; onset locking is the reviewer's reading (reasonable, as datasets give word timings).
   Fix: "the examples are per-word retrievals from 3-s word-level epochs (Sec. 3.1), which implies word onsets taken from the stimulus; word order and length therefore come from stimulus timing<!--calc-->."

9. **Minor — authors' wording characterised as a concession.**
   Text at fault: "which the authors concede by restricting their claim to top-10 and median rank (Sec. 3.2)".
   Evidence: Sec. 3.2 states "our method achieves the best Top 10 accuracy and median rank" for SchoffelenRead without mentioning top-1; the abstract still claims state of the art. Calling it a concession overstates.
   Fix: "Sec. 3.2 claims only the best top-10 and median rank on SchoffelenRead, while the abstract claims state of the art without that restriction."

10. **Minor — process note in JSON.**
    Text at fault: verification_status.reading: "Target read in full (arXiv v1 text layer, Table 1); figures not used for values. Priors read at the passage that defines their loss; ..."
    Evidence: rules forbid process notes in JSON fields other than open items that need follow-up.
    Fix: drop the `reading` entry or reduce it to the fixed version; keep open_items after correcting it per finding 2.

11. **Minor — linkedin.txt inherits findings 1-3.**
    Text at fault: "A concurrent benchmark puts the best decoder on these data at 47.19% balanced top-10, but the paper does not say whether its scorer is balanced." and "starts from a baseline far below the 24.67% that the published D-SigLIP pipeline reaches".
    Evidence: as findings 1-2; the post also omits that the target's Armeni baseline (48.0%) is far above the published pipeline (37-38% balanced), which is the stronger signal that the numbers are not comparable. "None of 8 earlier contrastive EEG/MEG decoders" also needs "scalp" and the corrected denominator (finding 4). Everything else in the post (authors, August 2026, margin precedent in Neuro2Semantic, D-SigLIP discards repeated words, encoder/split/runs missing) matches the review and the paper.
    Fix: "Where it stands: 48.0% to 48.9% top-10 among 250 words on Armeni MEG, against the authors' own D-SigLIP run, with no spread. The published D-SigLIP pipeline scores 37-38% there and 19-25% on the reading data, depending on the scorer; the paper's baselines are far above that on Armeni and far below on reading, so its numbers cannot be placed against published results." Update the reading-data bullet to "18.90% (unbalanced) to 24.67% (balanced)".

Count: 11 findings (3 major, 8 minor).

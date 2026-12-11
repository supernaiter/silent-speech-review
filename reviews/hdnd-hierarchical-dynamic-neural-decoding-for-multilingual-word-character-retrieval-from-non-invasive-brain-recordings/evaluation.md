Evaluator: a language model separate from the writer

# Evaluation: HDND (arXiv:2609.24095)

Scope checked: review .md, verdict.json (identical to slug copy), slots.json, slug.json/extra.json, both audits, claims.md, notes.json, plan.json, linkedin.txt. Sources: wiki papers/arxiv-2609.24095/source/text.txt (v2; notes record v1 headline values identical), d'Ascoli 2025 (pmc-12658044-word-meg), MEG-XL (arxiv-2602.02494), MD-SigLIP (arxiv-2608.16975), timing shortcuts (arxiv-2609.40359), MASD (arxiv-2506.12817). arXiv ids and first-public dates checked against the arXiv API; DOIs [2], [4], [6], [7], [10], [11] checked against Crossref (all match title, venue and year).

Verified correct: 47.19 / 38.07 / 9.12 (Table A1, Sec. 5.1); mean gain 4.09; LPPHK 0.23; base-output-only mean gain 2.80 of 4.09 and Armeni 6.29 (calc reproduced from Table A6 and Table A1); pyramid on top of base 0.62–2.83, mean 1.29; shuffled below base-output-only in all nine conditions; reading 4.31 vs listening 3.98; Table 2 Armeni 21.40 (+2.90), Gwilliams 18.09 vs 18.01; Gwilliams and LPPHK base-output-only gains 0.26 and −0.39; Nieuwland 21.31 vs 20.18; quotes from Sec. 3.4, 3.5, 4.2, 6.2, 6.4 and A.7 (frequency-weight exponent −0.25 in L_ret, so rare words are upweighted); d'Ascoli "up to 37% top-10 ... 250 words"; MD-SigLIP 48.9% (Table 1, scoring not stated as balanced); shortcuts 16.3 vs 17.6 on Armeni (Fig. 7); MASD 48 words read aloud, fastText targets. Prior/concurrent labels correct (MEG-XL 2026-02-02 prior; MD-SigLIP 2026-08-17 and shortcuts 2026-09-30 concurrent; DMF2Mel 2025-07, Jo 2024-05 prior). check_review.py: 0 FAIL, 1 WARN (read budget, 15 papers incl. reused table entries), body 6,973 characters. No Japanese, no banned words before the Appendix; `short` is 200 characters, no slot codes.

## Findings

1. **major. M02 precedent mischaracterised; the verdict's stated basis does not hold as written.**
   Text: Verdict "The character-form training term is standard: a 2025 MEG decoder already trained against character n-gram word vectors [4]"; M02 section "MASD trained MEG ... against fastText vectors built from character n-grams [4]: production, but the same target design."; linkedin.txt "a 2025 MEG decoder already trained against character n-gram word vectors".
   Evidence: MASD (arXiv:2506.12817, Sec. 4.4) uses fastText as one of "Two pretrained large language models, fastText [33] and BERT [34]" for its main text-modality target. Its vectors are corpus-trained distributional (semantic) embeddings enriched by subwords, used as the alignment target in place of BERT. HDND's form target is a fixed, seeded Gaussian projection of boundary-marked character n-grams (Sec. 3.5, Table A7), so it carries orthography only. It is also an auxiliary term next to the semantic target, not the main target. The authors cite fastText (Bojanowski [15]) themselves as the motivation (Sec. 6.3). So MASD is the nearest relative, not "the same target design". Within the declared population the Appendix count is 0 of 37.
   Fix: Rewrite as "The closest earlier design, MASD [4], aligned production MEG with fastText word vectors, which are subword-enriched semantic embeddings, as its main target; an auxiliary orthography-only target is new for perception decoders (0 of 37, Appendix)." Keep `standard` on the ground the review already gives: the term is never isolated, and inclusion is chosen on validation data, so its contribution is not shown (the rule "a novel component shown once is standard"). Say that explicitly. Update the Verdict sentence, the M02 section and linkedin.txt to match.

2. **minor. "beyond participant spread in nine conditions" is overstated.**
   Text: M06 "Verdict: ahead, by matched result beyond participant spread in nine conditions".
   Evidence: Table A1 gives LPPHK 11.95 ± 0.14 against 11.72 ± 0.16 (difference 0.23, under 2 SEM), and Nieuwland 20.18 ± 2.75 against 15.31 ± 1.05 (difference 4.87, under 2 SEM of HDND). The lead is in the same direction in all nine conditions and clearly beyond spread in several (Armeni, both Schoffelen, ChineseEEG2.0-L). Uncertainty is across participants, not seeds (Sec. 4.3: "summarized across participants rather than across random seeds").
   Fix: "ahead, by a matched result well beyond participant spread on Armeni, both Schoffelen conditions and ChineseEEG2.0-L, with the same direction in all nine conditions".

3. **minor. The M06 State of the art line names the wrong "strongest earlier alternative".**
   Text: "the strongest earlier alternative, long-context pretraining (2026), reaches 25.4% balanced top-10 among 250 words on Armeni under its own split [8]".
   Evidence: In the same MEG-XL table (Table 4, top-250, 100% data), BrainOmni reaches 26.8 ± 0.5 on Armeni, above MEG-XL's 25.4 ± 0.1.
   Fix: "the best other model in the long-context pretraining comparison reaches 26.8% (BrainOmni, as reported in [8]), MEG-XL itself 25.4%". Alternatively, drop the superlative.

4. **minor. Today's standing omits the concurrent reproductions of the backbone loss.**
   Text: Verdict "it is still the highest balanced value on this protocol; a [concurrent] 48.9% on Armeni is not stated as balanced [3]".
   Evidence: MD-SigLIP Table 1 also reports D-SigLIP (the loss of [2]) at 48.0% and SigLIP at 47.3% top-10 among the 250 most frequent words on Armeni. Preprocessing is the same (0.1–40 Hz, 50 Hz, 3-s word epochs). If that scoring were comparable, a plain rerun of the backbone loss would sit about 10 points above HDND's 38.07% rerun. This bears on how strong the matched baseline is. It does not affect the prior-only `ahead` verdict.
   Fix: Add half a sentence in the M06 section or in "Where the claims outrun the evidence": "[concurrent] reruns of the same loss reach 48.0% top-10 on Armeni without stated balancing [3], so the 38.07% rerun may understate the backbone."

5. **minor. The metric of the timing-shortcut numbers is not stated.**
   Text: Verdict "scores 17.6% from synthetic signals with no brain data on Armeni, against 16.3% from MEG [5]" (also linkedin.txt).
   Evidence: arXiv:2609.40359 Fig. 7 / App. A.4 reports balanced top-1 among the 50 most frequent words, on its own session split. Placed next to 47.19% top-10 of 250, the numbers invite a direct comparison.
   Fix: "... scores 17.6% balanced top-1 among 50 words from synthetic signals, against 16.3% from MEG [5]".

6. **minor. An inference is worded as fact.**
   Text: "Windows start at each word onset and last 3 s (Sec. 4.2), and the pyramid keeps 'coarse temporal order' (Sec. 3.4), so it sees when the following words begin."
   Evidence: The paper says the windows are 3 s from onset and that the pyramid preserves coarse order. That the pyramid bins encode the onsets of following words is the reviewer's inference. It is plausible from the window overlap but not shown.
   Fix: "so it can register when the following words begin<!--calc-->" or "which would let it register ...".

7. **minor. 42 candidates are left as "date unresolved" with no include/exclude decision.**
   Text: Appendix "Every candidate decided: include 37, [concurrent] 63, date unresolved 42, ...".
   Evidence: The M06 audit lists them with the reason "year 2026 without month". Several are perception decoders that could be prior if dated January–February 2026: Brain-CLIPLM EEG-to-text (doi:10.3389/fnins.2026.1899770), phoneme-level sentence reconstruction from MEG (doi:10.21203/rs.3.rs-9916752.v1), and decoding Chinese speech via EEG (doi:10.3389/fpsyg.2026.1833448 / PMC13453738). Writer lessons require checking the real date of year-only candidates, and an include/exclude decision for each.
   Fix: Resolve each month from the publisher page, decide include/exclude, and check any prior includes for the refinement design before keeping "0 of 37".

8. **minor. Process notes in the Appendix and JSON.**
   Text: Appendix "is not in the collection and not counted"; "read earlier for this topic"; extra.json verification_status.open_items "is not in the collection".
   Evidence: Writer lessons ban process notes in the Appendix and in JSON values.
   Fix: Appendix: "Wang et al. 2026, hierarchical decoding of perceived speech (IEEE TNSRE, first online 2026-04), is [concurrent] and excluded from the count." Replace "read earlier for this topic" with "also read: [6], [7], [10], [11]". In open_items, drop the collection sentence. (I could not confirm the 2026-04 date of this reference independently; the writer should keep the locator that dates it.)

9. **minor. The M12 usual-approach cell is unsupported.**
   Text: table row "M12 Evaluation | Balanced top-10, nine conditions | Balanced top-10".
   Evidence: The 37-study population is mostly text generators (14) and closed-set classifiers (13), which report BLEU/ROUGE or accuracy. Balanced top-10 is the protocol of [2] and of the 8 retrieval studies, not the field's default.
   Fix: Set the field to "Accuracy or text-overlap scores", or "Top-k retrieval (retrieval studies)", with matched null.

10. **minor. "hides" overstates what the abstract does.**
    Text: "The abstract's 'highest mean ... in eight of nine conditions' hides that the earlier contrastive decoder leads on Nieuwland reading EEG".
    Evidence: The abstract states "eight of nine" openly; it only does not name the exception.
    Fix: "does not name the exception: the earlier contrastive decoder leads on Nieuwland reading EEG (21.31% against 20.18%; Table A1)".

11. **minor. Incomplete bibliographic data for [4].**
    Text: Ref 4 "*Journal of Neural Engineering*, 2025."
    Evidence: The DOI resolves to J. Neural Eng. 22(6), 066014 (2025).
    Fix: Add "22(6), 066014" to refs.json and rebuild.

12. **minor. The table cells for count-carrying rows render badly.**
    Text: "Text tokens (of 37) (14)" (M02) and "Text generation (of 37) (14)" (M06).
    Evidence: `field` already embeds "(of 37)" and the renderer appends "(14)".
    Fix: Set `field` to "Text tokens" / "Text generation" and let n=37, matched=14 render the count. Alternatively, write the field as "Text tokens, 14 of 37".

Not findings: the standing (47.19 vs 38.07 rerun and 37% source value, still the highest balanced value) is like-for-like and correctly labelled. The M06 `ahead` holds against prior work under rule (b), with nine-dataset repetition, and the review credits the authors' own controls and caveats (Sec. 6.4 onsets). Recalibration, the Gwilliams/LPPHK inconsistency and the balanced versus word-macro gap are correct and well supported. linkedin.txt otherwise matches the review; it needs the change from finding 1 and should name the metric as in finding 5.

Count: 12 findings (1 major, 11 minor).

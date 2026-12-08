# Evaluator: a language model separate from the writer

Review: multiclass-covert-speech-classification-using-extreme-learning-machine (Pawar and Dhage, Biomedical Engineering Letters 10(2):217–226, online 2020-03-03).
Evaluated 2026-12-08 against the target source text, the named priors' source texts, the three topic audits, notes.json, slots/verdict/extra JSON and the gate output (check_review.py: 0 FAIL, 1 WARN read budget from reused tables; body 6,998 characters).

Severity: major = a published statement is wrong or misleads on a verdict; moderate = a position or comparison needs rewording or an added fact; minor = consistency, wording or schema.
Count: 2 major, 5 moderate, 9 minor (16 findings). A list of items checked and found correct closes the file.

Body budget: findings 2, 3 and 6 add about 330 characters. Cuts that pay for them: drop the M06 sentence "At the time, four covert phonemic structures reached 96.4% ... (§2)." (about 150 characters; the condition moves to the M05 table cell, finding 5), shorten the M12 state-of-the-art line to "Van Dyck and Van Hulle (2026) [later] tune inside outer training folds and test with permutations [6]." (about 40), drop "(Appendix)" after the ref. 22 clause in the Verdict and "e.g." clauses that repeat the Appendix (about 60), and replace the M05 "Two use language-area subsets ..." sentence as in finding 6 rather than adding a new one.

---

## 1. Major: verdict.short says "kernel ELM" was in 2 of 23 priors
- Location: `verdict.json` / `<slug>.verdict.json` `short` (also becomes `en.summary` in the row).
- Evidence: "M06 and M05 standard: kernel ELM was in 2 of 23 priors ...". The M06 audit `design_counts_prior` gives `elm_or_kernel_elm: 2, kernel_elm: 1`; Qureshi 2018 used "a sigmoid activation function-based extreme learning machine (ELM)" (Alsaleh 2019, Ch. 3, Sec. 3.5; notes c15). Only Min 2016 had kernel ELM. The body and the Appendix ("ELM 2 (kernel ELM 1)") are correct; the one-line summary is not.
- Fix: "ELM was in 2 of 23 priors (kernel ELM in 1)". Regenerate the row.

## 2. Major: the RBF-kernel SVM confound cites Min 2016 but leaves out its result, which ran in favour of kernel ELM
- Location: M06 section, "Without the RBF-kernel SVM of [[2]](#ref-2), the 8.50-point gain (21.6% relative) is not separated from the Gaussian kernel (inference)."; Verdict sentence on M06; "What the field needs next" M06 item.
- Evidence: Min et al. 2016 ran exactly this comparison: "In the cases of all subjects, the classification accuracies of ELM, ELM-L, and ELM-R are much better than those of SVM-R, which are approximately the chance level of 50%." (Results; ELM-R = RBF-kernel ELM; 10 × 10-fold cross-validation, pairwise vowel imagery). The review names [2] as the source of the missing control without saying that the only prior run of that control favoured kernel ELM. That is selective reporting on the confound at the centre of the M06 verdict. The confound still stands for this paper (no RBF-SVM here, a different task: four-class words against vowel pairs), but the reader must be told which way the prior evidence points.
- Fix: add a notes entry for the Min quote above and rewrite the sentence: "[2] ran it on vowel pairs, where the RBF-kernel SVM stayed near 50% chance and the ELM variants scored well above it. Here it is missing, so the 8.50-point gain (21.6% relative) is not separated from the Gaussian kernel (inference)." The added length is paid for by the cut proposed above.

## 3. Moderate: the oracle-selection lift is the largest of seven, and the Verdict implies it explains 47.92%
- Location: Verdict ("... the oracle selection that a later nested benchmark on four direction words separates from nested scores of 23.0% to 25.2% at 25.0% chance [6]"); M12 ("Oracle selection lifts CTNet on four direction words from 25.2% to 29.2% [6], 4.0 points without real decoding (inference)"); `verdict.position`.
- Evidence: Van Dyck and Van Hulle (2026), Table 4 (Supplementary Table 4), row "Nieto 2022", nCV/oracle: xDAWN 25.0/25.1, FB-CSP 23.7/23.3, FgMDM 24.1/25.6, PSD-RF 23.0/22.0, EEGNet 24.4/28.1, FBCNet 23.5/26.9, CTNet 25.2/29.2. The oracle minus nested difference runs from −1.0 to +4.0 points. CTNet's +4.0 is the maximum, and the shallow or kernel-like decoders closest to this paper's classifiers move by −1.0 to +1.5. Two more limits on the analogy: (a) Van Dyck's oracle picks one configuration per subject, while this paper reports one setting per algorithm for all subjects ("ELM (no. of hidden nodes L=78), kernel ELM (gaussian kernel spread sigma = 75)", §3), so it has fewer selection degrees of freedom; (b) the largest oracle score on that dataset (29.2%) is still about 19 points below 47.92%, so selection alone cannot account for the gap. The juxtaposition in the Verdict reads as if it could.
- Fix: M12: "On four direction words, oracle selection moves seven decoders by −1.0 to +4.0 points over nested selection [6] (inference): it inflates scores but cannot alone account for 47.92%." Verdict: keep the 23.0–25.2% nested benchmark as the condition-matched reference, but drop "the oracle selection that ... separates", or say "selection alone explains a few points at most [6]". Add a notes entry with the full Nieto 2022 row.

## 4. Moderate: "undescribed test folds" against the most direct reading of §3, and the M03 note states as fact what the body calls unstated
- Location: Verdict ("rests on undescribed test folds and settings chosen by the best cross-validated accuracy (§3)"); M12 ("Tenfold cross-validation is named only for tuning ... the scoring folds ... are not stated"); slots M03 note "Selection and scoring folds are not separated (§3)".
- Evidence: §3: "The tuning parameters were chosen using same computation platform and tenfold cross-validation ... We selected the best average cross-validated accuracy for each algorithm. Table 2 elaborates the multiclass classification accuracies for every subject using all these algorithms." Read straight, the reported accuracies are the best tenfold cross-validated accuracy over the tuning grid. In that case the scoring folds are the tuning folds, which is the selection problem the review raises, not an absence of folds. The body hedges ("not stated") while the M03 table note asserts "not separated". The two should match, and the claim should be stated as an inference.
- Fix: M12: "On the §3 wording, the reported accuracies are the best tenfold cross-validated accuracy over each grid, so selection and scoring share folds (inference); fold construction, session use and per-subject training are not stated (§2, §3)." M03 note: "No scoring folds separate from tuning are described (§3); see M12." Verdict: "rests on settings chosen by the best cross-validated accuracy, on the same folds as far as §3 states".

## 5. Moderate: the M05 state of the art is an earlier ranking finding, its table cell drops the block-design condition, and its year disagrees with the References
- Location: M05 "**State of the art:**" paragraph; slots M05 `sota` "Data-driven ranking, 64 ch, four classes, 96.4% (2018) [@jahangiri2018relative]"; reference 4 dated 2019.
- Evidence: (a) Jahangiri and Sepulveda is prior work (online 2018-12-18; issue 43(2), 2019-02). It reports a feature-ranking result, not a comparison of an electrode subset against the whole head. The rules require a state-of-the-art line to give a result on the slot's own step with its deciding conditions, and later work where it exists. (b) The 96.4% comes from "4 recording runs for a participant, each containing 30 trials of only one class" (Methods). The review discounts that design in M06 ("a block design the paper avoids"), yet the M05 table cell sets 96.4% beside the target's 47.92% with no condition. (c) The text and table say "(2018)" and References item 4 says 2019. One quantity, one year.
- Fix: table cell "Ranking over 64 ch; four classes, one class per run, 96.4% (2018, prior)" and give References a matching year (or cite it as online 2018). In the body, label the paragraph's source as prior. A later subset-against-whole-head result from the audit's sota candidates, if one exists, would be the better line; otherwise say that none later exists, with the audit count.

## 6. Moderate: the closest M05 prior already reported the paper's channel conclusion, and the review leaves it out
- Location: M05 "**Usual approach:**" ("Two use language-area subsets: four channels in [9] and Wang et al.'s 15 Broca and Wernicke channels (target ref. 11), as reported by [10].").
- Evidence: Nguyen et al. (Sec. 1), on Wang et al. 2013 (their ref. 24, the target's ref. 11): "they used two different electrode montages; one covered the whole brain area and included 30 channels, and another with 15 channels that covered Broca's area and Wernicke's area ... No specific effect on the classification accuracy was reported from the choice of setup though." The target cites Wang (ref. 11) only for a 67% accuracy (Introduction). Its main M05 conclusion, that language-area channels are "sufficient" (§5), repeats this earlier result. That is the strongest support for the standard verdict and is missing.
- Fix: replace the sentence with: "Two use language-area subsets: four channels in [9], and 15 Broca–Wernicke channels against 30 in Wang et al. (target ref. 11), who found no accuracy effect of the montage, as reported by [10]: the paper's own conclusion (§5)." Add a notes entry for the Nguyen quote.

## 7. Minor: two of the authors' own caveats are not credited before the review criticises them
- Location: M05 ("BA3 is highest in all 6 subjects ... so the subset costs accuracy"); M06 ("The paper's accuracy-and-efficiency claim (§5) repeats Qureshi's with four words.").
- Evidence: §4: "Moreover, the primary motor cortex can be attenuated, since it is having a marginal penalty in classification accuracy." (notes t33; this concerns BA1 against BA2). §4: "The various EEG studies using ELM reported better or similar classification accuracy with less computation time in comparison with other algorithms [37–40]. We achieved consistent results with the other research using ELM". The authors present ELM's speed and accuracy as consistent with earlier EEG ELM work, not as new. What they omit is the covert-speech precedent (Min, Qureshi).
- Fix: M05: "the authors concede a 'marginal penalty' for dropping motor cortex (§4); BA3 is highest in all 6 subjects ...". M06: "The authors call the efficiency result consistent with earlier EEG ELM work (§4) but cite neither covert-speech precedent."

## 8. Minor: Qureshi 2018 needs two descriptors (the source itself is acceptable)
- Location: M06 "**Usual approach:**"; reference 3.
- Evidence: Using a prior known only through the Alsaleh thesis is acceptable here. It is labelled ("as reported by Alsaleh [8]"), and the thesis supports every attributed fact: "For classification, a sigmoid activation function-based extreme learning machine (ELM) was compared with linear and non-linear SVMs, RF, and KNNs. In terms of classification accuracy and computation time, ELM outperformed the other classifiers. The maximum average accuracy for the classification of the five words was 40.30%." (Ch. 3, Sec. 3.5). The DOI 10.1109/TBME.2017.2786251 resolves to that title in IEEE Trans. Biomed. Eng. 65(10):2168–2177 with the same six authors. No verdict rests on it alone: Min 2016, read, carries the ELM precedent. The review drops two relevant facts: the ELM was sigmoid, not kernel, and the five words were "go", "back", "left", "right" and "stop" (same section), two of the target's four.
- Fix: "Qureshi et al. found a sigmoid ELM ahead of SVMs, RF and KNNs ... on five imagined words including left and right, 40.30% at best [3], as reported by Alsaleh [8]." This costs about 35 characters; take them from the cuts above.

## 9. Minor: banned wording and schema in slots.json
- Location: `<slug>.slots.json` M05, M06, M12 `matched_tier`: "fulltext term search (unique studies)".
- Evidence: "fulltext" is a form of a banned term. These three audited slots also carry `matched: null` and `n: null` while their `field` text shows design counts (15, 17, 13 of 23). The brief reserves null for unaudited slots.
- Fix: `matched_tier`: "term search (unique studies)"; `matched`: 15, 17, 13 with `n`: 23 for M05, M06, M12 (field text unchanged), or keep null and remove the counts from `field`.

## 10. Minor: denominators change between text, table and Verdict
- Location: M05 text "15 of 17 classified priors" against table "15 of 23 (6 unclassified)"; M12 text "13 of 16 classified" against table "13 of 23 (7 unclassified)"; Verdict "5 of 23 priors" against M12 "5 of the 13"; M06 consistently "of 23".
- Evidence: all of these are arithmetically correct (15+2+6, 13+3+7, 17+2+3+1 = 23), but each quantity appears on two bases.
- Fix: use "N of 23 (k unclassified)" throughout the body, as the table does, and "5 of 23" in M12.

## 11. Minor: "5 of the 13, each read" names only three of the five in the Appendix
- Location: M12 usual approach; Appendix M12 "Read: [11], [10], [5], [6]".
- Evidence: the M12 audit lists the five as Suppes 1997, Deng 2010, Yoshimura 2016, Nguyen 2017 and Sereshkeh 2017/2018. All are in the topic's read list, but Suppes and Yoshimura are neither cited nor named. The behind rule is still met (three read and cited, the best named: [5]).
- Fix: name Suppes 1997 and Yoshimura 2016 in the Appendix line (Appendix text does not count toward the body), or write "5 of 23 (3 cited)".

## 12. Minor: the M12 behind verdict should say which condition the five priors meet
- Location: M12 "Verdict: behind (5 read priors meet the condition)".
- Evidence: the inclusion rule covers both a chance reference and the separation of selection from test data. The five priors are classified only on the chance reference: Sereshkeh reports "20 runs of 10 -fold CV" with chance bounds and nothing on selection. The fold and selection critique rests on §3 and [6], not on those priors.
- Fix: "Verdict: behind (5 read priors state a chance reference on their own accuracies; the paper does not)".

## 13. Minor: the kappa finding is correct; optional precision
- Location: "Where the claims outrun the evidence", first bullet.
- Evidence: Table 1 is the four-class table; the pairwise Table 3 has no kappa, so the two-class formula does not apply. With balanced true classes (50 per word, §2), expected agreement is 0.25 whatever the predicted marginals, so κ = (acc − 25)/75 holds for a confusion matrix pooled over folds. All 18 pairs exceed the implied value, by 2.68 to 5.49 points; AVG BA3 is 47.92 → 30.56 against the reported 33.90. Solving the reported pairs for expected agreement gives 19.3% to 21.9%, close to a five-class 20% term (inference).
- Fix (optional, no added length): "... all 18 Table 1 kappas exceed the implied value; they imply about 20% expected agreement, as for five classes (inference)." Add "pooled over folds" if room allows.

## 14. Minor: the Abstract's multiclass maximum is also a single subject
- Location: "Where the claims outrun the evidence", second bullet.
- Evidence: Abstract: "maximum multiclass and binary classification accuracy of (49.77%) and (85.57%)". 49.77% is S4/BA3 alone (Table 1; §3 "for the subject S4"), and 85.57% is S1/BA3, left against up (Table 3; §3).
- Fix: "Both Abstract maxima are single subjects: 49.77% (S4, Table 1) and 85.57%, one subject's best class pair (Table 3); ...". Net cost about 40 characters.

## 15. Minor: process narration in the Appendix
- Location: Appendix: "(published table, entries appended)" three times; "each decided at the term"; "over all folders: 103 folders".
- Evidence: these describe how the tallies were produced rather than giving data, against the no-process-narration rule.
- Fix: delete the parentheticals and "each decided at the term"; "103 folders" → "103 records".

## 16. Minor: the M06 state-of-the-art table cell omits the metric and the significance result
- Location: slots M06 `sota` "Four direction words, nested CV, 23.0-25.2%, chance 25.0% (2026)".
- Evidence: the source metric is "multiclass balanced accuracy" (Fig. 2 caption), and no decoder is marked above chance (Table 4). The body states both; the table does not.
- Fix: "Four direction words, nested CV, 23.0-25.2% balanced accuracy, none above 25.0% chance (2026)".

---

## Checked and correct (no change)
- Version: wiki `pmc-7235109-elm` source is the PMC XML of the Version of Record (DOI 10.1007/s13534-020-00152-x, online 2020-03-03, 10(2):217–226); `doi-10.1007-s13534-020-00152-x` is the same article; both pids are merged. The window (prior before 2019-09, [concurrent] 2019-09 to 2020-09) is applied consistently; [later] is labelled on [6].
- Population 23 = 16 collection studies + 6 decoders cited by the target (refs. 8, 9, 10, 11, 17, 36) + Qureshi 2018. M06 17+2+3+1, M05 15+2+6 and M12 13+3+7 all sum to 23. Pawar and Dhage 2017 is counted as a same-group prior.
- DOIs resolve to the stated titles and authors: 10.1155/2016/2618265, 10.1109/TBME.2017.2786251, 10.1007/s10916-018-1137-9, 10.21203/rs.3.rs-9694892/v1, 10.1109/ICIIP.2017.8313744, 10.5220/0003769603700373, 10.1088/1741-2552/aa8235, 10.1088/1741-2560/7/4/046006.
- Van Dyck 2026: four Spanish direction words, 10 participants, 128 electrodes, 2.5 s imagery, outer and inner 5-fold, seven decoders, nested 23.0–25.2% at 25.0% chance, none above chance by sign-flip permutation with Holm correction. The comparison is reasonably like-for-like on class count, word semantics, per-subject models and trials per class (45–60 against 50). The review states the differences that remain (language, trial length, montage) and refuses a ranking.
- Torres-García 2012: F7, FC5, T7, P7 "nearest to Geschwind-Wernicke's model areas" (Sec. 2.1). Wang 2013 through Nguyen: 30 against 15 Broca–Wernicke channels, cited by the target as ref. 11. Jahangiri: PFC, Wernicke, right IFG and Broca "most significant", which is exactly BA1 (§2); the target itself takes its region list from ref. 22 (Introduction), as the review says.
- Sign test: BA3 > BA1 and BA3 > BA2 in all six subjects (Table 1); the two-sided p is 2/64 = 0.031, labelled inference.
- Chance: the paper gives chance only for others (DaSalla and Brigham "(60%)", Sereshkeh 57.8% and 39.1%, Introduction) and none for its own results. Sereshkeh thesis: "the upper limits of the 95% confidence interval of chance were 57.8% for the binary problems and 39.1% for the ternary problem" on combined sessions, 60.4% and 41.4% per session. Deng: binomial bound.
- Gamma (§4, "might be the first report"; authors' hedge credited as "possibly new"); ref. 22's 70–128 Hz and its EMG 20–200 Hz warning (Methods, Pre-processing); ADJUST removes ocular components only (§2).
- Arrow label (§2, "what is the direction of the arrow"), 15-s trial, 10-s repetition starting about 2 s after the second beep, no analysis window stated (§2); 85.57% is S1/BA3, left against up; the authors' caveat "the article is focused on multiclass classification" (§3) is quoted exactly and credited.
- Table values cited: 47.92, 39.42, 38.31 (BA3 AVG rows); 8.50 points = 21.6% relative to 39.42.
- No Japanese, model names or banned wording in the body, the verdict, the row or extra.json; the only banned form is in slots.json (finding 9). Generated wiki link labels and `wiki_commit` are allowed.

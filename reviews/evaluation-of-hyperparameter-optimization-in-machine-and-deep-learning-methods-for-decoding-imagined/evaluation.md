Evaluator: a language model separate from the writer

# Evaluation: Cooney et al., Sensors 2020, doi:10.3390/s20164629

Sources checked: target text (pmc-7472624-hyperopt/source/text.txt, version of record), Lee 2021 TNSRE text, Van Dyck and Van Hulle 2026 text, Sarmiento 2021 text, the 2024 systematic review (pmc-11679664-srcls) table of Coretto-dataset results, Crossref records for all nine DOIs and for doi:10.1109/INDICON45594.2018.8986984.

## Findings

1. **major. The nested protocol is the leaky variant, and the review says the opposite.**
   Text at fault (M12 section): "It removes selection on test folds, yet the same recordings give 24.90% six-way here and chance-level word pairs under the later nesting; undescribed fold assignment (Sec. 2.3) letting adjacent trials straddle training and test folds would explain the gap<!--calc-->." Also "Verdict: standard" and the table cell "Nested 4 x 4 cross-validation for all classifiers".
   Evidence: Sec. 2.3 / Algorithm 1 of the target choose one setting over all outer folds: "a single set of HPs is selected for each classifier based on an aggregate of all inner-fold validation accuracies", and the algorithm comment reads "θ* = argmax θ [totalAcc(θ)] // optimal set of hyper parameters across all folds". So each outer fold k is scored with a setting picked partly on inner validation data that contains fold k's test trials, because the inner splits of every other outer fold include them. Van Dyck and Van Hulle call exactly this procedure "oracle" selection: it "chooses a single configuration per subject by averaging inner cross-validation scores across outer folds" and "introduces model-selection leakage". On Coretto words that oracle adds +5.2 points of pairwise balanced accuracy over proper nesting (their Table 2, Δ Oracle column). The review quotes Van Dyck's leakage sentence as state of the art but never notices that the target does the same thing. It then blames an untested fold-adjacency explanation, which is speculation presented as an explanation.
   Fix: State plainly that the target's "nested" cross-validation selects one configuration across all outer folds (Sec. 2.3, Algorithm 1), which is the oracle selection that [5] shows leaks and inflates results. Put this first in the M12 section and in "Where the claims outrun the evidence". Mark fold adjacency as a further open question, not the explanation. Reconsider the M12 verdict: the paper presents leaky selection as robust nested CV, so it should be at least `standard`, with the defect named in the table cell (e.g. "4 x 4 cross-validation, one configuration chosen across all outer folds"). Bring it into the Verdict paragraph, because it also weakens the 24.90% standing figure. Add an author question: was θ* chosen per outer fold or once across all folds?

2. **major. The standing claim rests on a prior figure that was not checked, and it misses stronger earlier six-word results on the same data.**
   Text at fault: "the paper's best mean of 24.90% (chance 16.67%) [[1]] was the best six-class result at publication, ahead of the 18.58% random forest of the dataset paper [[2]]"; verdict.json `at_publication: "new best"`, `prior_best: "18.58% random forest"`; `short` "Best six-word result on its dataset in 2020"; Appendix "3 prior decoders on the dataset".
   Evidence:
   (a) [2] was read only as the target quotes it. Lee 2021, which the review did read, quotes the same dataset paper differently: "the 5-class vowel accuracy was 22.72% and the 6-class word accuracy was 19.60%". So the prior figure itself is not settled.
   (b) The 2024 systematic review in the collection (pmc-11679664-srcls, results table) lists Biswas and Sinha 2018 on the Coretto data: RWE+VMD features, SVM-rbf, 6 classes, K-fold, subject-dependent, 33.63%. That paper is "Lateralization of Brain During EEG Based Covert Speech Classification", INDICON 2018, doi:10.1109/INDICON45594.2018.8986984. Crossref gives December 2018 as the published date and 2020-03-17 as the deposit date, so it is prior on either date. The same table lists García-Salinas et al. 2018 on the Coretto data: 6 classes, K-fold, subject-dependent, 59.7% "(For the first three subjects only)". That one is not matched (3 of 15 participants), but it is prior and should get an include/exclude decision.
   (c) The writer's own M06 audit has the Biswas row in its fulltext_snippet and still records "3 prior decoders on the dataset".
   Fix: Read Biswas and Sinha 2018, or at least the matching passage, and the dataset paper, and check their split protocol. If 33.63% is a per-subject K-fold result on all 15 participants, the standing becomes "below the best prior six-word result (33.63%)", `at_publication` changes from "new best", and the M06 `ahead` falls (see 3). If it cannot be matched (different window or epochs, or subsets), say why in one sentence. Either way, add Biswas 2018 and García-Salinas 2018 to the M06 population with decisions and fix the Appendix count. Name 19.60% vs 18.58% as a discrepancy, or quote the dataset paper directly.

3. **major. The M06 `ahead` does not meet the rule.**
   Text at fault: "The decoders (M06) are ahead on words by result: the CNNs beat baselines on the same folds by 3.94 to 6.54 points, beyond the subject spread of Table 3."
   Evidence:
   (a) The rule (review-format rule 7) judges `ahead` against prior work only. The 3.94–6.54 margin is against the paper's own re-run baselines, and it is the authors' own figure (Sec. 4: "words: 3.94–6.54%"), not a review finding. The CNNs are unchanged published architectures (Schirrmeister 2017, Lawhern 2018). CNNs had already been applied to these recordings by the same group in 2019 ([3], and Graz 2019 word pairs, target ref. 43). So `ahead` by design or by first demonstration does not apply.
   (b) The matched-condition result against prior work hinges on finding 2. With a 33.63% prior, or with the leak in finding 1, `ahead` by result fails.
   (c) "Beyond the subject spread" mixes two quantities. Table 3 SDs are across-subject spreads (0.93–3.16), not run spreads, and the paper reports one run per configuration. Within the same mode, the gap to the best baseline (rLDA) is only 3.32–4.11 points (inter: 24.35–24.90 vs 21.03; intra: 24.42–24.88 vs 20.77<!--calc-->). That is about 1–2 subject SDs. The 6.54 figure compares EEGNet inter with the SVM, not with the best baseline. The support that does exist is the authors' repeated-measures Tukey test over 15 subjects (p < 1e-6, Sec. 3.5): cite that instead.
   Fix: Set M06 to `standard` (unchanged CNNs, already used on this dataset by the same group, and the gain is over in-paper baselines). Keep `ahead` only if finding 2 confirms that no matched prior beats 24.90%, and then word it as "against the best prior six-word result X under Y", crediting the 3.94–6.54 range to the authors (Sec. 4). Replace "beyond the subject spread" with the Tukey result and the same-mode margin over rLDA.

4. **major. claims.md is a skeleton.**
   Text at fault: every row of claims.md. The "Notes entry" column holds guessed IDs with question marks ("t1?, t2?, t3?"). The "Quote" column holds unrelated passages with question marks. For example:
   - row 2 (Lee 45% / Van Dyck) is backed by "The first group of prompts contained the vowels…";
   - row 21 (reference 60) by "In total, 128 different HP combinations…";
   - row 23 by a Table 4 sentence.
   Rows 5, 7, 10, 12, 15, 22, 24, 26–27 have no support at all.
   Evidence: claims.md lines 3–41.
   Fix: Fill each row with its real notes.json entry and the exact supporting quote with its location: Sec. 3.5 for the 18.26/18.58 "[ 60 ]" passage; Algorithm 1 for the selection; Lee 2021 abstract; Van Dyck Table 2. Remove the question marks. Mark own-arithmetic rows as calc.

5. **minor. Misquote.**
   Text at fault: "\"HP optimization is more important for CNNs\" (Sec. 4)".
   Evidence: the target says "HP optimization is of greater importance with regards to CNN approaches than it is to traditional ML methods" (Sec. 4).
   Fix: quote it verbatim, or drop the quotation marks and paraphrase. The 64-vs-128 grid point is correct: 4×4×4 for each benchmark, 128 per CNN.

6. **minor. Wrong location.**
   Text at fault: "the Discussion gives 24.90% a standard deviation of 1.27".
   Evidence: "The highest mean accuracy was recorded by the EEGNet (24.90%, std. 1.27%)" is in Results Sec. 3.5, before "4. Discussion".
   Fix: write "Sec. 3.5 gives".

7. **minor. Missed internal inconsistencies of the same kind the review already lists.**
   Evidence:
   (a) Sec. 3.5 and Sec. 4 give the vowel CNN range as "28.95% to 30.25%", but no CNN cell in Table 4 is 28.95 (the lowest is 29.06).
   (b) Sec. 2.3 lists the MIQL grid as "(6, 8, 10, 12)", but Sec. 3.1 reports selected MIQL values "2 (16.67%), 4 (30%), 6 (26.67%), 8 (26.67%)", and most of those are not in the grid.
   Fix: add both to the abstract/table bullet in one sentence, and add an author question.

8. **minor. The vowel comparison with the 2019 CNN is not like-for-like and is worded as fact.**
   Text at fault: "On vowels the paper trails its own lineage: the 2019 within-subject CNN on the same participants reported 32.75%".
   Evidence: [3] used 5-fold CV with model choice on a validation split (the review's own description), while the target uses its 4×4 aggregate selection. The protocols differ, so the 2.5-point gap<!--calc--> cannot be read as a head-to-head result.
   Fix: give the protocol difference in the sentence ("under 5-fold CV with validation-split selection") and soften "trails" to "reported a higher figure under a different protocol". This also applies to the verdict.json `basis` and to the Verdict paragraph.

9. **minor. The "today" anchor omits higher later six-word figures without saying why they are excluded.**
   Text at fault: "Today per-subject 5-fold cross-validation reports 45.00% on the six words [[4]]".
   Evidence: the 2024 systematic review lists later six-class Coretto results of 60.42% (Kamble 2022) and 72.36% (Kamble 2023). Both are subject-independent, so they are a different condition. It also lists Gasparini 2022 at 25.1% with nCV, which is the closest later protocol match. 45.00% is defensible only for the within-subject condition.
   Fix: add "within-subject" to the today clause (verdict and standing.today). In the M06 state-of-the-art line, add one clause saying subject-independent reports of 60–72% use a different condition. The Gasparini nCV figure can serve as the protocol-matched later point.

10. **minor. Reference label contradiction.**
    Text at fault: ref 8 "Sarmiento … 2021 … Prior; UNL-CONICET vowels, intra- and inter-subject CNN. [later]".
    Evidence: published 2021-09-29 (Crossref), so it is later.
    Fix: change "Prior;" to "Later;".

11. **minor. Length.**
    Text at fault: the body before "## Appendix".
    Evidence: it is about 7,430 characters including the header, which is over the 7,000 cap (review-format rule 11).
    Fix: trim. The incidental M01–M13 "standard" rows are fine. Shorten the Verdict and the M12 paragraph once finding 1 replaces the fold-adjacency speculation.

12. **minor. The selection-mode wording conflates two things.**
    Text at fault: "\"Inter-subject\" selection pools validation accuracy across participants, then trains and tests within each".
    Evidence: this is correct, but in inter-subject mode the setting is also aggregated across participants' outer folds. The pooled inner validation sets therefore include every participant's test trials, which compounds finding 1.
    Fix: fold this into the finding-1 sentence.

Checked and correct:
- Table 3 values: 18.72, 21.03, 24.90, SDs 0.93–3.16.
- Abstract 24.97% / 30.00% matching no table cell.
- Reference 60 = Ioffe and Szegedy, dataset = ref. 56.
- Blink template from subject one.
- 40 imagined trials per class.
- Lee 2021: 45.00 ± 3.13%, 5-fold.
- Van Dyck: outer and inner 5-fold, Coretto word row 48.0–50.1, the leakage quote.
- Sarmiento 65.62% with random 70/30.
- Lee 2020 Siamese 31.40% and its [concurrent] label (arXiv 2008.12487).
- All nine DOIs match their titles and venues.
- English only; no banned wording before the Appendix; the `short` has no slot codes; M12 is a changed component, not a seeds section.

Count: 12 findings (4 major, 8 minor).

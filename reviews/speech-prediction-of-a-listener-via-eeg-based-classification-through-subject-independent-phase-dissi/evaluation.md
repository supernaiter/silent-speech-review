Evaluator: a language model separate from the writer

# Evaluation: Speech prediction of a listener via EEG-based classification through subject-independent phase dissimilarity model (pmc-12274610-phasepred)

Sources checked: target text (wiki `papers/pmc-12274610-phasepred/source/sc_text.txt`, PMC JATS, version of record), Suppes et al. 1999 (`pmc-23179-invariance`), Monesi et al. 2021 (`isca-monesi21_interspeech`, `isca-monesi21-eeglstm`, and the stored PDF), Puffay et al. 2022, Soman et al. 2023, the 2023 J. Neural Eng. review in the collection (`arxiv-2302.01736`), the M03 audit, notes.json, claims.md, verdict.json, slots.json, the ISCA archive page and PDF of Watanabe et al. 2017, the arXiv API (2412.17829, 2608.22420) and Crossref for every DOI in the reference list.

Confirmed correct: 74.96% / 36.57% / chance 10.61%; Table 1 row at 60 s (own 1 trial 36.6%; other-listener 3/6/9/12/48 templates 20.7/31.8/39.3/44.7/75.0%), and "3 templates" is indeed "templates from one randomly selected subject" (Results); the electrode and band selection on phase dissimilarity "averaged across all 17 subjects" over within-groups of 51 trials (3 repetitions x 17 subjects), which includes the held-out listener's labelled trials, so the selection-leakage point is supported and correctly worded as unmeasured; kappa comparisons (Ng 15.3%, Zuk under 15%); the 5 s vs 20 s, 18/27 vs 18/24 and 74.96/74.94 inconsistencies; 80.84/77.01/15.86/8.91/14.62 and the "more robust under limited temporal information" sentence; the target cites none of Suppes, Monesi, Puffay, Soman; DOIs, volumes and pages of refs 1, 2, 4, 6-9 match Crossref; arXiv 2608.22420 title matches and v1 is 2026-08-23 ([later] correct). Body before the Appendix 6,938 characters; English only; no banned vocabulary before the Appendix.

## Findings

1. **Major. The Suppes 1999 comparator is the visual (reading) condition, not heard speech.**
   Text at fault: Verdict "the closest earlier listener-transfer figure, 90% for 48 heard sentences, averaged its test samples over trials and a second listener group [2]"; M03 State of the art "at 90% for 48 sentences, both sides averaged over trials and listeners [2]"; table M03 state-of-the-art cell "nearest: 90%, 48 sentences, averaged test samples across listener groups"; `verdict.json` standing.prior_best; `slots.json` M03.sota; audit `state_of_the_art.note`; notes.json entry for pmc-23179-invariance.
   Evidence: Suppes et al. 1999, Experiment III results: "The results were 27% for the auditory condition and 90% for the visual condition" (Separate Average, SepAS); Table 3 row "SepAS 27 ... 90". The visual condition presented the sentences word by word on screen, i.e. read speech, which the review's own inclusion rule excludes. The abstract sentence quoted in notes.json omits the modality. Also, Suppes chose sensor, filter band and time window per condition by "Select best recognition performance and corresponding parameters" (Table 1 procedure), i.e. on the test outcome.
   Fix: replace 90% with 27% for 48 heard sentences (chance about 2%), prototypes and test samples each averaged over trials and over disjoint listener groups, with sensor, band and window chosen on recognition rate. Update notes.json (add the Table 3 / Results passage), verdict.json standing, slots.json sota, the audit note and the table cell. The standing ("no shared measure") survives; the comparator sentence should no longer suggest the earlier figure was higher than the target's.

2. **Major. The closest prior design is missing: Watanabe et al. 2017 used leave-one-subject-out EEG phase templates for heard sentences.**
   Text at fault: "The nearest earlier design (1999) matched prototypes from one group of listeners to test samples from another"; "other-listener templates with a held-out listener date from 1999 [2] and recur in three match-mismatch studies"; Appendix prior population of 15.
   Evidence: Watanabe, H., Tanaka, H., Sakti, S., Nakamura, S. "Subject-independent classification of Japanese spoken sentences by multiple frequency bands phase pattern of EEG response during speech perception." Proc. Interspeech 2017, 2431-2435, doi:10.21437/Interspeech.2017-854 (Crossref title match; ISCA archive PDF). It takes the Luo and Poeppel phase-template method to EEG, builds templates by averaging training-set trials, evaluates subject-independent models "by leave-one-subject-out cross validation" on single trials, and reports 44.0% for template matching on all bands, three sentences (chance 33.3%) (Sec. 3.2.2). It also chose the top three channels from Cphase averaged over all participants (Sec. 2.3), the same selection-on-all-listeners issue the review raises. The target does not cite it. This is the direct precedent for the paper's one changed component: same method family, same signal, same held-out-listener protocol, eight years earlier.
   Fix: add it as a deciding prior (cite as [n], prior). Rewrite the M03 state-of-the-art line so the nearest earlier design is Watanabe 2017 (EEG phase templates, held-out listener, 44.0% on 3 heard sentences, single trials). Make the verdict sentence "other-listener phase templates scored on a held-out listener date from 2017 [Watanabe], with trial-averaged precedents from 1999 [Suppes]". Add it to the Appendix population with its decision, note that it lies outside the collection, and add it to the "cites none of them" claim. The point that Watanabe also selected channels on all participants belongs in "Where the claims outrun the evidence" as context: the leakage is inherited practice, not a new flaw. Trim elsewhere to stay under 7,000 characters.

3. **Major. Monesi et al. 2021 is classified as holding the test listener out on the strength of a sentence about the authors' earlier paper.**
   Text at fault: Verdict "4 of 15 earlier studies ... already held the test listener out [2] [3] [4] [5]"; M03 "4 of 15 evaluate on listeners absent from training"; "recur in three match-mismatch studies [3] [4] [5]"; audit `prior_population.studies.isca-monesi21_interspeech` = "other listeners only"; read_fulltext quote "model works better than the linear model and generalizes well to unseen subjects" (Introduction).
   Evidence: the full sentence in the Introduction reads "We showed that the proposed model works better than the linear model and generalizes well to unseen subjects", and the next sentence names "the LSTM-based model [14]", i.e. the 2020 paper. Nothing in the extractable 2021 text describes a held-out-subject evaluation; its results are "Violin plots ... over 86 subjects" (Fig. 4), which implies every recorded subject was tested. The 2023 J. Neural Eng. review in the collection (`arxiv-2302.01736`) credits the unseen-subject experiment to "the LSTM model of Monesi et al. (2020)" and says only that "the same architecture was used ... in Monesi et al. (2021)". (The 2021 PDF's method pages are stored as images, so the split cannot be quoted. That uncertainty is a reason not to count it as held out.)
   Fix: reclassify Monesi 2021 as pooled, test listener seen (or "split not stated"), and drop [3] from the held-out citations. Counts become: held out 3 of 15 (Suppes, Puffay, Soman), pooled 3 of 15. With finding 2 added, held out 4 of 16. Correct "three match-mismatch studies" to "two". Update the Verdict, M03 text, table, `slots.json` (n), audit prior_population, and `verdict.json` position. The verdict stays standard.

4. **Minor. Puffay et al. 2022 holds the listener out only in one comparison, and that comparison is evidence the review could use.**
   Text at fault: audit "match-mismatch with F0 and envelope, EEG; evaluated on unseen subjects".
   Evidence: the main results (Figs. 4-5) average "across the test sets of 60 subjects". The subject-independent condition (Sec. 2.5, 3.3: "40 and 20 distinct subjects ... for training and testing") is a separate comparison, which found "No significant increase ... between SD and SI training conditions".
   Fix: describe it as "a subject-independent condition with 20 held-out listeners (Sec. 2.5)". Optionally add that it found no loss from listener transfer. Together with Table 1 of the target, this supports the review's point that "other listeners" is not where the gain comes from.

5. **Minor. The d'Ascoli et al. preprint date is resolvable, so the study should be counted.**
   Text at fault: Appendix "One study received in 2024-11 with an unresolved preprint date is not counted"; same note in extra.json / `<slug>.json` verification_status.
   Evidence: arXiv 2412.17829 ("Decoding individual words from non-invasive brain recordings across 723 participants"), v1 published 2024-12-11, before the 2025-01-18 cutoff.
   Fix: count it as prior, classify its listening datasets (pooled across participants, test participant seen) and update the denominators (16, or 17 with finding 2). Remove the "unresolved" sentence from the Appendix and from both JSON verification_status fields.

6. **Minor. The authors' concession is located in the wrong place.**
   Text at fault: Verdict "compares 48 averaged templates with one, as the authors concede (Table 1)".
   Evidence: the concession is a Results sentence: "We acknowledge that the subject-independent model benefits from having a larger and more averaged template set (16 subjects x 3 repetitions = 48 trials) ... This discrepancy in template quantity may partly explain the improved performance". Table 1 is the measurement, not the concession. The M03 section already says "(Results)".
   Fix: "as the authors concede (Results) and their Table 1 quantifies".

7. **Minor. The template-count inference is stated as fact, and its strongest form is left implicit.**
   Text at fault: "The gain credited to listener independence is a template-count effect".
   Evidence: the authors say the template count "may partly explain" the gap. Table 1 supports a stronger, comparison-based statement that the review hints at but does not state: one own trial (36.6%) beats all three trials of another listener (20.7%) at 60 s.
   Fix: "Table 1 indicates the gain is a template-count effect: one of the listener's own trials (36.6%) beats all three trials of another listener (20.7%), and only six to nine other-listener trials match it." Mark it as the review's inference.

8. **Minor. The description of later work overgeneralises from one paper.**
   Text at fault: "later cross-listener work fine-tunes on the test listener [10] [later]"; standing.basis "later cross-listener work fine-tunes on the test listener".
   Evidence: the included later population also has zero-shot cross-subject evaluations: Zhang and Chen 2026 (arXiv 2609.30832, cross-subject MEG/fMRI decoding) and Li and Tao 2026 (doi:10.1088/1741-2552/aea4f7, leave-one-subject-out EEG vowel decoding, which found results near chance once leakage was audited). The Li and Tao paper bears directly on the selection-leakage point.
   Fix: "one later cross-listener decoder fine-tunes on the test listener [10]". Optionally cite Li and Tao [later] in the selection bullet, as later evidence that cross-subject EEG perception results shrink once selection and splits are audited.

9. **Minor. The held-out count is bound to the screened collection, and the review does not say so where the count appears.**
   Text at fault: Verdict and M03 "4 of 15 earlier studies".
   Evidence: earlier held-out-listener match-mismatch work exists outside the collection: Monesi et al. 2020 (ICASSP), as described in the collection's 2023 review, and Watanabe 2017 (finding 2). The count understates the precedent, which only strengthens "standard".
   Fix: keep the count, and say in the Appendix that the 2020 LSTM study is named in the 2023 review and was excluded from the count because it lies outside the screened population.

10. **Minor. Two citations lack page ranges.**
    Text at fault: refs [3] and [5].
    Evidence: Crossref gives pages 526-530 (Interspeech 2021-336) and 5177-5181 (Interspeech 2023-2378).
    Fix: add the pages in the reference list and the .bib file.

11. **Minor. The body length leaves no room for the fixes.**
    Evidence: the body is 6,938 characters against the 7,000 cap, and findings 1-3 add text.
    Fix: shorten the "Internal inconsistencies" bullet (for example, drop the 74.96/74.94 typo) and merge the last "outrun" bullet into the Verdict, to make room for the Watanabe sentences.

Count: 11 findings (3 major, 8 minor).

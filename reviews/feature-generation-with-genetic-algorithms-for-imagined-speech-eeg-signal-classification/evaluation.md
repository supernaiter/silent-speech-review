Evaluator: a language model separate from the writer

# Evaluation: Feature Generation with Genetic Algorithms for Imagined Speech EEG Signal Classification (doi-10.3390-eng6040075)

Files evaluated: `<slug>.md`, `verdict.json`, `<slug>.slots.json`, `<slug>.audit/M06-...audit.json`, `<slug>.plan.json`. Sources checked: the target text (`papers/doi-10.3390-eng6040075/source/text.txt`), Sereshkeh 2018 thesis (`oa-W3088488915`), Alsaleh 2019 thesis (`oa-W2975100131`), Rekrut 2025 (`pmc-12263900-elecred`), Min 2016, Panachakel 2019 (`arxiv-2003.10433`), Saha 2019, Adedotun 2026, Rahimipour Anaraki et al. 2020 (`arxiv-2008.07660`), Panachakel et al. 2021 review (`doi-10.3389-fnins.2021.642251`), Panachakel 2020 (`arxiv-2003.09374`), and the DOI registry for all nine references. check_review.py run here: 0 FAIL, 0 WARN, body 6,907 characters.

## Findings

### 1. (major) Standing misses the best prior yes-versus-no result, which the target itself cites

Text at fault (Verdict, sentence 1; `verdict.json` `standing.prior_best`): "the closest yes-versus-no imagined-speech EEG results, 63.2% offline and 69.3% online [2], were scored on unseen trials".

Evidence: Balaji et al. 2017 (EMBC, doi:10.1109/EMBC.2017.8037000; target ref. 11) classified the imagined yes/no decision at 85.2% (5 participants, 32-channel EGI system, bilingual yes/no questions). Three texts in the collection report this. Alsaleh 2019, which the writer read, says at lines 1578–1579: "best classification accuracy: 85.20% and 92.18% for decision and language classification, respectively". Panachakel 2020 (`arxiv-2003.09374`, l. 140–141) and the Panachakel et al. 2021 review (`doi-10.3389-fnins.2021.642251`, chance-level table, row 7: "Decision 'yes' vs. 'no' ANN 85.2 50") say the same. The target's Table 4 reports Balaji only as "73.4%" on four words. The review accepts that framing ("four-word comparators"), so the strongest prior binary yes/no figure is missing. "No shared measure" can still stand, because data and protocol differ, but the best prior on the task named in `standing.task` is Balaji's 85.2%, not Sereshkeh's 63.2%/69.3%. Balaji is one of the 12 "unclassified" priors, so the review has no basis for presenting Sereshkeh as the closest.

Fix: Name Balaji et al. 2017 (85.2% yes vs no, 5 participants; split protocol not reported in the sources consulted) as the best prior yes/no figure. Keep Sereshkeh as the best prior on held-out trials and online use. Add to "Where the claims outrun the evidence": Table 4 quotes ref. 11 at 73.4% (four words) and not at its own binary decision result. Update `standing.prior_best`, the M06 "State of the art" line and refs.

### 2. (major) The "0 of 34" count has a counterexample in the collection, and the population misses it

Text at fault (M06 Usual approach): "all 34 earlier imagined-speech EEG decoders with text in the collection fix their features or rank them by a filter or embedded criterion; none scores feature subsets by classifier accuracy". Also M05: "none of the 34 earlier decoders with text searches channel subsets by classifier accuracy". Appendix: "among the 34 with text, 0 of 34".

Evidence: Rahimipour Anaraki, Moon and Chau 2020 (arXiv:2008.07660, first public 2020-08, in the collection with text) is a prior imagined-speech EEG decoder on KARA ONE and the DaSalla SpeechImagery set. It ranks channels with Relief, mRMR and Laplacian score, then picks the channel subset by classifier accuracy: "To find the best top n features, we iterate over the ranked list and calculate the resulting classification accuracies. The highest resulting accuracy resulting from each classifier with the corresponding number of selected features is returned as the outcomes" (§ II–III). Classifiers include kNN, on a 70/30 split. Its introduction also says channel selection by feature-selection methods had been tried "many" times in BCI (refs. 16–21). This paper is not among the 259 audit candidates at all: no pid, title or author match. The paper is a filter-plus-accuracy hybrid, not a pure wrapper. Even so, the review's design definition ("chosen by a search scored on classifier accuracy ... sequential forward or backward search") covers a sweep over n scored by accuracy. At the least, the review must classify it. The recall sample of 10 no-match priors does not protect the absence claim, because the population itself missed this item.

Fix: Add arxiv-2008.07660 to the population with a decision. Recount as 1 of 35 (or record it as a filter–wrapper hybrid with its own row) and change "none" to the corrected count. It is also a same-group prior of the Sereshkeh comparator (Chau lab). Rerun the population step with "speech imagery" + "feature selection/channel selection" synonyms over the whole collection.

### 3. (major) "Standard" for M05 and M06 conflicts with the review's own usual-approach counts, and the M06 justification mixes filter and wrapper

Text at fault: table rows "M05 ... No accuracy-scored channel search (34) ... standard" and "M06 ... No accuracy-scored feature search (34) ... standard". M06 body: "Data-driven feature selection was not new to the task: Min et al. selected features by sparse regression [4] ... Verdict: standard; a different optimizer for an existing step".

Evidence: The review's own count says the paper departs from 34/34 (or 46/47) priors. A reader of the table sees a design used by about 2% of priors labelled "standard", the same as the default. For M05, a design precedent exists (Torres-García 2016, plus Anaraki 2020 per finding 2), so "not ahead" is defensible. But the text should say that the verdict rests on a prior demonstration, not on the design being usual. For M06 the review cites only a filter method (Min 2016, sparse regression) as precedent for an accuracy-scored feature search. By the review's own counts, no prior accuracy-scored feature search exists in the population: Torres-García selected channels, not features. So the "standard" verdict rests only on "benefit unmeasured", which is a result argument. Under rule 7, `ahead` by design would need more, and the missing ablation is a valid reason to withhold it. Still, the prose must state that reason rather than claim the step "was not new". Finding 2 (Anaraki) supplies a closer precedent.

Fix: (a) In the table, recast "Usual approach (count)" for M05/M06 as the field's selection practice with the minority shown. For example: "Fixed or filter-ranked features; accuracy-scored selection in 2 of 48 (Torres-García 2016 channels; Rahimipour Anaraki 2020 channel count)". (b) In M06, replace "Data-driven feature selection was not new" with the actual precedent for accuracy-scored selection (Anaraki 2020; Torres-García 2016 for channels). Say plainly that a departure shown without an unselected baseline earns no `ahead`.

### 4. (minor) Torres-García 2016 details are drawn from two summaries but credited to one, and the summaries differ

Text at fault (M05): "a multi-objective wrapper on a 14-electrode Emotiv EPOC, 27 participants, five imagined Spanish words [3], keeping seven channels at 68.18% against 70% with all channels, as reported by Alsaleh [6]."

Evidence: Alsaleh (l. 1527–1531) gives the dataset as that of González-Castañeda 2017 and the figures "68.18% when using seven channels compared to using all channels, which provided 70% average accuracy". Alsaleh does not say "wrapper", and gives 27 participants and 14 channels only in a separate table row (l. 1833). "Wrapper", "Emotiv EPOC headset with 14 electrodes for 27 participants" and the random-forest error objective come from Rekrut 2025 (Introduction). Rekrut also reports "The system selected 6 to 8 channels and achieved a maximum classification accuracy of 90% on the dataset of five classes". That is a maximum, not the average Alsaleh gives. The M05 claim itself (accuracy-scored channel selection on the same headset with Spanish words, 2016) is supported by both.

Fix: "...a multi-objective wrapper scored by random-forest error on the 14-channel Emotiv EPOC, 27 participants, five imagined Spanish words [3]; Rekrut et al. report 6–8 channels kept with a best accuracy of 90% [5], Alsaleh an average of 68.18% with seven channels against 70% with all [6]."

### 5. (minor) Leakage mechanics are stated as fact where the paper is silent; the Questions section contradicts the body

Text at fault: Verdict "overlapping one-second windows cut from the same trials are split at random, and the same split scores the genetic search". M12: "With a random 80/20 split of windows ... The genetic search then maximizes accuracy on that split". Questions: "Was the fitness measured on the split that produced Table 3?"

Evidence: § 2.1 says only "The data were divided into training and test sets with a proportion of 80–20%". It does not say "random" or whether the split is grouped by trial. § 2.5 says "Fitness function: accuracy" without naming the split. The inference is strong: no validation split is described, and Fig. 8a's GA accuracy "above 96% after 20 generations" equals Table 3's 0.96. The overlap arithmetic is correct: 1,024 samples, step 80, gives 12 windows, and 444/12 = 37, 480/12 = 40. But the body asserts as fact what the Questions section treats as open.

Fix: Word it as an inference with its evidence: "No grouping by trial and no validation split are described (§ 2.1, § 2.5); the GA's best fitness, above 96% after 20 generations (Fig. 8a), equals the test accuracy of Table 3, so the search was scored on the windows later reported." Keep the question.

### 6. (minor) M12 usual-approach count says "training and selection" but one of the four counted works is not shown to keep test data out of selection

Text at fault: table "Test trials kept out of training and selection (4)"; Appendix "test trials or test participants kept out of training and selection, 4 of 4".

Evidence: Min 2016 states "The training and testing of the classifier model are conducted using the segments extracted only from training data and testing data". Its sparse-regression feature selection, however, is described as applied to "the selected set of features extracted from all segments", with no statement that selection is inside folds. So the count confirms separation from training, not from selection, for Min. The body's own M12 opening says only "out of training", which is correct. The "behind" verdict survives (≥3 comparators: Sereshkeh with FCBF per participant and CV, Panachakel with its explicit trial-grouping against "data leakage", Saha with LOSO), but the count label overstates. The denominator (4 cited works) also differs from M05/M06 (34) without an Appendix justification.

Fix: Label the count "test trials or participants kept out of training (4 of 4); out of feature selection as well, 3 of 4". Add one Appendix line on why M12 uses the cited-work denominator.

### 7. (minor) M12 "State of the art" line is not a state-of-the-art result and overgeneralizes

Text at fault: "a [later] 2026 Emotiv study reports 98.10% on five imagined commands [9], also from one random 80/20 split, so no figure on unseen trials exists for this setting."

Evidence: Adedotun 2026 has four imagined commands plus a neutral state (l. 14, 78: "five command classes (four actions and a neutral state)"). A later study with the same flaw is not the state of the art for evaluation. "No figure on unseen trials exists for this setting" is contradicted by Emotiv imagined-Spanish-word work with trial-level cross-validation (Torres-García 2016; García-Salinas 2019, target ref. 21) and by Sereshkeh's held-out online yes/no.

Fix: "four imagined commands and rest". Replace the conclusion with the best held-out figure on a comparable Emotiv or yes/no task, or say only that the later Emotiv study repeats the same split.

### 8. (minor) Verdict misdescribes the Table 4 comparators

Text at fault: "The claimed superiority over the state of the art (Abstract; Table 4) rests on that figure and on five-vowel and four-word comparators."

Evidence: Table 4 also lists ref. 12, "/Yes/,/No/ ... 63.16%", a two-word yes/no comparator. The "claims outrun" bullet does mention "two- and four-word tasks".

Fix: "...and on five-vowel, four-word and two-word comparators whose protocols differ".

### 9. (minor) One more internal inconsistency in Table 3 was not used

Evidence: Table 3 gives kNN precision 0.95 and recall 0.97, which give F1 ≈ 0.96 <!--calc-->, but the table prints 0.94. This adds to the Fig. 10a point (1.0/0.88 → about 94% accuracy, which checks out at 0.938–0.942 for either class order).

Fix (optional): Add to the Fig. 10a bullet: "and its F1 of 0.94 does not follow from its precision 0.95 and recall 0.97".

## Checks passed

- Numbers checked against the target: 214 features, 228-bit genome, 100 individuals/generations, 444/480/924 windows, 48-sample overlap, k = 7 vs k = 9, eight electrodes, Eq. (3) precision TP/(TP+TN), "228 (factorial)", the authors' limitations (vocabulary, latency, saline electrodes), and the computational-cost rationale for the single split.
- Sereshkeh 63.2% ± 6.4 offline (chance 57.8%) and 69.3% ± 14.1 online confirmed in the thesis.
- Labels: Rekrut 2025 (published 2025-07-02) is [concurrent] to the target (published 2025-04-10); Adedotun 2026 is [later].
- All nine DOIs resolve to the stated titles, venues and years. No banned pipeline words before the Appendix. `short` has no slot codes. M12 is raised because it undoes the named headline.

9 findings: 3 major, 6 minor.

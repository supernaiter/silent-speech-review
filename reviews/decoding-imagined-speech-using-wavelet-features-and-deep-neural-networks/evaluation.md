# Evaluator: a language model separate from the writer

Date: 2026-12-04. Review: decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks (target arxiv-2003.10433; INDICON 2019, doi:10.1109/INDICON47234.2019.9028925).
Inputs checked: review .md, compact.md, claims.md, notes.json, slots.json, verdict.json, extra.json, en.json, row.json, refs, plan.json, both audits, the target text and the source passages of every named paper, and Crossref.

Gate rerun: check_review.py 0 FAIL, 1 WARN (21 papers read besides the target, all from the reused topic tables; this review's own reads are 7, so the WARN is acceptable); verify_quotes.py 94 found, 0 missing. Body 6,998 characters (limit 7,000).

Severity counts: major 2, moderate 8, minor 11 (21 findings).

## Findings

### 1. Major: a [concurrent] paper is presented as priority and carries the M06 verdict
- Location: Verdict sentence 2 ("M06 is standard: the same group's AIBEC paper [2] [concurrent] used this channel-as-sample vote"); M06 body ("The AIBEC paper ... already treats CSP-selected channels 'as independent data vectors'"); verdict.json `short` and row `expert_take_short` ("carried over from the group's ref. [10]"); verdict.json `position`.
- Evidence: the target is first public 2019-12 (Crossref issued 2019-12). AIBEC 2019 met on 20–21 October 2019 in Vienna (conference listings), and arXiv 2003.09374 was posted on 2020-03. Both dates fall inside the 2019-06 to 2020-06 window, so the paper is [concurrent] either way. A [concurrent] paper never counts as prior. "Already", "used" and "carried over" all imply priority. The verdict can still be `standard` under the "difference not supported well enough to call" rule: there is no ablation, and 0 of 14 priors have a channel-as-sample pattern hit. But that has to be the stated reason.
- Fix: Verdict: "M06 is standard because no ablation separates the channel-as-sample vote from the wavelet features or the DNN; the same group's [concurrent] AIBEC paper [2] reports the same channel treatment on the ASU dataset." M06 body: replace "already treats" with "treats"; say the target cites it as ref. [10]. verdict.json and the row short: replace "carried over from the group's ref. [10]" with "shared with the group's [concurrent] ref. [10]". extra.json `open_items`: the AIBEC date is now settled (October 2019, [concurrent]), so remove the "unresolved" item.

### 2. Major: "the one prior result on all 11 KaraOne prompts" is false
- Location: M06 body ("Saha et al., the one prior result on all 11 KaraOne prompts, report 28.08% ...").
- Evidence: target Sec. II: "In 2018, Cooney et al. [9] used Mel frequency cepstral coefficients (MFCC) as features and SVM as classifier to classify all the 11 prompts in the KARAONE dataset". Table I copies Cooney's per-participant values. The review itself relies on Cooney's 22.43% for the headline arithmetic. Cooney 2018 (ISSC, doi:10.1109/ISSC.2018.8585291, published 2018-06) is therefore a prior result on all 11 prompts. The Saha numbers are correct: Table 5 gives 28.08 (EEG data) and 53.36 (phonological features) on 10% test data, and Sec. 3.2 gives 1913 signals from 14 individuals with an 80/10/10 random shuffle.
- Fix: write "Saha et al., the one prior ledger study on all 11 prompts besides Cooney et al. 2018 (the target's ref. [9]), report ...", or drop "the one".

### 3. Moderate: MultiDiffNet is described as "within subjects"
- Location: Verdict last sentence ("reports 17.57% within subjects [4]"); verdict.json `position`.
- Evidence: MultiDiffNet Sec. 4.1: "a seen-subject (intra-subject) split and an unseen-subject (cross-subject) split". Table 1 gives 17.57±1.16 with 14 subjects. This is one model trained on all 14 subjects and tested on held-out trials of those subjects. The target trains a separate model for each of 8 participants. "Within subjects" reads as per-subject training.
- Fix: "17.57% on held-out trials of 14 seen subjects with one pooled model, a validation split and three seeds [4]".

### 4. Moderate: point gaps computed across different protocols
- Location: M06 State of the art ("The target's 57.15% is 39.58 and 21.33 points higher under a weaker protocol (inference)").
- Evidence: the arithmetic is right (57.15−17.57=39.58; 57.15−35.82=21.33), but the three settings differ:
  - The target: per-participant 5-fold CV on 8 participants.
  - MultiDiffNet: one pooled model on 14 subjects, held-out trials.
  - Sharon and Murthy: leave-one-subject-out, which is a subject-independent task, not a "weaker protocol" version of the same task.

  Sharon and Murthy's 35.82% also comes from the "best performing model", which uses "HL-projected CorrNet features of the analysis+spoken phase EEG" (Sec. 5.1). Spoken-phase EEG enters training as a support phase. The rules forbid presenting numbers from different protocols as like-for-like, and the SoA line has to state the conditions that decide the result.
- Fix: drop the point gaps, or keep one and say it is not like-for-like. Add to the Sharon line: "subject-independent; spoken-phase EEG used as a training support phase". Add chance (1/11 = 9.09%) to both SoA cells.

### 5. Moderate: the criterion for the M06/M12 state of the art is unstated
- Location: M06 and M12 **State of the art**; slots M06/M12 `sota`.
- Evidence: the topic's published SoA is Jahangiri 2018 at 96.4% (four-class, subject-specific CV). The ledger sota_candidates go up to 99–100%. Carvalho et al. 2024 (doi-10.3389-fnhum.2024.1398065, Results) mention later 11-class KaraOne results with "nearly perfect performance ... including the 11-class problem" (Hernandez-Galvan 2023). That is a mention only and was not read. Choosing 17.57% is defensible, but only because of a criterion the text never states: separate validation data and seeds on all 11 prompts.
- Fix: state the criterion in the SoA line, e.g. "Among results on all 11 prompts that report a validation split and seeds, ...". The 17.57% then reads as best comparable work, not as the best value reported.

### 6. Moderate: "chosen on the evaluation folds" goes beyond the source
- Location: Verdict ("the architecture chosen on the evaluation folds (Sec. IV)"); verdict.json `position` ("chosen on the same folds"); en.json `limitations`.
- Evidence: Sec. IV says only: "This DNN architecture is adopted based on cross-validation performance of several DNN architectures." The paper does not say whether these were the reporting folds (notes t13, t55: no separate selection set is described). The M12 body ("Selection is not guarded") is correct.
- Fix: "the architecture chosen on cross-validation performance with no separate selection data (Sec. IV)".

### 7. Moderate: the Cooney comparison claims different "folds" with no support
- Location: Where the claims outrun the evidence, bullet 1 ("by Cooney et al. 2018, with other features, classifiers and folds"); Verdict ("not rerun on the same folds (inference)").
- Evidence: the target does not restate Cooney's protocol. extra.json `open_items` concedes that "its fold protocol is not restated in the target", and no notes entry covers Cooney's split. "Other features, classifiers" is supported by the Table I headers SVM+MFCC [9] and DT+MFCC [9]. "Other folds" is not.
- Fix: "copied from Cooney et al. 2018 (Table I, 'reported in the literature', Sec. V), not rerun on the target's folds". Do not say Cooney's folds differ.

### 8. Moderate: the 8-of-14 participant question ignores the KaraOne precedent
- Location: Where the claims outrun the evidence, last bullet ("Table I uses S01 to S08 without a reason"); Questions ("Why were 8 of the 14 KaraOne participants used?"); en.json `limitations`.
- Evidence: Sharon and Murthy, Table 1 (nS column), list Zhao and Rudzicz 2015, the KaraOne paper, with 8 subjects. Table I of the target gives Cooney values for exactly s01–s08, so the target's subset matches its baseline's subset. Saying the paper does not state a reason is correct. Presenting the 8 as an unexplained choice overstates the issue.
- Fix: "Table I uses S01 to S08, the subset of the original KaraOne analysis (8 subjects in Zhao and Rudzicz 2015, as tabulated by Sharon and Murthy [5]) and of the copied baselines; the remaining 6 are not evaluated." Rephrase the question to ask whether the method was run on all 14.

### 9. Moderate: the M12 table count is a mention count but is not labelled so
- Location: 13-components table, M12 row ("of 14 prior (pattern match 11)"); slots M12 `matched: 11`.
- Evidence: `matched_tier` says "mention count", and the M12 prose and Appendix say "mention count", but the rendered cell does not. The brief requires mention or pattern counts to be labelled as such, or `matched=null`.
- Fix: write "Chance stated or tested; mention count" in `field`, or set `matched` to null.

### 10. Moderate: the target's own cited priors are named but not classified
- Location: Appendix M06 ("Named by citation in the target: Wang 2013, DaSalla 2009, Brigham and Kumar 2010, Balaji 2017, Cooney 2018"); same list in the M12 entry and extra.json.
- Evidence: these five lie outside the 14-study denominator, and the Appendix gives no classification and no "unclassified" count for them. Target Sec. II describes four of their decoder stacks:
  - DaSalla: "CSP ... and nonlinear SVM"
  - Brigham: "autoregressive (AR) coefficients and k-nearest neighbor"
  - Balaji: PCA and an ANN
  - Cooney: MFCC with SVM, and DT in Table I

  All four are hand-crafted features with a shallow classifier. Wang's classifier is not described. The target's ref. [8] (Sereshkeh et al. 2017, TASLP) appears in the population only through the 2018 thesis; the Appendix should say so. The brief asks for counts with denominators and for these priors to be described through the target's citation and labelled.
- Fix: "Five further priors cited by the target are outside the 14 ledger studies; described through the target's citation (Sec. II), 4 use hand-crafted features with a shallow classifier and 1 (Wang 2013) is unclassified; their chance reporting is unclassified." Note that Sereshkeh 2017 (ref. [8]) is counted as the 2018 thesis.

### 11. Minor: the authors' stated reason for CV only is dropped
- Location: M12 body ("Selection is not guarded: 'only cross-validation is performed' ...").
- Evidence: the full sentence in Sec. IV is "Because of the availability of very limited data, only cross-validation is performed." The rules ask for authors' caveats to be credited. The review does credit the trial-grouping caveat (Sec. V).
- Fix: quote the full sentence and credit the stated reason, then say why it does not cover architecture selection.

### 12. Minor: the chance level assumes balanced classes
- Location: M12 Usual approach ("for 11 classes chance is 9.09% (inference)").
- Evidence: the trials per class are not reported (notes t75).
- Fix: "1/11 = 9.09% if classes are balanced (inference); the paper gives no class counts".

### 13. Minor: the Wang et al. finding is stated too strongly
- Location: Where the claims outrun the evidence, bullet 4 ("found no effect of a 15-channel Broca and Wernicke set").
- Evidence: Nguyen et al. Sec. 1: "No specific effect on the classification accuracy was reported from the choice of setup though."
- Fix: "reported no specific effect of".

### 14. Minor: the M05 note overstates the channel overlap with Nguyen et al.
- Location: slots M05 `note` ("channels match the CSP channels of [@nguyen2018inferring]"); extra.json `unchanged.M05` ("following the same group's ref. [10]").
- Evidence: Nguyen Sec. 4 names "FC3, F5, FT7 (Broca's area) and CP5, TP7, CP3 and P5 (Wernicke's area)" in a time-frequency analysis, not a CSP list. Only FC3, F5 and FT7 overlap the target's 11 channels. The CSP-backing claim is the target's own (Sec. III-B). AIBEC chose 9 CSP channels on the ASU montage (Abstract), so "following ref. [10]" is unsupported.
- Fix: "Authors cite CSP analysis of [@nguyen2018inferring] (Sec. III-B); 3 of the 11 channels (FC3, F5, FT7) are among the Broca channels Nguyen et al. name (Sec. 4)." Drop "following ref. [10]".

### 15. Minor: the covariance-matrix point is given the wrong location
- Location: M06 Usual approach ("features from all channels enter one vector or one covariance matrix, as the authors note (Sec. I)").
- Evidence: Sec. I covers only "concatenating the features to form a single feature vector". The covariance and Riemannian point is in Sec. III-B ("Reimannian manifold features used by Nguyen et.al [6] ... cannot be used").
- Fix: "(Sec. I; Sec. III-B)".

### 16. Minor: "3, all from Saha et al." hides that the three are one design lineage
- Location: M06 Usual approach; Appendix ("CNN or recurrent 3").
- Evidence: Saha 2019a, 2019b and 2019c come from one group. The published table's Saha entry records that the ICASSP paper is "extended by" the Interspeech paper. Counting them separately is allowed (distinct papers), but the reader should know the 3 are one group's hierarchical CNN/LSTM line.
- Fix: "3 papers from one group (Saha et al.), one hierarchical CNN/recurrent line".

### 17. Minor: the Appendix confuses "read in full" with passage reads, and the recall line is inconsistent
- Location: Appendix M06 ("Papers read in full: [2], [6], [5], [4]"); Appendix M12 ("Known-item recall of the table: 0.0 (4 seeds; three of them are in the 14-study population, one is [later])").
- Evidence: verification_status says that for each comparator only "the passages holding the cited values" were read. The M12 audit's `known_item_recall` is `seeds_in_wiki: 1, found: 0`, with 4 listed as missed, which does not match "4 seeds". This recall belongs to an earlier target's seed set, while Suppes 1997 and Min 2016 appear in this review's 14-study population.
- Fix: write "Papers read (passages with the cited values): ...". Either drop the M12 recall line or restate it with the audit's numbers and say that it is the table's recall for an earlier target.

### 18. Minor: Cooney et al. 2018 has no reference entry
- Location: Verdict, Where the claims outrun the evidence bullet 1, slots M12 `note`.
- Evidence: Cooney carries the headline arithmetic but has no [n] and no locator. Crossref: doi:10.1109/ISSC.2018.8585291, "Mel Frequency Cepstral Coefficients Enhance Imagined Speech Decoding Accuracy from EEG", ISSC 2018, pp. 1–7, published 2018-06.
- Fix: add it to refs.json as prior, the target's ref. [9], "values copied into Table I of the target", and cite it.

### 19. Minor: JSON wording and dates
- Location: extra.json and <slug>.json `verification_status.open_items` ("is named through the target's Table I"); extra.json `concurrent`/`later_same_design` ("Sharon and Murthy 2020-11").
- Evidence: "named through" is a near-variant of the banned "named only through". Crossref dates SMM 2020 (doi:10.21437/SMM.2020-5) to 2020-10-23. It is [later] either way.
- Fix: "Cooney et al. 2018 (ISSC) is the source of Table I's MFCC columns; its split is not stated in the target." Date Sharon and Murthy 2020-10. Remove the AIBEC open item (see finding 1).

### 20. Minor: two en.json fields have no notes support
- Location: en.json `session` ("One recording session per participant"); en.json `sensor` ("KaraOne 62-channel scalp EEG").
- Evidence: notes t54 says session identity is not specified in the target. The target gives no channel count. KaraOne used a 64-channel cap (Sharon and Murthy Sec. 4; Carvalho 2024), and Sharon and Murthy work on 62 EEG channels.
- Fix: session: "Not stated; five-fold trial-grouped cross-validation per participant". Sensor: "KaraOne 64-channel cap; 11 electrodes used".

### 21. Minor: appended topic-table entries carry no `used_by`; a [concurrent] same-task comparator is left unnamed
- Location: both audits. The appended `read_fulltext` entries (arxiv-2003.09374, arxiv-1904.05746, arxiv-2011.02195, arxiv-2511.18294 in M06; doi-10.1088-1741-2552-aa8235 "Abstract; Sec. 1" and oa-W3088488915 "Ch. 5" in M12) have no `used_by`. Text: the [concurrent] list in the Appendix.
- Evidence: every earlier per-target entry in these tables carries `used_by`/`by`. Append-only is otherwise respected: no published key was changed or removed, and the 4 new keys per table are slug-suffixed. The appended entries contain none of the banned wording. Singh and Gumaste (arxiv-1911.04255, [concurrent] 2019-11; journal version arxiv-2010.03360) classify all 11 KaraOne categories with 10-fold stratified CV and state "that for 11 class classification is 0.0909" (Sec. 4.2.4). This is a [concurrent] comparator on the same task with a stated chance level.
- Fix: add `used_by` with this slug to the appended entries. Optionally name Singh and Gumaste [concurrent] in M12 as the one contemporaneous 11-prompt study that states chance (it is not prior and not a missed citation).

## Checked and correct
- Dating: INDICON 2019, Crossref issued 2019-12. Window: prior before 2019-06, [concurrent] 2019-06 to 2020-06. Saha 2019 (arXiv 2019-04) is prior, and its absence from Sec. II and Table I is a fair point. MultiDiffNet (2025) and Sharon and Murthy (2020-10) are [later].
- Headline arithmetic: 57.15−22.43 = 34.72 points; 34.72/22.43 = 155% relative. Table I column headers "SVM+MFCC [9]" and "DT+MFCC [9]" with [9] = Cooney, Folli, Coyle 2018 ISSC. Sec. V: "along with other results reported in the literature". Per-participant values in notes t22–t37 match Table I. Column means 22.43 / 21.20 / 57.15 recompute exactly.
- Participants: 8 (s01–s08). Range 37.43 (s05) to 84.23 (s03). Sample SD 16.26 (population SD 15.21; "standard deviation" is fine because it is marked inference).
- M06 tally: 9/14 hand-crafted with a shallow classifier, 3 CNN/recurrent, 2 other; 0 channel-as-sample hits among the 14; 6 [concurrent]; 3 date unresolved. All agree with extra.json and the audit `at_target_time` entry.
- SoA values: MultiDiffNet Table 1, "MultiDiffNet + Mixup 14 11 17.57±1.16 ... 12.12±0.38", three seeds (App. D.1), train/val/two test splits (Sec. 4.1). Sharon and Murthy Sec. 5.1 give 35.82% leave-one-subject-out on the 11 prompts and a per-channel plurality vote over 10 channels plus the channel average (Sec. 3).
- M12 priors: Deng 2010 Sec. 3 "Assuming a binomial mass of n = 300, p = 1/3". Sereshkeh 2018 Ch. 5 and table notes: upper limits of the 95% binomial confidence interval of chance (57.8%, 60.4%, 39.1%). Nguyen et al. Abstract: "in all cases significantly above chance level". The target states no chance level, test or spread (Table I and Sec. V checked). The behind rule is met: 3 earlier ledger papers, all read, best comparable named. AIBEC Table I reports mean ± SD over 10 folds per subject.
- Trial-grouped split: Sec. V, "it is ensured that all the channels corresponding to a trial are either in the training set or in the test set", together with the authors' leakage caveat. The review credits this correctly.
- Cue-window and correlated-votes points: both are marked "(inference)". The quotes are exact: "only the first 3000 samples (3 seconds) of collected data" (Sec. III-B); "the high correlation present between the signals of various channels" (Sec. III-B). The Sec. III-A stage list (rest, cue, imagery, articulation) is cited. Both are framed as conditional, which is acceptable.
- Quotes: all review quotes appear in the sources, apart from PDF hyphenation breaks.
- DOIs (Crossref): 10.1109/INDICON47234.2019.9028925, 10.1088/1741-2552/aa8235 (issued 2017-12-01, print 2018), 10.1088/1741-2560/7/4/046006, 10.21437/Interspeech.2019-3041, 10.21437/SMM.2020-5 all resolve to the stated titles and authors. hdl 1807/97898 resolves.
- Text checks: no CJK characters in any file. No banned wording in the .md, slots, verdict, plan, refs, extra, row or the appended audit entries (only the near-miss in finding 19). Body 6,998 characters.

## Top findings
1. M06 standard rests on a [concurrent] paper described with priority wording ("already", "carried over"). AIBEC met in October 2019, so it is [concurrent]. Rest the verdict on the missing ablation.
2. "The one prior result on all 11 KaraOne prompts" is false: Cooney 2018, the target's own Table I baseline, is a prior 11-prompt result.
3. The SoA lines mix protocols. MultiDiffNet is a pooled model on seen subjects, not "within subjects". Sharon and Murthy is subject-independent and uses spoken-phase EEG as a training support phase. The 39.58/21.33-point gaps and the criterion behind the 17.57% choice need restating.
4. "Architecture chosen on the evaluation folds" and "Cooney's other folds" both go beyond the source.
5. The target's own cited priors (DaSalla, Brigham, Wang, Balaji, Cooney) are named but not classified or given a denominator. The M12 table count is a mention count without the label.

Sources for the AIBEC date: [IEEE-hosted AIBEC 2019 listing](https://ewh.ieee.org/soc/ras/conf/financiallycosponsored/sii/SII2019/www.aconf.org/conf_166551.html), [event listing](https://biocontact.ihu.edu.gr/events/2019-10-20/).

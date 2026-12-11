Evaluator: a language model separate from the writer

# Evaluation: Classification of Imagined Speech Using Siamese Neural Network (arxiv-2008.12487)

Scope checked: the review body, verdict.json, slots.json, the M06 audit (target-suffixed keys), notes.json and extra.json, against the target text (arXiv v1, all pages incl. Tables I-IV and the reference list), the 2024 systematic review (pmc-11679664-srcls, results table), Carvalho et al. 2024 Table 1 (pmc-11140152-delaydiff), Lee et al. 2021 (doi-10.1109-tnsre.2021.3096874), Cooney et al. 2020 (pmc-7472624-hyperopt), arXiv API dates and DOI records.

Verified correct: 31.40 ± 2.73% (Abstract, Table II); chance 16.67% (§III.A); Table IV values 17.46/18.89/19.81/21.47; margins 9.93-13.94 (§III.B); <!--calc--> values 2.23, 13.6 and 4.80 ("within five points of chance"); margin m=0.5, k=5, 8-d embedding (Table I, §II.B); electrodes F3, F4, C3, C4, P3, P4 (§II.A); no EOG removal stated by the authors (§IV); contrastive EEGNet/DeepConvNet mentioned without values (§IV); the Table IV label/reference mismatch (refs 17, 18, 19, 23 are Dasalla, Shahtalebi, Coretto, Saha); 45.00 ± 3.13% per-subject 5-fold CV in Lee et al. 2021; EEGNet 24.90% in Cooney et al. 2020; 34% in Carvalho et al. 2024. All DOIs and arXiv ids match their titles, venues and years. Body 6,509 characters; English only; no banned or pipeline words before the Appendix; `short` has no slot codes; no M12 section; state-of-the-art cells are "–" except M06.

Counts checked: 0 of 28 prior and 0 of 13 [concurrent] pair-based objectives match the target-suffixed audit decisions (17 collection + 11 added; 13 [concurrent] includes listed). I found no earlier imagined-speech EEG decoder with a pair or triplet objective; the zero holds, but the denominators need the corrections in findings 2 and 4.

Stober 2017: confirmed as a triplet (relative similarity constraint) objective on EEG: its indexed abstract and the arXiv precursor (1511.04306) describe encoders trained so that two same-class trials are more similar to each other than to a trial of another class, on OpenMIIR music perception and imagination EEG. The review's use of it as precedent is correct (see finding 5 for wording and reading).

## Findings

1. **Major. The at-publication standing rests on a figure the review has not read, and its comparability is asserted, not shown.**
   Text at fault: verdict.json `standing.basis`: "2.23 points below an earlier reported six-class result under a comparable within-subject protocol"; `standing.at_publication`: "below the best"; M06 section: "On results, the earlier six-word figure of 33.63% [[2]](#ref-2) is 2.23 points above the headline".
   Evidence: the only source for 33.63% is one row of the Alzahrani et al. 2024 table ("RWE, VMD SVM-rbf ... Accuracy K-fold cross-validation 33.63% Subject-dependent"). K, whether all 15 subjects and all 40 trials per word were used, and whether CV was per subject or over pooled subject-dependent data are not given there; extra.json itself records the INDICON paper as closed access. rules.txt: "Do not rest a verdict on a paper you have not read". The Verdict sentence says this honestly ("that a 2024 systematic review lists"), but the M06 section and `basis` cite [2] alone and call the protocol "comparable". In addition, the 2.23-point gap is smaller than the across-subject SD of 2.73, so "below the best" is stronger than the evidence.
   Fix: in the M06 section cite "[[2]](#ref-2), as listed by [[3]](#ref-3)"; in `basis` replace "under a comparable within-subject protocol" with "listed as subject-dependent K-fold CV (K and subject handling not given)"; change `at_publication` to "not above the best reported" (or "on par with") and word the Verdict's first clause to "did not exceed the 33.63% ...", unless the INDICON paper is obtained and its protocol shown to match.

2. **Major. A higher earlier six-class result on the same dataset, listed in the very table the review relies on, is neither decided nor mentioned.**
   Text at fault: Verdict "the result does not clear the best earlier six-word number"; `standing.prior_best`; Appendix population "28 prior in total".
   Evidence: Alzahrani et al. 2024 table: "García-Salinas et al. (2018) [22] Coretto et al. (2017) ... CWT, PARAFAC ... SVM-linear Multiclass classification (6 classes) ... K-fold cross-validation, ANOVA 59.7% (For the first three subjects only) Subject-dependent" (MICAI 2018, LNCS 11289, pp. 239-249, doi:10.1007/978-3-030-04497-8_20; prior). Carvalho et al. 2024 Table 1, which the writer read, lists the same study as "PARAFAC + SVM 10-fold CV (S01-S03) ... Vowels 60%"; a 2022 Chinese review (pmc-10950764-speechimgrev) lists it as six words, 59.70%. Whatever the class set, it is a prior imagined-speech EEG decoder on the Coretto data and is absent from the 28.
   Fix: add it to the prior population (hand-crafted features with a shallow classifier; 29 prior, still 0 pair-based) and add one clause to the standing and M06 section: "a 59.7% tensor-decomposition result (García-Salinas et al. 2018) covers only three of the 15 subjects and is listed for vowels by one review, so it is not a matched comparison." Add its reference.

3. **Minor. "Today" names the best same-protocol result but does not decide the higher Coretto six-class numbers under other protocols.**
   Text at fault: M06 "State of the art: On the same six words under per-subject 5-fold cross-validation, the best result is the same authors' 45.00% (2021)".
   Evidence: the same 2024 table lists Kamble et al. 2022 (SPWVD-CNN, 60.42%) and Kamble et al. 2023 (ARADWT + bagging, 72.36%) on six Coretto classes, both "Subject-independent", and Biswas and Sinha 2022 at 40.59% (subject-dependent, 5-fold per Carvalho 2024). I found no higher same-protocol result; 45.00% holds as the matched best.
   Fix: one Appendix sentence: "Higher six-class figures (60.42%, 72.36%; Kamble et al. 2022, 2023) are reported under a different, subject-independent protocol and are excluded; Biswas and Sinha 2022 reach 40.59% under subject-dependent 5-fold CV."

4. **Minor. Two items are labelled [concurrent] although they fall outside the ±6-month window by date.**
   Text at fault: reference 6 "Concurrent ... [concurrent]"; M06 "[[6]](#ref-6) [concurrent]"; Appendix "[concurrent] 2020-02 to 2021-02, month resolution" and "[concurrent]: 13".
   Evidence: arXiv API: 2002.00904 (Shahtalebi et al.) v1 2020-02-03; target v1 2020-08-28: 207 days apart, beyond six months. arxiv-2002.01116 (counted among the 13 [concurrent]) v1 2020-02-04 is likewise prior. writer_lessons: "±6-month window using the first-public date".
   Fix: relabel Shahtalebi et al. as prior (in references, M06 text and Appendix); move arxiv-2002.01116 to prior (prior 29 or 30 with finding 2, [concurrent] 12); state the window by day (prior before 2020-02-28).

5. **Minor. The "standard" verdict relies on two cross-paradigm priors that were not read, and the objective of one is understated.**
   Text at fault: "for the pair training the authors cite a similarity-constraint EEG encoder [[5]](#ref-5) and a Siamese contrastive CNN for four-class motor imagery [[6]](#ref-6)"; Appendix read list (neither [5] nor [6] is read; extra.json lists only the abstract of [6]).
   Evidence: these two works are the deciding priors for "imported from cited EEG work" (SKILL step 4: deciding priors named and read). Stober 2017 does train a triplet relative-similarity objective on EEG (confirmed above), so the conclusion holds.
   Fix: read [5] and [6] at the method passage and add them to the Appendix read list; describe [5] as "a triplet similarity-constraint encoder on music perception and imagination EEG".

6. **Minor. The rule that turns "earliest in imagined speech" into `standard` is not stated.**
   Text at fault: "None of the 28 earlier decoders and none of the 13 [concurrent] ones uses a pair-based objective (Appendix), so within imagined speech the design is the earliest." followed by "Verdict: standard".
   Evidence: under SKILL step 4 rule (a), zero of N earlier studies in the declared topic qualifies as `ahead` by design; rules.txt says to follow field-wide precedent from any signal "or justify a narrower boundary explicitly". The review uses both boundaries without saying which decides.
   Fix: add "Judged across EEG, not imagined speech alone, the design has earlier precedents ([5]; [6], prior), so it is standard." Keep the imagined-speech zero as a fact.

7. **Minor. The 22.01% cross-entropy control cannot be traced in the 2021 paper's text.**
   Text at fault: "The authors' later same-network control, 22.01% with cross-entropy against 45.00% with the contrastive loss on spectral input [[4]](#ref-4)".
   Evidence: the text and PDF text layers of doi-10.1109-tnsre.2021.3096874 contain the sentence "we classified the base class using the cross-entropy loss based on the proposed CNN architecture" but no "22.01"; Table III is an image. The notes.json quote does not contain the number.
   Fix: confirm 22.01% from the Table III image and add it to the notes quote. If it cannot be confirmed, write "the authors' 2021 paper reports a cross-entropy run of the same CNN below the contrastive result (Table III)".

8. **Minor. The dataset paper's six-word figure is given as the dataset paper's own value.**
   Text at fault: "the dataset paper the authors cite gave 19.60% on the words (§I) [[11]](#ref-11)".
   Evidence: the 19.60% is the target's citation (§I). Simistira Liwicki et al. 2022 and Gasparini et al. 2022 cite the dataset paper at 18.58% for six words and 22.32% for vowels (the target says 22.72%).
   Fix: "which the authors cite at 19.60% (§I) [[11]](#ref-11)".

9. **Minor. The usual-approach label puts hand-crafted pipelines under "class-prediction training".**
   Text at fault: table cell "Class-prediction training (27)"; slots `field`.
   Evidence: 17 of the 27 are hand-crafted features with a shallow classifier, which train no encoder at all. The design contrast is "no pair-based objective".
   Fix: "Class-label training, no pair objective (27)".

10. **Minor. The known-item recall is uninformative.**
    Text at fault: Appendix "Known-item recall 1.0 (2 of 2)".
    Evidence: the seeds are the target and its own 2021 journal successor (audit `known_item_recall_...seeds`), which any Siamese search finds.
    Fix: use independent known items from the population, for example Saha et al. 2019 ICASSP, Cooney et al. 2020 and Pressel Coretto et al. 2017, and report the recall.

Count: 10 findings (2 major, 8 minor).

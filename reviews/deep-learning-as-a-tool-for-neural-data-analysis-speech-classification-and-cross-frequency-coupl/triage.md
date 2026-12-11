# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Many-class unit classification existed before 2017-09 (Brumberg 2011, 38 phonemes, 16-21%; Mugler 2014), so rule (c) does not fit; no earlier intracranial decoder classifies speech units with a network and the deciding priors were read, so rule (a) holds. | Verdict sentence 2; M06 section last sentence; slots M06 note; verdict.json position |
| 2 | accepted | Mao et al. 2026 (arXiv 2607.14086, Sec. 3 and App. A) train a network on the same public recordings to predict full syllables, pooled across participants with a temporal 80/20 split; protocol not matched. | Verdict sentence 1; State of the art line; Appendix later search; verdict.json standing basis; new [later] reference |
| 3 | accepted | v1 and the journal also differ in band definitions (journal Signal processing: theta 4-7, alpha 8-14, beta 15-29); attribution to preprocessing alone is not stated by the paper. | Verdict sentence 4 ("revisions ... including preprocessing"); Version drift bullet; first question |
| 4 | accepted | EMBC abstracts (PubMed): Jiang 2016 HMM, Bouchard and Chang 2014 principal components regression, Blakely 2008 SVM, Zhang 2012 template correlation; Pailla 2016 and Herff 2016 name no decoder family. Martin 2016 uses an SVM with a nonlinear time-alignment kernel. Population 22, 0 network classifiers; usual design relabelled "trained non-network decoder" (17 of 22). | Usual approach line; Appendix population and labels; audit usual_approach, target_time_population, target_time_tally; slots M06; verification_status |
| 5 | accepted | Chartier 2018 (Neuron, online 2018-05) decodes articulator kinematics with an LSTM; Stavisky 2018 EMBC (2018-07) names no decoder family in its abstract. | Appendix concurrent: 7, 1 with a network (regression, not unit classification); new [concurrent] reference |
| 6 | accepted in part | The S1 Appendix yamls folder holds 61 YAML files (README.txt is outside it), so "5 of 61" stands; EC9_a_ds does have three hidden layers (f0, f1, f2), outside the 1-2 range of S1 Table. | Depth bullet |
| 7 | accepted | Eq. 6 does not state per-fold or pooled confusion matrices. | Channel capacity bullet (conditional wording); Verdict last sentence; new question |
| 8 | accepted in part | Standing kept as first of its kind; earlier many-class sets (Brumberg 2011, Mugler 2014) and the v1 approximate capacity, 1.3 against 0.75 bits (v1 Table 1), added. | Verdict sentence 1; verdict.json standing prior_best and basis |
| 9 | accepted | Qualifier made explicit. | verdict.json short |

Counts: 7 accepted, 2 accepted in part, 0 rejected.

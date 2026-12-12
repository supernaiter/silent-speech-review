# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Sec. 4.1: "We applied this original technique to our data"; the 9.2% is an in-table re-run, the Table 1 scoring set is unstated, and Toda and Shikano's 11.1% differs in input, language, speaker and data. | verdict.json standing (no shared measure, prior_best null), short, Verdict sentence 1 |
| 2 | accepted | McLoughlin et al. 2013 Sec. 1 ("which estimates pitch and voicing") and Meenakshi and Ghosh 2017 Sec. 1 ("energy ratio between higher and lower frequencies, was employed by Morris et al.") describe Morris and Clements 2002 as a prior whisper converter with a voicing decision apart from pitch. Added it, the same authors' ICASSP 2002 paper (prior, unclassified) and Ahmadi et al. APCCAS 2008-11 (concurrent, unclassified); prior population 8, F0 predicted 2; absence claim bounded to the collection. | M06 section, Verdict sentence 2, Appendix, audit slug keys, extra.json, refs (3 added) |
| 3 | accepted in part | The 2026-12-09 rule does not withhold "ahead" by design for one speaker, so the repetition argument alone is rejected; but after finding 2 the design difference narrows to a trained classifier against an energy-ratio voicing measure known only from later descriptions, which cannot carry "ahead". M06 set to standard. | slots.json M06, Verdict, M06 section, audit verdict key |
| 4 | accepted | Crossref: 10.21437/Interspeech.2008-422, Tran, Bailly, Loevenbruck, Jutten, pp. 1465-1468, 2008-09-22; figures quoted come from that version (Sec. 3.1.1, Table 1). | refs: tran2008improvement replaces the journal entry; journal noted as later extension; "the group's" |
| 5 | accepted | Not an arXiv paper. | linkedin.txt deleted |
| 6 | accepted | The paper gives "current ± 8 frames" with no frame shift. | M06 table cell now "±8-frame PCA segment" |
| 7 | accepted | Process wording and unbounded absence claim. | Clause removed from M06 section; Appendix bounds the main-text step to the collection |
| 8 | accepted in part | Checker counted 6,820 before triage (under the limit); body trimmed to 6,867 after additions. | Draft |
| 9 | accepted | Sec. 4.3.1 is hedged ("This might be caused by..."). | Claims section, quoted as a suggestion |
| 10 | accepted | Row fields were empty. | key_result and limitations filled in the row |
| 11 | accepted | Later bound copied from the sister review. | Audit decisions re-dated "after 2008-11" |

Counts: 9 accepted, 2 accepted in part, 0 rejected.

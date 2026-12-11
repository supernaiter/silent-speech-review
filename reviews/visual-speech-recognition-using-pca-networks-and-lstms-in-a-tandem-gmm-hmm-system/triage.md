# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Jeon and Kim 2022 Table 2 gives 98.31 frontal on the phrase set, same split with twelve test speakers (Sec. 3.1); the column header reads "Top 10 Accuracy" and the value is one reported run with data augmentation. It is now the best reported value, and 93.6 (ten runs) is kept as the best with repeated runs. The M05 multi-view cell is unchanged because Jeon and Kim report single views. | Verdict s1, M06 State of the art, M06 table cell, standing.today, refs, both audits (state_of_the_art and read_fulltext under this review's keys), ten-phrase audit candidate decision |
| 2 | accept | Petridis et al. 2019 Table 1 lists Saitoh 85.6, Lee 82.8/81.1, Chung and Zisserman 2016b 94.1 (ACCV 2016 challenge) and the target at 74.1. | Verdict s2, standing.basis, notes s6/s7 |
| 3 | accept | Petridis 2019 s.d. 1.0 is a run spread on the test split, not cross-validation uncertainty; measures differ; Sec. 4.2 tuning on training speakers precedes cross-validation on the whole data. | Result ground dropped (Verdict, M06, slots note); points moved to the cross-validation bullet |
| 4 | accept | Wand et al. Sec. 3: "All experiments are speaker-dependent". | M06 text, refs note, notes p4/p5 |
| 5 | accept | Petridis 2017 Table 1 lists the 73.0 latent-variable baseline. | Verdict s1, short, standing |
| 6 | accept | Sec. 4.2 says only "leave-one out cross-validation scheme on the whole data". | Verdict s1, M12 cell |
| 7 | accept | Sec. 4.2 quote. | Questions |
| 8 | accept | Sec. 4.2: frontal plus 30 degrees is also the best pair in cross-validation (nearly 83%). | View-pair bullet |
| 9 | accept | Sui 2015-12 and Ninomiya 2015-09 are prior to 2016-05. | refs notes |
| 10 | accept | Process wording in reference notes and the Appendix. | refs notes, Appendix |
| 11 | reject in part | The reference backs no claim, but the gate requires every deciding prior read in the topic table (read_fulltext, role prior) to be cited while M06 is ahead, and the topic table's entry carries the pid doi-10.2197-ipsjtcva.7.64, which has no page in the collection, so the reference build refuses that pid. The reference is kept, with the pid added to the built references; the bibliographic data are correct. | open item for the operator |
| 12 | reject | Design counts in text or JSON must come from per-study labels, never from keyword mention counts; the 96 of 122 count is a mention count dated against a different target. | none |
| 13 | accept | Ref 3 is the 2020 journal version of a 2019 preprint. | M06 State of the art |
| 14 | reject | This review's key state_of_the_art_<slug> already carried timing "later"; the "prior" value is the published key of the topic table, which stays unchanged. | none |

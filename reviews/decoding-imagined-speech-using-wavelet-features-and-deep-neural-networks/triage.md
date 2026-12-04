# Triage: decoding-imagined-speech-using-wavelet-features-and-deep-neural-networks

Evaluation: 21 findings (2 major, 8 moderate, 11 minor). Applied 20, rejected 0, partly applied 1. No verdict changed (M06 standard, M12 behind).

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | AIBEC dated October 2019 (conference listing) or 2020-03 (arXiv); both in the 2019-06 to 2020-06 window, so [concurrent]. The verdict now rests on the missing ablation. | Verdict s2; M06 body ("treats", "cited by the target as reference 10"); verdict.json short/position; slots M06 note; refs first_public 2019-10; open item removed |
| 2 | applied | Target Sec. II (notes t87): Cooney et al. classify all 11 prompts. | M06 body: "Besides Cooney et al., the other prior result on all 11 prompts, Saha et al." |
| 3 | applied | MultiDiffNet Sec. 4.1 (c11): one model, seen-subject split. | Verdict; M06 SoA "one pooled model, held-out trials of 14 seen subjects"; slots; verdict.json |
| 4 | applied | Sharon and Murthy Sec. 5.1 (c21): best model uses analysis+spoken phase EEG. | Point gaps removed; Sharon line says subject-independent with spoken-phase support; slots M06 sota adds chance 9.09% |
| 5 | applied | Selection criterion stated. | M06 SoA "Among 11-prompt KaraOne results with a validation split and seeds" |
| 6 | applied | Sec. IV (t13): selection on cross-validation performance, folds not named. | Verdict, M12 body, slots M03, verdict.json, en.json |
| 7 | applied | No notes entry on Cooney's split. | Claims bullet 1 and Verdict: "not rerun on the target's folds"; "other folds" removed |
| 8 | applied | Sharon and Murthy Table 1 (c22): Zhao and Rudzicz, 8 subjects. | Claims bullet 5 rewritten; question now asks whether all 14 were run; en.json; slots M11 |
| 9 | applied | Mention count must be visible. | slots M12 field "Chance stated or tested (mention count)" |
| 10 | applied | Target Sec. II (t38-t49) describes DaSalla, Brigham, Balaji, Cooney stacks; Wang unclassified. | M06 usual approach; both Appendix entries; audit named_by_citation_classified; Sereshkeh 2017 counted as the 2018 thesis |
| 11 | applied | Sec. IV (t17). | M12 body quotes the full sentence |
| 12 | applied | t75: class counts not reported. | M12 usual approach |
| 13 | applied | Nguyen Sec. 1 (c17). | Claims bullet 4 "reported no specific effect" |
| 14 | applied | Nguyen Sec. 4 (c18) names FC3, F5, FT7; AIBEC chose 9 CSP channels on ASU. | slots M05 note; plan M05 |
| 15 | applied | t88, Sec. III-B. | M06 usual approach "(Sec. I; Sec. III-B)" |
| 16 | applied | Saha 2019a-c are one group. | M06 usual approach; Appendix "CNN or recurrent 3 (one group)" |
| 17 | applied | Comparators read in passages; M12 recall seeds_in_wiki 1, found 0. | Appendix "Papers read (passages with the cited values)"; M12 recall line restated |
| 18 | applied | Crossref 10.1109/ISSC.2018.8585291, Cooney, Folli, Coyle, ISSC 2018, pp. 1-7, issued 2018-06. | refs.json new entry, cited in Verdict, M12 note, claims bullet 1 |
| 19 | applied | Crossref SMM 2020 dated 2020-10. | open_items rewritten; audit Sharon date 2020-10 |
| 20 | applied | t54 (session unstated); Sharon Sec. 4 64-channel cap. | en.json sensor and session |
| 21 | partly applied | used_by added to all six appended read_fulltext entries. Singh and Gumaste not named: its 11-class chance statement was not found in the wiki text of arxiv-1911.04255, and it is [concurrent], so it changes no verdict. | audits |

Body after triage: 6,955 characters. Dropped for length: the M04 next-step item, the separate Saha claims bullet (folded into M06), the optimizer question (M03 stays not reported in the table), and the AIBEC fold-spread sentence.

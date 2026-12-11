# Triage: unsupervised-clustering-and-ensemble-learning-for-classifying-lip-articulation-in-fingerspelling

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Random stratified clip split over seen signers (cell 15) tests the same condition as a held-out-repetition split; after finding 2, 13 of 21 earlier letter studies test on seen speakers | M12 usual approach rewritten (target follows the majority); behind rests on the 5 held-out-speaker precedents and the Sec. 5 claim; slots M12 field/n/matched; M12 audit slug-suffixed usual approach |
| 2 | accept | arxiv-1601.05861 Table 4 is "SSD speech recognition on AvLetters" (SI only on OuluVS); w2812118123-iasiss runs MS/SI on CUAVE, AVLetters in related work only | Held-out speakers 7 -> 5, prior population 22 -> 21, repetitions 12; Verdict, M12 section, Appendix, verdict.json, slots; corrections recorded under slug-suffixed keys of the M12 audit |
| 3 | accept | arxiv-1810.03414 Table 5: DMF 75.87 with video input, multimodal training, four speakers train and one test | 36.8% now qualified as trained and tested on video only, 5-fold; DMF named with its reason for exclusion; DMF added to read_fulltext and refs |
| 4 | accept | arxiv-2505.13784 Sec. 2 describes Koller et al. 2014 as the first viseme recognition in sign language recognition; Sec. 3 uses a random 8:1:1 clip split; Crossref confirms Koller 2014 (ECCV, pp. 281-296) and the FG 2025 DOI | Koller 2014 added as prior (no record; M08 candidate with design not located); Pham and Avramidis added as [concurrent]; Verdict cites Koller for mouthing and for signer-independent evaluation |
| 5 | accept | Format rule: state-of-the-art cell only for the same task; arXiv v1 April 2019, journal 2020 | M12 sota cell set to "–"; section gives "arXiv 2019; journal 2020" |
| 6 | accept | M08 is the grouping step; a hand-stream fingerspelling accuracy is off-component | M08 State of the art line replaced (none comparable, bounded to the Appendix population); [3] kept in the Verdict standing only |
| 7 | accept | Hilder et al. use graph-based clustering (CLUTO) over pairwise DTW costs of segmented gestures, one speaker, no recognizer | Verdict and M08 text reworded to "same two ingredients" with those differences |
| 8 | accept | Clustering code is not released; subset relation implied by Sec. 3.2 | Sentence made conditional ("If, as §3.2 implies") |
| 9 | accept in part | cell 9 drops I2, MZ, TV (MZ and TV are the two signs, so I2 is the extra letter); folder names (cell 7) suggest fewer interpreters | I2 exclusion added; "apparently two interpreters by the set names" added as an inference |
| 10 | accept | Table 2: 0.43 at 5 clusters above 0.42 at 6; Table 3: "Clustering quality declines" at 5; Table 3 note: assessed "through classification performance" | Added to the leakage bullet |
| 11 | accept | Sec. 3.3 gives both "63% accuracy on the training dataset" and "62% accuracy on the training set"; cell 18 test accuracy 0.62 | Bullet rewritten |
| 12 | accept | Parelli has no record; the claim rests on Table 2 of [3] | Verdict now cites Koller 2014 and "[Parelli], as tabulated by [3]" |
| 13 | accept | Cell references are 0-based positions | "notebook cells counted from 0" added at first cell reference and in notes locations |
| 14 | accept in part | Synonym titles (lip gesture, mouth gesture, mouthing, visual phoneme, lip pattern, articulatory class) add 4 studies, none an earlier grouped-class decoder | Synonyms run and recorded in the Appendix and audit (49 keyword studies); claim kept bounded to the Appendix population |
| 15 | accept | House rule: marker before the full stop | Marker moved to the end of the first Verdict sentence |

Counts: 13 accepted, 2 accepted in part, 0 rejected. Standing unchanged (no shared measure).

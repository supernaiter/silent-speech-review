# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | SyncVSR Table 3 caption: "scores have a standard deviation smaller than 0.5"; Ma et al. 2022 Table 2 LRS3-only 38.6±0.4. The 1.1 and 0.8 leads exceed these, and without an LM the SyncVSR rows are 33.3 and 30.7, so the unstated LM can only widen the lead. Standing relabelled "new best". M02 not made `ahead`: staged versus SyncVSR's joint use of the same target, the margin is 0.45 points, below the ~0.7-point spread of a two-run difference, and input size and augmentation also differ. The review states in one sentence why no component can be credited. | Verdict s1-s2; standing; short; M02 section; linkedin |
| 2 | accept | Table 3 relative gains checked: LRS3 pose and occlusion gains grow, blur gains shrink; on LRS2 the hardest bin gains most for every condition. The augmentation and missing per-condition ablation confound now leads. | Verdict s4; claims-outrun bullet; short; field-needs M06 |
| 3 | accept | VALLR arXiv:2503.21408 is 18.7% on LRS3 with 30 h of video (Sec. 4, Fig. 1), first public 2025-03-27, so [concurrent]. Added to the standing and Verdict with its condition. | Verdict s1; standing.today; refs; notes s3-s4; M12 audit |
| 4 | accept | Crossref: 10.1109/CVPR52733.2024.02556 is ES3. | refs.json, rebuilt .md/.bib/.json; verification_status |
| 5 | accept | USR 2.0 v1 is 2026-02, within six months. | refs note |
| 6 | accept | Sec. 4.4.1 draws "complementary cues" from 28.45 to 28.24. | Verdict s3 |
| 7 | accept | The SD of a difference between two runs is about 0.71 (calc). | M12 section |
| 8 | accept | USR 2.0 uses far more data than the target's settings. | slots M12 sota set to "–" |
| 9 | accept | Evaluator compared v1 and v2: tables identical. | verification_status.first_public |
| 10 | accept | Applied findings 1-3 and the [concurrent] label. | linkedin.txt |

Counts: 9 accepted, 1 accepted in part, 0 rejected.

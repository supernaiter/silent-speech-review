# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Feng et al. 2020 Table 5: 48.0% on LRW-1000 without word boundaries (row before "+ Word Boundary 88.4% 55.7%"), with a 40-frame window (Sec. 3); RAL 2024 Table II 46.5%; TD3Net 52.01% (concurrent). | Verdict, M06/M12 State of the art, What the field needs next, verdict.json standing, refs (feng2020learn, lee2025td3net), M12 audit, notes c18-c23 |
| 2 | accept | Sec. 3.1 describes SDM landmark tracking in general and Sec. 4.1 aligns LRW frames to a mean face shape; what is missing is how the 12 points were obtained on LRW and LRW-1000. | Verdict last sentence; M06 paragraph rewritten; notes t40 |
| 3 | accept in part | LipFormer arXiv v1 reports CMLR and GRID only; the 45.2% matches the 2020 face-cutout LRW-1000 row in Feng et al. Table 5. Third-party citing tables were not added. | Verdict and M12 wording scoped to LipFormer's experiments; 45.2% coincidence stated; verification_status |
| 4 | accept | Liu et al. 2020 Table 1: graph branch alone 49.31% on LRW. Landmarks alone 4 (Liu 2020, Sheng 2021, Pouthier 2023, SyncVSR 2024); two studies have both designs. | Verdict, M06 usual approach, Appendix, slots M06, extra.json, M06 audit design counts and read_fulltext |
| 5 | accept | 3 of the 95 were added from citations, and the 92 come from LRW results tables. | M06 usual approach label |
| 6 | accept in part | Sheng et al. 2022 is known from its abstract only and is kept as supporting evidence; the target's ref. 35 is a 2022 multi-view fusion lip reader. The verdict rests on the landmark-only priors. | Verdict and M06 closing sentences |
| 7 | accept in part | The bottleneck on/off comparison exists only on LRW (Table 4); none on LRW-1000 or held-out OuluVS speakers. The point about how LRW is split was left out to keep the section within length. | M06 paragraph; claims section first bullet |
| 8 | accept | The count measures run reporting, not the comparison-set design. | M12 usual approach rewritten from the read priors; Appendix relabelled "Run reporting ... keyword matches, all years" |
| 9 | accept | SyncVSR trains with audio-token targets; label-matched values are 90.4% and 48.0%. | Verdict wording, M12 State of the art, slots M12 sota cell, verdict.json short and standing |
| 10 | accept | Body trimmed (gate count 6,766 characters). | Throughout |
| 11 | accept | Feng et al. Table 5 lists 25.7% on LRW-1000 for the LRW baseline (Chung et al.). | M12 paragraph; notes c20 |

Counts: 8 accepted, 3 accepted in part, 0 rejected.

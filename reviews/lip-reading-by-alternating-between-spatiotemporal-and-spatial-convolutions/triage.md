# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | arXiv:1810.06178 Fig. 8 caption ("FPA modules embedded prior to and inside the ResNet") and Table IV (CRNL 0.7780, +3D-FPA*1 0.7895, +3D-FPA*4 0.7926) | Relabelled in the slug-suffixed candidates (between-stage 3D modules); usual approach 23 of 33, beyond input 10; Verdict, M06 section, claims bullet, Appendix, slots, extra.json; Xiao et al. 2018 added to refs and reads; M06 stays standard |
| 2 | accepted | cvf-xu20-aemsr Sec. 3: 1x3x3 spatial and 3x1x1 temporal filters | M06 now says "factorised spatial and temporal filters"; "not a new class" rests on Xiao et al. 2018 |
| 3 | accepted | Liu et al. 2020 graph model in the audit labels | M06 enumeration lists it; total now ten |
| 4 | accepted | notes u1: run count unstated | Verdict now says "with no run count reported" |
| 5 | accepted | Courtney et al. Table 1: 83.4% top-1, 96.8% top-5 | Claims bullet reworded to "implausible" with the comparison; verification_status updated |
| 6 | accepted | arXiv:2007.06504 Table 1: Ensemble 88.5 | Verdict and Appendix standing line, verdict.json basis |
| 7 | accepted | arXiv:2209.01383 Table 3: "Ours (w/o S.D., Scratch) 90.4" | Cited directly as [later]; M06 state-of-the-art line and slot cell lead with the 90.4% video-only value; standing "today" updated; audit slug state of the art set to it with a sota read |
| 8 | accepted in part | Target Sec. 2 cites Tran et al. 2018 as its reference 36 | One clause in M06 naming the citation; not added as a numbered reference, since its source is not in the collection |
| 9 | accepted | Table 4 row names | "ALSOS before ResNet-18" for the 85.65% system; "four-stacked" kept for the ALSOS-only row |
| 10 | accepted | Target Sec. 4.4: "in line with the implementational structure of the LR system proposed by Courtney et al." | Claims bullet credits the authors' own link |

Counts: 9 accepted, 1 accepted in part, 0 rejected.

# Triage: Multi-Temporal Lip-Audio Memory for Visual Speech Recognition

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target Sec. 3.1-3.2 never mention word boundaries; SyncVSR Table 1 lists MTLAM in the LRW (no WB) column; Ma et al. Table 2 best single model with WB 92.8% | Verdict first sentence, verdict.json short and standing.basis, linkedin.txt |
| 2 | accept | Ma et al. Table 2: teacher 92.1, students 92.5/92.8/92.5 (scratch), ensemble 93.4 | Claims bullet 1 |
| 3 | accept | Ma et al. Sec. 3 registers faces to a mean face (RetinaFace, FAN); target crops 136x136 "without aligning the face" (Sec. 3.1) | M02 section, claims bullet 2, question 1 |
| 4 | accept | Target Sec. 3.2: 90.1% with MS-TCN; MVM 88.5% (Table 2) | M02 section |
| 5 | accept | MVM: "before the back-end and after every MS-TCN layer except the last layer" | M06 usual approach |
| 6 | accept | InfoSyncNet Table 3: 60.72% LRW-1000; Table 4: full model uses WB; SyncVSR CAS-VSR-W1K column has no WB split | Appendix standing paragraph, new reference |
| 7 | accept | ±0.1 is SyncVSR's three-run std on its own model | M02 section reworded as an assumed spread; verdict "margin beyond the assumed spread" |
| 8 | accept | Tool name and process wording in verification_status | extra.json verification_status |
| 9 | accept | Crossref: TNNLS 35(2), 2772-2782, issue 2024-02 | refs.json (year 2024, vol/issue/pages); first_public 2021-12 unchanged |

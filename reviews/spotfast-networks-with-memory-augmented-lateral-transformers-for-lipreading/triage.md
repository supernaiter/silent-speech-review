# Triage of the evaluation (2026-12-12)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted in part | The ICONIP 2020 chapter's full text is not openly available (Springer page is subscription only); its abstract states the spot pathway uses word-boundary information and reports a SlowFast fine-tuning baseline (16.1%) and a boundary-window gain (up to 12.1%). The review now states that it assesses arXiv v1, scopes the "no run removes" claim to v1, drops the field-needs item on the fixed window, and asks about boundary use in the ICONIP version; no claim about ICONIP results is made. | Title line, Verdict s3, M06 verdict line, claims bullets, Questions, verdict.json standing, extra.json fixed_version and verification_status, refs note |
| 2 | accepted | Audit labels: the three two-pathway decoders (arxiv-1903.09616, arxiv-1905.02540, arxiv-1908.11618) are recurrent; single-pathway recurrent is 9 of 16. Design redefined as "recurrent back end, no memory layer: 12 of 16" with the 9/3 split stated. | M06 Usual approach, slots M06 field, audit usual_approach and design_counts (slug keys), Appendix |
| 3 | accepted | 85.2% (Courtney and Sreenivas 2019) is the best earlier visual-only no-boundary result, with LRS2 pretraining; SpotFast uses Kinetics (non-speech) pretraining. "Level with the best" kept with the condition "without extra labelled speech data" stated in short, standing task/basis and Verdict s1; 84.33% dated 2017. | verdict.json short and standing, Verdict s1, linkedin.txt |
| 4 | accepted | 84.33% < 84.4%; only 85.2% overturns the claim. | Verdict s4, claims bullet 1 |
| 5 | accepted | Sec. 4.3 "comparable" refers to validation and test agreeing. Attribution removed. | Claims bullet 4 |
| 6 | accepted | Table 2 rows use the dual temporal-convolution back end (Sec. 3.2). | Verdict s3, claims bullet 2 |
| 7 | accepted | Window settings are different configurations, not repeated runs. | Verdict s4 |
| 8 | accepted | Basis named: absence over 16 priors and the memory-term search, not a result. | Verdict s2, M06 verdict line |
| 9 | accepted in part | Ref notes rewritten as neutral role labels. Angrick et al. and the other non-LRW reads stay cited in the Appendix because they are recorded prior reads of the reused topic table and the ahead verdict on M06 requires every recorded prior read to be cited; they are now labelled as outside the LRW population. | refs.json notes, Appendix |
| 10 | accepted | SyncVSR condition added (no boundary input at test, audio-token targets in training). | Verdict s1 |

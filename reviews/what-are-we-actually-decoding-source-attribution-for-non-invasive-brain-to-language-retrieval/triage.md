# Triage of the independent evaluation

Backup of the pre-triage files: work-aux/<slug>/pre-triage-2026-12-11/.

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Sec. 4.1 calls only Brennan EEG "an evidence-limited negative control" (notes t40); MOUS tests transfer; App. A.5 expects Whisper alignment noise to "slightly degrade" MOUS (t39). | Verdict last sentence limited to Brennan EEG; first claims bullet separates the MOUS gap and credits App. A.5 (15 points marked calc); linkedin.txt. |
| 2 | applied | Abstract credits "fixed-duration windows and stimulus-identity splits" together (t37); Fig. 2a labels the variable-length real-MEG arm "Subject Iso." (t38); real MEG 90.6% -> 5.10%, random 0.05% (t2, t3). | Verdict sentence 3 and M12 paragraph say length and split change together and report 90.6% -> 5.10%; new claims bullet: 1.53% is about 31 times chance (calc); M12 next-experiment adds "with the split fixed". |
| 3 | applied | M07 audit prior_time_tally: 14 whole-sentence inputs, 3 pool per-window outputs at test. | Verdict uses 3 of 35 as the precedent; M07 usual approach separates 18 / 14 / 3; slots M07 note rewritten. |
| 4 | accept in part | MEGformer (MICCAI 2024, open-access PDF, sha256 198d0abf...): Table 1 at 3 s, Gwilliams top-10 83.99 / top-1 55.08, Schoffelen 70.49 / 39.43 (p14); non-overlapping sound-block segmentation for Gwilliams (p15); 70/20/10 split (p16); pool size not stated. Higher but not matched, so standing stays "level with the best". | Verdict sentence 1, standing prior_best and basis, M12 population (now classified, 35 of 41), audits, refs (boyko2024megformer, DOI resolves), extra.json, linkedin.txt. |
| 5 | accept in part | Basis now gives the reason (split and pool differ, MOUS far below, MEGformer unmatched); the in-paper Défossez reimplementation (41.9, Table 3, t8) is not a prior published result and is left out of the basis. | verdict.json standing.basis; short. |
| 6 | applied | The cell said "other pool" and was below the target. | slots M06 sota set to "–"; extra.json standing note. |
| 7 | applied | 2610.08229 Sec. 3: evidence "only from preceding windows", stimulus timing identifies presentations (c5). | M07 state of the art; Verdict sentence 4; standing.today. |
| 8 | applied | Three sizes; App. E.3 base 44.1% (t19, t23); Exp-dilated 8.7 vs per-seed intervals [9.7, 11.4] to [10.5, 12.3] (t41). | Claims bullet "One gain, three sizes" with the 44.1% base and the Exp-dilated instance. |
| 9 | applied | Table 17 pool N=7,011, 4.8 times larger (t15, t42); authors attribute the drop to weaker local logits and larger competition. | Moved from the Verdict to the M07 paragraph with pool and cause. |
| 10 | applied | Screen lists 8 [concurrent] works, 5 from the earlier screen. | Appendix M12 population. |
| 11 | applied | Klein et al. is a NeurIPS 2025 FMBB workshop spotlight (p17). | refs.json container. |
| 12 | applied | Body was near the cap. | Trimmed restatement; body 6,826 characters including the rendered tables. |
| 13 | accept in part | Content fixes as in 1, 2, 4 and the App. E.1 concession (t12) applied; "post only after publication" is a release step, not a text change. | linkedin.txt (1,264 characters). |

Counts: 10 applied, 3 accept in part, 0 rejected. Standing: level with the best.
Gates: check_review 0 FAIL, 1 WARN (read budget); verify_quotes 61 found, 0 missing, 7 unchecked (MEGformer quotes checked by hand against the proceedings PDF, and unstated entries); audit_tally exit 0 for both audits. claims.md rebuilt and re-mapped (37 rows, no placeholder rows); compact.md rebuilt.

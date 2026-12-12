# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Serdyuk 2022 Table 1 (17.0%) is a lip-reading experiment with its own training set; LRS3 fine-tuning details there belong to the AV section. "Same recipe" withdrawn. `ahead` kept, now on design (0 of 14 earlier LRS3 systems use a single linear projection, Appendix) with first demonstration at the best LRS3 result, plus the matched Table 1 throughput comparison; the WER gap is stated as confounded. | Verdict; M06 section; verdict.json standing.basis; claims list item 2 |
| 2 | accept | §5.1: 18 vs 8 days, so not matched; authors' own hypothesis credited; "does not" changed to "not established". | Verdict; M12 section; slots M12 note |
| 3 | accept | §2.1 (64x64x3 for VSR), §5 (1024-d encoder); 3072 = 32x32x3, the AVSR variant profiled in §3.1. | M06 usual-approach paragraph |
| 4 | accept | Table 1 #PARAMS is the whole model. | Verdict; M06 section |
| 5 | accept | Table 2 gives only 90K and 100K; overlap unstated. | Verdict |
| 6 | accept | Auto-AVSR §3: visual-only models use a transformer LM; SynthVSR 18.2% without LM (§4.6). | M06 state of the art |
| 7 | accept in part | arxiv-2312.10088 p.1: TMLR 08/2022, reviewed on OpenReview; target cites it as [1]. The submission month could not be fixed, so first_public is recorded as 2022 (date unresolved) and the text calls it the group's earlier system rather than [concurrent]. | Verdict; claims list; refs.json |
| 8 | accept | Ma et al. 2022 Table 2: 32.1 +/- 0.3 at 32% WER. Operating point now stated. | M06 and M12 sections |
| 9 | reject in part | The reused topic table's prior reads are the deciding priors the gate requires to be cited for an `ahead` on this slot; dropping them would force a lower verdict that the design count does not support. Sentence relabelled "Deciding priors read for other populations of this topic table". | Appendix |
| 10 | accept | ASRU 2021 and Interspeech 2022 are separate studies, counted as 2 of 14. | refs.json note |
| 11 | accept | Wording changed to "recent comparison tables". | verdict.json short; linkedin.txt |

Counts: 8 accepted, 2 accepted in part, 1 rejected in part.

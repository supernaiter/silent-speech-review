# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | SwinLip Table 9: "SwinLip + DC-TCN (Ours) 90.67" without boundaries or audio, 92.43 with; the same table lists CRO-TSM (Xiang et al., ICASSP 2024, prior) at 92.4 with boundaries; DOI 10.1109/ICASSP48485.2024.10446453 checked. | standing.today and basis, M06 State of the art, §4.3 bullet, Appendix SOTA line; new reference; notes c4-c6; audit sota_candidates and read_fulltext |
| 2 | accept | SyncVSR reports one CAS-VSR-W1K column with no boundary variant; the review's own open item said so. | Verdict sentence 1, verdict.json position and basis, short; earlier boundary anchor now 58.17% [li2022relative]; concurrent 59.41% and 60.7% named |
| 3 | accept | Largest SD in Table 2 is 0.13; 1.18 / 0.13 = 9.1. | M06 section: "about nine times the largest standard deviation in Table 2 (0.13)" |
| 4 | accept in part | The subset filter is a mention filter over text and component records, not an evaluation filter. Restated as such rather than recounted; the usual design is now "no per-input dilation, 82 of 82", with MS-TCN/DC-TCN "at least 13 of 82" as the closest family. | Usual approach line, Verdict sentence 2, Appendix inclusion rule and usual design, slots M06 field/matched/n, audit inclusion_rule and usual_approach, extra.json |
| 5 | accept | Concurrent 59.41% and 60.7% exceed 59.20%. | verdict.short |
| 6 | accept | lipreading/eval.py line 17 loads ckpt.best.pth.tar and run_training calls the Tester after training (main.py). | Selection bullet cites eval.py line 17; question reworded; note t26b |
| 7 | accept | Table 2 reports back-end parameters, GFLOPs and inference time. | slots M13 verdict standard, note keeps the missing causal-mode accuracy and latency |
| 8 | accept | arXiv v1 contains no "causal" and no §5.3; the v4 sentence is quoted in full. | Verdict sentence 4 quotes §5.3 and states it was added after v1; note t22c; open item |
| 9 | accept | extra.json and the row carried the old topic key. | extra.json topics key and plan now word-lipreading-back-end-dilation-design |
| 10 | accept | Body was close to the cap. | Cost percentages, a needs-next item and some wording cut; body 6,938 characters |

Counts: 9 accepted, 1 accepted in part, 0 rejected. Gates after triage: check_review 0 FAIL / 0 WARN; verify_quotes 52 found, 0 missing; audit_tally 0 FAIL.

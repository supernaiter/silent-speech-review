# Triage: SwinLip review (arXiv 2505.04394)

Backup of the pre-triage state: /mnt/project-files/automation/work-aux/swinlip-an-efficient-visual-speech-encoder-for-lip-reading-using-swin-transformer/pre-triage-2026-12-11/

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Ma 2022 Table 2 Student 2 at 92.8 (note p6) and abstract 92.8 single model (p7); target Sec. 5.4 excludes auxiliary techniques (t106). | Verdict sentence 2 and verdict.json `standing.prior_best` now say "without distillation or audio" and name the 92.8% self-distilled model [@ma2022training]; question added on the distillation boundary. |
| 2 | applied | TD3Net Table 1, 59.20 ± 0.11 over three runs, video only, with boundaries (notes l1, l3); target Tables 2 to 4 show gains over the matched baseline on LRW, LRW-1000, LRS2 and LRS3. | M06 rests on four-benchmark repetition plus the 1.24-point lead at about eleven times the 0.11 spread, stated as another system's spread; SyncVSR spread argument removed; verdict.json `basis` and M06 audit updated. M06 stays ahead. |
| 3 | applied | Baselines below sources: 0.88, 0.45, 2.30, 0.54 points; gains against published values 0.27, 0.33, 0.09, 3.71 (notes p6, p8, l2, t97 to t104). | M12 rewritten: all four baselines below their sources; 0.09 gain inside the 0.07 to 0.11 TD3Net spreads, so "consistently improved" is not shown for that row, and the Sec. 5.1 conclusion holds for the other three. "Does not hold" wording removed. |
| 4 | applied | Day-resolution dates: target 2024-12-14; InfoSyncNet 2025-06-30; TD3Net 2025-06-19; window ends 2025-06-14. | Both labelled [later] in body, refs.json, verdict.json and audits; Appendix bins stated at day resolution; counts recomputed (11 concurrent, 16 later). |
| 5 | applied | Whole-collection keyword search (swin, shifted window, window attention, video swin): 72 records, 34 on lip reading or audio-visual speech; FA-GAN (Sci Rep 2024, note f1) uses a Swin encoder on lip video for speech synthesis. | M06 novelty sentence bounded to lip reading, FA-GAN cited as earlier Swin use for synthesis; Appendix gives keywords, counts and recall; ref yang2024fagan added. |
| 6 | applied | chen21k and arXiv 2012.14360 are the same work; Lip2Text has no LRW match. | Merged and excluded in population; counts now 58 prior, 50 with source text, 41/50 (M06), 50/50 (M12), 45/50 (M13), 0 of 58 prior Swin lip readers; slots, audits and Appendix updated. |
| 7 | applied | Ma 2020 Table 3: 84.4% without distillation (note p9), 85.3% with. | M13 states both values. |
| 8 | applied | DC-TCN defines causal and non-causal variants; target follows the [38] recipe without naming one. | Streaming bullet reworded: DC-TCN recipe, no causal variant named, no delay reported; ma2021dctcn note changed; M04 note. |
| 9 | applied | Sec. 4.1 speech activity interval label (note t105). | Point limited to test-time boundaries on LRW-1000; Sec. 4.1 credited; question narrowed; M07 note. |
| 10 | applied | SyncVSR uses audio-token targets; TD3Net matches the headline condition. | M12 SOTA cell and State of the art line now TD3Net 59.20 ± 0.11% [@lee2025td3net] [later]. |
| 11 | applied | Body was 7,216 characters. | Body now 6,665 characters (check_review). |
| 12 | applied | Wording. | "label-matched" replaced by "matched"; [later] placed after the citation for Panagos et al. |

Counts: 12 findings, 12 applied, 0 rejected, 0 unverified.

Gates after triage: check_review 0 FAIL, 1 WARN (read budget, 9 papers read in full against 8, from the TD3Net and FA-GAN reads this triage needed); verify_quotes 153 found, 0 missing, 11 unchecked; audit_tally ok for all three audits. claims.md (52 claims) and compact.md rebuilt. Snapshot not rerun.

# Triage: learn-an-effective-lip-reading-model-without-pains

16 findings: 16 applied, 0 rejected, 0 unverified. No verdict changed (M03, M05, M06, M12 standard).

| # | applied/rejected/unverified | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Hyphen- and whitespace-normalised recount: label smoothing in 1 of 25 prior LRW decoders (arxiv-1611.05358, Sec. 3.5 "with dropout and la-/bel smoothing") and 4 of 212 prior decoders (1611.05358, 1809.02108, 1810.00108, 1811.05250), all sentence-trained; mixup 0; cosine 1. New notes entry p9b. | Verdict s2; M03 Usual approach and paragraph; Appendix M03; slots M03 (matched 24, tier, note); verdict.json position; M03 audit (label_smoothing, usual_approach n 24) |
| 2 | applied | M05 audit: alignment used in 5 of 25, the other 20 crop without alignment; target §4.2 "In most existing methods, the lip region is cropped by a ﬁxed-size rectangle". | M05 Usual approach; Verdict clause (follows [2], not the majority); slots M05 field/matched 20/tier/note; M05 audit usual_approach (n 20, aligned_first listed); Appendix M05 count |
| 3 | applied | Code facts hold (prepare_lrw1000.py lines 35, 101, 131), but every LRW-1000 system uses annotated word times; what is specific is extra context and the dropped long words; code is a 2025 commit with README values differing from Table 5 (k4). | M05 code sentence and verdict; slots M05 note; en.limitations; open item added on the code commit |
| 4 | applied | Table 3: 86.5 - 83.7 = 2.8 of 4.7 (LRW); 53.6 - 46.5 = 7.1 of 9.2 (LRW-1000). | Verdict s4; verdict.short; verdict.position; en.limitations |
| 5 | applied | WAS is an LSTM encoder-decoder; LRW-1000 44.5% cannot come from it; only 76.2% matches (p1d). | M06 paragraph (now "matches WAS on LRW", pre-training clause and [14] dropped) |
| 6 | applied | [2] Table 2 lines 274-276: BGRU 84.60 fixed, 82.40 variable; TCN 85.30 variable; TCN wins under both, label is TCN. | M06 paragraph |
| 7 | applied | Target Table 5 line 286: Ma et al. 87.7% / 43.2%; [7] best single models 87.9% (c1c) and 45.3% (c1d). New notes entry t14b. | M12 paragraph |
| 8 | applied | arxiv-1810.06178 names SENet in its body (p12); only "squeeze-and-excitation" is confined to the reference list. | Appendix M06; M06 front-end audit note |
| 9 | applied | lrw_win.json: label smoothing 3 hits among the [concurrent] 10 (2005.10903, 2006.08599, cvf-xu20-aemsr). MobiLipNetV3 (isca-koumparoulis20-resource) uses an SE unit; it is in the [concurrent] whole population, outside the LRW subset (the claim that it is missing from the population does not hold, the fix still applies). | Appendix M03 and M06; M06 front-end audit |
| 10 | applied | [4] compares dropout, batch normalisation and pooling (V11-V15); new are mixup, label smoothing and schedules. | Appendix M03; "For the ﬁrst time" bullet; M03 audit wording already matched |
| 11 | applied | arxiv-2406.12233 line 335: "tokens from vq-wav2vec [49]". | M06 and M12 State of the art |
| 12 | applied | Paper gives no run count (u1), code sets no seed (u6); neither says single runs. | Verdict, M03, M06, M12 verdict line, slots M03/M06/M12, en.key_result and limitations, verdict.position, notes conditions |
| 13 | applied | LRW-1000: 0.3 + 0.8 + 0.5 + 0.1 = 1.7 against 1.5; gap holds on LRW only. | slots M03 note; en.limitations |
| 14 | applied | Table 1 marks the row as existing work only; Table 5 line 263 attributes 38.2% to Stafylakis et al. 2017; [3] reports 38.19% (p5). | Claims bullet 1; Verdict s3 ("a literature 38.2%"); verdict.position |
| 15 | applied | arxiv-2406.12233 line 200: 58.2 ± 0.0 on CAS-VSR-W1K, three seeds (l2, l2c). | M05 State of the art; slots M05 sota; M05 audit state_of_the_art (SyncVSR) |
| 16 | applied | Crossref 10.1016/j.cviu.2018.10.003: volume 176-177, pages 22-32. | refs.json, bib, reference 4 |

Gates after triage: verify_quotes 73 found, 0 missing, 6 unchecked; audit_tally --write on 5 audits, no warnings; check_review 0 FAIL, 1 WARN (read budget), body 6994 characters. claims.md and compact.md regenerated.

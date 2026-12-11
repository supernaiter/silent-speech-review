# Triage: SilentWhisper (doi-10.1109-access.2025.3612004)

| # | Decision | Evidence checked | Where applied |
|---|---|---|---|
| 1 | accept | arXiv 2407.21211 Table I, §III.B: normal speech of all CHAINS speakers trains, whispers of the same speakers with "identical" texts test; 18.8% is untuned Whisper large-v2. | Verdict, M03 state of the art, standing.basis (both verdict files, extra.json), refs.json note, notes p9/p10/p25 |
| 2 | accept | Chang §3.1 "still speaker overlap", Lin §2.1.1 "allowing speaker overlap", Jou §3 MLLR/FSA "speaker-dependent"; DualVoice Table 2 53.33% WER on held-out users' per-user phrases. | M12 section (4 of 5, DualVoice named closest), Verdict, M12 audit (DualVoice reclassified, design_counts), slots M12 matched 4, notes p21-p24 |
| 3 | accept | Unseen-text test covers P14-P16 only (§IV.D.2); §VI.A "captures the universal" and §VI.B "crucial for scalability" are the claims undercut. | Verdict, M12 section, plan.json notes, notes t47/t48 |
| 4 | accept | 10.21437/Interspeech.2004-318 is a dereverberation paper; Jou 2004 pp. 1493-1496 is 2004-565. | refs.json; md, bib, refs and row JSON rebuilt |
| 5 | accept | §IV.A headset, §IV.C.2 A100 and 1-2 s per file; only <200 ms is unmeasured. | slots M13 (standard), claims bullet reworded |
| 6 | accept | Whisphone 40 dB(A) is at 1 m; target level is headset input; scales not comparable. | slots M04 note |
| 7 | accept | Whisphone §2.3: 15 Japanese phrases. | Verdict, M04 state of the art, standing.basis, notes p26 |
| 8 | accept | Xu 2026 Table 1 WUS column, official wTIMIT partition. | M03 state of the art, M03 audit metric |
| 9 | accept | Keyword search of main text of 1,697 records: 48 matches, 0 same design; nearest is an intracranial study's volume indicator. Design absent among 38 priors, so ahead by design. | M04 audit (fulltext_pattern, fulltext_check, recall_sample), Appendix, M04 section and slots (ahead), Verdict |
| 10 | accept | §IV.B "additional 240 sentences" vs Fig. 4 IDs 1-240; §IV.C.1 1,300 vs 12 x 100 = 1,200. | Claims-outrun bullet rewritten; Fig. 5 question kept |
| 11 | accept | Fig. 4 caption "consistent improvement" vs 9.1% against 8.5% (§IV.D.2). | New claims-outrun bullet, notes t45 |
| 12 | accept | §III.C is titled calibration; the gap is distance and level reference. | Verdict, M04 section, question to authors, linkedin.txt |
| 13 | accept | candidates_total 196, keyword 177. | Appendix |
| 14 | accept | 31 of 38 prior studies without split classification. | Appendix M12 |

Totals: 14 accepted, 0 accepted in part, 0 rejected. Standing unchanged: no shared measure. M04 moves from standard to ahead; M13 from not reported to standard.

Gates: check_review 0 FAIL 0 WARN (body 6,967 characters); verify_quotes 31 found, 0 missing; target quotes checked separately against the target text, all found; audit_tally runs clean for all three audits. claims.md rebuilt and every row mapped; compact.md rebuilt; linkedin.txt updated.

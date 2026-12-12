# Triage: Speech Imagery Classification using Length-Wise Training based on Deep Learning

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Tates et al. use only hello vs thank you on the Track 3 recordings (Sec. II.A) and attribute the post-imagery accuracy to temporal leakage (Sec. IV-V); the word-length artifact argument is made for the Nguyen data (Sec. IV). | Verdict last sentence, verdict.json position and short; claims bullet notes both items are long |
| 2 | accept | Duhair et al. 2026 (BSPC 116, 109475): mean 91.37% vs 57.33% baseline on the released validation trials, pretraining on ASU, Kara One and FEIS, early stopping on the subject validation split. 82.6% kept as the best on the released test trials. | Verdict sentence 1, M06 and M12 state-of-the-art lines, slots M06/M12 sota cells, standing.today, refs, audits |
| 3 | accept | arXiv 1911.04255, 2003.09374 and 2003.10433 each classify a short-versus-long word pair. | Appendix and M06 audit: word length as a cue 5 of 21; M06 text |
| 4 | accept | 1.2/6.86 and 1.2/9.62 are both under 0.2. | M12: "under a fifth" |
| 5 | accept | Baseline matrix entries are multiples of 1/12; the paper does not say what Fig. 2 aggregates. | M12: stated as the most likely reading, with the 1/12 evidence |
| 6 | accept | Sec. III states neither the subject count nor per-subject training. | Verdict cites the competition report for 15 subjects; M03 slot note |
| 7 | accept | The report gives the test release and 82.6%/75.5% but not per-subject models or a February 2021 final round. | Removed from text, standing, refs note and audits |
| 8 | accept in part | Report labelled [later], entries [concurrent]; M06 audit timing set accordingly. The top-level timing in the shared M12 topic table belongs to an earlier review and is left unchanged; this review's own key uses the new label. | Appendix, M06 audit, M12 slug key |
| 9 | accept | A learned kernel is not constrained to suppress ocular activity; the paper reports no check. | Claims bullet |
| 10 | accept | Tates et al. Sec. V: Track 3 results likely driven by trial temporal leakage. | M12 sentence; next-steps bullet with block-held-out splits |
| 11 | accept | Lee S.-H. et al., IEEE SMC 2019 (doi:10.1109/SMC.2019.8914645) and IEEE TNSRE 2020 (doi:10.1109/TNSRE.2020.3040289); neither is in the collection. | Appendix and M06 audit not-counted list |

Counts: 10 accepted, 1 accepted in part, 0 rejected.

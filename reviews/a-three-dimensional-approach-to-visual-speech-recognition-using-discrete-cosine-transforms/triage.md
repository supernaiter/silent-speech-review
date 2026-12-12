# Triage: a-three-dimensional-approach-to-visual-speech-recognition-using-discrete-cosine-transforms

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Thangthai et al. Sec. 2.4 decode phonemes with "pronunciation dictionary and the word bi-gram language model"; Sec. 5.1 "the viseme recognizer requires no dictionary or language model"; Table 3 SI viseme accuracy 44.61% (eigenlips) and 42.48% (DCT) | Verdict sentence 1, M06 State of the art, M12 State of the art, verdict.json standing.today, M06/M12 audit state_of_the_art, extra.json, linkedin.txt |
| 2 | accepted | LipNet (arXiv 1611.01599, 2016-11, [concurrent]) abstract: spatiotemporal convolutions, recurrent network and CTC over whole sentences | M06 State of the art, Appendix; reference added with [concurrent] label |
| 3 | accepted | The 0 of 138 design count shows a first design; the reason for withholding ahead is that it is shown once, on one split, and never against 2D in its own pipeline | Verdict sentence 2, M06 verdict sentence |
| 4 | accepted in part | 30 of the 33 keyword candidates stay unclassified; stated instead of classified | M12 Usual approach, Appendix, slots.json M12, M12 audit design_counts |
| 5 | accepted | Female prefix is an inference, not arithmetic | M12 evidence sentence reworded, calc tag removed, contrast with the gender-balanced test group drawn |
| 6 | accepted | Duplicate label came from the refs.json note | Note text changed; reference shows [later] once |
| 7 | accepted | Scanlon 2003 and André-Obrecht 1997 only fill design counts | Moved from read in full to read at the matching passage; removed from M06 audit read_fulltext; read-budget WARN gone |

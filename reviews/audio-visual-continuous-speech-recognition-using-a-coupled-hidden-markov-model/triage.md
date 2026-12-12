# Triage

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Seymour et al. 2007 Sec. 3 (200/95 speaker split), Sec. 4.1 (white noise on test audio; video-only 14.82%), Sec. 1 (no prior knowledge of noise); Fig. 2 of the ISCA PDF re-rendered: MWSP about 5.3%, MSP about 6%, PUM about 6.5% WER at 0 dB. Remaining differences stated: 15,200 digit tokens vs 700 sequences; video front end 14.82% vs about 42%. Standing kept as "no shared measure" at publication (no prior on the split); today filled. | Verdict sentence 1; M06 State of the art; verdict.json standing.today, basis and short; audit standing_today; Appendix; notes s3-s6 |
| 2 | applied | Target cites [8] in Sec. 1 (feature fusion, concatenation), Sec. 2 (phoneme-viseme pairs), Sec. 3 (tables), never for the product HMM. | M06 paragraph 3; refs note; notes t24 |
| 3 | applied | DOI 10.1109/ICASSP.2001.940794: Luettin, Potamianos, Neti, "Asynchronous stream modeling ...", pp. 169-172; target Sec. 1 calls it state-synchronous and lists Potamianos first. Counted as unclassified (40 prior, 12 unclassified). | Claims outrun (new bullet); Appendix; audit dated_population; refs (luettin2001async); notes t25 |
| 4 | applied | Dean et al. Sec. 3.2: 200 client speakers train, 95 impostors test; sessions 1-2 train, 3 tune, 4 test; babble noise. | Appendix; refs note; audit; notes n2 |
| 5 | applied | Target Sec. 4 names no data for exponent choice and assumes per-SNR exponents; Seymour Sec. 1 assumes no noise knowledge. Worded as inference. | Verdict sentence 4; Tuned exponents bullet |
| 6 | applied in part | Dean kept with corrected description as the nearest later same-split study under different noise; not dropped. | Appendix |
| 7 | applied | Pages: Chu and Huang vol. 2, 747-750; Dean et al. 666-669. | refs.json |
| 8 | applied in part | Gate counts 6,896 characters after the rewrite; Weak reference bullet trimmed (second clause removed), other trims made. | Body |

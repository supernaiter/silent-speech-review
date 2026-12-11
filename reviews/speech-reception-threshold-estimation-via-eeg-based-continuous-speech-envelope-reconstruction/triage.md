# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Lesenfants bioRxiv 10.1101/471367 v1, Table 1: theta Env row has 11% not assessable and 88% of the rest within 2 dB, so about 15 of 19 under the sigmoid-midpoint scorer. The 89% comes from FS* (added phonetic features; the bioRxiv text describes a zero-crossing score without sigmoid fitting). | Verdict sentence 1; standing (at_publication "level with the best", prior_best, basis); short; M04 State of the art; notes l1-l5; audit read_fulltext entries |
| 2 | accept | Results: "With the delta Env-model, ... 8/19 participants showed a difference of less than 2dB". The target compares with the delta-band variant. The authors' own Sec. 4.3 remark on phonetic and spectral features is credited. | Claims section, third bullet; linkedin.txt |
| 3 | accept | Lesenfants bioRxiv v1 reports shares within 1 and 2 dB, with no across-listener correlation in its Results. The earlier count relied on a joint sentence in Vanthornhout 2019. Muncke reports a mean deviation. | M12 Usual approach; slots M12 (share or mean deviation, 2 of 3); audit M12 usual_approach and design counts; Appendix; [8] no longer cited for Lesenfants |
| 4 | accept | Checked the arithmetic. Range -6.00 to -3.28 dB, mean -5.35 dB; (m - a)(b - m) = 0.65 x 2.07 = 1.3455 dB^2; sample SD at most sqrt(1.3455 x 20/19) = 1.19 dB. The 2.72 dB range is credited to Sec. 4.1. | Verdict; extra.json verification_status; notes t27 |
| 5 | accept | No calculation is involved; the authors' simulation is acknowledged. | Claims section, second bullet (calc marker removed) |
| 6 | accept | Sec. 4.1 lists the differences; Sec. 4.1 and 4.3 state the narrow-range caveat. | M04 ("as the authors list"); M12 names the Abstract and Sec. 5 reading |
| 7 | accept | The cell is filled and the reporting follows the usual practice (2 of 3). The missing baseline is 0 of 3 in the priors too. | M12 verdict changed to standard; confound kept in the Verdict and in the claims section |
| 8 | accept | Muncke full text (publisher): grid at SRT50 +4, +2, +0.5, -0.5, -2, -4 dB; mean deviation 1.2 dB; behavioral SD 0.9 dB. Verschueren bioRxiv v1: mixed-effect models, no per-listener threshold. Vanthornhout 2018: the CT does not need the target SNR known a priori, so its grid is classified as fixed. | M12 body (Muncke sentence); Appendix counts (fixed 2, centred 1); M04 audit note; notes m3-m5, p16, p17 |
| 9 | accept | One clause states that the decoder reconstructs the acoustic envelope as a hearing test and decodes no linguistic content. | Verdict |
| 10 | accept | Follows findings 1-2. | linkedin.txt |

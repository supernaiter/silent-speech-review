# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Duchnowski et al. 1994 set the entropy-weight bias "to the empirical optimum for each parameterization and noise condition" (Sec. 3, footnote); Meier et al. 1997 set it "depending on the signal-to-noise-ration (SNR)" (Sec. 2); Potamianos and Neti 2000 report clean audio only (Abstract). No prior is both fully automatic, local and tested in noise, so the difference cannot be called. The automatic/trained labels of the two entropy schemes are kept (their weights are computed from the data at run time), with the offset now stated beside the count. | Verdict, M03 section and Appendix; slots M03 to standard; verdict.json, extra.json, M03 audit note |
| 2 | accept | Target ref. 18, Heckmann et al., ICASSP 2001, doi:10.1109/ICASSP.2001.940792 (DOI resolves); its abstract describes geometric weighting developed on a single-speaker 1712-utterance corpus with two noise types. [Concurrent] (2001-05). | New reference and notes entry; M06 credits geometric weighting to it; Appendix; "First" dropped from short; audit concurrent entry updated |
| 3 | accept | The 20% is on clean audio phonetic classification (Abstract). | M03 section: "on clean audio"; within-session sentence now the reviewer's own, with no citation |
| 4 | accept | Sec. 7 states a design aim. | Verdict reworded as "stated aim"; full sentence quoted in the claims section |
| 5 | accept | Data for the optimum are not named in either paper. | Claims section: conditional wording, "optimistic" |
| 6 | accept | Video-only WER is shared: 35.1% (2000, Table 1) against 25.9% (target Table 1). | standing.basis in verdict.json and extra.json |
| 7 | accept | Table 2 covers five SNRs plus clean; Fig. 2 spans -12 to 18 dB. | M03 section: "at the five tabulated babble SNRs" |
| 8 | accept | 17 recognizers state a rule. | slots M03 n = 17, tier wording; table renders "of 17" |
| 9 | accept in part | The gate counts 6,870 characters (limit 7,000), so the body is within bounds; the repeated M06 state-of-the-art sentence was shortened. | M06 state-of-the-art line |

Counts: 8 accepted, 1 accepted in part, 0 rejected.

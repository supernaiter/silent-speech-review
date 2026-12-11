# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Sec. 6 also states that the Table 1 run ("the last experiment") used the weights from the first experiment on "the last 5 speakers", and the speaker split (25 + 5 + 5 = 35) puts weight finding on 5 separate speakers; "the test part" is a loose term, not proof of test-set tuning. Added notes entry t25. | Verdict sentence 3 rewritten; M12 section removed; M12 slot standard with new choice; `short` rewritten in both verdict files; Verdict closing sentence rewritten; question on Sec. 6 rephrased; open item in extra.json updated |
| 2 | accept | Gains of 61-63 points in strong noise cannot come from weight selection on about 100 tokens; only the 2-4 point gains at 20 dB are at stake. | Test-size point moved to a bullet under "Where the claims outrun the evidence", no longer presented as undoing the visual benefit |
| 3 | accept | Audit counts: not stated 19, separate data 5, test set 3 of 27; Gurbuz 2001 Set 1 uses weights chosen on the same data. | M12 audit usual_approach now "selection data not stated" (19 of 27); slots field "Separate data, 5 of the 8 that state it (19 of 27 do not)"; Appendix wording and Gurbuz Set 1/Set 2 note |
| 4 | accept | Sec. 7 reports a feature-extraction time; decoding time is what is missing. | M13 standard, cell "Not stated beyond feature extraction", 1.5 s figure in the note |
| 5 | accept | Sec. 7 picks babble weights because SmartRoom noise "should be very similar as babble noise"; "for all noise" was an inference. | Claims bullet reworded |
| 6 | accept | arXiv 2109.04894 has a different title; values checked only in the Sensors article. | refs.json note and first_public (2022-08) |
| 7 | accept | Body fell from 6,960 to 6,127 characters after 1-2; no padding. | Whole body |

# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Kunz et al. (Cell 2025; bioRxiv 2024-10): "For an initial feasibility test using a limited 50-word vocabulary, we achieved word error rates (WERs) of 24%" (then 14%, 33%); it is an online inner-speech decoder, so the candidate reason was wrong. The unverified clause about later learning tests was not added. | M09 State of the art; slots M09 sota; audit candidate reasons and read_fulltext; refs (kunz2025inner, [later]); Appendix |
| 2 | accepted in part | Wu et al. Fig. 3d: 55.1% static / 60.1% adaptive is a predicted accuracy from an offline LDA replay of the target's data, not online control. It is added to the standing basis as a simulation; "below the best" is kept because both scorings stay below 69.3%. | verdict.json standing.basis |
| 3 | accepted | 55.7% is below the day-5 value (Fig. 2b). | Verdict sentence 1; standing.today |
| 4 | accepted | Nalborczyk et al. 2020 Abstract: "it failed to discriminate inner speech phonetic content based on surface electromy[ography]". The target itself had been named as the state of the art. | M04 State of the art; slots M04; refs; audit read_fulltext |
| 5 | accepted in part | The Discussion (p. 16) says "below chance in most"; Fig. 2a shows a minority below 50%. The review does not give an exact count read from the figure. | Claims-outrun bullet |
| 6 | accepted | The verdict is a design difference (rule a): 0 of 8 classified priors. | Verdict; M09 section |
| 7 | accepted | The Appendix population is 10, with 2 unclassified. | Verdict; extra.json open_items |
| 8 | accepted | Moon and Chau: 75.3% ternary with a rest class. | M09 section; standing.basis |
| 9 | accepted | v1, p. 5 does not name the measure. | Questions |
| 10 | accepted | The DOI 10.1142/S0129065717500332 is cited by the target. | New ref sereshkeh2017online in Verdict and standing; thesis kept for passages |
| 11 | accepted | The Crossref title is "A Noninvasive Brain-Computer Interface ...". | refs.json |
| 12 | accepted | The scorer difference is now in `short` (195 characters). | verdict.json short |

Counts: 10 accepted, 2 accepted in part, 0 rejected. Gates: check_review 0 FAIL, 1 WARN (read budget: 9 papers besides the target); verify_quotes 59 found, 0 missing; audit_tally passes.

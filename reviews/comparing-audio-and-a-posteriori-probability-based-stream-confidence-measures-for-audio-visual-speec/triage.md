# Triage

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted in part | Journal paper, published 2002-11 ([later]): its abstract says "Next, we compare different criteria to estimate the reliability of the audio stream". Its full text was not obtainable, so the review uses no number from it. The AVSP 2003 paper, Sec. 2.2, builds the mapping from entropy alone "for each of these 60 noise scenarios". Garg et al. 2003 is known from its title only, so it is cited as frame-dependent reliability indicators with no claim about its results. | Verdict sentence 1; M03 State of the art; standing.today and basis in verdict.json; M03 slot note; Appendix (also cited, corpus check now includes 2003); refs (3 added); notes l1-l4; audit read_fulltext (2003 as sota) |
| 2 | accepted | All three measures are scored on the same 60 conditions. The Table 1 variance describes spread across conditions, not sampling error. The paper reports no paired difference. | Verdict ("is not established"); first claims bullet rewritten without unpaired standard errors; short; M12 slot note; next-steps item "with a test" |
| 3 | accepted | Each criterion gets its own sigmoid, fitted and scored the same way (Sec. 4). | Verdict: the in-sample point now stands as its own clause about all three values |
| 4 | accepted | JSALT 2000 (Sec. 5.4.2) and Potamianos and Neti 2000 (Sec. 6) already set weights without a per-condition bias. | M03: the step is now stated relative to the group's 2000 system |
| 5 | accepted | Sec. 5 names white noise and babble at 3-6 dB but gives no ranking between them. | Claims bullet: "one of the two noises where the voicing index errs" |
| 6 | accepted in part | The Adjoudani and Benoît label rests on the target's Sec. 3.1. The Appendix now says so and gives the alternative count (3). Rogozan and Deléglise 1998 has no source text and stays unclassified; the verdict direction does not change. | Appendix; audit usual_approach note |
| 7 | accepted | The counts reconcile through Meier et al. 1996, classified here and unclassified in the sibling review. | Appendix sentence; audit dated_population (with_meier1996_unclassified 17 / 11). The sibling's "local weights" wording is passed to the coordinator. |
| 8 | accepted | Internal pids appeared in published note values. | Audit usual_approach note; extra.json population list now uses author-year names |

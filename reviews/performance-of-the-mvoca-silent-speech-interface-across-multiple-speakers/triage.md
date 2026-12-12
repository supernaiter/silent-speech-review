# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Demange and Ouni 2011 decode "from an acoustic speech signal" and "do not extend the acoustic feature with any explicit articulatory measurements" (Sec. 1-3); Molina et al. 2011 augment "MFCC features with the articulatory stroke features" (Abstract); Wrench and Richmond 2000 report an articulatory-only result for fsew0 only (55%, Fig. 2). Both excluded; classified speakers now one 3 of 5, two or more 2 of 5; usual approach one speaker. Verdict stays standard, resting on the ten-speaker prior. | Verdict; M12 Usual approach; slots M12 (One speaker, 3 of 5); audit population and usual_approach; Appendix |
| 2 | accepted | Fagan 2008, Wang 2009, Wang 2010 and Wang ICASSP 2012 are in the published Wang 2012 review's prior population; DOIs resolve. Added with Gilbert 2010 and Hofe 2013 as prior recognizers without source text; population 11 (5 in the collection). Only Hofe 2013 is classified, from the target's Sec. 1. | Appendix; audit tally_at_target_time; refs |
| 3 | accepted | Kim et al. 2017: "twelve healthy and two laryngectomized English speakers", best speaker-independent PER 40.3% (Sec. IV.B), 56.0% for laryngectomees (Sec. IV.D), leave-two-subjects-out. Now the state of the art for M12 and standing.today; Gonzalez 2017 kept only for the whispered-excitation point. | Verdict; M12 State of the art; slots M12 sota; verdict.json standing; audit state_of_the_art |
| 4 | accepted | Wang 2012 Sec. 4: "The classification (training) accuracy using our approach ... 93.71%", on pre-segmented words. Anchor reworded; speaking mode moved out of the standing task. | Verdict; verdict.json standing |
| 5 | accepted in part | "with its best feature set" added to the 98.7% anchor; the optional Speech Communication value was not added (that paper is not in the collection). | Verdict; standing.prior_best |
| 6 | accepted | Toth 2005 Table 3, fsew0: unvoiced 0.645 (MFCC) against 0.356 (EMA); phone-level prediction from static positions. Both speakers and the static, non-pair nature are now stated. | Verdict; M05 State of the art |
| 7 | accepted | Gonzalez 2014 Sec. 4.1: "apparent contradiction"; second explanation "possible coarticulation effects between phone boundaries". Both explanations named; "states that it contradicts this paper" removed. | Verdict; M05 State of the art |
| 8 | accepted | §4 does not say how "about 90%" was computed; now worded as "appears to be" with 87.7% marked as own arithmetic, and asked of the authors. | M05 section; Questions |
| 9 | accepted | Gonzalez 2017: 74.81% is "the RNN method but with whispered excitation". Stated in M05 as the group's best output without predicted voicing. | M05 section |
| 10 | accepted | M05 table cell now counts the voicing source: no laryngeal sensor 4 of 6 classified. | slots M05 |
| 11 | accepted | Table 2: M2 90.97 - 82.72 = 8.25, M3 90.97 - 84.91 = 6.06; tied to speakers, with M2's smaller data (§3.1). | M12 section |
| 12 | accepted | Uraga and Hain 2006 printed pages 353-356. | refs.json, bib |

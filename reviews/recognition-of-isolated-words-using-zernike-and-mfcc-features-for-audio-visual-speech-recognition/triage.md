# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted in part | Yau, Kumar, Arjunan and Kumar 2006 (ICINCO 2006, doi 10.5220/0001209903400345; the venue is ICINCO, not VISAPP, per the publisher record) compares Zernike, geometric and Hu moments of mouth motion-history images in one MLP; abstract: "all these moments can achieve high recognition rate in classification of 3 consonants". Added as a prior for M06 and M12. The per-moment percentages are not in the abstract, so the review says the moments all reach high rates and does not quote the numbers or say that Zernike is level with geometric moments. The 2007 journal follow-up was not read and is not cited. | Verdict; M06 evidence; M12 evidence; Appendix (M06, M12, papers read); refs.json; both audits; notes p11; slots M06 note |
| 2 | accepted | Table 3.a: the Latur and Solapur rows are all zeros with 3 missed each, so six test utterances get no class, which a Euclidean nearest match (Sec. 4.1) cannot produce; Sec. 4.1 names "Jalna", which is not one of the 12 words in Sec. 2. | Verdict; claims-outrun bullet; question for the authors; notes t22, t23; slots M12 note |
| 3 | accepted | Luettin et al. is now called "an earlier small-vocabulary result", with chance 25% set against 8.3%. Zhao 2009 (OuluVS) has no source text in the collection and was not read, so it is not used as an anchor. | Verdict sentence 1; standing basis |
| 4 | accepted in part | The same-group 2016 vVISWa study could not be located through the publisher indexes, so it is not cited. The standing is now bounded to the frontal-view 12-word task, and the Appendix notes the corpus's other poses and that later same-group work on them is not counted. | Verdict; Appendix population paragraph; standing basis; verification_status |
| 5 | accepted | The usual-approach line now says that most earlier recognisers report one feature set, and gives the 4 of 104 as the studies that tested a claimed feature advantage in one recogniser; the table field reworded. Verdict behind unchanged (4 checked priors, best one Luettin read). | M12 usual approach; slots M12 field |
| 6 | accepted | Reworded as an inference: "imply that only 108 of the 1,200 entered the experiment", with the calc marker. | M12 evidence |
| 7 | accepted | Fixed 2 s clip of 52 frames (Secs. 2, 3.3); onset and speed mismatch in a frame-by-frame match. | M06 evidence; question for the authors; notes t24 |
| 8 | accepted | Changed to "no noisy-audio condition is reported (Sec. 4.2)". | claims-outrun bullet |

Counts: 8 findings; 6 accepted, 2 accepted in part, 0 rejected. Verdicts unchanged: M06 standard, M12 behind; standing no shared measure.

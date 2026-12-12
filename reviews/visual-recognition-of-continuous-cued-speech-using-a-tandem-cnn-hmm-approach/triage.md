# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | EcoCued Sec. V-A: "35 French phonemes", videos at 30 fps, one 4:1 split; its Table IV lists a re-implementation of the target at 38.0 and CMML at 24.9. Not the target's protocol (ten partitions, 34 classes). | Verdict sentence 1, M06 and M01 State of the art, table cells, standing.today and basis |
| 2 | accept | Wang 2021 Table 2: "cos+CTC 79%" for French at sequence level; 74.2% is frame-level; 80/10/10 split; Sankar 2022: shuffling gains "more than 8%". | M01 State of the art |
| 3 | accept | Sankar 2023 Table 1: 77.5% accuracy on CSF22 (22.5% error); Papadimitriou 2025 Sec. 4: 8.35% PER, official split, 108 test videos. Different corpus; labelled [later]. | Verdict sentence 1, standing.today; two references added |
| 4 | accept | Crossref confirms Heracleous et al. 2009 (Signal Processing Letters), 2009 (VECIMS), 2010 (Speech Communication), 2010 (ICPR); the 2012 paper (Sec. 2.1) states that the earlier vowel and consonant studies tracked the hand by blue colour; the target (Sec. 1) describes painted lips and colour landmarks for its refs [5] and [7]. Counted as studies without source text; an IEICE letter with the same 82.9/81.5 experiment is merged with the 2012 paper. Denominator now 9; neither verdict changes. | Body counts, Appendix, slots n/matched, both audits, extra.json |
| 5 | accept | The capability is now named as joint lip-and-hand phoneme decoding from unmarked video; static hand classifiers (Burger 2005, Caplier 2004) are stated as outside the decoder population. | M06 verdict line, slots note, Appendix, audits |
| 6 | accept | Table 2: 68.3 to 73.3 correctness (5.0), 58.4 to 61.5 accuracy (3.1); the interval for a difference of two estimates at about 4% each is about 5.7. | Verdict, claims-outrun bullet, M12 note |
| 7 | accept | Same evidence as finding 1. | verdict.json standing.basis |
| 8 | accept | Key renamed to further_entries_naming_cued_speech in the review's own topic tallies. | extra.json, <slug>.json |

Counts: 8 accepted, 0 accepted in part, 0 rejected.

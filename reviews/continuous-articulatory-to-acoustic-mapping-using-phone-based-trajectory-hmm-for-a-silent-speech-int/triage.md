# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Table 1: gain 0.33 dB (68.4% accuracy), 0.37 dB (78.3%), 0.30 dB (phones given); the old `short` inverted this | verdict.json `short` rewritten |
| 2 | accept | Table 1: lowest MCD1 is 5.46 dB with phones given; 2011 report 4.6 dB in that condition (Sec. 5) | Verdict sentence 1 ("from decoded input"); `standing.paper` and `standing.basis` |
| 3 | accept in part | No lawful open copy of Zen et al. 2011 (open copy withdrawn) or Toda et al. 2008 was found, so neither could be read. The verdict no longer rests on them: it rests on the result against the read 2011 paper [2] and on the authors' own statement, now quoted with its task qualifier (Sec. 1); the same-group [concurrent] inversion paper, read at Sec. 1 and Sec. 4, is added | Verdict sentence 2; M06 section; Appendix read list; extra.json open item |
| 4 | accept in part | Denby and Stone 2004 and Denby et al. 2006 (DOIs resolve) are same-group ultrasound-to-speech priors; their design is taken from the 2007 paper's description (Sec. 3.1.1), as neither has source text in the collection | Population 7 prior studies; M06 Usual approach; Appendix; slots M06; audit key of this review |
| 5 | accept | Sec. 4 reports t-tests for the two decoding scenarios only | Verdict sentence 3 |
| 6 | accept | Sec. 4: 37 lists, 2 for validation, 35 test folds | slots.json M03 |
| 7 | accept | Only Tongue2Speech's own Table 1 supports "lowest" | `standing.basis` |
| 8 | accept | isca-hueber12b_interspeech (Interspeech 2012, doi:10.21437/Interspeech.2012-240) uses the same model for inversion; results "almost identical" to its baseline (Sec. 4) | M06 section; Appendix; audit concurrent_excluded |
| 9 | accept | The review's DOI is correct; the collection id differs | extra.json verification_status open item |

Counts: 7 accepted, 2 accepted in part, 0 rejected.

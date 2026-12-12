# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Hahm and Wang, ICPhS 2015 (ICPHS0524.pdf, target ref. [53]) uses MOCHA-TIMIT, the five coils UL, LL, TT, TB, TD (Sec. 3.1), the same 5-fold jackknife with 92 test sentences (Sec. 3.2), and reports 37.1% (female) and 35.5% (male) DNN-HMM PER with a two-sample t-test (Sec. 4). The target gives 35.20% and 34.74% for the same configuration (Table 2): a 1.9 and 0.8 point gap. | Verdict sentences 1 and 3; M05 state of the art; "Missing yardsticks" bullet; Questions; Appendix (read list, designs); new reference; notes h1-h5; audit read_fulltext and state_of_the_art (slug keys); verdict.json standing.today/basis and short; open item removed |
| 2 | accept | Uraga and Hain state only a split into five equal subsets (Sec. 3), not the fold assignment; the target is monophone (Table 1), so 39.6% is the like-for-like value. | Verdict sentence 1 ("same speaker and protocol", "monophone (like-for-like)"); standing.prior_best and basis |
| 3 | accept | Table 2 EMA-only differences are +1.44, +3.04, -0.60, +1.72; MFCC+EMA +0.08 is the fourth positive row. | Verdict sentence 3 ("helps in three of four rows"); "Definition" bullet ("three of them by more than one point"); short rewritten |
| 4 | accept | The M05 cell named the target itself. | slots.json M05 sota set to "–" |
| 5 | accept | Laryngectomy and ALS are named in Sec. 1 (and the Abstract), not Sec. 2.1; "healthy" is not stated in the target. | Verdict sentence 5 |
| 6 | accept | The open items described the review's sources, not the paper. | extra.json verification_status.open_items keeps only the figure-only item |
| 7 | accept in part | The 2013 ICASSP report has no source in the collection and is described only through the target's Sec. 1 and Wang et al. 2014 Sec. 1; Newman's removal is cumulative back to front (Sec. 3.1), so TB is never dropped with TT and TD kept. The count of 3 stays, as the design is stated by the target itself, but the text now says 2 were read. | M05 evidence paragraph; Appendix designs line; audit filtered_population prior_subset_by_accuracy_read |

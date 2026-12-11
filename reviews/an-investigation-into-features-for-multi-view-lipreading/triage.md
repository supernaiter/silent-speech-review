# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | The headline is a profile WER on the authors' own corpus. Frontal-trained profile tests existed before (Lucey 2007, Table 1) and after (Estellers 2011, Table 1), on other protocols. The new part is the ten-angle grid. | verdict.json and the slug verdict copy: standing.at_publication is now "no shared measure", with a new basis and short. The first Verdict sentence now gives the standing; the second credits the grid. |
| 2 | accept | Lucey 2007 AVSP Sec. 3.1 says the left profile is the right profile mirrored. The ±90/±60/±30 plan is in Lucey 2007 Interspeech Sec. 5. CUAVE three real poses are in Lucey 2008. | M05 State of the art line; notes p11, p12 |
| 3 | accept | HIT-AVDB-II has 30 speakers (Sec. 3) and four view points at 0, 30, 60 and 90 degrees (Table 2). It reports no recognition result. | M05 State of the art and Appendix; new reference; read entries appended to the M05 and M06 audits; notes h1, h2 |
| 4 | accept | wu06d is synthesis, Jiang 2002 a correlation study, Almajai 2006 feature prediction, Melenchon 2007 viseme analysis and Almajai 2009 enhancement. AV@CAR and the two Czech corpus papers report no recognition rate, and the GRID and AVICAR corpus papers give no lip-reading result. All 10 had been labelled frontal / no pose handling. | M06 audit (10 excluded, prior 76, no-pose 62); M05 slug keys (one frontal view 65 of 76); slots, extra, body and Appendix |
| 5 | accept | Sec. 4.2 compares the masks only at 0, 30, 60 and 90 degrees; Fig. 6 shows the Tri mask only; at 0 and 30 degrees Even is better in Fig. 7. The authors propose dynamic selection (Sec. 4.2). | Verdict, M05 evidence, M06 evidence; notes t32, t33 |
| 6 | accept | Sec. 2 says only "on our database", and the tested mask is the two-column approximation (Sec. 3.3). | Verdict and claims bullet reworded to "mask shape was chosen from a variance map ...", "not an independent check" (marked as inference); question kept; short reworded |
| 7 | accept | Both masks are scored on the same digits. | Sentence now reads "an unpaired binomial approximation puts the standard error ... near 3.4 points" |

All 7 findings were accepted. Two items were cut to keep the body within 7,000 characters: one What-next item (the mask against projection) and one question (HMM size selection). Their content is not needed for any position.

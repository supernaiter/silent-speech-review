# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target Abstract: "Its weights map to source space [4, 8]" and builds on Petrosyan et al.; Petrosyan 2022 extracts "spatial and frequency domain patterns" from layer weights (lines 233-234). Défossez attention is a smooth learned map over sensor positions. The interpretable design existed on intracranial data; the new step is the first localization of a deep non-invasive perceived-speech decoder's front-end weights to cortical sources with spectra, rule (c). | Verdict sentence 2; M06 section rewritten (interpretable part credited to [4]/[5]; verdict "ahead as a first demonstration, not by design"; spherical basis called a reparameterization); slots M06 note; short; linkedin.txt. Petrosyan 2021 added. |
| 2 | accept | Sec. 4.5: effect order "is confounded by the duration of the replaced intervals"; Discussion: decoder "relies both on sustained acoustic state and on changes that segment the continuous speech stream". The ratio sentence read the confounded magnitudes as contribution sizes. | Verdict last sentence; "What the decoder reveals" bullet rewritten with the authors' caveats credited; ratio sentence deleted; duration-matched occlusion added to next steps; short; linkedin.txt. |
| 3 | accept | Zhang et al.: GCB "shifts Dense-TCNN R@1 from 44.4% to 52.1%" on the same pool. | M06 state-of-the-art line and table cell; standing.today; notes s3; audit state_of_the_art metric. |
| 4 | accept | Smaller bank favours the target; onset alignment favours the earlier works (target Sec. 3.7 says unaligned windows are "more challenging"); no decoder was run on both protocols. | First Verdict sentence; standing.basis. |
| 5 | accept | Sec. 3.8 states ablations use seed 42 unless stated otherwise. | Question deleted. |
| 6 | accept | Petrosyan 2022 DOI is the preprint of J Neural Eng 19(6):066016, doi:10.1088/1741-2552/aca1e1 (checked); Petrosyan 2021, J Neural Eng 18(2):026019, doi:10.1088/1741-2552/abe20e (checked), is the target's ref. 4. | refs.json: [5] now cites the journal version with the preprint DOI in the note; [4] added. |
| 7 | accept | Two features had been merged; 42 year-only 2026 records were left undated. Publisher records give 2026-03 to 2026-08 for the 13 records that decode perception (concurrent); the other 29 are excluded on topic (production, neurophysiology, spellers, fNIRS sub-word units). No new prior include. | Audit (decisions, year_only_2026_resolution, separate design counts); Appendix. |
| 8 | accept | Cell rendered "(of 35) (33)". | slots.json M06 field. |
| 9 | accept | Follows from 1 and 2. | linkedin.txt rewritten. |

Counts: 9 accepted, 0 in part, 0 rejected. Standing unchanged: no shared measure (39.75% among 1,005 fixed-stride windows; prior best 41.3% among 1,363 onset-aligned; concurrent 44.4% window-level, 52.1% with sentence aggregation).

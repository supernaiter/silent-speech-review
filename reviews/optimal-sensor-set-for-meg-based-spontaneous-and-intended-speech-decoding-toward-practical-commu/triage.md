# Triage: evaluation of 2026-12-11

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Verified: Sec. 2.6.1 "using only the training set" vs Algorithm 1 line 4 "on a 70/30 split" and Fig. 1E caption "including optimal sensor selection"; Sec. 2.6.3 repeats per-band decoding on S*; Sec. 3.3 "overall lower". The 55-66% values are figure-only (Fig. 9) and were not stated. | M12 section rewritten (arg max peak; inconsistent placement; band-by-band subsets "overall lower"); `short`, standing basis, linkedin.txt reworded to "no independent held-out score"; new question on the inconsistency; notes t45, t46, t48 |
| 2 | accept | Dash 2024 Discussion: "A previous EEG study (Ouyang et al., 2016) noted the presence of articulation artifacts at least 300 ms before voice/acoustic onset." | M12 "Second" sentence; notes p21 quote corrected |
| 3 | accept (second option) | Dash 2024 Discussion: "in a previous study that incorporated movement tracking, we showed that overt speech decoding from MEG signals is clearly a combination of both neural and movement signals". | Kept 3 of 19; one clause in the M12 section and one Appendix sentence; notes p22; extra.json open item |
| 4 | accept | The behind rule is met only for the movement test (three read priors). | Verdict rewritten: behind on movement control; subset peak stated separately |
| 5 | accept in part | Gap 2.3-5.3 points vs SD 13.0-13.1% across participants (Sec. 3); preprocessing differs (2024 marked muscle artifacts, ICA). Trial-count difference not added (from a 2024 figure table not checked here). | Verdict sentence 1 ("split rule", within participant spread, different preprocessing); standing basis |
| 6 | accept | Ref. 3 is cued five-class imagined phrases, not uncued binary. | slots.json M05 sota set to "–"; prose keeps it as the closest design |
| 7 | accept | Sec. 2.5 mean squared amplitude; Sec. 3 "equivalence test: p < 0.05, effect size = 0.16". | Claims bullet reworded ("can carry the class", no length-matched control, effect size credited); notes t47 |
| 8 | accept | Process notes in verification_status. | extra.json open items replaced with a finding about the paper and the unclassified priors |
| 9 | accept | Read budget 9 vs 8. | Csaky 2025 moved to a matching-passage label (removed from M05 read_fulltext; Appendix updated); WARN cleared |
| Dash 2020 review | noted | The published Dash 2020 review describes the 85.8% as a chronological test-block score; this is inconsistent with Sec. 3.1 and Algorithm 1. | Not changed here (other review); reported to the caller |

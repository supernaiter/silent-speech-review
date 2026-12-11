# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Galatas 2012 reports HTK word accuracy for a free grammar on connected digits (Table 1, Sec. 3.3), so the metric matches; the depth-only stream gives 20.72% word accuracy. | Standing changed to "new best" with prior_best Galatas 2012 and the task differences in the basis; first Verdict sentence; M05 state-of-the-art line; short; linkedin |
| 2 | accepted | Rule (c) does not apply because Galatas 2012 and Freitas 2014 had shown depth-only recognition; what is new is making it work at this scale (rule b/c "first made to work at this scale"). | Verdict sentence 2 and the M05 section now say "depth alone first works at this scale", repeated over ten participants and five folds |
| 3 | accepted | Sec. 7.2 tests a held-out handheld placement: 7.25% WER within-user and 28.00% cross-user, P1 only, 50 sentences (notes t45, t49). | M05 limits sentence; "What the field needs next" |
| 4 | accepted in part | Pouthier 2023 models sequences of 478 RGB-landmark point clouds (Sec. 4, Fig. 1); its text was checked. The later Shimizu 2024 (ISPRS Archives) uses P4Transformer on point-cloud video, per its publisher page. Fan et al. credit added. | M06 claim narrowed to depth-sensor point clouds; Pouthier named as the closest prior; Shimizu added as [later]; "none later" removed; M06 audit state_of_the_art, design key and boundary note |
| 5 | accepted in part | Rekik 2014, Rekik 2016 and Wang 2016 are fused RGB-D or Kinect 3D-lip systems (Crossref titles verified). They lie outside the searched collection, so they are named but not added to the classified population. | Appendix sentence citing all three ("would raise the fused count to 11 of 12"); M05 audit outside_collection field |
| 6 | accepted | Sec. 6.2.3 raw within-user word errors are substitution 10.7%, deletion 0.7% and insertion 0.2%, about 11.6% in total. | Light/skin bullet now states the raw rate; Question 4 narrowed to cross-user and VideoVSR |
| 7 | accepted | The released script has separate minima (lines 168-189), the "upcoming" dictionary update (line 27) and a 300-epoch default (line 240), against 250 epochs in Sec. 6.2.1. | Reported-epoch bullet, tied to the 8.06% headline and the 4.96-point lead; Question 3 |
| 8 | accepted | MAVD Table 4 rows are audio-visual. | M05 evidence sentence |
| 9 | accepted | Table 3 compares 2-fold ablated rows with the 5-fold full-model row. | M06 ablation sentence |
| 10 | accepted | The M06 cell repeated the system headline. | M06 sota set to "–"; M05 cell kept, now backed by the new-best standing |

Counts: 8 accepted, 2 accepted in part, 0 rejected. Gates after triage: check_review 0 FAIL / 0 WARN (body 6,790 characters); verify_quotes 76 found, 0 missing; audit_tally exit 0 on both audits.

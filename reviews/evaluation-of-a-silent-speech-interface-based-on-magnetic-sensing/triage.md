# Triage of the evaluation

Accepted 21, rejected 0 (two accepted in part, as noted).

1. Accepted. Fagan et al. (first public 2007-06) is a recognizer from measured magnet sensing and meets the M05 inclusion rule; the target's §2 cites the 2005 patent application as the source of the idea. Changed: M05 prior count is 4 of 5 EMA with the fifth the group's magnet recognizer (confirmed); M06 lists Fagan as unresolved for features; the Verdict cites §2 and Fagan for the origin of the design.
2. Accepted in part. Frankel et al. 2000 states that both original and recovered data are modelled (§1), so it stays included, with that reason in the Appendix. Demange 2011 and Molina 2011 use acoustic input at test and are now excluded. The intra-oral PMA recognizer of Cheah et al. 2016 (HMM, isolated words) is added as [later]; [later] in the setting is 11 (8 EMA, 3 PMA).
3. Accepted in part. Zlokarnik 1995 (coil positions with first derivatives, HMM) and Frankel and King 2001 are now named and counted as prior; Frankel and King 2001 is unclassified. No search over other signals for derivative-only features was run, so the absence and "new" wording is removed: M06 states only that none of the 4 classified prior designs uses derivatives alone, and 2 are unresolved.
4. Accepted. Gonzalez et al. 2014 §1 reports 98.80% against 99.70% for audio on the 57-word task of the journal version. Changed: "best" dropped; the Verdict and M06 state of the art give 98.80% vs 99.70% [later], with Hofe 2013 kept as the three-speaker WordRec result.
5. Accepted. Hueber et al. was first public 2009-11, before the 2010-03 cutoff. M12 is now 0 of 6 prior (none 5, unresolved 1), with 1 [concurrent]; table row and dated M12 key updated.
6. Accepted. The HMM count is recounted at 2010-03: 14 of 16 prior non-acoustic recognizers (pattern match), stated with its date in M06 and the Appendix.
7. Accepted. The M05 state of the art now comes from the setting (Hofe 2013 WordRec, 82.72-90.97%, and Cheah 2016, 75.7%); Dash 2025 stays only as a sentence labelled as outside the setting.
8. Accepted. M12 credits §3.1 (single speaker), §4.1 (same-day sessions to keep the pellets in place), §4.3 (pooling against drift) and §6.1 (feedback and endpointing); the McNemar tests (§5) are named as covering one partition. Next items that repeated §3.1, §6.1 and §6.3 are replaced by what goes beyond them: re-attached magnets on another day, matched dimension with a high-pass baseline, and silent trials endpointed in the sensor signal.
9. Accepted. The 15.8% is a segment-level SegRec confusion rate that its authors read as below chance. The voicing bullet now cites Gonzalez 2014 (PMA carries little voicing information) and no longer uses the 15.8% figure.
10. Accepted. Gonzalez 2017 used six magnets and three tri-axial sensors at 100 Hz. Changed to "the same sensing principle" and "frame-wise phone error on sentences".
11. Accepted. verification_status is rewritten as plain facts; the Kaushal open item is removed because its values are quoted from the paper; claim row 11 is now traced to the target's reference list entry for Gilbert et al.
12. Accepted. The Appendix and the appended keys state the inclusion rule and the tier only, with no reference to the source of a value.
13. Accepted. Fagan et al. is given as first public 2007-06 in the Appendix; the body cites it without a year claim.
14. Accepted. The bullet says "§7 states 98%".
15. Accepted. The Verdict says "raw field values, which the authors treat as positions (§6.2)".
16. Accepted. The label is "linear dynamic models".
17. Accepted. WordRec is named for 82.72-90.97%, and M06 notes that the group's 2013 study went back to positions plus first derivatives.
18. Accepted. A notes entry now records the Wrench and Richmond jackknife over sentence groups (§3), so the folds statement cites both studies.
19. Accepted. The M05 and M06 counts are read and decided, so they now carry the tier "confirmed", like M12.
20. Accepted. M06 names both explanations: drift removal by differentiation, and the halving of the feature vector from 24 to 12 for single-Gaussian models; next item 2 tests both.
21. Accepted. The 2005 patent application is listed first among the same-group designs as prior.

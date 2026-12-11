# Triage of the independent evaluation

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Porbadnigk et al. 2009, Table 1 and Sec. 3.1 (full PDF, six pages): Blocks 7 subjects / 11 sessions 45.95%, BlocksReordered 11 subjects / 11 sessions 45.05%, "average over all block recordings: 45.50%"; 21 subjects is the whole study. Target Sec. 1 cites seven subjects. | Verdict sentence 1; verdict.json prior_best and basis; notes q4, q5, t39; Appendix lists the prior as read |
| 2 | accept | Alsaleh 2019, Ch. 3.5.1: the corpus "recorded in blocks, with 33 trials for each word"; Porbadnigk Table 1: short blocks 22.10%, random 19.48%, sequential 18.09%; target Sec. 3.2 "relatively comparable". | Verdict: word order made the strongest confound, window duration second; basis states the block-vs-block match and protocol differences; claims section credits the authors' "relatively comparable" (t38) |
| 3 | accept in part | Alsaleh 2019, Ch. 3.5.1 reports 58.41% / 63.82% / 83.34% (Gonzalez-Castaneda 2017) and 70% with all 14 channels (Torres-Garcia 2016) on the same corpus; protocol not given there and the originals are not in the collection. | today in verdict.json; Verdict sentence 1; M05 State of the art; audit state_of_the_art_<slug>; protocol caveat in text and verification_status. 82.6% kept as a different-dataset reference |
| 4 | accept | pmc-9354666-bcicomp Sec. 2.3.3: "Four cross mark ... and imagined speech (2 s) phases were sequentially performed per random cue"; 82.6% is the best entry. | M06 State of the art, slots M06 sota, verdict today; note b5 |
| 5 | accept | Adedotun 2026 Sec. 1, 2.3, 2.5: four actions plus neutral state, motor imagery instruction, rows are temporal segments, random 80/20 split. | 98.10% removed from M05 State of the art, table cell and today; audit marks it not comparable |
| 6 | accept in part | Counts restated as 0 of 3 classified with 5 unclassified; Porbadnigk read in full; justification reworded to the design alone. Classifying the unclassified priors from recollection rejected: no passage read supports it. | M05 section, Appendix design counts, slots M05 tier, audit at_target_time and usual_approach |
| 7 | accept | Mean is the reviewer's reading of Fig. 2. | Calc marker placed in the clause in Verdict sentence 1; standing.paper says "read from the bars" |
| 8 | accept | Against the paper's nominal 20% criterion the subjects are above; only the significance criterion fails. | Chance bullet reworded |
| 9 | accept | Sec. 2.1 does not say who places the markers; RF ranks "seleccionar" third (Sec. 3.2, note t37). | Window-length bullet and Verdict reworded ("mouse markers", "can enter"); RF ranking added |
| 10 | accept | Moctezuma and Molinas are at NTNU. | "reused by other groups" in M05 section; Verdict no longer calls it the group's corpus |
| 11 | accept | Body checked at 6,884 characters by the gate after trimming. | Throughout |
| 12 | accept in part | Porbadnigk et al. 2009 Sec. 1.1 cites Calliess 2006 as earlier unspoken-speech recognition; added as unclassified prior. Same-group search recorded (authors' names in the collection index and the target's references: none before 2012-02). | Appendix; audit decisions and at_target_time (8 prior) |
| 13 | no action | Passed checks. | – |

Also applied from reading Porbadnigk et al. in full: they already used dual-tree complex wavelet features with LDA before their HMM (Sec. 2.2), so the M06 design counts and the M06 section now say wavelet features were not new to the task.

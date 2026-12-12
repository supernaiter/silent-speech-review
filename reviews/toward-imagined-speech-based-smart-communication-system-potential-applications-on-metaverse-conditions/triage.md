# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Publisher abstract of Lee, Lee, Lee, IEEE TNSRE 28(12), 2020 (doi:10.1109/TNSRE.2020.3040289): 22 subjects, twelve words plus rest, "imagined speech: 39.73 ± 5.64%". The Siamese paper attributes 20.4% to its ref. [14], the SMC 2019 paper (target ref. [13]). | Verdict sentence 1, standing (prior_best, basis), short, notes c18/c26/c27, refs (lee2020tnsre, lee2019smc), extra.json |
| 2 | accepted | Diff-E 46.27% is a 22-subject re-run with EOG/EMG removal and its own split (Diff-E Sec. 3.5.2, Table 1); not the same protocol. | Verdict: "no gain" inference removed, replaced by missing-control statement; claims bullet now gives 39.73% and 46.27% with their conditions |
| 3 | accepted | Fig. 2 caption "BTS system based on real-time decoding of imagined speech"; Sec. IV "potential of online BCI communication"; Sec. II.C "In each 2000 ms epoch, the model generates single output". | New claims bullet; Verdict window wording now an inference tied to Sec. II.C |
| 4 | accepted | Thesis Sec. 1: Chapter 4 "is reproduced from" Sereshkeh et al. 2017, Int. J. Neural Systems 27(8):1750033 (Crossref-matched DOI 10.1142/S0129065717500332). | Reference re-keyed to the 2017 article (read in the thesis); dates changed to 2017 in text, slots, short |
| 5 | accepted | Tasks, trial lengths (2 s vs 10 s) and modes differ. | M13 paragraph rewritten to state differences in both directions |
| 6 | accepted in part | Refs [5] (abstract: offline 13-class classification) and [13] (Siamese Sec. I: CSP with RLDA/RF, offline) counted as prior offline; ref. [15] has no available description of its design and stays unclassified. | Audit screen and tally (37 prior, 36 classified, 32 offline), Usual approach line, Verdict, slots M13, Appendix, extra.json |
| 7 | accepted | "simulations" meant decoders of synthetic EEG. | Appendix and audit inclusion rule |
| 8 | accepted | n now 36, matched 32. | slots.json M13 |
| 9 | accepted | The 26/40 arithmetic concerns Table I binary results, not onset. | Separate claims bullet |
| 10 | accepted | Process notes in verification_status.open_items. | Removed from extra.json |

# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Lee et al. 2025 is offline, on the 99-utterance split, scored against forced-alignment transcripts (ground truth 8.6% vs 3.76% in target Table 5); the target's split is unstated; no causal Gaddy prior exists in the population. | Verdict sentence 1; standing set to "no shared measure", prior_best and today null; short; linkedin.txt |
| 2 | accept | Same as 1: the condition differs. | slots M06 sota "–"; M06 State of the art line rewritten as a cross-condition figure; M06 audit metric note |
| 3 | accept | A confound prevents credit; it does not prove the source of the gain. | Verdict sentence 4 |
| 4 | accept | Public code checked: build_corpus.py split_of applies 90/5/5 to the ALS emg2speech key; readers.py read_gaddy sets "train" for every path containing "voiced" and applies testset_largedev.json only to the others. | Questions; new claims bullet worded as an inference; notes t86 corrected, t112 added; extra.json open item |
| 5 | accept | Lee et al. 2025 reference [10] is D. M. Gaddy, Voicing Silent Speech, UC Berkeley, 2022. | Verdict and claims bullet attribute 12.6% to Gaddy's model retrained by Lee et al.; [3] kept for the Table 5 row and the usual approach; notes l5 |
| 6 | accept | Table 7 caption is GPU only; CPU figures are in Sec. 3.2. | M13 section; notes t113 |
| 7 | accept | Fig. 4 already covers -40 to 200 ms lookahead. | What the field needs next, M13 |
| 8 | accept | Seeds undo no named conclusion; the unstated split undoes the standing comparison. | Claims bullet; M12 next item; slots M12 |
| 9 | accept | Ambiguity with Gowda et al. and the ALS corpus. | "the paper's Gaddy speech task (emg2speech)"; Questions |
| 10 | accept | Section 2.3 restricts pretraining to the official training partition. | en.limitations; linkedin.txt |
| 11 | accept | Scheck's latency is on his own audible-EMG corpora. | slots M13 sota; M13 audit metric note |
| 12 | accept | Crossref pages 175-181. | refs.json gaddy2021improved |
| 13 | accept | verify_quotes rerun with --code-dir on a shallow clone of the repository: 106 found, 0 missing. | notes t86, t112 |

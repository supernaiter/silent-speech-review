# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted in part | Lv et al. 2025 (BIBM, doi:10.1109/BIBM66473.2025.11356045) exists and cites Yin et al.; the OpenAlex abstract confirms a subject- and stimulus-disjoint fMRI split and a claim of beating baselines, but the paper is closed access and the abstract gives no dataset, window or BLEU-1. "Still stands" removed; standing today set to open, not replaced by a value. | Verdict sentence 1; verdict.json standing (today null, basis); Appendix standing check; refs (lv2025endtoend); linkedin |
| 2 | accepted | Table 4: lambda 1 / 0.5 / 0.5 are the best BLEU-1 rows at 10 / 20 / 40 frames; at 40 frames lambda 1 = 20.56 and 0.25 = 20.28, below 21.76; LeBel uses lambda 1 for all subjects (Table 5 = Table 1). App. A.2 does define a validation set. | Verdict sentence 1; claims-outrun "Selection" item rewritten; undone conclusion now Sec. 4.2 lead and App. E |
| 3 | accepted | Worst-lambda rows: 18.33 < 20.37 (Narratives 20), 27.26 < 27.91 (LeBel s1), 19.23 < 26.23 (LeBel s2); no-side-network 18.08 < 19.92 and 18.01 < 20.31 (Table 7). | Verdict; M06 section ("Ahead by design only", robustness sentence); slots M06 note |
| 4 | accepted | App. E: "we randomly shuffle the order of the input fMRI images". The control measures order, not brain share. | Claims-outrun item retitled "Order-shuffled floor", baselines below the floor added |
| 5 | accepted | EEG2Text (arXiv 2405.02165, 2024-05-03) Sec. 3.4 fuses ten region-specific convolutional transformers. | M06 usual approach; refs (liu2024eeg2text, published title and pages from the DOI record); linkedin |
| 6 | accepted | arXiv v1 is Narratives-only; LeBel tables and Fig. 7 first appear in v2 (2026-04). | M06 and M02 State of the art dates; Appendix standing check |
| 7 | accepted | Sec. 3.3 / Fig. 4 mask admits only representations after step t. | M02 paragraph; "subject-averaged cell" wording |
| 8 | accepted | 13.2 is twice subject 2's 6.2, not the 9.8 maximum. | Verdict now uses the Narratives loss-weight point; LeBel spread kept as sensitivity in claims-outrun |
| 9 | accepted | Paper gives no (l, d) for Table 1. | "Table 1 cannot come from one shared grid setting" |
| 10 | accepted | UniCoRN is not among the 32 screened studies. | M06 usual approach |
| 11 | accepted | App. A.4 states baselines follow original settings. | Baseline protocol item |
| 12 | accepted | Follows from 1, 2, 5. | linkedin.txt rewritten; link to the review page |

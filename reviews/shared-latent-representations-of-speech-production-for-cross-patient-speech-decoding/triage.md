# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Makin 2020 (notes p1) shows a cross-participant gain before the target, so the first-demonstration route does not apply. M03 is now ahead by design (0 of 8 prior decoders align activity). The standing keeps "first of its kind" but limits it to the design and names Makin's 17% WER cut in the same sentence, one of the evaluator's two options. | Verdict sentence 1; M03 verdict paragraph; verdict.json standing (task, prior_best, basis) and short |
| 2 | accept | Du-IN is in the collection (arxiv-2405.11459, Appendix: "initializing different spatial encoders for different subjects"; Table 2: poms 59.18 against mae 62.70). H2DiLR (arXiv 2410.12866, first public 2024-10-13) is confirmed from its abstract and is outside the collection. Both added, so the denominator is 8 with a new design row. | Usual approach; Appendix; audit (candidates, prior_tally, usual_approach, read_fulltext); slots M03 n=8; extra.json; refs; notes p14-p16; linkedin |
| 3 | accept | Fogg 2026 covers intracortical sentence decoding with a relative WER metric, a different task. "Largest" is removed, the task difference is stated and the M03 state-of-the-art cell is set to "–". Zhang 2025 (arXiv 2511.21740, in the collection) is added as concurrent and Levin 2026 as later (outside the collection). | Verdict sentence 2; State of the art line; slots M03 sota; Appendix; audit |
| 4 | accept | Source: "...to use neural activity aligned across human patients for speech decoding" (Discussion). The quote is now complete and the transfer-learning credit is stated beside it. | M03 verdict paragraph |
| 5 | accept | The per-patient values run from 20.92% to 42.96%, so 0.31 is below only their mean (36.6%). The target reports balanced accuracy. | Weak reference bullet |
| 6 | accept | The section title says "simulated real-time". The authors' explanation (notes t32) is now credited. | Real-time bullet |
| 7 | accept | The one-third statement sits in the Results text beside Fig. 4b (and again in the Fig. 4e passage). | S3 bullet |
| 8 | accept | The comparators are concurrent or later and use other designs, so the wording is changed to "suggest". | Density bullet |
| 9 | accept in part | "folders" is replaced with "entries" in the Appendix, and extra.json and <slug>.json now carry `fulltext_only_entries`. The audit's script-generated tally key keeps its name because the tally scripts write it. | Appendix; extra.json; <slug>.json |
| 10 | accept | Crossref: volume 17, article 8716, published online 2026-07-16. | Header line; refs volume and pages; extra fixed_version |
| 11 | accept | The CCA latent alignment comes from Safaie 2023. Tang and Huth used functional alignment on fMRI. | linkedin.txt |

Counts: 9 accepted, 2 accepted in part, 0 rejected.

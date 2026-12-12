# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Auto-AVSR Sec. 3: its visual-only models "are incorporated with a transformer-based language model"; the target uses no language model (Sec. 4.2); "below" read backwards | Verdict (now "trailed the best public-data result ... with an external language model"); comparison-table bullet; question kept; standing prior_best |
| 2 | accept | The M06 count was a count of keyword matches, not of designs; no deciding prior had been read. Chang et al. 2023 (arXiv 2305.18108, Interspeech 2023, cited by the target as [8]) was read from arXiv: it feeds discretized self-supervised tokens to a speech recognizer to cut compute and storage (Sec. 2.1) | M06 usual-approach line reworded as an absence among keyword-matched studies; standard justified by the named prior; audit: VSP-LLM "prior" row removed (kept as sota), Chang added as prior; Appendix states that novelty is judged across signals |
| 3 | accept | Ma et al.'s best-to-mean gap is at most 0.8 points; leads are 7.7 to 13.6 points | Removed from the overreach list; moved into the standing basis as conservative on run selection and language model, not on data |
| 4 | accept | Tables 5 and 7 give -0.6, +0.3, -2.1 and +3.2 | Verdict lists all four differences; the cause is now worded as an inference ("points to") |
| 5 | accept | Sec. 4.3.4 says "the performance dramatically decreases", qualified by "in some languages" | Curriculum bullet re-quoted; the French and Portuguese contrast dropped |
| 6 | accept | Sec. 1 and Sec. 4.3.2: "more than 10 times faster", "a factor of about 12", "even if considering both the pre-training and finetuning stages" | Training-time bullet quotes these and credits the qualified contribution bullet |
| 7 | accept | Sec. 1 claims "first ... sentence-level"; Table 6 caption and Sec. 4.3.5 say "no prior work that can perform multilingual VSR with a single model" | M03 credits the authors' claim and confirms it with the count; overclaim located at Table 6 caption and Sec. 4.3.5 against Luo et al. |
| 8 | accept | Luo et al. Table 4: SBL-All-Flag 87.32% and 56.85% | Values replaced |
| 9 | accept | Target Table 7: Kim et al. 56.9 / 59.7 / 64.9 / 58.6 | [Concurrent] clause and reference added (ICCV 2023, doi 10.1109/ICCV51070.2023.01409) |
| 10 | accept | Ma et al. Tables S12-S13 give standard deviations | "standard deviation over ten runs" |
| 11 | accept | Yeo et al. Italian 51.8 | Added to the text and the table cell |
| 12 | accept | No lower later visual-only mTEDx result among the concurrent and later multilingual studies | Appendix line on later results added; "in the population" removed; open item about MultiVSR removed |
| 13 | accept | ViT3D-CM 17.0% uses 90,000 non-public hours (Auto-AVSR Sec. 4.3) | Verdict says "best public-data result" |

Counts: 13 accepted, 0 accepted in part, 0 rejected.

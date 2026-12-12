# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Abstracts of Takada et al. ICIP 2020 (doi:10.1109/ICIP40778.2020.9191015), Takada et al. GCCE 2020 (doi:10.1109/GCCE50665.2020.9291860) and Shichida et al. ICASSP 2023 (doi:10.1109/ICASSP49357.2023.10096890) describe answering visual questions from fMRI of viewed images. M08 population recounted: 14 prior, answers to questions 3, captions 10, retrieved 1. | M08 set to standard; Verdict, M08 section, new "For the first time" claims bullet, table cell, Appendix, short, LinkedIn post, M08 audit |
| 2 | accepted | Ye et al. Table 1 is in percent and lists BrainChat at 14.30 / 10.70; BrainChat v1 gives 0.155 / 0.124. | Verdict sentence 1 and the M06 state-of-the-art line on one percent scale, with both BrainChat listings (gaps 5.2 / 9.5 and 6.4 / 11.2); standing in verdict.json |
| 3 | accepted in part | The target's Table II does not label the UniBrain row by subject. UniBrain's subject-1 value (0.170) was not read here, so it is not quoted. | Verdict now says Table II "copies" the value; standing.prior_best says the subject is not stated; question to the authors asks which subjects |
| 4 | accepted | OneLLM v1 is dated 2023-12-06, more than six months before 2024-06-10. | Day-level window in both audits and the Appendix; OneLLM counted as prior (M06: 9 prior, router 1; M08: 14 prior); OneLLM citation dropped from the body |
| 5 | accepted | Table IV runs from 0.385 to 0.417. | Verdict |
| 6 | accepted | Table III: ID 10 BLEU-4 is 0.090, ID 5 is 0.058; Table IV: ID 5 0.391, ID 7 0.385, ID 10 0.417. | Claims bullet rewritten with matched IDs; the VQA v2 language-only baseline was not added because it was not read |
| 7 | accepted | Ye et al. Table 1 lists multi-reference ROUGE values of 40 to 46 for several systems. | Mixed-scorer bullet now says the two rows were scored differently, without calling BrainChat's value anomalous |
| 8 | accepted in part | The Brain-IT-VQA abstract (arXiv 2605.29588) reports results on its own NSD-VQA benchmark, not VQA-v2. | MindLLM kept as state of the art with its condition named (own test split, subject 1); Brain-IT-VQA noted in verification_status |

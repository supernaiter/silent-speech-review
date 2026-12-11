# Triage: NeuroSketch (arXiv 2512.09524), 2026-12-11

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | BrainStratify Table 2: "MC [55] ! 10 58.24±4.39" with BrainStratify-Fine without pretraining as backbone (Sec. 4.3); per-subject MC rows (App. K, Tables 12-14) against target Table 8 give +7.0 points, paired SE 2.6, 10 of 12 subjects (recomputed). | Verdict sentence 1; M06 State of the art and evidence; subject-10 comparison now 30.59%; slots M06 note; verdict standing; linkedin.txt |
| 2 | accepted in part | Du-IN-v2 (bioRxiv 10.1101/2024.10.16.618686, 2024-10-18, same group) abstract claims SOTA on the 61-word task with codex-guided mask modelling. Its full text was not obtainable, so its value is unknown. | Added as a prior with no source text: M06 usual approach 3 of 3, Appendix population 13 studies / 5 included, refs, audits, extra.json; standing caveat in verification_status. M12 count kept at 2 of 2 "with source text", since its protocol is unknown. |
| 3 | accepted in part | Target App. D.2 / Table 7: strong augmentation (shift, noise, channel and time masking, mixup), 500 epochs; Du-IN App. D: shift of 0-0.3 s only. | M06 now says labels favour the comparators but training does not, and calls the gain a system result; verdict "ahead by system-level result"; next-step item for the Du-IN encoder under Table 7 settings. Verdict kept as ahead: rule (b) compares systems on a matched task, labels and channels. |
| 4 | accepted | BrainStratify Table 3: 66.35±3.86 on MC (10 channels); 66.44 uses about 11.33 channels (Table 2). | State of the art now 66.35% in text, slots, verdict standing, audits, extra.json. |
| 5 | accepted | 25.8 is the lead over ConvFormer (Sec. 3.2). The concurrent study's EEG-Conformer row averages 46.0% over 12 subjects (recomputed). | M12 evidence rewritten; concurrent EEG-Conformer value added. |
| 6 | accepted | Merged exclusions: 3 reviews, 5 others. | Appendix, audits. |
| 7 | accepted | The population has no later study. | Verdict sentence 1: "the Appendix population has no later result on the task". MDM-Tent mean not added (length). |
| 8 | accepted | doi.org/10.52202/079017-2542 resolves to the Du-IN NeurIPS 2024 entry. | refs.json Du-IN DOI; arXiv id kept. |
| 9 | accepted | Sec. 1 claim is "across all evaluated datasets"; Table 4 has eight tasks from six datasets. | linkedin.txt now says "all eight tasks" and uses the 7.0-point / 58.24% figures. |

Counts: 7 accepted, 2 accepted in part, 0 rejected.

# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | VLAAI abstract: "the subject-independent VLAAI network was finetuned for 26 holdout subjects to obtain subject-specific VLAAI models"; gains from 5 minutes of data. Its first public is bioRxiv 2022-09, so it is prior and inside the population. | Verdict sentence 3; M03 usual approach and following paragraph; claims bullet 1; Appendix design counts (1 of 18, designs not exclusive); slots M03 note; audit design tally, deciding-priors note and VLAAI decision; notes v3. Keyword expression widened and rerun; VLAAI was found at its method passage. M03 stays standard. |
| 2 | accept in part | SICMD Table 1: ConvConcatNet 68.9, CPSD 71.9, fMMF 72.6 Top-10 on the SICMD dataset. fMMF adds fMRI and is within-subject, so it is a different-input comparison and is labelled that way. fMMF (2025) and ConvConcatNet (2024) were added to the population as same-group decoders without source text: fMMF counted as own-listener from SICMD's description, ConvConcatNet unresolved. Wang et al. 2026 (TNSRE) has an unresolved first-public date and is not counted. | Verdict sentence 1; verdict.json standing.today; Appendix population (18 studies, 1 unclassified); both audits; notes x3, x5. |
| 3 | accept | SICMD §3.3.1: "ConvConcatNet achieves a Top-10 accuracy that is 9.1% higher than Brainmagic"; target §IV-F1: "These results validate our choice of the Brain Encoder." | New bullet under claims; notes x4, t31. |
| 4 | accept | VLAAI Fig. 7 sweeps fine-tuning data from 1 to 120 minutes. | Needed next, M03 item now cites VLAAI. |
| 5 | accept | Table I durations together with the 70/10/20 split give about 7 h (Armeni), 1.9 h (PKUEEG) and 42 min (Broderick) per listener, assuming equal per-listener duration; marked as own arithmetic. | M03 section; minutes question dropped; notes t30. |
| 6 | accept | The Brainmagic Broderick value is 17.7 ± 7.1 in the target and 17.7 ± 0.6 in Défossez et al. Table 2, under different protocols. | Questions for the authors. |
| 7 | accept | §III-B1: "D is set to 270, consistent with [4]". | Verdict sentence 4 reworded. |
| 8 | accept | The 6.8/15.4/15.8 margins are CPSD minus CL-CS only (Table II). | linkedin.txt |
| 9 | accept | Same evidence as finding 1. | linkedin.txt |
| 10 | accept | The body was trimmed (gate count 6,750 including the table). | Whole body; zero-shot sentence and hyperparameter bullet merged into Questions. |
| 11 | accept | The `field` already held the count. | slots.json M03, M06 field. |
| 12 | accept | The open items were process notes. | extra.json verification_status rewritten as open items about the paper. |
| 13 | accept | Crossref page range 135371-135383. | refs.json, rebuilt .md, .bib and .json. |

Counts: 12 accepted, 1 accepted in part, 0 rejected.

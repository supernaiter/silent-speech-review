# Triage: DCIM-AVSR

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Auto-AVSR Table 4 "Ours 818 1.5" (audio-only LRS3 at 818 h), Table 3 "Ours 818 2.6"; the ±0.4 is a marginal interval for another system and cannot show parity; LRS2 gap 2.31 vs 1.95 = 0.36. Standing changed to "new best" with the margin untested and the same-data audio-only result stated. | Verdict sentence 1; verdict.json standing and short; refs (Auto-AVSR added); linkedin.txt; interval argument and the Branchformer reference removed |
| 2 | applied | Sec. III-B: 22M x 100 + 29M x 30 + 53M x 20 = 4,130 vs 53M x 80 = 4,240 parameter-epochs; neither route is timed. "Opposite of the stated saving" dropped; claim stated as not measured. | Verdict; claims section; linkedin.txt; notes t35 |
| 3 | applied | v1 Secs. II-C and IV-A name the comparison module SLCA [25]; MLCA-AVSR Sec. 1 describes SLCA as single-layer cross-attention. The swap changes operator and depth together; the label change is a rename, the value change (2.35/1.78 to 2.37/1.74) stays a question. | Verdict; M06 section; Questions; linkedin.txt; notes p27, question 1 |
| 4 | applied | CMFE Sec. III-B: "Outer insertion (AV11-AV13) slightly outperforms inner insertion"; inner insertion is one of two tested variants. | M06 section; notes p23 |
| 5 | applied | GILA Sec. 3.2: cross-attention inside each of three GI layers; relabelled multi-level. 6 of 174, 168 single-stage, stated as a lower bound. Verdict unchanged. | Verdict; M06 section; Appendix; slots; audit slug keys; refs (GILA added) |
| 6 | applied | Ma et al. 2021 Sec. 3: "initialised randomly, with the exception of the front-end modules"; MISP line (CMFE, MLCA-AVSR) initialises both branches. matched stays null; Appendix states no tally. | M03 section; slots M03 field; Appendix; refs (Ma 2021 added) |
| 7 | applied | Seeds extended with refs. 11 (arxiv-2405.12983), 25 (arxiv-2303.06341) and 29 (arxiv-2102.06657), all in the population: 9 of 11 = 0.818. | Appendix; audit known_item_recall key; extra.json |
| 8 | applied | slots M06 field set to "One fusion stage"; table re-rendered. | slots.json |
| 9 | applied | v1 Sec. I: "13% relative reduction in parameters while an 11% relative reduction in WER"; 61M to 53M is 13%. | Claims section; notes question 1 |
| 10 | applied | AVWhisper-LoRA Sec. 2.1 (AV-HuBERT Large visual encoder) and Table 1 audio-only Large V2 0.54. | M06 state of the art; verdict standing.today |
| 11 | applied | AVEC pages 2257-2266 and CMFE pages 2627-2632 (DOI records); duplicated [concurrent]/[later] notes removed from refs. | refs.json, .bib, .refs.json |
| 12 | applied | linkedin.txt regenerated from the revised Verdict; nao-ki-mura link kept. | linkedin.txt |

Counts: 12 applied, 0 applied in part, 0 rejected.

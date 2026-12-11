# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | The journal's issue archive for Vol. 13 No. 1 states that all contributions were originally published in print and are now digitally available with their original page numbers; the paper header reads Jan 2025. First public set to 2025-01; prior before 2024-07; Pourmousa and Özen 2024 (online 2024-09) relabelled [concurrent]; Dual-Stream Former (2025-09) becomes [later]. | notes.json target; refs.json; extra.json; both audits (inclusion rules, candidate period); Appendix; counts M06 and M12 |
| 2 | accepted | Target names 20% test and 10% validation portions (Results; Validation and testing), which is the topic table's "test set kept apart" label; augmentation order and speaker separation bear on independence, a separate question. Recounted: kept apart 1 of 8 (Aripin and Setiawan). Standard justified by the behind rule (only one earlier study with a stricter verified division). | Verdict; M12 section; M12 slots; Appendix target label; audit target_label key |
| 3 | accepted | Lu and Li Sec. 2.2 (ImageNet pre-training of VGG19), Sec. 3.1 (six speakers, up to 100 repetitions), Sec. 3.2 (random 80/20, no validation); target never says "random". | Verdict first sentence; standing.prior_best |
| 4 | accepted | 83 minus 76 is the reviewer's arithmetic. | Verdict, calc marker |
| 5 | accepted | Five of the seven are "not stated". | Verdict and M12 usual approach ("keep none apart or do not state the division") |
| 6 | accepted | Table 3: 2,230 before augmentation, 4,500 after augmentation, 6,200 after Data Gain. | M12 section |
| 7 | accepted | Lu and Li differ in language, corpus and condition. | M06 State of the art cell set to "–"; comparison kept in prose and standing |
| 8 | accepted in part | Pourmousa and Özen 2024 Sec. 2 describes Pourmousa and Özen 2022 (70 people, 20 numbers, CNN, 56.25%) and Atila and Sabaz 2022 (ResNet-18 with Bi-LSTM, 84.5%); both added to the M06 population from that description (6 of 10). Miled et al. date corrected to online 2022-06 (registry date of doi:10.1007/s11042-022-13321-0), but it stays unclassified: the target's description gives the network, not whether the data were recorded by the authors. The two added studies are unclassified for M12, where the description does not give the division. | M06 audit (added_from_descriptions, usual_approach); Appendix; M06 section |
| 9 | accepted | Dual-Stream Former Sec. 5.4: ten participants not involved in dataset construction; lowest average CER 4.06%. Added as [later]. | M12 State of the art; refs.json; M12 audit |
| 10 | accepted | Spelling. | Body and Appendix use Özen |

Counts: 9 accepted, 1 accepted in part, 0 rejected. Standing unchanged: no shared measure.

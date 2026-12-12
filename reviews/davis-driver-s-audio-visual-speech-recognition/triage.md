# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | ICASSP 2024 project page (smil-spcras.github.io/DAVIS, retrieved 2026-12-12) results table: CMA fusion 98.65% test, concatenation 98.63%, audio 95.61%, video 83.46%; its video rows equal the 2023 ITMO Table 2 rows. AVCRFormer abstract gives 98.87% on RUSAVIC with no split on the page; the 95.75% and 84.03% values were not found on the page and are not used. DOIs 10.1109/ICASSP48485.2024.10448048 and 10.1016/j.eswa.2024.124159 resolve. | Verdict first sentence; M06 State of the art; M06 and M12 table cells; verdict.json standing.today and short; audit and extra.json state_of_the_art; two [later] references added |
| 2 | accept | Same table gives the audio-only versus fusion comparison on RUSAVIC itself (95.61% to 98.65%); CI-AVSR noise is added to simulate the car (Abstract). | M06 State of the art: RUSAVIC comparison first, CI-AVSR kept as recorded outside a car with car noise added |
| 3 | accept in part | SPECOM 2021 (doi 10.1007/978-3-030-87802-3_27, online 2021-09-22) and EUSIPCO 2022 (doi 10.23919/EUSIPCO55093.2022.9909819, 2022-08-29, target ref. 13) exist and are now named. SPECOM is closed access, so no figure is used and prior_best stays null. The Computer Optics 46(6) paper could not be matched to a DOI record and is not added. | Appendix, same-group work; extra.json verification_status |
| 4 | accept | ISCA 2022 paper, not arXiv. | linkedin.txt deleted |
| 5 | accept | The 10 and 120 come from the topic table's labels. | M06 Usual approach now says "by keyword-based labels"; verdict reason reworded (design predates DAVIS, including the group's 2018 algorithm) |
| 6 | accept | Kim et al. ICCV 2021 is a memory-augmented lip-reading paper. | Claims-outrun bullet on citations |
| 7 | accept | "exists in the comparison set" removed with the rewrite for finding 1. | M06 State of the art |
| 8 | reject | check_review counts 6,837 characters before the Appendix after the changes (6,896 before); the evaluator's count included the table. Trimmed the Yu et al. paragraph anyway. | M06 rationale sentence shortened |
| 9 | accept | CER on Cantonese open transcription is not comparable to closed-set command accuracy. | CI-AVSR removed from the Verdict standing sentence and from standing.basis |
| 10 | reject | First-page title kept, as the evaluator allows; the DOI is given in the reference. | none |

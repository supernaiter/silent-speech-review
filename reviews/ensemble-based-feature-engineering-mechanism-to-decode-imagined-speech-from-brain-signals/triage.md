# Triage of the evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | The paper never states which trials form the 10 folds (Secs. 2.1, 2.2, 3.4); "validation data" covers only the classifier (Sec. 4). | Verdict; M12 section now says the selection was made outside the folds on unnamed trials; optimism and the 3.4-point gap are worded conditionally; Table 4 failure rests on mismatched trial sets |
| 2 | accepted | Salari 2019 decodes overt articulator movements (ECoG); Yoshimura 2016 uses embedded sparse regression; only Martin 2017 is clearly nested selection; Rahimipour 2020 scores on its 30% test split (Sec. III-C). | M12 verdict changed from behind to not reported; Yoshimura and Salari citations removed; Martin and the Rahimipour design named; audit verdict_basis and usual approach updated |
| 3 | accepted | The channel figures do not bear on the 18% lead. | Verdict split: 19 vs 64 channels gives montage size only; 18% lead unsupported because the trial sets differ |
| 4 | accepted | Rule against cross-protocol arithmetic. | 10.6-point subtraction removed from the Verdict and standing basis; "fails" changed to "is unsupported" |
| 5 | accepted | The 46 with text include the target. | "44 of the 45 other studies with text"; slots and audit updated |
| 6 | accepted in part | Torres-García 2016 has no text in the collection; Alsaleh 2019 (target refs. 13, 34) summarises it: seven channels 68.18% vs 70% with all. Rahimipour's datasets are mainly speech-mode (Table I). | M05 cites Alsaleh's summary (read, added to notes and audit) and notes Rahimipour's speech-mode tasks; verdict stays standard |
| 7 | accepted | Rekrut Sec. 2.2.1 states only the predefined train/test split. | "on the competition's predefined train/test split" in text, slots and reference note |
| 8 | accepted | "over validation data" refers to the classifiers only. | M12 section: band, channels and PCA size on accuracy over unnamed data, classifier on validation data |
| 9 | accepted | Random folds, pooling and SVM tuning are not stated. | M06: "suggests an untuned baseline"; "if the folds pool trials at random" |
| 10 | accepted | The plurality across the 18 studies is the a-priori subset (6); the 5 is among 11 data-driven selectors; the screen ends at 2021-04. | Slots field "5 of 11 data-driven selectors, 18 studies to 2021-04"; body states the 2021-04 cutoff |
| 11 | accepted in part | The text is silent; the code repository was reachable only at its README (GitHub returns 403 for the file listing). | M03 kept not reported; usual approach cell set to "–"; open item in verification_status and notes questions |

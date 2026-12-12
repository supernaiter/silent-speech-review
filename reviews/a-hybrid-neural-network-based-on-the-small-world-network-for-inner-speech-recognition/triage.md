# Triage of the evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Gasparini et al. Table 3: SVM 26.2%, XGBoost 27.9%, LSTM 27.2% and 26.7%; Merola et al. (via Radwan et al. Sec. 1): 27.5%, 25.8%. All of these are near or below 27.66%. | Verdict sentence 1 now reads "well below the best earlier figures with a stated partition ... level with weaker baselines at 25.8% to 27.9%"; standing.basis rewritten; M06 "lowest figure" changed to "well below the best figures". |
| 2 | accepted | Gasparini Sec. 4.2: "each subject individually, using nested cross-validation" applies to the networks; the four-fold splits of Sec. 4.1 belong to SVM/XGBoost. Karakas 2026 (Abstract; Methods): 54.13%, 10-fold repeated 30 times, feature selection within each training fold. | Verdict, standing.prior_best/today, ref 3 note, M12 Usual approach and State of the art, slots M12 sota, M12 audit slug keys; Karakas added as [later] reference with notes kk1-kk3. |
| 3 | accepted | Wei et al. 2022 Table 6: 99.24%, partition unit not stated, prior. | M06 State of the art now says "with a stated partition" and names Wei 99.24%; standing.prior_best lists it. |
| 4 | accepted | Gasparini Table 3: "EEGNet Raw Data (channels left hemisphere) 29.67%". | M12 paragraph, Verdict, ref 4 note; "like for like" removed. |
| 5 | accepted | Kumarasinghe et al.: regression of muscle activity and kinematics, Talairach-atlas reservoir, eSPANNet readout. | Verdict "closely related brain-coordinate, small-world spiking design"; M06 paragraph notes regression and different neuron model and readout; slots M06 note. |
| 6 | accepted | Classes are cued in random order (Nieto et al.); macro recall would be close to accuracy unless test classes are unequal or the metric is computed inconsistently. | Claims-outrun bullet reworded as inference (marked). |
| 7 | accepted | No ablation exists, so "shows no gain" overstates. | verdict.short: "is never shown to add anything". |
| 8 | rejected (optional) | Correct, but dropped to keep the body under 7,000 characters; the M12 paragraph already names both sources. | none |

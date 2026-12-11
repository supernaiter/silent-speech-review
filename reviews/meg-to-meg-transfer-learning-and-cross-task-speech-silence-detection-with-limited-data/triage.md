# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Abstract claim is qualified by "spanning perception and production" (Abstract); the unqualified claim is Sec. 1 ("first successful application of transfer learning to a MEG speech decoding task"). | Claims-outrun bullet now quotes Sec. 1 in full and says the abstract's narrower claim stands; Verdict sentence 2; LinkedIn. |
| 2 | accepted | arXiv v4 (ICML 2025) Table 2: random frozen backbone .519, supervised linear .539, all tasks .630, + smoothing .700, best .705; baseline "uses randomly initialised and frozen weights". | Verdict, M03 State of the art, standing.prior_best, audit state_of_the_art, extra.json, notes p3/p3b, LinkedIn; "from 0.519" dropped and the comparison with the target's AUC marked as not comparable. |
| 3 | accepted | AUC chance is 50 regardless of label prior; cross-task AUC 54.0-61.6 (Tables 2-3). | M12 verdict sentence: "above chance" stands, the reliability claim does not. |
| 4 | accepted | Target reference [29], Dash et al. 2019 EMBC, "Decoding speech from single trial MEG signals using convolutional neural networks and transfer learning". | M03 evidence paragraph (named as the target's own reference); notes t89. |
| 5 | accepted | Sec. 4.3 sentence summarises Fig. 1 (ΔF1); authors write "nearly all metrics and tasks" (Sec. 4.1). | Bullet retargeted to "consistent improvements" (Abstract) and "consistently improved in-task performance" (Sec. 5), crediting Sec. 4.1. |
| 6 | accepted | Authors: "production naturally involves auditory self-monitoring" (Sec. 4.3). | Bullet rewritten as the BCI consequence, crediting the authors. |
| 7 | accepted | Standing is "no shared measure"; Armeni and LibriBrain are other tasks and conditions. | slots.json M03 and M12 sota set to "–"; comparisons kept in prose. |
| 8 | accepted in part | One paper is not a usual approach; chance reporting not counted over the 33 detectors. | M12 usual approach reworded to "chance stated per metric" with LibriBrain as the closest MEG precedent; matched stays null; verdict not reported kept for the missing chance level. |
| 9 | accepted | Methods say "F1-macro" (Sec. 3.3); reinterpretation is an inference. | M12 "the numbers imply speech-class F1"; Verdict "read as speech-class F1, as the numbers imply"; short and LinkedIn carry the conditional. |
| 10 | accepted | Post wording checked against the revised review. | linkedin.txt (a)-(c) corrected, (d) kept. |
| 11 | accepted | arXiv journal_ref "Proc. Interspeech 2026, pp. 1212--1217"; target ref [7] places LibriBrain in the NeurIPS 2025 Datasets and Benchmarks Track; Crossref gives J. Neural Eng. 22(4) 046039. | Title line, refs.json (target, LibriBrain, Silva), extra.json venue. |
| 12 | accepted | Process wording in verification_status. | open_items rephrased as data; Bras item removed. |

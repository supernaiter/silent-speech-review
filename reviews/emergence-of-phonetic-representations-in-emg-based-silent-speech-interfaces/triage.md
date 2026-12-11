# Triage: Emergence of Phonetic Representations in EMG-based Silent Speech Interfaces

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | AV-HuBERT App. E.3 ("clustering quality of features of different layers"), LiRA Sec. 4 / Fig. 3 (frozen features per layer) and Belinkov and Glass 2017 (abstract: phone classifiers on each layer of a CTC recognizer) confirm cross-modal precedents. M06 stays `ahead`, now under the first-demonstration rule for EMG (a component that existed elsewhere but is first made to work for this signal), with the EMG boundary justified explicitly and the precedents cited; standing task and `short` now say "first for EMG" and name the borrowed method. | Verdict S2; M06 section; Appendix; slots M06 note; verdict.json standing, short; refs |
| 2 | accept | Table 2: EMG-to-speech above EMG-to-phones at layers 8-11 (by 1.48-4.22 points), reversed at layer 12 and in Table 1. | Verdict S4; first claims bullet |
| 3 | accept | §4 lists three alternatives (unaligned classes, unsuitable method, too little data); under-convergence is the review's own inference; Fig. 4 row values (pretrained 0.100-0.197 vs random 0.055-0.109) and §3 ("useful for the actual EMG-to-text task") argue against it; §1 says "may have failed". | Verdict S4 ("do not rule out"); pretraining bullet rewritten; new question on shared initialization |
| 4 | accept | Lee 2026 Table 1 / §5.1: Gaddy model 26.75% vs 25.14% under one 10-seed protocol. | Verdict S1; standing basis |
| 5 | accept | Table 1 no-silence column 4.45 vs 4.24. | pretraining bullet; slots M03 note |
| 6 | accept | Silence share is not reported; wording now marked as the review's inference. | M06 section |
| 7 | accept | Repetition named as the consistent ordering of objectives across layers 8-11. | M06 section |
| 8 | accept | Full-collection keyword search with a 30-study recall sample added to the audit and Appendix; emg2vec stated as outside the counted population (not in the collection; the target describes its phone classification as a downstream task). | Audit (fulltext_pattern, recall_sample, decisions); Appendix |
| 9 | accept | The transferred seed spread was dropped. | second claims bullet |
| 10 | accept | Speaker coverage retagged to M01. | What the field needs next |

# Triage: decoding-eeg-brain-activity-for-multi-modal-natural-language-processing

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 (major) | accepted | Mishra et al. 2017 (ACL, doi:10.18653/v1/P17-1035), Sec. 3: "Once the global features are learned from both the text and gaze components, they are merged" and passed to a fully connected layer, for binary sentiment. With the cross-signal precedent rule, the design existed before the target. M06 stays standard, now justified by that read prior; the missing concatenation run is a separate finding. | Verdict sentence 2; M06 section; Appendix boundary and precedent; audit (candidate, read_fulltext); refs; slots note |
| 2 (major) | accepted | Journal Table 5 BERT theta 0.704, alpha 0.707, gamma 0.697 vs baseline 0.710; Table 9 combined bands 0.584 vs 0.623; Table 7 noise 0.883 vs EEG full 0.926. The noise tie (0.913 vs 0.915) holds only for the recurrent network (Table 4). | Verdict sentence 5; M12 section rewritten |
| 3 | accepted | v1 vs journal: best BERT EEG 0.677 to 0.696 (Table 6) and 0.588 to 0.707 (Table 9); full v1 clause quoted. | Claims outrun, relation bullet; Verdict sentence 4; notes v8, v9, t46 |
| 4 | accepted | Han App. C: BERT features from the last four layers, 80/10/10 split, oversampling; Han Table 1 RNN-Multimodal 0.728/0.717/0.714 equals the target's eye-tracking row in Table 5; 9.3% is Han's own claim (abstract). The claim that Han has no repeated runs was not adopted. | Verdict sentence 1; M06 state of the art; standing.today; slots M06 sota set to "–" |
| 5 | accepted | CogAlign Sec. 5.2: 10-fold cross-validation, GloVe; Table 2 is text + EEG. | M06 section; Appendix; notes c1 text |
| 6 | accepted | Target Sec. 1.1 sentence verified in the journal text. | Claims outrun, priority bullet |
| 7 | accepted in part | 2019 Table 1 has gaze rows, so the eye-tracking comparison is not new; the noise row stays standard because it sits outside the significance test and decides no conclusion (reason now stated). | M12 usual approach and verdict sentence |
| 8 | accepted | Sec. 4.2 compares with noise descriptively; the missing element is the significance test. | short, linkedin.txt |
| 9 | accepted | 2019 Secs. 5.1 and 6 test a type-level lexicon and multi-task EEG targets. | M06 usual approach; Appendix design counts |

Counts: 9 findings; 8 accepted, 1 accepted in part, 0 rejected.

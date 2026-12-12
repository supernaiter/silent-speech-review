# Triage: contrastive-representation-learning-with-transformers-for-robust-auditory-eeg-decoding

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted in part | The standing label must be one of the fixed values, so "new best" stays. The training-data mismatch (180 against 71 subjects, 109 not public; Dataset) is now in the standing task, today and basis fields, in both state-of-the-art cells and in both State of the art lines. | verdict.json; slots M02/M06 sota; M02/M06 State of the art lines; Verdict sentence 1 |
| 2 | accepted | SCANS Tables 1 and 3: 71 training subjects, 87.09 / 84.12, total 86.1. Target single model 85.72 / 84.37 (Results), which gives a total of 85.27 (own arithmetic). At publication the record stands against the priors, but under near-matched data a later single model is ahead, so the lead rests on the ensemble and the extra data. | Verdict sentence 2; M02 State of the art; verdict short/standing |
| 3 | accepted in part | The 2024 five-candidate task was first public in 2024-04, inside the concurrent window. Its baseline and entries are not prior, and Wang et al. is already counted as a prior entry of that format. Counts are unchanged in kind; a note was added. | M02 Usual approach; Appendix; audit screen note |
| 4 | accepted | Cui et al., arXiv 2303.10897v1 (2023-03): binary choice between two audio inputs, with attention (ACM) blocks in the EEG encoder branch (Sec. 2.1-2.2); 78.94% (Sec. 4; SCANS Table 3). Added as a prior matching model with attention layers. The population is now 25, with 11 matching models, a binary loss in 9 of 11, convolutions in 12 of 21 and attention layers in 3 of 21. | audits (CU23 group, read entry), notes u1-u3, c5, refs, M02/M06 text, slots, Appendix |
| 5 | accepted in part | The full text is not available. The published abstract says multi-head attention and GRU process both EEG and speech, so the class stays and its basis is stated in the Appendix and the audit. | Appendix M06; audit BO23 basis |
| 6 | accepted | Fig. 7 gives no value at 71 subjects, so the conclusion is reworded as an inference. The subject counts conflict: 1-194 in Methods, 1 to 190 in the Fig. 7 caption, 180 outside test set 2. This is added as a fifth contradiction (notes t49-t51). | Claims-outrun bullets 1 and 3 |
| 7 | accepted | The body is trimmed to 6,503 characters by the gate count (6,810 including title and byline). | whole body |

Totals: 4 accepted, 3 accepted in part, 0 rejected.

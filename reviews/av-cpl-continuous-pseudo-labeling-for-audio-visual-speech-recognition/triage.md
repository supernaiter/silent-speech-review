# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | AV-HuBERT App. B.4: the labeller is the fine-tuned Large HuBERT of the A/MFCC to AV family, pre-trained on the unlabelled audio; the student is sequence-to-sequence with subwords, AV-CPL's is greedy character CTC. | Verdict sentence 3; M02 evidence paragraph (labeller, students, Sec. 1 objection); verdict.json basis; linkedin.txt |
| 2 | applied in part | Ren et al. 2021 abstract: an audio-visual master teacher that adapts "with the evolution of the student", trained on labelled data; AV-data2vec uses an EMA feature teacher. Both added as excluded candidates and Ren 2021 named in the Verdict and Appendix; the Verdict now states the boundary (text pseudo-labels for unlabelled video). Li et al. 2019 is not in the collection, so it gets no candidate entry. | Verdict sentence 2; Appendix; audit candidates; slots M02 note; linkedin.txt |
| 3 | applied | RAVEn App. A.4: 16-block Transformer LM on 166 million characters of external text; Table 2: 24.4% without LM. | verdict.json basis |
| 4 | applied | Target Table 3 note 2: u-HuBERT* uses 452 h of extra unlabelled audio; RAVEn 23.1% is in the self-training group, not skipped from the SSL group. | Claims bullet 2 |
| 5 | applied | Target Sec. 5.4: lower p'm means "the model is trained on more video-only data". | M03 paragraph |
| 6 | applied | 30 h vs 433 h is the language model (Table H2 caption). | Claims bullet 3 |
| 7 | applied | The Sec. 4.3 location is u-HuBERT's. | Claims bullet 2 |
| 8 | applied | Target v1 2023-09-29; Auto-AVSR v1 2023-03-25. All March 2023 arXiv items dated by v1 day: 8 move to prior (incl. Auto-AVSR and MuAViC), 2 stay concurrent. Prior 538, concurrent 62; offline round 7, concurrent offline labels 4; in-training 0 unchanged. | Appendix; audit dated counts and candidates; extra.json; slots M02 |

Totals: 7 applied, 1 applied in part, 0 rejected. To stay under the length cap, the validation-overlap bullet (the authors' own finding, App. E) and the question on the Table 3/H1 swap (still raised as the first claims bullet) were removed.

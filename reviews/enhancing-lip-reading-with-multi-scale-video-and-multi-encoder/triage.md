# Triage: enhancing-lip-reading-with-multi-scale-video-and-multi-encoder

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Target Sec. 3.1 trains on ChatCLR Task 2 train and dev only; Zhang et al. Sec. 5.1-5.2 pretrain on LRS3 (about 438 h) and CN-CVS (about 308 h); winner's external data inferred from its title only | Verdict sentence 1; standing.task/paper/today/basis; M05, M06, M07 state-of-the-art lines and slots cells; audits state_of_the_art metrics; linkedin.txt |
| 2 | accepted | Zhang Table 5 intervals belong to Zhang's systems; Sec. 5.3.4 no-significance statement credited instead | short; standing.basis ("level" = not separable from the winner); Verdict sentence 1 |
| 3 | accepted | Ma et al. 2022 pre-processing: faces registered to the mean face, removing size differences, before a 96x96 crop | Verdict sentence 3; M05 usual approach and slots note; M05 audit read entry; field-needs item; linkedin.txt |
| 4 | accepted | Table 1 / Sec. 3.3.1: 0.42, 0.04, 1.05 vs E-Branchformer; 1.27 to 3.41 vs Conformer and Transformer | Verdict, position, M06 section, M06 and M12 slot notes, linkedin.txt |
| 5 | accepted | Table 2 augmentation 3.61; Sec. 3.3.2 widening 4.31; fusion 3.39 | M07 section; linkedin.txt |
| 6 | accepted | S14 Dev 76.21 equals A3 Dev 76.21; Dev decoded before fine-tuning | Claims-outrun bullet rewritten |
| 7 | accepted | Full sentence supports the mainstream claim by the review's own counts; overreach is "novel" without credit | Bullet now quotes the "novel" sentence and cites [4] Table 1; mainstream criticism dropped; linkedin.txt |
| 8 | accepted | Relative 21.6% vs absolute 21.53: no material difference | Bullet replaced (baseline near 99.7%); linkedin sentence removed |
| 9 | accepted | Window 2021 to 2023-09: 88 decoders with source text, Transformer 69, recurrent 59, Conformer 39, Branchformer 1 | M06 usual approach, slots field (69 of 88), M06 audit suffixed keys, Appendix |
| 10 | accepted | Unpaired single-system interval does not bound paired gaps | Sentence replaced by "no repeated runs or paired test support the order within the Branchformer family" |
| 11 | accepted | Process qualifier before the Appendix | M05 usual approach now "(Appendix)" |

Counts: 11 accepted, 0 in part, 0 rejected.

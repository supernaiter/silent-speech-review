# Triage of the independent evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | arXiv 2108.03543 Sec. 4.2 credits the distillation to "Mabrouk et al." and lists the target as "Under Review"; same 87.82 / 88.64 as the target's Table 3 | Verdict sentence 2; M02 usual approach (3 of 7 distil) and verdict reason (Ren et al. only); Appendix counts; audit decision changed to exclude; slots M02 matched 3 |
| 2 | applied | Ren et al. Table 6, LRW-only training, 11.8% WER (88.2%) | M02 evidence paragraph; Appendix standing line |
| 3 | applied | Target Sec. 5.3 names batch size, learning rate and GPU count as well as the seed | Verdict sentence 1; M02 paragraph; standing.basis; linkedin.txt |
| 4 | applied in part | SyncVSR Sec. 2 uses tokens from vq-wav2vec; its pretraining corpus is not named in the SyncVSR text, so the review says "pretrained vq-wav2vec quantizer" | Verdict sentence 1; M02 state of the art; audit state_of_the_art metric; standing.basis; linkedin.txt |
| 5 | applied | Ma et al. 2022 Table 2, Scratch, Student 2 92.8; LiRA Table 1 pre-trained on LRS3 | M02 state of the art; Appendix standing; Verdict LiRA clause; linkedin.txt |
| 6 | applied | Perfect Match (arXiv 1809.08001) Table 2, LRW 71.6% with a front end pre-trained by audio-visual matching | Audit decision added (include, prior); M02 usual approach; Verdict; claims bullet; Appendix; questions |
| 7 | applied in part | Learned alignment is one study; Afouras et al.'s rate mapping not re-read, so the cell names "a fixed frame-rate mapping" without a count | slots M06 usual cell (no count); M02 paragraph on the frame-level term |
| 8 | applied | Target Sec. 5.3 "0.4% and 0.84%" against Table 3 88.25 / 88.64 from 87.82 | New bullet in "Where the claims outrun the evidence" |
| 9 | applied in part | "target ref. [7]" removed from the CroMM-VSR decision; CroMM-VSR has no source text in the collection, so the LRW count reads "at least 4 of 7" | Audit decision note; Appendix and M02 usual approach wording |
| 10 | applied | Process-style entry removed | extra.json verification_status.open |

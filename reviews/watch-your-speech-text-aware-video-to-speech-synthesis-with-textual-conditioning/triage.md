# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | AlignDiT arXiv v1 (29 Apr 2025) checked: audio-video query over text in DiT cross-attention (Sec. 3.2), CFM objective (Sec. 3.3), multimodal CFG (Sec. 3.5), LRS3 accurate transcripts in training (Sec. 4.1), the same Auto-AVSR lip reader [46] as LipVoicer for video-to-speech (Sec. 5.4). Target cites it as ref. [7] and describes it only as a "Diffusion transformer based model" (Sec. 4.3). | Verdict; M07 and M06 sections; Appendix counts (M07 154 of 158, 4 use-time designs, 2 learned inputs; M06 6 of 6, 3 with lip-reader text); both audits (slug keys); refs; question for the authors; slots M06/M07 |
| 2 | accept in part | AlignDiT Table 6 gives 19.513% vs LipVoicer 21.164%, but under Whisper-large-v3 and a test set whose triplets include same-speaker reference speech (Secs. 4.1-4.2), which WYS does not have; not a matched prior result. Under the target's scorer WYS trails LipVoicer on WER but leads three of four sync numbers, so "level with the best" is kept. | AlignDiT result added to M07 State of the art and to `standing.prior_best`/`basis`; the 29.67% vs 19.51% inconsistency added to claims outrun and to the questions |
| 3 | accept | Table 1 LRS3 LSE-D: WYS 7.2586, FTV 7.2633 (lower is better). | Verdict sentence; `short`; linkedin.txt |
| 4 | accept | Hegde et al. Table 1: LRS3 LSE-C 7.886, LSE-D 6.850 (Wav2Lip implementation). | Claims-outrun bullet now gives both LRS2 and LRS3 |
| 5 | accept | Dubbing decoders known by name (Neural Dubber, HPMDubbing, StyleDubber, EmoDubber) are not in the population. | "six earlier systems in this topic table"; Appendix counts them as prior with no source text; M06 audit slug key |
| 6 | accept | Target reports no run count or seeds (Sec. 4.2). | M06 sentence reworded; M03 cell "Runs and seeds not stated" |
| 7 | accept | Conclusion: "A current limitation is the reliance on lip-reading accuracy"; the output-vs-input WER comparison is the review's own. | M07 paragraph now says the paper does not discuss the gap and credits only the stated limitation; Table S3 named as the source of 14.60% and 19.10% |
| 8 | accept | "without text" in the Appendix is on the banned list; length checked by the gate. | Appendix wording "with no text conditioning"; body kept at 6,981 characters |
| 9 | accept | The `reading` field described the reading process. | `verification_status.reading` reduced to the cited comparator locations |
| 10 | accept | Same as findings 1 and 3. | linkedin.txt rewritten |

Counts: 9 accepted, 1 accepted in part, 0 rejected.

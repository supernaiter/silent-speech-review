# Triage of the evaluation (2026-12-12)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Jadczyk and Ziolko, EECSS 2015 (Paper 343), checked from its full text (source URL and sha256 in extra.json). It uses the same Igras et al. 2013 corpus (Sec. 3.4) and the same 21/3 folds repeated 8 times, about 1000 test utterances (Sec. 4), with street noise only. Table 1 at 0 dB: DBN-AV with AAM 76.39%, HMM-MFCC 63.69% (notes q1-q4, q6). | Standing set to "level with the best", prior best 76.39%. The gap is +2.18 points, about 1.2 SE of a difference at 1000 utterances, with a different noise mix. Verdict sentence 1, `short`, both verdict files, refs/bib (new ref [2]), and a "Claims outrun" bullet on the uncited self-prior. Appendix updated. |
| 2 | accepted | The 2015 paper uses a multi-stream DBN with separate phone (audio) and viseme (visual) nodes sharing one word variable (Sec. 2.1, Fig. 1; notes q5). | Design count changed to 7 of 22 labelled, DBN fusion 1. M06 Usual approach now says the DBN is the author's 2015 design. M06 adds that the 2018 DBN (76.53%) reproduces the 2015 one (76.39%) while switching visual units from visemes to phones. Slots, audit slug keys and extra.json updated; the open item is removed. |
| 3 | accepted | Dupont and Luettin Sec. IV-C/D: Model 2's slight gain over Model 1 is not significant; learned asynchrony is "significantly better (16.1% ...) than ... (18.8%) and ... (17.9%)". Table II caption gives clean to 5 dB white noise, with no 0 dB condition (notes p12, p13). | Verdict sentence 2: "who tested it for significance" deleted. M06 paragraph rewritten: the DBN-below-HMM result runs against [4] and is untested. |
| 4 | accepted | Table 1: DCT-40 beats AAM-I at 6 of 7 SNRs and AAM-II at 4 of 7 (5, 15, 20 dB and clean). The remark about the 2015 paper's "very similar" results was not applied (not retrieved). | M06: the paper's claim holds only below 5 dB. |
| 5 | accepted | Table 2 at 5 dB: DBN-AAM 84.13 = HMM-DCT 84.13. | M06: "within each fusion model, AAM beats DCT at every SNR". |
| 6 | accepted | k/126 = 8k/1008, so the grid also fits about 1000 utterances. | M12: "the rows may score different numbers of phrases; if a row scores 126 phrases ... under half a standard error of the difference". |
| 7 | accepted | At n = 1000 and p ≈ 0.78, the SE of a difference is ≈ 1.85 points, so the gaps are 1.1 and 1.8 SE. | Verdict sentence 4. |
| 8 | accepted | Sec. 7.1: concatenation features go to "a standard ASR engine and HMM decoder" (notes t29). | Verdict sentence 3 now refers to the abstract's multi-stream HMM claim. M12 separates the decoder change (two-stream HMM) from the training-data change (concatenation). |
| 9 | accepted | Target [22] is the same group's lip tracker. The design label of [2] comes from its abstract. | M06 sentence and Appendix ("[2] from its abstract"). |

Counts: 9 accepted, 0 accepted in part, 0 rejected.

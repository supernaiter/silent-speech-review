# Triage of the independent evaluation (2026-12-11)

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Target says only "frozen USR 2.0 Huge" (Sec. 4.2). USR 2.0 App. A: Huge is self-supervised pre-trained before semi-supervised fine-tuning. The official usr2 README offers self-supervised and fine-tuned checkpoints. 3,305 h fits both. | M12 is now not reported. The 656-hour reading and the 25.8% baseline point are stated as conditional. "By its authors' account" and "does not hold" are removed from the Verdict, short, standing and LinkedIn. The LRS2 bullet, M02 row and question are reworded. |
| 2 | accept | The companion USR 2.0 review dates the work by its ICLR 2026 OpenReview submission, public 2025-10, so it falls outside the 6-month window. | refs first_public set to 2025-10 and USR 2.0 labelled prior; [concurrent] removed; audits and extra.json timing set to prior. Standing kept at the 433-hour LRS3-only condition, with the 17.6% (656 h) result named as a different condition. |
| 3 | accept | Table 2: 24.3 to 23.1 at matched model and data. Table 3: 23.1 to 21.9 from length reranking. One run each (App. A). | M06 stays ahead on design/first demonstration (Appendix) only. "By matched result" and "six SDs" are removed. The 1.2-point order effect is stated in the Verdict, M06 and LinkedIn. |
| 4 | accept | VALLR 18.7% (Table 2), with a front end trained on LRS2 and LRS3 (Sec. 4.1). Teng et al. 17.3%, initialised from Auto-AVSR (Sec. 3). | Both are named in M12 and the Appendix inclusion rule as excluded from the 433-hour LRS3-only condition. VALLR is added to the questions. Notes v1, v2, te1, te2 and two new refs. |
| 5 | accept in part | The collection does not cover audio-only ASR. The cited audio-ASR papers were not checked here, so they are not named. | The claim is reworded to "5,617 earlier silent-speech and neural-decoding studies". The Appendix says the collection excludes audio-only ASR. |
| 6 | accept | 0.56 is USR Base at 34.2% WER (USR Table 15). | "of USR Base" is added in the Verdict and claims section; the Appendix states 34.2 ± 0.56. |
| 7 | accept | The oracle uses ground-truth length (Table 3). | M07 state of the art is now "–" and the oracle moves to the evidence. FastLR is called the closest prior design; the slot field is reworded. |
| 8 | accept | The 17.6% result is at 656 labelled h, a different condition. | M06 and M12 sota cells set to "–". The M12 prose state of the art is now at the 433-hour condition. |
| 9 | accept | Follows from 1. | M02 choice: "LRS3 transcripts (decoder); encoder checkpoint's labels not stated". |
| 10 | accept | The target's Table 1 has Yuan et al. at 22.0% with video side information. | "Without such side information" is added; the 0.1-point gap is noted in M06 state of the art. |
| 11 | accept | FastLR does length-candidate rescoring; LipsFlow uses flow matching. | The Appendix lists each related design separately. |
| 12 | accept | Follows from 1 to 3. | linkedin.txt rewritten. |
| 13 | accept | The origin/main reviews.jsonl row gives ECCV 2026, LNCS. | Reference container updated. |

Counts: 12 accepted, 1 accepted in part, 0 rejected.

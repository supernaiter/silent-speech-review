Evaluator: a language model separate from the writer

# Evaluation: AlignVSR (arxiv-2410-16438-alignvsr)

Sources checked: target arXiv v1 text (wiki `papers/arxiv-2410-16438-alignvsr/source/text.txt`, 2024-10-21); Ma et al. 2022 (arxiv-2202.13084, Table 1, Methods); SyncVSR (arxiv-2406.12233 v1, Tables 3-4, Sec. 3); Kim et al. 2021 (arxiv-2204.01265, Sec. 3.2-3.4); MVM (arxiv-2204.01725, Eqs. 7-10); AKVSR (arxiv-2308.07593, Sec. III, Table IX); RAVEn (arxiv-2212.06246, Appendix B, Table 9); GLip (arxiv-2509-16031-glip, Table 1); ES3 (cvf-zhang24-es3, as cited in GLip Table 1); CNVSRC 2023 (arxiv-2406.10313, Tables 1, 4); GUA-Speech (arxiv-2312.07254); NPU-ASLP (arxiv-2408.02369); Crossref for all DOIs; arXiv API for all arXiv ids.

Points the caller asked about:
- (1) Standing. No prior result below 30.2% on the LRS2 test set uses no video beyond LRS2. Ma et al. 25.5% uses LRW+LRS3+AVSpeech (1,459 h). Prajwal et al. 28.9% uses LRS2+LRS3 (698 h), and 22.6% uses 2,676 h. MVM's 44.5% uses 818 h. SyncVSR (v1 2024-06-18) is correctly [concurrent], four months before the target. "New best against prior work" therefore holds, but only under a condition the review does not state (finding 1).
- (2) The M02 downgrade via Kim et al. 2021 is correct on design. Kim et al. Sec. 3.4 has a per-step KL "bridging loss" between visual and audio addressing vectors. The verdict still conflicts with the result rule (finding 2).
- (3) The venue is right. Crossref gives 10.1145/3784833.3784842 as "ALIGNVSR: AUDIO-VISUAL CROSS-MODAL ALIGNMENT FOR VISUAL SPEECH RECOGNITION", ICCIP 2025 (11th International Conference on Communication and Information Processing, Lingshui), pp. 161-165, published 2025-11-12, with the same six authors. arXiv has no journal reference, and a Crossref title search finds no ICASSP 2025 record. The manifest's "ICASSP 2025" is wrong, and the review is right to drop it.
- (4) linkedin.txt matches the review and links to https://nao-ki-mura.com/r/linkedin/reviews/alignvsr-audio-visual-cross-modal-alignment-for-visual-speech-recognition (correct slug). It repeats the CNVSRC claim criticised in finding 3.

## Findings

1. **major — the standing condition is misstated, and stronger results with the same 223 labelled hours go unmentioned.**
   - Text at fault: verdict.json `standing.task`: "trained on LRS2's 223 labelled hours only". The Verdict also says "from LRS2's 223 labelled hours".
   - Evidence: AlignVSR is not LRS2-only. Its unit bank comes from "a pre-trained Hubert model" (Sec. 2.2.1), which was trained on external audio.
   - The paper's own Table 2 compares on "Labeled data 223h". With exactly 223 labelled LRS2 hours, these prior systems are well below 30.2%:
     - RAVEn-Large (Dec 2022): 23.2% without self-training, 19.3% and 17.9% with it, all with 1,759 h of unlabelled video (RAVEn Appendix B, Table 9).
     - AV-HuBERT-Large: 25.5%, and VATLM-Large: 24.3%, as listed in SyncVSR Table 3.
   - [Concurrent] ES3 (CVPR 2024) reaches 28.7% with 433 h of unlabelled LRS3 video (GLip Table 1).
   - The closest prior with audio-only pre-training is Pan et al. 2022: 43.2% with 60,000 h of unlabelled audio and 223 h labelled (RAVEn Table 9). AlignVSR beats it.
   - So "new best" holds only for "no video beyond LRS2; audio-pre-trained units allowed".
   - Fix: change the task to "LRS2 test WER, no video beyond LRS2's 223 h (external audio pre-training allowed)". Add one sentence saying that the paper's "Labeled data 223h" framing leaves out prior systems that use the same labels plus unlabelled video, e.g. RAVEn-Large at 23.2% (17.9% with self-training and LM) [cite arXiv:2212.06246]. That makes "achieves the best performance" (Sec. 4.2) depend on excluding unlabelled video, which the paper never states.

2. **major — every component is `standard` or `not reported`, even though the standing is "new best".**
   - Text at fault: the M02 "Verdict: standard; a strong sentence-level instance of a 2021 design", and the Verdict sentence "The lead over Ma et al. cannot be credited to that loss".
   - Evidence: SKILL.md step 4 says that if the headline result was the best of its time, "at least one component is `ahead` under (b) or (c): find which one carries the gain". It also says that a component that existed elsewhere but is first made to work for this task at this scale is `ahead` under (b), and that a lone unrepeated run does not veto `ahead`.
   - The design argument is sound: Kim et al. 2021 Sec. 3.4 Eq. 5, a per-step KL between source and target addressing vectors, is a prior of the same design, on word-level LRW. Rule (a) therefore fails.
   - Rule (b), however, is met:
     - 30.2% is 2.7 points below Ma et al.'s best run (32.9%) and 3.4 below its ten-run mean, against a spread of ±0.5 (Ma Table 1).
     - The paper's only evidence for what carries the gain points to M02: 64.30% to 45.63% on the subset, against 2.45 points for the bank (Table 1).
     - The review itself says "Inside the paper the loss is the driver".
   - Fix: make M02 `ahead` under (b). Name the sentence-level LRS2 result without extra video against Ma et al. 32.9/33.6 ±0.5. Keep the confounds (HuBERT units, curriculum, LM unstated, subset ablation) as the caveat, and keep Kim et al. 2021 as the design prior. Alternatively, if the writer holds that the gain cannot be assigned to any component, lower the standing instead. "New best" with no `ahead` component is inconsistent under the rules. Update `short`, the table row, slots.json M02 and linkedin.txt to match.

3. **major — the CNVSRC.Single comparison is not like-for-like, yet it is stated as a fact in the Verdict.**
   - Text at fault: "On CNVSRC.Single the system is 7.97 CER points behind the prior challenge entry GUA-Speech [7], a comparison the paper does not make". The claims section has "GUA-Speech reached 38.09% eval CER in the 2023 fixed track [7] … NPU-ASLP 30.47% [11]". linkedin.txt has "sits 7.97 points behind an earlier challenge entry".
   - Evidence on training data: AlignVSR trains on "a training set of 83 hours" of CNVSRC.Single only (Sec. 3.1). GUA-Speech's fixed-track system uses CN-CVS (308 h, CNVSRC 2023 Table 1) plus CNVSRC-Single.Dev (~90.6 h) (GUA lines 25-33). NPU-ASLP (2024) also uses CN-CVS.
   - Evidence on test sets: AlignVSR reports "a test set of 10 hours", but the challenge Eval set is 8.41 h, with transcripts kept secret during the challenge (CNVSRC 2023 Sec. 2.2). The two test sets may differ, and the review's own question "Does the CNVSRC.Single result use all 83 hours and the challenge eval set?" admits this.
   - GUA was not the best prior entry either: the 2023 fixed-track rank 1 was 34.76% (CNVSRC 2023 Table 4).
   - Fix: remove the 7.97-point sentence from the Verdict and from linkedin.txt. In "claims outrun", state that the paper gives CNVSRC.Single no outside reference point. Note that challenge systems with CN-CVS reached 34.76% (2023 fixed track, rank 1) and 30.47% (NPU-ASLP 2024) on the Eval set, and that differences in training data and test split prevent a direct gap.

4. **minor — the MVM description is wrong.**
   - Text at fault: "AKVSR's frames attend to a 200-slot HuBERT memory trained by the task loss alone [6], as in MVM [8]".
   - Evidence: MVM trains its memories with L_tot = L_task + L_rec + L_cont (MVM Eqs. 7-10, "reconstruction and contrastive losses"). The Appendix states this correctly.
   - Fix: "…trained by the task loss alone [6]; MVM adds reconstruction and contrastive losses [8]; neither supervises the addressing with the aligned audio."

5. **minor — `short` blurs which lead lacks run spread.**
   - Text at fault: "and the lead is not shown beyond run spread".
   - Evidence: the 3.4-point lead over Ma et al. is beyond its ±0.5 spread. Only the 0.5-point edge over SyncVSR is inside it.
   - Fix: "…and its claimed edge over concurrent SyncVSR (0.5 points, one run) is inside run spread."

6. **minor — the 29-hour question has an answer in the data.**
   - Text at fault: "Sec. 3.1 calls the 29-hour set 'validation' while Table 2 trains on 223 hours: the tuning data is unknown", and the question "is the 29-hour set among the 223 training hours?".
   - Evidence: 195 h + 29 h = 224 h ≈ the 223 h in Table 2<!--calc-->. LRS2's own splits are pre-train (195 h) and train (~29 h). The paper mislabels the train split as "validation" and trains on both, and LRS2 has a separate small validation split. The real open point is only which data chose α, β, γ.
   - Fix: replace the clause with "Sec. 3.1 labels LRS2's 29-hour train split 'validation' although Table 2's 223 hours include it; the data used to choose α, β, γ is not stated", and drop the second half of that question.

7. **minor — the M12 state-of-the-art line and cell are not about M12.**
   - Text at fault: the M12 "**State of the art:** GLip 28.1% … USR 2.0 12.6% …" and the table cell "[[4]] LRS2-only 28.1% WER (2025)" for M12.
   - Evidence: M12 compares evaluation practice (run spread). GLip reports one run, so it is not the best practice for this slot. WER cells belong to the task-level standing and to M02.
   - Fix: for M12, cite the best spread reporting on this benchmark: Ma et al. ten runs ±0.5 and SyncVSR three seeds with std < 0.5, or USR 2.0 if it reports seeds. Otherwise set the cell to "–".

8. **minor — the Appendix uses "pattern match".**
   - Text at fault: "54 unique studies by pattern match", "2 of 4 (0.5) by pattern match", "127 unique studies matched by pattern".
   - Evidence: the writer lessons say to use "keyword matches", with "pattern match" allowed only as the rendered tier label.
   - Fix: replace with "keyword matches".

9. **minor — the body length is at the cap.**
   - Evidence: the body before the Appendix is 6,999 characters including link markup<!--calc-->. Rule 11: "the cap is not a target". Fixes 1-3 add text.
   - Fix: trim elsewhere, e.g. shorten the "claims outrun" CNVSRC item after fix 3, and drop the duplicate GLip/USR line from M12 after fix 7.

Checked and correct:
- All arithmetic: 3.4, 2.1, 18.67, 29% relative, 2.45, 2.06 and 7.97 (the last as arithmetic only).
- Quotes from Sec. 4.1, 4.2 and 5.
- SyncVSR Table 4 (43.2 to 30.7) and its three seeds.
- Ma's 32.9 is a best run with an external LM.
- The a2i−2…a2i indexing defect (a0 undefined).
- Labels: GUA-Speech prior (Dec 2023); SyncVSR, CNVSRC 2023 paper and NPU-ASLP concurrent; GLip and USR 2.0 later.
- All DOIs and arXiv ids match their titles (Crossref and the arXiv API).
- No banned wording before the Appendix or in the JSON values.

Count: 9 findings (3 major, 6 minor).

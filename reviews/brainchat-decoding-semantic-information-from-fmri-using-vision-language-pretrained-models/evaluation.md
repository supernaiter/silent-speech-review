Evaluator: a language model separate from the writer

# Evaluation: BrainChat (arxiv-2406.07584; ICASSP 2025, doi:10.1109/ICASSP49660.2025.10889434)

Sources checked:
- Target arXiv v1 text (wiki `source/sc_text.txt`; v1 is the only arXiv version, submitted 2024-06-10).
- Ye et al. arXiv 2505.10356 v3 (wiki source), Table 1 and §4.2.
- UniBrain arXiv 2308.07428 v1 PDF, Tables 2 and 4.
- MindLLM arXiv 2502.15786 HTML, Table 2.
- arXiv abstract pages for the v1 dates of OneLLM, BrainChat, UniBrain and Ye et al.
- The IEEE SPS Resource Center listings for Takada et al. ICIP 2020 and Shichida et al. ICASSP 2023.
- Crossref records for the ICASSP, CVPR and HBM DOIs, which all match their titles.

## Findings

1. **major — M08 is not ahead by first demonstration.** At fault: "Scored VQA answers from fMRI had no precedent among the 10 earlier decoders (Appendix), so the component is ahead by first demonstration, as the authors claim (Abstract)". The same claim appears in the Verdict ("none of the 10 earlier fMRI decoders of viewed images answered scored questions"), in `short` ("First to answer questions from fMRI of viewed images") and in the Appendix ("answers to questions 0").
   - **Evidence:** the Hokkaido group already answered free-form visual questions from fMRI of viewed images.
     - S. Takada, R. Togo, T. Ogawa, M. Haseyama, "Estimation of visual contents based on question answering from human brain activity", ICIP 2020. The listing describes "brain decoding VQA", which answers arbitrary visual questions from fMRI recorded while subjects view the images.
     - The same authors, "Question answering for estimation of seen image contents from multi-subject fMRI responses", GCCE 2020.
     - R. Shichida, R. Togo, K. Maeda, T. Ogawa, M. Haseyama, "Estimation of visual contents from human brain signals via VQA based on brain-specific attention", ICASSP 2023. Its abstract claims a significant improvement in estimation performance, so the answers are scored.
     - The same group's 2020 caption paper (Takada, ICIP 2020, captions) is already in the review's M06/M08 prior population. This is a missed same-group prior series.
   - **Fix:**
     - Read Takada ICIP 2020 and Shichida ICASSP 2023 at their method and results passages. Add them to the M08 population and recount the designs (answers to questions ≥ 2 of 12 or more).
     - Withdraw "first demonstration". Set M08 to standard unless a narrower design difference survives the reading and is stated, for example open-vocabulary VQA-v2 questions on NSD against the earlier datasets and question sets.
     - Report the authors' "for the first time" claim as an overreach under "Where the claims outrun the evidence", not as an endorsement.
     - Rewrite `short`, the Verdict sentence, the table cell, the Appendix design counts and the M08 deciding priors.

2. **major — scale mismatch in the standing sentence.** At fault (Verdict, sentence 1, and the M06 State of the art line): "today the best subject-1 system reaches METEOR 20.71 and BLEU-4 21.92 against BrainChat's 0.124" and "against BrainChat's 0.155 and 0.124 (Table III)".
   - **Evidence:**
     - Ye et al. Table 1 reports percentages: the UniBrain row reads 16.90 / 22.20, the same values as 0.169 / 0.222 in the target's Table II. BrainChat reports fractions.
     - The Verdict also sets two Ye numbers (METEOR and BLEU-4) against one BrainChat number (BLEU-4).
     - The M06 calc ("about 5 METEOR and 9.5 BLEU-4 points") converts silently and is right: 20.71 − 15.5 = 5.2 and 21.92 − 12.4 = 9.5.
     - The comparison is like-for-like on subject and split. Ye et al. train single-subject models on NSD subject 1 (§4.2) on the shared-image test set, and BrainChat uses subject 1 with 982 test samples (§IV-A).
     - Ye's own BrainChat row is 10.70 BLEU-4 / 14.30 METEOR, from the later version, not the v1 values. The scorers are not shown to match.
   - **Fix:** put everything on one scale, for example "METEOR 20.71 and BLEU-4 21.92 (percent) against BrainChat's 15.5 and 12.4 on the same scale<!--calc-->, NSD subject 1, same test images". Add that Ye et al. list BrainChat lower still (14.30 / 10.70), so the gap is 5.2–6.4 METEOR points either way. Apply the same scale to `standing.today` in verdict.json.

3. **minor — UniBrain value and "subject 1".** At fault: "On NSD subject 1 captioning, BrainChat's METEOR of 0.155 was below the 0.169 its own Table II lists for the earlier UniBrain".
   - **Evidence:**
     - The target's Table II row (0.169 / 0.245 / 0.222 / 85.3) is copied verbatim from UniBrain v1 Table 2, which is not labelled by subject. UniBrain works on four subjects.
     - UniBrain's subject-1 value is in its Table 4 (ablation, "Sub-1 Image Captioning"): 0.170 / 0.247 / 0.225 / 86.1%.
     - The numbers used do come from the BrainChat paper's own table (attributed correctly), and the standing "below the best" is unchanged.
   - **Fix:** write "the 0.169 that its Table II copies from UniBrain's summary table (UniBrain's own subject-1 value is 0.170)". Update `standing.prior_best` to match.

4. **minor — OneLLM is prior, not [concurrent].** At fault: "The [concurrent] OneLLM …", reference 5's "[concurrent]" label, and the Appendix window "prior before 2023-12; [concurrent] 2023-12 to 2024-12".
   - **Evidence:** OneLLM arXiv v1 is dated 2023-12-06 and BrainChat v1 2024-06-10, so OneLLM came out 6 months and 4 days earlier. The ±6-month window starts 2023-12-10.
   - **Consequences:** M08 is unaffected, because OneLLM scores captioning only. OneLLM does belong in the M06 prior population (8 → 9). Its METEOR of 13.55 in Ye Table 1 leaves the standing unchanged.
   - **Fix:** relabel OneLLM as prior, state the window as 2023-12-10 to 2024-12-10, and recount M06 and M08.

5. **minor — fQA range.** At fault (Verdict): "accuracy stays between 0.38 and 0.41 across ten settings".
   - **Evidence:** Table IV runs from 0.385 to 0.417 (IDs 2, 4 and 10 exceed 0.41). "Between 0.38 and 0.41" is the authors' wording in §IV-F, and the review itself cites 0.417 later.
   - **Fix:** "0.385–0.417 across ten settings (Table IV)".

6. **minor — the question-only argument mixes IDs.** At fault: "The best accuracy, 0.417, comes from ID 10 with no pretraining, while no pretraining cuts captioning BLEU-4 to 0.058 (Table III, ID 5). Halving caption quality leaves answer accuracy flat".
   - **Evidence:**
     - In Table III, ID 10 (CoCa-L, no pretraining) has BLEU-4 0.090, not 0.058. 0.058 belongs to ID 5 (CoCa-B, no pretraining), whose fQA is 0.391.
     - The correct pairing still supports the argument. ID 5 against ID 7 halves BLEU-4 (0.058 vs 0.124) while fQA moves from 0.385 to 0.391. ID 10 against ID 7 cuts BLEU-4 by about 27% while fQA rises to 0.417<!--calc-->.
     - The incidental M12 reading is otherwise right. The paper has no question-only or shuffled-fMRI control (§IV-E/F), and MindLLM's Table 2 lists BrainChat at 40.02% VQA-v2 accuracy.
   - **Fix:** use the matched IDs. Optionally anchor the control with the language-only (question-only) baselines published with VQA v2 (Goyal et al., CVPR 2017; check the exact value and scorer before citing), which lie in the same range as 0.385–0.417.

7. **minor — ROUGE inference points the wrong way.** At fault: "BrainChat's ROUGE-L (0.476) exceeds its ROUGE-1 (0.300), impossible for one single-reference scorer, while UniBrain's is below …".
   - **Evidence:** multi-reference COCO-caption ROUGE-L values of 0.40–0.46 are normal for this task. Ye Table 1 lists BrainCap 40.69, UMBRAE 42.15 and BrainChat 45.70. The outliers are UniBrain's and MindEye2's single-reference style values (0.222, 0.353).
   - **Fix:** keep the conclusion (the ROUGE-L lead is not like-for-like), but word it as different scorers on the two sides, not as an anomaly in BrainChat's score.

8. **minor — the M08 state of the art may be out of date.** At fault: "in 2025, MindLLM reports 52.14% VQA-v2 accuracy … the best system".
   - **Evidence:** a 2026 preprint (arXiv 2605.29588, Brain-IT-VQA / NSD-VQA) claims state-of-the-art fMRI captioning and VQA. Its protocol may differ (a new NSD-VQA set).
   - **Fix:** check whether it reports VQA-v2 accuracy on subject 1. If not, keep MindLLM and name the condition (BIT test split, subject 1).

Format checks passed:
- English only.
- No banned or pipeline words before the Appendix.
- Body roughly 5,500 characters without the table.
- `short` has no slot codes.
- M12 is raised only inside a claims bullet tied to the named fMRI-dependence conclusion.
- State-of-the-art cells are filled only for M06 and M08.
- DOIs for the target (ICASSP), OneLLM (CVPR) and DC-LDM (HBM 42(15) 5089–5100) match Crossref.

Count: 8 findings (2 major, 6 minor).

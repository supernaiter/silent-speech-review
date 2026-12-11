Evaluator: a language model separate from the writer

# Evaluation: STCCA (doi-10.3390-s25216541 / pmc-12610093-stcca)

Scope: review .md, verdict.json, slots.json, row JSON, both audits, against the target source text (PMC12610093, same as the publisher version), the comparator source texts in the collection, arXiv/Crossref records, and the TSCA-Net and CBraMod papers (publisher/arXiv pages). check_review.py, rerun by the evaluator: 0 FAIL, 1 WARN (12 papers read besides the target, budget 8); body 6,949 characters.

What I verified as correct:
- Wilcoxon recomputation. Per-subject means, STCCA vs EEG-Deformer, exact two-sided: Dataset I W=6, p=0.0273 (two subjects, S02 and S05, favour EEG-Deformer); Dataset II W=4, p=0.219 (S01 favours EEG-Deformer); Dataset III W=3, p=0.156 (S05 favours EEG-Deformer). The review's 0.027 / 0.22 / 0.16 and "one of six subjects" for Tables 4 and 5 are right. Mean gains 1.953 / 3.975 / 1.975 match 1.95 / 3.98 / 1.98.
- M04 pooling. The target's Table A1 per-class counts (125, 150, 125, 150, 150, 135, 150, 125, 150, 150) equal pronounced + inner + visualized trials for **all ten** participants in Nieto et al. Table 4 (for example sub-06: 27+54+54=135). Inner-only counts (45 to 60 per class) cannot give these numbers, so the pooled reading is the only one that fits. The "behind" rule is met: Lopez-Bernal 2024, Tasin 2024 and Radwan 2025 (Crossref 2025-01-24) are prior and use inner speech only, and the best of them (Tasin, 81.13%) was read and the figure checked in the source.
- Other numbers: 31.41% mean Acc_5 (Table 6), the 31% relative loss, LOSO 27.50 to 30.37%, 7.155 M parameters for all four fusion variants (Table 12), the ablation shown only in Fig. 6 for Datasets I and III, 22 subjects vs 18 subjects, 27 test trials per fold for Dataset II, Lopez-Bernal 59.55%, Gasparini 36.1%, and the Van Dyck nested range 23.0 to 25.2% (Table 4, Nieto row, nCV columns; the oracle columns go up to 29.2%).
- All 13 DOIs and arXiv ids resolve to the stated titles, venues and years. The target's first public date is 2025-10-23 (Crossref), and no preprint was found.

## Findings

1. **Major: the "ahead by design" call for M06 does not hold under the novelty rule.** Text at fault: "The decoder (M06) is ahead by design: none of 4 earlier attention-equipped imagined-speech EEG classifiers couples temporal and spatial branches by cross-attention (Appendix)", and slots.json M06 `ahead`.
   - Evidence: TSCA-Net (Xu et al., "Temporal-spatial cross attention network for recognizing imagined characters", *Sci. Rep.* 2024, doi:10.1038/s41598-024-59263-5, published 2024-07-04) is a prior neural decoder of imagined output. It keeps separate temporal and spatial branches and couples them in both directions with cross-attention. Its TSCross-SingleT module uses channel vectors as the query against the temporal branch's keys and values. Its TSCross-SingleC module uses time vectors as the query against the spatial branch. This is the same coupling idea as the target's CCA (Eqs. 4 to 6).
   - TSCA-Net uses intracortical recordings and imagined handwriting. The rules say novelty counts precedents from any signal unless a narrower boundary is justified explicitly. The review drops intracranial work only through the inclusion rule, gives no reason for doing so, and never names TSCA-Net.
   - With the design precedent in place, "ahead" would need rule (b) or (c). The review itself says the gain over EEG-Deformer is inside the fold SDs and that the four-variant ablation appears only in a figure. So (b) is not met against the re-run baselines, and (c) does not apply.
   - Fix: either (a) downgrade M06 to `standard`, name TSCA-Net as the prior that already had the design, and state the target's contribution as the first application of this design to speech-imagery EEG; or (b) keep `ahead` only under rule (b), on the matched pooled-condition result against Gasparini et al. (see finding 2), and say so explicitly. In either case, name TSCA-Net in the M06 section and in the Appendix, with the reason it sits outside or inside the boundary.

2. **Major: the standing uses an anchor that does not match the target's condition.** Text at fault: Verdict sentence 1, and verdict.json `standing.at_publication: "below the best"` with `prior_best: "81.13% on inner-speech trials only ... [@tasin2024ensemble]"`.
   - Evidence: the target's headline (45.45%) is on pooled pronounced + inner + visualized trials (finding above), with random stratified 5-fold CV and no feature selection. Tasin 2024 uses inner-speech trials only, a stacked ensemble of logistic regressions, 10-fold CV and per-subject feature selection. The trial pool, the protocol and the selection all differ.
   - The only prior on the matched condition is Gasparini 2022: four classes, per-subject 4-fold CV, and fold sizes of 118 to 142 test and 357 to 428 training trials per subject. Those sizes are possible only with pooled trials (inner-only would give 45 to 60 per class). STCCA's 45.45% beats Gasparini's 36.12% by 9.3 points<!--calc-->, and every STCCA subject (40.00 to 50.00%) is above every Gasparini BiLSTM subject mean (31.67 to 40.43%).
   - On the matched condition, then, the standing is "new best". The review's own `basis` admits the anchors only "bracket" the target. That does not meet the like-for-like rule.
   - "today" is also off-condition: Van Dyck 2026 is inner-speech only, nested, and a critical benchmark rather than the best result. Two later Thinking Out Loud decoders (Nayeemulla Khan 2026; the sub-band decomposition paper, 2026) remain unclassified.
   - Fix: set `at_publication` to "new best" on four-class pooled-condition Thinking Out Loud (45.45% vs 36.1% [@gasparini2022inner], with the fold count difference and that Gasparini's pooling is inferred from its fold sizes). Name 81.13% only as a result on a different trial pool and protocol. For "today", write that no later pooled-condition result exists, and give Van Dyck as the inner-speech, nested-CV reference with its condition named. Rewrite Verdict sentence 1 and `short` to match.

3. **Minor: the M06 population is undercounted, and one "0" count is wrong.** Text at fault: "All 4 earlier imagined-speech EEG classifiers with an attention or transformer layer place it after convolution in one stream", and the Appendix "branches fused by sum or concatenation 0".
   - Evidence, missing priors:
     - (i) Radwan et al. 2025 (prior, 2025-01-24, already read by the writer for M04) uses a Conformer feature extractor on Thinking Out Loud inner speech: "the data is first fed to a feature extraction model such as a conformer". This is one stream, so the count becomes 5.
     - (ii) CBraMod (arXiv 2412.07236, 2024-12-10) evaluates imagined-speech classification (BCIC2020-3, five classes) with "parallel spatial attention (S-Attention) and temporal attention (T-Attention)" whose outputs are concatenated. That is a prior with parallel spatial/temporal branches fused by concatenation, so that cell is 1, not 0. CBraMod is the closest prior on the fusion axis, and it strengthens the contrast the target draws (concatenation vs cross-attention).
     - (iii) Datta et al. 2021 (convolutional attention network for silently spoken words, cited in the collection by Alharbi 2024, pmc-11595501) and the target's own reference 12 (Li et al. 2024, adaptive graph attention, *IEEE TNSRE* 32:249) are prior attention decoders. Neither appears, even as unclassified, although reference 11 does.
     - (iv) D-FaST (the target's baseline; reading EEG, three attention branches fused by concatenation per the target's Sec. 3.3) should be named as the excluded closest design, with its exclusion reason.
   - Fix: recount (prior classified at least 6: one stream 5, parallel branches concatenated 1, cross-attention 0), list the unclassified ones, and update the M06 "Usual approach" sentence, the table count "(4)", the Appendix and the audit.

4. **Minor: FAST is wrongly labelled [concurrent].** Text at fault: "FAST [concurrent] tokenizes by brain region", reference 9 "Concurrent", and the Appendix window "prior means first public before 2025-04".
   - Evidence: arXiv 2504.03762 v1 is dated 2025-04-02. The target's first public date is 2025-10-23. Six months earlier is 2025-04-23, so FAST is prior by 21 days. The window was set at month granularity, which moved it the wrong way.
   - Fix: label FAST prior, count it in the prior population (one stream, region tokenizers then a transformer), and give the window by day (prior before 2025-04-23).

5. **Minor: Gasparini's pooling is stated as fact; it is an inference.** Text at fault: "Gasparini et al. pooled the same way (Sec. 4.1) [[3]]" and "the one earlier decoder that also pooled conditions".
   - Evidence: Gasparini Sec. 4.1 says "four words ... of inner speech". The pooling follows only from the fold sizes (118 to 142 test, 357 to 428 training trials).
   - Fix: "Gasparini et al.'s fold sizes (118 to 142 test trials per subject, Sec. 4.1) fit only the pooled trial counts, although the paper calls the task inner speech". This is also a point to credit as an internal inconsistency of that prior.

6. **Minor: the M04 evidence is understated.** Text at fault: "Table A1 lists 125 or 150 trials per class for most subjects: exactly the sums ... for sub-01 and ... sub-02".
   - Evidence: all ten columns of Table A1 equal the Nieto Table 4 sums, including 135 for sub-06 (27+54+54).
   - Fix: "Table A1's per-class counts equal the pronounced + inner + visualized sums for all ten participants (Nieto et al. Table 4)".

7. **Minor: the state-of-the-art cells do not match the target's condition.** Text at fault:
   - The M06 cell "[[2]] 81.13%, inner-speech trials only, 10-fold CV with per-subject feature selection". This is a logistic-regression ensemble on a different trial pool, not a decoder result on the target's condition.
   - The M04 cell, Van Dyck, inner-speech condition.
   - The M12 cell, which gives a protocol rather than a result.
   - Evidence: the format rule allows state-of-the-art cells only for the same task and condition, else "–".
   - Fix: M06, use "–" or the matched pooled result (Gasparini 36.1%, prior). M12, use "–". For M04, if a cell is kept, label it as the inner-speech condition the field uses, not the target's condition.

8. **Minor: own calculation in the Verdict without a marker.** Text at fault: "Significance holds on per-subject means only for Dataset I" (Verdict). Evidence: this comes from the reviewer's own Wilcoxon recomputation. The later bullet carries `<!--calc-->`, but the Verdict sentence does not. Fix: add `<!--calc-->` before the full stop.

9. **Minor: a very high Thinking Out Loud result is left out of the body.** Text at fault: Appendix "Wei et al. 2022, class set not identified".
   - Evidence: Wei et al. (Research Square rs-2287259) describe the four Thinking Out Loud word classes with 559 trials per word (the inner-speech totals) and report 99.24% average individual-scheme accuracy (Table 6). Read at face value, this would be the highest earlier figure on the same recordings, above the 81.13% that the review calls "the highest earlier figure on the same four words".
   - Fix: either classify it (four inner-speech words, near-ceiling scores that suggest leakage) and say why it is not taken as the anchor, or drop "highest earlier figure".

10. **Minor: process notes in the JSON.**
    - Text at fault:
      - `known_item_recall.note`: "FAST names a transformer without the attention terms of the screen; added from the target-time search for covert-speech transformers"
      - `verification_status.figures`: "... the review cites only what the text states about them"
      - `verification_status.open[1]`: "... has no source text in the collection ..."
    - Evidence: the lessons ban process notes in JSON fields.
    - Fix: rewrite these as plain data, for example "FAST: covert-speech EEG transformer, prior (2025-04-02)" and "Fig. 6 values not given in the text". Or drop them.

11. **Minor: a missed internal inconsistency that bears on the channel-dropout claim.** Text at fault: "Dropping 5% of channels lowers Dataset I accuracy from 45.45% to a mean of 31.41% (Table 6)".
    - Evidence: in Table 6, dropping 10% of channels gives a higher accuracy than dropping 5% for S01 (32.00 vs 30.00), S04 (32.50 vs 31.67) and S07 (26.67 vs 25.83). The 10% mean (30.86%<!--calc-->) is almost the same as the 5% mean. The drop from 45.45% happens at the first removal and does not grow with the dose. This points to a retraining or protocol change, not graded spatial loss.
    - Fix: add it to the same bullet, which strengthens the existing "whether the model was retrained" question.

Count: 11 findings (2 major, 9 minor).

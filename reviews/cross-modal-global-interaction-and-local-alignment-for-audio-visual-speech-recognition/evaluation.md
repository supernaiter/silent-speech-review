# Evaluator: a language model separate from the writer

Review: Cross-Modal Global Interaction and Local Alignment for Audio-Visual Speech Recognition (GILA), Hu, Li, Chen, Zou, Zhu, Chng, IJCAI 2023, pp. 5076-5084 (doi:10.24963/ijcai.2023/564; arXiv:2305.09212 v1, 2023-05).
Date: 2026-12-09. Sources checked: target arXiv v1 (12 pages incl. appendix and Table 6), Shi et al. 2022b (arXiv:2201.01763), Ma et al. 2021 (arXiv:2102.06657), Kim et al. 2024 (arXiv:2407.03563), Zhang et al. 2022 (arXiv:2202.07428), the published MLCA-AVSR and MSRL reviews, and the three published topic tables on origin/main (c7afa80).

Counts: 2 high, 8 medium, 8 low (18 findings).

## High

### 1. The baseline confound covers only the Transformer half, but the Verdict says "every gain"
- Severity: high
- Location: Verdict, sentence 3; verdict.json `short` and `position`; M12 section; slots.json M12 note.
- Evidence: Table 1 has two baselines. The Transformer baseline (3.75% clean, 17.22% N-WER) is weaker than Shi et al. 2022b Table 3 row (d) (LARGE, no pre-training, 433 h, AV 3.5 / 14.8). The Conformer baseline (2.64 / 11.89, Table 1) is already better than that row. The headline result (1.96 / 7.03), the "SOTA" claim (Sec. 4.2), and the Conformer halves of Tables 3-5 all start from the Conformer baseline. So "every gain starts from the authors' from-scratch AV-HuBERT run (3.75% clean, 17.22% N-WER)" is false for half of the results. The 9.8% figure is right for the Transformer without DA. Both sides use noise augmentation at 0 dB with p = 0.25 (target App. A.4; Shi Sec. 3.1), so row (d) is the right reference for that comparison, and the arithmetic is correct: 17.7% and 9.8% against the published row, 23.2% and 22.5% against the authors' own baseline.
- Fix: Limit the confound to the Transformer rows ("the Transformer gains start from ..."). State that the Conformer baseline beats the published from-scratch Transformer row, and that no published from-scratch Conformer reference exists for comparison. Rewrite `short` so it doesn't imply that every gain shrinks to 9.8%.

### 2. The SOTA criticism presents the authors' own disclosure as a finding, and the differences it lists favour the comparator; "595 h" is also wrong for LRS2
- Severity: high
- Location: Verdict, last sentence; "Where the claims outrun the evidence", bullet 1; slots M03 and M07 notes.
- Evidence: The authors state the differences themselves. Sec. 4.2 says "while without the CTC training loss, external LM rescoring and extra A/V front-end pre-training that their method uses" (notes t81), and the Table 1 caption lists the same items (t82). Those differences (LM rescoring, extra front-end pre-training data, more hours) help Hyb-Conformer, not GILA, so they make the comparison conservative for GILA rather than inflated. The 595 h is LRW (157 h, word-level, used to pre-train the front ends) plus LRS3 v0.4 (438 h) (Ma et al. 2021, Table 4). Ma's audio-only filter-bank model also reaches 2.3% on LRS3 v0.4 alone (438 h, same table). The LRS2 cell (3.7%) is trained on LRW (157) + LRS2 (224) = 381 h (Ma et al. 2021, LRS2 table), not 595 h. "The paper never states its own training hours" overstates notes t86. Sec. 4.1 gives "433 hours", and App. A.1 splits that total into the pretrain and trainval (30 h) partitions. What is missing is an explicit statement of which partitions train the model. The rules require crediting the authors' caveats and not presenting them as the reviewer's findings.
- Fix: Credit the disclosure (Sec. 4.2, Table 1 caption). Correct LRS2 to 381 h. Recast the weakness as what actually limits the claim: a single comparator per corpus, no spread, and the unstated training partition. Drop "rests on a copied 2.3% cell ... with an LM" as a sign of overreach, or say explicitly that these conditions favour the comparator.

## Medium

### 3. M06 and M02 depart from the usual approach; the review never says which branch of the "standard" rule it uses or why "ahead" fails
- Severity: medium
- Location: M06 and M02 sections (closing "Standard."); the Verdict's first two sentences; the 13-components table.
- Evidence: GILA does not match either usual design: concatenation is named in 85 of 124 (mention count), and 124 of 124 AVSR decoders use no audio-visual contrastive loss. "Standard" therefore has to rest on "difference not supported well enough to call", and the text doesn't say so. Repetition is not the obstacle for the components as wholes: GI and LA both improve on LRS3 and LRS2 with two backbones (Tables 1-2). What blocks "ahead" is different for each slot:
  - M06: cross-modal attention has 4 prior uses. The bottleneck (IR) has 0 prior uses among AVSR decoders, but its separate effect is shown on LRS3 only (Table 3) and without spread.
  - M02: the rules count precedents from any signal type. Ma et al. 2021 (local AV contrastive, lip reading) and Zhang et al. 2022 (AVSR pre-training) are such precedents. The cross-layer term is shown on LRS3 only (Tables 4-5).

  On the question put to the evaluator: "standard" for M02 is defensible under the any-signal rule, but only if that rule is invoked explicitly. The Verdict also never credits the one design that has no AVSR precedent (attention bottleneck, 0 of 124).
- Fix: Add one sentence per slot naming the branch and the reason "ahead" fails, as above. In the Verdict, say that the bottleneck is new among AVSR decoders but rests on one corpus.

### 4. "The cross-layer term adds little" cites the single-pair table and leaves out the combined effect; pair selection is stated as validation-tuned without support
- Severity: medium
- Location: M02 section, paragraph 3; slots M02 note.
- Evidence: Table 5 covers single pairs, reports clean WER only, and the review's 0.01-0.07-point range comes from it. Table 4 reports the configuration actually used: CL added to WL takes 2.13 → 2.04 clean and 9.53 → 8.97 N-WER (Conformer), and 3.03 → 2.88 and 13.92 → 13.35 (Transformer). That is 4-6% relative. The paper says only "All hyper-parameters are tuned on validation set" (Sec. 4.1). Table 5 reports test-set values, and the two chosen pairs, (0,3) and (3,0), are its two best cells (2.07 and 2.06). "The pairs are tuned on validation" is therefore not established.
- Fix: Report the Table 4 CL gains as both absolute and relative values. Replace the validation statement with a question on how the pairs were chosen. Keep "no spread".

### 5. M12 usual-design count conflicts between the table and the Appendix
- Severity: medium
- Location: 13-components table, M12 row ("Stated-SNR noise named, one value per condition ... (pattern match 72)"); Appendix M12 ("Usual design: stated-SNR noise with one value per condition, at least 114 of 124"); M12 audit `usual_approach` note.
- Evidence: 72 is the count of decoders that name stated-SNR noise, and 114 = 124 − 10 is the count that report one value per condition. The conjunction "stated-SNR noise with one value per condition" can't exceed 72, so "at least 114" is wrong for that design, and the table attaches 72 to the conjunction as if it were its count (one quantity, two values).
- Fix: Give the two counts separately ("stated-SNR noise named in 72; at most 10 report any variability, so at least 114 give one value per condition"). Drop the conjunction label or give it its own count.

### 6. Priors in the target's own reference list that fall outside the AVSR population are not named
- Severity: medium
- Location: M06 and M02 sections; Appendix.
- Evidence: None of the 4 prior AVSR uses of cross-modal attention is two-way. Sterpu 2020 has audio queries and video keys only (notes p6), and the audit decisions show AV Align and VCAFE as one-directional. The target itself cites non-AVSR audio-visual cross-attention priors: Lee et al. 2020 (cross-attentional audio-visual fusion for action localization), Goncalves and Busso 2022 (AuxFormer, audio-visual emotion) and Mercea et al. 2022 (Sec. 1-2). For frame-level audio-visual contrastive alignment it cites Korbar et al. 2018 and Morgado et al. 2021, and it credits Wang et al. 2022 for intra-modal correspondence. The rules require naming such priors, each identified by the target's citation and labelled. They decide whether the two-way element (M06) and the AV contrastive element (M02) are new.
- Fix: Add one Appendix line per slot listing these target-cited priors with their labels. In M06, state that two-way cross-attention has no AVSR precedent among the 124 but does have audio-visual precedent in other tasks (Lee et al. 2020, as cited by the target).

### 7. The same-group priors are incomplete
- Severity: medium
- Location: Appendix, "Same-group work".
- Evidence: The Appendix names only Hu et al. 2022b (interactive feature fusion). The target also cites the group's Hu et al. 2022a (Hu, Hou, Chen, Chng, "Dual-path style learning for end-to-end noise-robust speech recognition", arXiv:2203.14838) among the works that use contrastive learning for cross-modal temporal alignment (Sec. 1, Sec. 2). That is the same-group work most relevant to M02. Reference [4] (Zhang et al. 2022) comes from co-author Qiushi Zhu's USTC group: five of its six authors co-author Zhu et al. 2022, which the target cites. Co-author Zhu's VATLM (arXiv:2211.11275, 2022-11, an AVSR decoder in the collection and one of the known-item seeds) is a same-author [concurrent] work. It is missing from the three same-group [concurrent] decoders listed.
- Fix: Name Hu et al. 2022a as a same-group (NTU/Chng) prior, identified by the target's citation. Label [4] as from co-author Zhu's group, and add VATLM to the [concurrent] same-author list.

### 8. The published MLCA-AVSR review is contradicted by GILA (recorded here; do not edit it in this review)
- Severity: medium
- Location: `reviews/mlca-avsr-multi-layer-cross-attention-fusion-based-audio-visual-speech-recognition/review.md`, M06 paragraph 3 ("New is cross-attention in both directions at several depths"), and the M06 table key `usual_approach_mlca-avsr-...` ("in-encoder cross-attention in 1 design"; "[concurrent] ... none with both directions at several depths").
- Evidence: MLCA's prior window ends at 2023-07, so GILA (arXiv 2023-05) is prior work for MLCA. GILA stacks three GI layers. Each has per-stream self-attention, two-way cross-attention (Eq. 2: audio attends video and video attends audio) and an FFN (Sec. 3.2; App. A.3 for the Conformer GI layer). These sit ahead of the shared encoder. That is cross-attention in both directions at several depths. MLCA's own in-encoder count (1 of 135 prior) does not list GILA, and the MLCA review never cites it. MLCA's M06 verdict (standard) still holds; only the novelty sentence and the in-encoder tally are affected. The MSRL review is consistent with this one: the prior counts grow from 117 to 124, concatenation from 80 to 85, stated-SNR from 71 to 72, and variability stays at 10, and each review labels the other [concurrent].
- Fix: Queue a separate correction for the MLCA review, naming GILA as a prior with two-way multi-depth cross-attention. No change to this review is needed beyond an optional [later] note.

### 9. The M06 state-of-the-art gap is computed across pre-training conditions
- Severity: medium
- Location: M06 section, "State of the art"; also the 13-components table, M02 and M06 SOTA cells.
- Evidence: The conditions are named (AV-HuBERT Large pre-trained on noise-augmented LRS3 + VoxCeleb2), but "30% below GILA's 7.03%" is then given as the gap, and it mixes pre-training with design. Kim et al.'s own design gain over the same pre-trained backbone is 5.8 → 4.9 N-WER (Kim Table 1, AV-HuBERT noisy-PT row against "Ours noisy"). Kim also trains with 0 dB noise always added (Sec. 4.1), where GILA uses p = 0.25. In the same table, 1.5% clean is not the best clean value: u-HuBERT, MIR-GAN and UniVPM report 1.2%.
- Fix: Say that the 30% is not attributable to fusion, and add Kim's backbone-relative gain (5.8 → 4.9, 16% relative, inference). Either drop "1.5 clean" from the state-of-the-art line or note that 1.2% is the best clean value there.

### 10. The compute bullet does not show an overreach
- Severity: medium
- Location: "Where the claims outrun the evidence", bullet 3.
- Evidence: "Much more efficient" (Sec. 4.1) is supported by the paper's own figures: about 5.2 GPU-days against about 998 (inference). The accuracy gap the review cites as the overreach is conceded by the authors: Sec. 4.2 says GILA "moves closer to the self-supervised learning SOTA (1.96% vs. 1.2%, 3.10% vs. 2.6%)". The bullet also pairs the Conformer's 1.96 / 7.03 with a training-time figure the paper does not tie to a backbone (App. A.5).
- Fix: Drop the bullet, or recast it around something not disclosed. For example: the efficiency figure omits the backbone and the DA doubling, and AV-HuBERT's cost also includes fine-tuning.

## Low

### 11. "Stacked" overstates the 4 prior uses
- Location: Verdict, sentence 2.
- Evidence: The 4 prior uses are AV Align, Sterpu 2020, AV Taris and VCAFE. Only Sterpu 2020 stacks cross-modal attention layers, and none is two-way.
- Fix: Write "Cross-modal attention predates it in AVSR (4 of 124 ...); stacked, one-way, in [2]".

### 12. The ablation gains are given only as absolute clean values
- Location: M06 paragraph 3 (0.21 and 0.14 points); M02 paragraph 3.
- Evidence: The rule asks for relative and absolute values. The noisy-test values are in Table 3: 15.90 → 15.06 and 10.94 → 10.34, which is 5.3% and 5.5% relative.
- Fix: Add the relative values and the noisy column.

### 13. The M02 table cell labels an absence count as "pattern match"
- Location: 13-components table, M02 ("No audio-visual contrastive loss, among 124 prior (pattern match 124)"); slots M02 `matched_tier`.
- Evidence: 124 is the population minus 0 uses. Keyword-match counts are upper bounds on presence, and an absence count derived from them is a lower bound.
- Fix: Add "(0 uses among keyword matches)" or a similar note so that 124 is not taken as 124 matches.

### 14. The speaker-overlap question has a known answer
- Location: Questions for the authors, bullet 4.
- Evidence: LRS3 v0.4 is the speaker-independent version. Ma et al. 2021 say that in v0.0 "some speakers appear both in the training and test sets", which v0.4 fixes. The validation utterances come from trainval, so they cannot share speakers with test. The open point is whether the 1,200 validation utterances were removed from training (App. A.1).
- Fix: Ask whether the 1,200 utterances were held out of training.

### 15. Duplicated chronology labels in the References
- Location: References 7-11.
- Evidence: "Later; ... [later]" and "[Concurrent], same group; ... [concurrent]".
- Fix: Keep one label per entry.

### 16. The target mis-attributes the 5.8% cell
- Location: M12 paragraph 3 (optional addition).
- Evidence: Table 1 of the target attributes 1.4 / 5.8 to "AV-HuBERT [2022a]". The 5.8% N-WER comes from Shi et al. 2022b, Table 3, row (f). The review's attribution is correct. The target's is not.
- Fix: Optional: add a clause naming the mis-attribution.

### 17. notes.json references missing entries and an unrecorded code reading
- Location: notes.json `questions` (entries 2 and 3).
- Evidence: The questions cite entry ids t20, t21, t32-t38, t42 and t57, which don't exist. One answer reports repository conditions (seed 1337; tokenizer fitted on labels that include test transcripts), but `target.read.code` is null and no `code_condition` entry remains. If the tokenizer point holds, it bears on M11/M12.
- Fix: Either confirm the point in the repository and record it as `code_condition` entries, or remove the answer text. Nothing about it should appear in the review unless it is confirmed.

### 18. The baseline question could name a known recipe difference
- Location: Questions for the authors, bullet 2.
- Evidence: GILA trains for 60K steps (App. A.5). Shi et al. fine-tune for 100K steps in the 433 h setting (Sec. 3.1, stated for fine-tuning; the step count for from-scratch row (d) is not stated).
- Fix: Optional: ask whether the 3.75 / 17.22 baseline used the same number of steps as row (d).

## Checked and found correct
- Bibliographic data: all nine DOIs resolve to the stated titles, authors and pages, including GILA (5076-5084, verified at the resolver), Zhang 2022 (1346-1350), Shi 2022b (2118-2122), Ma 2021 (7613-7617), Kim 2024 (447-454), MIR-GAN (11610-11625), Ma 2023 (1598-1602) and MSRL (12607-12615). The Sterpu 2020 DOI resolves to the ISCA page. Ma et al. 2021 (NeurIPS) and Haliassos 2026 carry arXiv ids.
- Chronology: window 2022-11 / 2023-11 from 2023-05. Labels: [2]-[6] prior, [8], [9] and [11] [concurrent] (2023-06, 2022-11, 2022-12), [7] and [10] [later]. No [concurrent] or [later] work is counted as prior.
- Numbers: Shi Table 3 rows (d) 3.5 / 14.8 and (f) 1.4 / 5.8. Gaps of 0.25 and 2.42 points (7% and 16% relative). Gains of 17.7% / 9.8% against 23.2% / 22.5%. Table 3 values, with 0.21 and 0.14 points added by IR. Table 5 range 2.06-2.12 against 2.13. Differences of 0.56 and 1.23 against AV-HuBERT. 30.3% to Kim's 4.9. Parameters 465M / 529M (Table 6). Beam 50, no LM, 1,000 unigram units (App. A.5). Kim lists GILA-Conformer at 7.0 / 2.0.
- Published topic tables (M06 avsr-stream-fusion-and-weighting, M02 avsr-visual-stream-auxiliary-supervision, M12 avsr-noise-and-run-variability-protocol): every key on origin/main is unchanged in the local audits, including `tally`, `usual_approach`, `state_of_the_art` and `used_by`. `read_fulltext` is append-only (111 → 115, 13 → 16, 152 → 156; no earlier entry removed or altered). New keys are suffixed with this review's slug only.
- Wording: no Japanese, no tool or model names, and no banned process wording in the review, the JSON values, extra.json (including `verification_status`) or the audit entries written for this review. The only hits are generated link labels, the rendered tier label and paper titles or ids.
- Gate: check_review.py gives 0 FAIL and 1 WARN (papers counted as read, caused by the reused append-only tables). Body is 6,868 characters.

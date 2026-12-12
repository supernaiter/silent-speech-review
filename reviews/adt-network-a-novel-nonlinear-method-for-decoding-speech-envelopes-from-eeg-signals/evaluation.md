Evaluator: a language model separate from the writer

# Evaluation: ADT Network review

Checked against the target (PMC11489951 text in papers/pmc-11489951-adt/source/text.txt; the three wiki entries hold the same published article), the released code at commit e31ad25 (models/adt_env.py, experiments/adt_env.py), HappyQuokka (arXiv 2305.06806 abstract), DECAF (arxiv-2602.19395), SSM2Mel (arxiv-2501.10402), HFFN-ID (ijcai-2026-402-hffnid), VLAAI, Ciccarelli 2019, Vanthornhout 2018 and CA-TCN.

## Findings

1. **major — Standing rests on a weakened comparator, and a stronger result on the same corpus and split is missed.**
   Text at fault: Verdict sentence 1, "was level with the best earlier system, HappyQuokka, which scored 0.159 when the authors retrained it in their pipeline ... today the best value under ADT's condition is 0.170 [[3]], a tie"; `verdict.json` `standing.at_publication: "level with the best"`, `standing.today`; `short`.
   Evidence: ADT's test set is held-out segments of the training subjects (80/10/10 per recording, Methods), i.e. a within-subject test where subject identity is available. HappyQuokka's own abstract attributes its within-subject performance to the component ADT removed: "For within-subjects generation, we additionally utilize an auxiliary global conditioner ... significant improvements on the within-subjects task, likely thanks to our use of the auxiliary global conditioner" (0.1895 within-subject). SSM2Mel (arXiv 2501.10402, first public 2025-01-03, [concurrent]) reruns envelope regression on SparrKULee with the same 80/10/10 division and reports HappyQuokka 0.185 and SSM2Mel 0.208 (Table II), both with subject-ID input. Later work on the same setting: DMF2Mel 0.204 and HFFN-ID 0.211 (HFFN-ID Table 4). So HappyQuokka with its conditioner sits at about 0.185-0.19 on a within-subject SparrKULee test, above ADT's 0.168, and the best value today on the closest split is 0.211, not 0.170. Dropping subject input is ADT's design choice (M03), not a condition of the task it tests. The "subject-independent" framing hides this; the paper's own baseline is the version its source says is weaker on exactly this test.
   Fix: set `at_publication` to "below the best" (0.168 vs HappyQuokka 0.1895 official within-subject, 0.185 in an 80/10/10 rerun [SSM2Mel, concurrent]); or, if the review keeps the no-subject-input restriction, state it as ADT's choice and give both lines ("level with HappyQuokka stripped of its conditioner, 0.168 vs 0.159; below HappyQuokka as designed, 0.185-0.19"). Today: 0.211 [HFFN-ID, later] with subject IDs; DECAF 0.170 only as the best without subject input on the official split. Cite HappyQuokka's own attribution in the "lead over HappyQuokka" bullet. Update `short`, the M06 State of the art line, the slots.json M06 `sota`, extra.json `state_of_the_art`, and add SSM2Mel / HFFN-ID to the references with labels.

2. **major — Conditions are matched inconsistently, and the "retraining spread" compares different splits.**
   Text at fault: "0.1895 on the official within-subject challenge test, a different split" vs "today the best value under ADT's condition is 0.170 [[3]]"; M06 State of the art "0.170 mean Pearson r on held-out stories of SparrKULee training subjects"; "Two retrainings of VLAAI on the same corpus differ by 0.023 (0.130 here, 0.153 in [[3]]), more than the margin".
   Evidence: DECAF states it uses "the prescribed training, validation, and test splits" of the ICASSP 2023 challenge and evaluates "exclusively on the unseen-stimulus test set" — the same official split the review rejects for HappyQuokka's 0.1895. ADT uses its own per-recording 80/10/10 split. The VLAAI 0.130 (ADT split) and 0.153 (official split) therefore differ in split as well as lab, and a third value exists (0.161, SSM2Mel rerun on an 80/10/10 split); none of them is run-to-run spread.
   Fix: treat DECAF and HappyQuokka-official alike (both official split, neither ADT's split); call the VLAAI values "values from different labs and splits, 0.130-0.161", and word the margin argument as an inference ("the 0.009 lead is smaller than the spread of published VLAAI retrainings on this corpus").

3. **minor — Code check (point 2): the claim is verified but the leak is understated.**
   Text at fault: "Its mask keeps only strictly later keys, so the current sample is excluded (models/adt_env.py:61) ... each output already mixes about 7 earlier EEG samples, roughly 110 ms at 64 Hz, from the front end alone".
   Evidence: line 61 builds `1 - band_part(ones, -1, 0)` (strict upper triangle) and line 73 passes it as Keras `attention_mask`, where 1 means attend: query i attends only keys j > i — correct. Line 8, `Conv2D(kernel_size=(16,1), padding='same')`: TensorFlow pads 7 before and 8 after, so 7 earlier samples, about 109 ms — correct. But lines 66-67 add two kernel-3 'same' convolutions per block and experiments/adt_env.py:86 uses 4 blocks, so the stacked residual path reaches 7 + 2×4 = 15 earlier samples, about 234 ms<!--calc-->, close to the whole 250 ms window. Also the residual `inputs + attn_output` (line 74) keeps the current sample in every block output, and the last query row of each 320-sample window has every key masked, which Keras resolves to uniform attention over the whole window. The paper's equation Mask_ij = 0 for i ≥ j is indeed the causal pattern (text line "Mask i j = { 0 , i ≥ j − ∞ , i < j").
   Fix: "the front end alone reaches 7 earlier samples (about 110 ms) and the feed-forward convolutions of the four blocks add 8 more, about 230 ms in all"; say the mask excludes the current key while the residual path keeps the current sample.

4. **minor — M06 `standard` (point 3) is right, but the precedent among networks is not stated.**
   Text at fault: "restricting reconstruction to EEG at and after each stimulus sample is the convention of linear backward decoders"; Appendix "one fixed 250 ms segment 1 (Ciccarelli), span not classified 7".
   Evidence: `ahead` by result (b) fails (finding 1; the 0.009 lead is over a weakened baseline and not significant on DTU); `ahead` by design (a) fails because the restriction is the standard post-stimulus window of linear decoders, which counts as a precedent, and the released code does not implement it strictly (finding 3). The verdict holds. But 7 of 9 prior network spans are unclassified, and the text does not say whether Ciccarelli's 26-sample DNN segment is post-stimulus, which is the only network-level precedent the review names.
   Fix: state the setting boundary in one clause ("the anticausal window counts as a precedent from linear decoders") and state the direction of Ciccarelli's segment, or drop it as a precedent.

5. **minor — Misquote.**
   Text at fault: filter EEG over a "post-stimulus integration window" [[6]].
   Evidence: Vanthornhout 2018 reads "across a post-stimulus temporal integration window", and that sentence describes earlier MEG decoders.
   Fix: quote exactly ("post-stimulus temporal integration window") and attribute it as the description of backward decoders in [6].

6. **minor — Denominator dates differ.**
   Text at fault: Appendix "Linear backward decoders or CCA: 27 of 33 envelope decoders before 2022-03"; M06 Usual approach "27 of 33 envelope decoders before 2022-03".
   Evidence: the prior window everywhere else is "before 2024-04".
   Fix: recount to 2024-04 or say why the table stops at 2022-03.

7. **minor — Table cell renders badly.**
   Text at fault: "Convolutional or fully connected network (of 9) (6)".
   Fix: "Convolutional or fully connected network (6 of 9)" (adjust the slot field so the renderer does not append a second count).

8. **minor — Process wording in JSON.**
   Text at fault: extra.json and <slug>.json `fixed_version`: "PMC11489951 JATS full text (Europe PMC)".
   Evidence: writer lessons ban "full text" in JSON values.
   Fix: "published version, PMC11489951 (Europe PMC)".

## Checked without finding

- Not on arXiv: no linkedin.txt in the work dir, in the three wiki entries, or under the review path on origin/main; no arXiv id is attached to the target reference (point 4).
- All target numbers and quotes match the text: 0.168/0.161/0.146, 0.167/0.154/0.118/0.152, 0.159 (p < .01), 0.130, "feature injections related to identity", "overlook the speech–brain mapping", "remain somewhat subjective", Table 1 kernel values and SDs; arithmetic 0.009, 0.049, 4.3%, 36-51% correct.
- DOIs and arXiv ids for [1]-[7] match their titles; HappyQuokka 2023 (arXiv 2023-05) prior; DECAF (arXiv 2026-02) and CA-TCN (arXiv 2026-03) correctly [later]; prior/concurrent window correct for a 2024-10-14 first public date.
- No pipeline words before the Appendix; `short` has no slot codes; no M12 section.

Count: 8 findings (2 major, 6 minor).

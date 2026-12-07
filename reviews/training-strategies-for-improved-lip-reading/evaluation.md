# Evaluator: a language model separate from the writer

Review: training-strategies-for-improved-lip-reading (Ma, Wang, Petridis, Shen, Pantic, ICASSP 2022; arXiv:2209.01383).
Date: 2026-12-07. I read the review .md, slots, verdict, extra, refs, claims.md and the three audits, and checked them against the sources of the target and the cited papers (target, 2202.13084, 2108.03543, 1811.01194, 2011.07557, 2406.12233, 2102.06657, 1611.01599, 1809.02108, and the TCN and boundary term-search hits).

Summary: 9 findings, 2 high, 5 medium, 2 low. Separate list of items I checked that need no change.

---

## Findings

### 1. High: M03 novelty, "new to lip reading" ignores earlier temporal frame-drop augmentation and [2]'s earlier public date
- **Location:** M03 section, last sentence ("Verdict: standard; new to lip reading, shown once."), plus the M03 first paragraph ("None of the 251 prior lip-reading decoders masks video frames in time"), Verdict sentence 2, slots M03 note.
- **Evidence:**
  - The count only holds for masking with mean-frame replacement. The term search (`time[- ]mask|temporal mask|mask… consecutive frames|specaugment`) cannot find temporal frame-drop designs. Two prior lip-reading decoders use one:
    - LipNet (arXiv:1611.01599, §4.1): "to encourage resilience to varying motion speeds by deletion and duplication of frames, this is performed with a per-frame probability of 0.05".
    - Afouras et al., Deep AVSR (arXiv:1809.02108, §5.1): "data augmentation in the form of horizontal flipping, removal of random frames [4, 45]".
  - The concurrent same-group paper [2] names this lineage itself (§3.6): "Only a few works exist that apply temporal augmentations like deleting or duplicating frames [58] or variable length augmentation [59]", where [58] is LipNet.
  - [2] went public on arXiv in February 2022 (2202.13084) and states "In this Article, we propose the use of time-masking". The target went public in April 2022 (Xplore record created 2022-04-27). So time masking for VSR was first public in [2], two months before the target. "New to lip reading" credits the target with a first that belongs to [2].
  - The 2 LRW-subset hits are audio masking (2102.06657 §3: "For each audio waveform, additive noise, time masking …") and saliency masking (2003.03206). These are classified correctly. The count of 0 is correct as defined. The problem is the novelty label and the missing nearest priors.
- **Fix:** Keep "0 of 251 mask consecutive frames (Appendix)". Name the nearest prior temporal designs: frame deletion and duplication in LipNet, and random frame removal in Afouras et al. 2018, both prior. Replace "new to lip reading, shown once" with "new on LRW; [2] [concurrent] proposed it for sentence-level VSR two months earlier; shown once here". This needs 1–2 new references. To stay within 7,000 characters, cut M07's "Every other Table 1 row keeps the indicator (caption)." (the same point is in the claims list as "No augmentation is ablated without boundaries") and M12's "The [concurrent] [2], cited here for pre-training, reports ten-run means and standard deviations; this paper reports none." (the Verdict and M03 already say this).

### 2. High: M07, "the gain shrinks as recipes improve" uses the weaker Feng figure, and [8] and [6] both contradict it
- **Location:** M07 section: "The gain shrinks as recipes improve: 3.75 points in [5] (Table 6), 2.8 in [8] (Table 3), 1.7 here (inference)."
- **Evidence:**
  - The 3.75 is correct: [5] Table 6, V16 15.67 minus V15 11.92 misclassification rate.
  - The 2.8 is [8]'s gain at its weakest baseline: Table 3, "Baseline 83.7%" to "Word Boundary Input 86.5%".
  - At [8]'s full recipe the gain is larger, 3.4 points: Table 5, "Ours SE+MixUp+Cosine LR+LS+WB … 85.0%" then "+ Word Boundary 88.4%". That is a stronger recipe with a larger gain, which runs against the stated trend.
  - The review's own state-of-the-art line gives 1.8 points for [6] at 93.2% (Table 1: 93.2 to 95.0). That is a stronger recipe than the target's 90.4% with a slightly larger gain.
  - The target's other rows also give 1.8: 91.6 to 93.4 for ensembles and 91.1 to 92.9 with pre-training (Table 3).
  - The data show no shrinking trend after 2020.
- **Fix:** Replace the sentence with: "The gain was 3.75 points in [5] (Table 6) and 3.4 at the full recipe of [8] (Table 5). Since then it has held near 1.7–1.8: here, and in [6] (inference)." The length is about the same. Update the slots M07 note if it echoes the trend (it does not at present).

### 3. Medium: Abstract 4.6 points, the review does not say which way the 88.8% error cuts, and the authors' own disclosure is not credited
- **Location:** Verdict sentence 4; first bullet of "Where the claims outrun the evidence"; Question 6; en.limitations in the row.
- **Evidence:**
  - Mixing an ensemble with a single model inflates the gain by 0.6 points (93.4 ensemble against 92.8 single; Table 2).
  - The 88.8% listing cuts the other way. Against the source's own 88.08% ([5] Table 6, V15 11.92), the single model gains 4.7 points (92.8 − 88.08) and the ensemble 5.3 (inference).
  - Against the best prior with boundaries that the target cites, [8] at 88.4% (target Table 3; [8] Table 5), the single model gains 4.4.
  - So the headline overstates the like-for-like single-model gain by at most about 0.2 points. The wrong 88.8% understates it.
  - The authors disclose that 93.4% is an ensemble in §1 ("92.8% for a single model and 93.4% for an ensemble") and in Table 3 ("Ours (Ensemble, Scratch) 93.4"). Only the Abstract omits it.
- **Fix:** In the claims bullet, add: "single-model gain over the source's 88.08% is 4.7, over [8] 4.4 (inference); §1 and Table 3 label the ensemble". In the Verdict, change "unlabelled ensemble" to "an ensemble, unlabelled in the Abstract". Shorten elsewhere to compensate, for example by dropping "(§1, Table 2)" from the bullet.

### 4. Medium: The SyncVSR "today" gaps mix conditions (self-distillation, outside pre-trained targets)
- **Location:** Verdict last sentence; M12 "State of the art" line ("the paper's single models (92.8%, 90.4%) trail by 2.2 and 2.8 points"); M03 "State of the art" line.
- **Evidence:**
  - 92.8% is self-distilled Student 2 (Table 2). 90.4% is without self-distillation (Table 3, "w/o S.D., Scratch"). The two gaps compare different recipes.
  - [6] Table 1 lists the target as "Training Strategy [31] DC-TCN 157 90.4 92.1", the non-self-distilled pair. Against it the with-boundary gap is 2.9, not 2.2.
  - [6]'s targets are audio tokens from the pre-trained vq-wav2vec (§4: "quantized acoustic tokens from vq-wav2vec"). That is an outside pre-trained audio model, and it is reported as a mean of three seeds (§3).
  - The target's own models with outside data, single and without self-distillation, are 91.1 without and 92.9 with boundaries (Table 3). That gives gaps of 2.1 and 2.1 (inference).
- **Fix:** State the pair once, for example "[6] (3-seed mean, pre-trained audio-token targets) is 2.8 / 2.9 points above the paper's single models without self-distillation (90.4 / 92.1), and 2.1 / 2.1 above its pre-trained ones (inference)". Use this pair in the Verdict, M03 and M12, and drop the duplicate figures from M06 (see finding 5).

### 5. Medium: The M06 state-of-the-art line credits the gap to the back end
- **Location:** M06 "State of the art" line ("a Transformer at 93.2% without boundaries, 2.8 points above the paper's DC-TCN"); slots M06 sota.
- **Evidence:**
  - [6]'s gain comes with its audio-token synchronisation loss, not a back-end swap. Its own Table 1 has "MTLAM [12] DC-TCN 157 91.7", a [later] DC-TCN model at 91.7% without boundaries. It also has "Koumparoulis et al. [30] Transformer 157 89.5" ([concurrent], ICASSP 2022), a Transformer below the target's DC-TCN.
  - The rules require that "state-of-the-art lines must cite a result on that slot's own step". Here the 2.8-point gap is not a result of the back-end step.
- **Fix:** Reword to "[6] [later] (2024): 93.2% with a Transformer and audio-token targets; the gain is not separable from the training objective, and a DC-TCN reaches 91.7% in the same table (inference)". Or keep [6] and add "not a back-end comparison". MTLAM would need its own reference. If space is short, keep [6] and state the confound in the table cell instead.

### 6. Medium: M06 usual approach rests on inflated mention counts, and the table cell does not label them
- **Location:** M06 "Usual approach" ("a recurrent back end is named in 40 of 42 prior LRW decoders, temporal convolution in 30 (mention counts; Appendix)"); table row M06 "Recurrent, named in 40/42 prior LRW"; Appendix M06.
- **Evidence:**
  - The `tcn` regex `temporal convolution|\btcn\b` has no word boundary before "temporal", so it matches "spatiotemporal convolution" and "spatio-temporal convolutional" (3D front ends). At least four of the 30 prior hits match only that way: 1710.11201 ("combines spatiotemporal convolution, ResNets"), 1810.06990, 2003.03983 and 2003.05709. The 30 therefore counts mentions of front ends as well as back ends.
  - The 40 for recurrent models is also a mention count. Related-work citations of BiLSTM count.
  - The brief requires table counts to be design counts or labelled mention counts. "Named in" in the table does not say that the count is a mention count, and the usual-approach line treats a mention count as the field's design.
- **Fix:** In the table cell write "Recurrent, mentioned in 40/42 prior LRW (mention count)". In the text, drop "temporal convolution in 30", or recount with `\btemporal convolution` and say it is an upper bound. The Appendix line "temporal convolution 30" should carry the same correction. This is about length-neutral.

### 7. Medium: The "misses [4]" charge overstates the overlap with Elashmawy et al.
- **Location:** M03 section ("The claims that combining strategies 'has not been explored' (Abstract) and that [8] is 'the only similar study' (§1) miss [4] (prior)…"); Verdict ("92.8% with boundaries against 88.64% [4]").
- **Evidence:**
  - [4] combines three new modules of its own (spatio-temporal attention, knowledge distillation, lip alignment) on the pipeline of [8]. Abstract: "we propose a new lip-reading model that combines three contributions". It is not a study that combines published training strategies and ablates each one.
  - [4] does report the combination (87.88%) below each addition alone, including KD at 88.64% (Table 2). The numbers in the review are exact.
  - [4]'s KD uses audio: "Knowledge Distillation (KD) techniques that allow leveraging audio data during the visual model training" (Abstract). So 88.64% is not trained on LRW video alone, unlike the target's scratch 92.8%. The like-for-like claim still holds in the target's favour, but the condition should be stated.
  - Timing: [4] went public on 2021-08-07. That is 8 months before the target's April 2022 publication (prior under the ±6-month rule) and about two months before the ICASSP 2022 deadline.
- **Fix:** Replace "miss [4] (prior)" with "do not cite [4] (prior), which had already combined three additions on [8]'s pipeline". Add "audio-distilled" before "88.64%" in the Verdict. This is about length-neutral.

### 8. Low: Unlabelled inference and an overstated Table 3 reading
- **Location:** M06: "The recipe shrinks that gap tenfold". M12: "…the 88.5% ensemble of [7], which Table 3 lists among single models (inference)".
- **Evidence:**
  - "Tenfold" (2.9 / 0.3) is the reviewer's calculation, and the sentence has no "(inference)".
  - Target Table 3 gives no single or ensemble label for any other method. It lists "ResNet-18 + MS-TCN + S.D. [5] 88.5" unmarked, while its own rows say "Ensemble". "Lists among single models" claims more than the table shows.
- **Fix:** Add "(inference)" after "tenfold". Change the M12 clause to "which Table 3 does not mark as an ensemble".

### 9. Low: M13 verdict, and wording close to process notes in the Appendix
- **Location:** Table row M13 ("No size or ensemble cost | Not compared | standard"); Appendix "(published)" tags and "slot records".
- **Evidence:**
  - The headline result is an ensemble of all students and the teacher (Table 2). Its size and inference cost are not reported (notes u5). The rule for `not_reported` is "The paper needed to state it and does not", which fits this better than `standard`.
  - In the Appendix, "(published)" after the record counts and recall, and "named in title or slot records", read as pipeline notes rather than search data.
- **Fix:** Set M13 to `not_reported` with the note "ensemble cost not reported (Table 2)". In the Appendix, replace "slot records" with "component records" and drop the repeated "(published)" tags, keeping "published table reused" once per topic heading.

---

## Checked, no change needed
- **First-public date 2022-04:** correct. The IEEE Xplore record was created on 2022-04-27 and the print date is 2022-05-23. arXiv v1 is from 2022-09. No wiki paper before 2022-05 cites the target. Acceptance (January 2022) is not a public release.
  - Under 2022-04, 2202.13084 (2022-02) is [concurrent] and 2108.03543 (2021-08-07) is prior, 8 months earlier.
  - With a January 2022 date, 2108.03543 would become [concurrent] and the citation charge would fall away. The date is right, so it stands (but see finding 7).
- **2108.03543 citation and numbers:** the target does not cite it (reference list [1]–[21]). It reports "Baseline + KD 88.64" and "Baseline + KD + Alignment + Attention 87.88" in Table 2, so the combination is below each single addition (88.64, 88.43, 88.37). The baseline is 87.82.
- **M03 numbers:** time masking 92.1 to 89.7 (−2.4), mixup 91.0 (−1.1), boundaries 90.4 (−1.7) in Table 1. Error 7.9 to 10.3 is +30% relative. Nmax is 15 frames, tuned on validation (§3). [8]'s mixup is +0.3 (83.7 to 84.0, Table 4). [2] Table 5 gives 29.5 ± 0.4 to 32.6 ± 0.5 over ten runs.
- **M06 numbers:** MS-TCN 90.0 and BGRU 89.7 (Table 1). [9] Table 2 gives 85.30 against 82.40. DC-TCN leads MS-TCN by 2.1 (§4). [3] gives 88.36 against 85.3, about 3.1.
- **M07:** "4 feed indicators" is correct: 1710.11201, 1811.01194, 2011.07557 and 2108.03543. The paper indeed gives no test-time boundary source. §2 defines the indicator and §3 says only "The isolated word is centred within the clip". LRW supplies the boundaries ([5] §1).
- **M12 and state-of-the-art values:** [6] Table 1 gives "93.2 ± 0.1 95.0 ± 0.0", mean of three seeds (§3), LRW only (157 h). The target's 90.4, 91.6, 92.1, 93.4 and 94.1 match Tables 2–3. [7]'s 88.5 is an ensemble (§4) and 87.9 its best single model. The best prior single model without boundaries is [3] at 88.36. Higher values in [6] Table 1 (NetVLAD 89.4, ICMI 2022; Koumparoulis 89.5, ICASSP 2022; MVM 88.5, AAAI 2022) are [concurrent] or [later].
- **Abstract arithmetic:** 93.4 − 4.6 = 88.8, which is [5] as listed in target Table 3. [5] reports 11.92% MCR (V15), which is 88.08%. The figure 88.86 in [5] is V18's MCR for frame removal inside the boundaries, not an accuracy.
- **Quotes:** all 72 checkable entries in notes.json were found verbatim in their sources. The inline quotes in the review ("has not been explored", "the only similar study", "significantly outperforms", "difficult words") are exact. The authors' caveat on self-distillation (§4) is credited.
- **DOIs:** all 7 resolve to the right title, venue and pages: 10.1109/ICASSP43922.2022.9746706 (pp. 8472–8476), 10.1038/s42256-022-00550-z, 10.1109/WACV48630.2021.00290, 10.1016/j.cviu.2018.10.003, 10.21437/Interspeech.2024-432 (pp. 867–871), 10.1109/ICASSP39728.2021.9415063, 10.1109/ICASSP40776.2020.9053841. [4] and [8] have only arXiv ids, both correct.
- **Banned wording:** the published .md has no Japanese and no tool or model names. Outside the generated [wiki: …] link labels and URLs it has none of the listed terms. The JSON values are clean apart from the schema value `"review_basis": "full_text"` and the key `papers_read_fulltext`, which are schema fields.

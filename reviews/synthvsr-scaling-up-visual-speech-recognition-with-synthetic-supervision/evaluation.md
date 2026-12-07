# Evaluator: a language model separate from the writer

Review: SynthVSR: Scaling Up Visual Speech Recognition With Synthetic Supervision (Liu et al., CVPR 2023). Evaluated 2026-12-07 against the target's own text (CVPR open-access version and arXiv 2303.17200 v2), the named papers and the published LRS3 reviews.

Findings: 17 (high 2, medium 5, low 9, info 1).

## Checked and correct

- DOI 10.1109/CVPR52729.2023.01803 resolves to SynthVSR (pp. 18806-18815). 10.1109/CVPR52729.2023.01806 resolves to a different CVPR 2023 paper (Post-Processing Temporal Action Detection). The source record for the published version carries .01806, so it is wrong, and the review correctly avoids it. All other reference DOIs resolve to the cited works.
- First public 2023-03 (arXiv v1, 2023-03-30). The window is correct: prior before 2022-09, [concurrent] 2022-09 to 2023-09. Auto-AVSR (2303.14307) and LP Conformer (2302.10915) are correctly labelled [concurrent], and USR 2.0 and LipGen [later].
- Cheng et al. ("Towards Pose-Invariant Lip-Reading") was first public 2019-11 (arXiv 1911.06095) and published at ICASSP 2020. It shares three authors with the target (Ma, Petridis, Pantic). The quote "on synthetic data" is exact.
- None of DualLip, Sen et al. 2021, Su et al. 2018, Liu et al. 2020 or Cheng et al. is in the target's reference list.
- The 30-h generator setting is correct: LAM-Baseline generates the 30-h synthetic data (Sec. 4.4) and was trained on the LRS3 pre-training and training-validation splits plus 933 h of AVSpeech (Sec. 4.1). That is 408 + 30 + 933 = 1,371 h.
- AV-HuBERT-LARGE at 30 labelled hours reaches 32.5%, and 28.6% with self-training (S2S, no external LM; AV-HuBERT Table 1). The target's Table 1 lists only AV-HuBERT-BASE (46.1%).
- Table 2: Serdyuk et al. [41] report 17.0% without an LM. SynthVSR-LARGE reports 16.9% with an LM and 18.2% without. No Conformer-LARGE row is trained without synthetic data.
- Recomputed: (36.7 − 21.2)/36.7 = 42.2%; (36.7 − 28.4)/36.7 = 22.6%; (21.2 − 19.4)/21.2 = 8.5%. All four of these rows are without an LM.
- USR 2.0: 17.6% (Huge, 656 labelled + 2,649 unlabelled h, no external LM, Table 7). 23.7% (Large, 30-h low-resource block, Table 2). USR 2.0 lists SynthVSR at 6,720 h. LP Conformer: 12.8% on 100k h.
- Ma et al. 2022: ten runs, 32.1 ± 0.3% on LRS3 (Table 2).
- Both reused topic tables (M03 synthetic-biosignal-training-data, M12 lrs3-visual-only-wer) are append-only on top of origin/main. Every published key, candidate and earlier reading entry is unchanged. New material sits under keys ending in the slug, and the slug is added to the list of reviews that use each table.
- None of the listed process words, banned phrases, tooling model names or Japanese/Chinese/Korean characters appear in the review, the JSON fields (verification_status included), the row, the plan, the appended audit entries or the Appendix. The reported body length (6,957 characters) is within the limit.
- The SynthVSR numbers quoted in the published reviews that cite it match the target. These are AKVSR (18.2% without LM; 16.9% with LM), Auto-AVSR (16.9%/18.2%; reuse of the 2,630 h), Serdyuk et al. front ends, VALLR, Ma et al. 2022 and ASR-is-all-you-need. The one exception is finding 17.

## Findings

### 1. High: misquoted abstract claim
- Location: Where the claims outrun the evidence, fourth bullet.
- Evidence: The review quotes the Abstract as saying "29 times less data". The Abstract actually says SynthVSR surpasses approaches "trained with 29 times more non-public machine-transcribed video data (90,000 hours)". The phrase "29 times less data" does not occur anywhere in the paper.
- Fix: Quote the exact wording. Keep the point as (inference): 90,000/3,068 ≈ 29.3 counts only real hours, whereas 90,000/6,720 ≈ 13.4 also counts the synthetic hours.

### 2. High: the M03 usual-approach count includes studies that train no recogniser
- Location: M03 Usual approach; 13-components table, M03 row; Verdict; Appendix, M03 topic; the JSON topic tally.
- Evidence: The 460 prior studies are every study whose title or component record names lip reading, VSR or AVSR. The M03 Appendix itself excludes 4 of the 9 prior pattern matches as human-perception or human-training studies with synthetic talking heads. Those 4 therefore sit inside the 455 that "train on recorded video", although they train no recogniser at all. Unlike M12, where 2 surveys were removed, no surveys or dataset-only papers were removed from the M03 base. The rule restricts populations to decoders/systems.
- Fix: Restrict the denominator to recognisers (remove surveys, perception studies and dataset-only papers), or relabel 455 as "VSR/AVSR-named studies with no generated-training-input match (pattern match, upper bound)". The 4 excluded perception studies must not be counted in the usual-approach group.

### 3. Medium: "standard" is worded as field practice when the count says the design is rare
- Location: Verdict, second sentence; verdict.short and the row summary; M03 verdict sentence.
- Evidence: The text says training on generated visual input "is standard: 5 of 460 prior VSR/AVSR studies do it". The same section gives the usual approach as recorded video only in 455 of 460. About 1% is rare, not standard practice. The label "standard" is right under the verdict rule, because it is not ahead when precedents exist. The prose turns that label into a claim about field practice.
- Fix: Keep the verdict, but write it as "not new: prior studies already did it (5 of 460, Appendix)". Do the same in verdict.short.

### 4. Medium: the precedents are partly mischaracterised and weighted toward the weakest one
- Location: Verdict, second sentence; M03 evidence paragraph; first bullet of Where the claims outrun the evidence.
- Evidence:
  - Su et al. 2018 and Liu et al. 2020 generate visual features from audio to train AVSR systems. They are not lip readers, so "training a lip reader ... 5 of 460" overstates. The lip-reader precedents are 3.
  - Of those 3, Cheng et al. re-render real LRW clips in new poses with a 3DMM. That is augmentation of recorded video, not video generated from speech or text.
  - The direct counterexamples to "for the first time, we study the potential of leveraging synthetic visual data for VSR" (Abstract) are DualLip (text-generated lip video trains a GRID lip reader) and Sen et al. 2021 (TTS-driven Wav2Lip video trains a word-level lip reader).
  - Overall the review characterises the abstract claim fairly: it is overstated. But the Verdict leads with the authors' own group, and that is the weakest of the three precedents.
- Fix: Name DualLip and Sen et al. as the precedents that decide the novelty question. Describe Cheng et al. as pose re-rendering of real clips by three of the same authors. Count lip readers (3) separately from AVSR feature generation (2).

### 5. Medium: the authors' own caveats are presented as reviewer findings
- Location: Verdict, fourth sentence; Where the claims outrun the evidence, second and third bullets.
- Evidence:
  - The authors write in Sec. 4.6 that "the speech-driven lip animation model is trained from part of the VSR training data".
  - The Abstract and Sec. 4.1 disclose the generator's training video.
  - Sec. 4.5 calls the margin over AV-HuBERT-LARGE "slightly" better.
  - Sec. 4.4 attributes the 100.3% synthetic-only result to domain mismatch.
  - The review gives the generator-data point and the 0.2-point margin without crediting these statements.
  - The sharper problem is in the presentation, and the review does not name it. Table 1 lists no unlabelled hours for the SynthVSR rows but 1,759 h for AV-HuBERT, and Sec. 1 and Sec. 4.4 say "only 30 hours of real video data".
- Fix: State first what the paper discloses (Sec. 4.1, 4.5, 4.6). Then place the overreach in the "only 30 hours" wording and the empty unlabelled-data cell of Table 1. Also note an inconsistency in the authors' own comparisons: they compare against AV-HuBERT-LARGE at 438 h (Sec. 4.5) but only against BASE at 30 h.

### 6. Medium: state-of-the-art comparisons omit the conditions that decide them
- Location: M03 State of the art; M12 evidence paragraph; Verdict, last sentence.
- Evidence:
  - The 30-h comparison "23.7% against SynthVSR's 44.7%" does not say that 23.7% comes from USR 2.0 Large. That model was pre-trained on 1,759 unlabelled h of LRS3 and VoxCeleb2 (USR 2.0 Table 2, low-resource block). SynthVSR's 44.7% comes from Conformer-BASE (250M) with 3,652 synthetic h, and its generator was trained on about 1,371 h of real video. Both are without an LM.
  - The 17.6% is the Huge model, trained with LRS2 plus LRS3 labels (656 h). The 0.6-point gap is computed against SynthVSR-LARGE, and the model sizes are not named.
- Fix: Name the model size, the unlabelled or synthetic hours and the labelled corpora on both sides of each comparison.

### 7. Medium: the M12 denominator is mention-based, and one "spread" study is a different kind of experiment
- Location: M12 Usual approach and evidence paragraph; Appendix, M12 topic; 13-components table, M12 row.
- Evidence:
  - The 33 prior studies are those whose text names LRS3 and WER. Only the 7 hits on the spread pattern were decided. The published inclusion rule for this table requires a visual-only WER on the LRS3 test set, so the 29 "no spread" studies include studies not confirmed to report one.
  - One of the 2 "training-run spread" studies (Fenghour et al., Sensors 2021) is a viseme-to-word converter. Its input is visemes, not video. It is evaluated by five-fold cross-validation over re-split LRS3 sentences, so its spread is over test folds, not over training runs on the fixed LRS3 test set.
  - Ma et al. 2022 is the only clear training-run spread. The verdict is unaffected.
- Fix: Label 33/29 as mention counts, or apply the published inclusion rule. Reclassify the Sensors study as fold spread on a non-standard split ("1 of 32" if it leaves the population).

### 8. Low: "like for like" matches only the LM condition
- Location: M12 evidence paragraph.
- Evidence: Serdyuk et al.'s 17.0% (without an LM) comes from 90,000 h of non-public video. SynthVSR's 18.2% comes from 3,068 real plus 3,652 synthetic hours. Only the LM condition is matched.
- Fix: Write "with LM use matched" and name both data budgets.

### 9. Low: the LM status of Tables 3–6 can be inferred
- Location: Where the claims outrun the evidence, last bullet; Questions for the authors, third question.
- Evidence: The 36.7% baseline in Tables 3, 5 and 6 and in Fig. 3 equals the without-LM row of Table 2. Table 5's combined 28.4% also equals the without-LM value (Sec. 4.7 links both explicitly). The ablations are therefore decoded without an LM (inference).
- Fix: State this as an inference. Narrow the question to the LM identity, weight and beam for the marked rows.

### 10. Low: the TED-LIUM 3 overlap is offered as evidence when it is only a question
- Location: Where the claims outrun the evidence, fifth bullet.
- Evidence: 465 TED-LIUM 3 hours give 30.9% against 944 LibriSpeech hours at 30.8% (Table 5). That per-hour advantage is explained equally well by domain match, since both are TED speaking style, and the paper gives no overlap figure.
- Fix: Mark the per-hour contrast "(inference)", say that domain match and talk overlap cannot be separated, and leave overlap to the question already asked.

### 11. Low: quotes are altered or partial, and the strongest wording is missed
- Location: Where the claims outrun the evidence, first and second bullets.
- Evidence:
  - "For the first time" and "Only 30 hours of real video" are capitalised, but the source has them in lower case mid-sentence. The novelty claim is quoted as a fragment.
  - Sec. 1 makes the stronger claims and is not cited: "has never been studied in the literature", and "the first successful attempt that trains a VSR model with considerable WER performance using only 30 hours of real video data".
- Fix: Quote exactly and in full, and add the Sec. 1 locations.

### 12. Low: the M03 state of the art is not on the slot's own step
- Location: M03 State of the art; 13-components table, M03 row.
- Evidence: USR 2.0 is the state of the art for the task and uses no synthetic video. The Appendix includes 3 [later] synthetic-visual studies, but the review does not say whether any of them reports LRS3 VSR WER. If none does, SynthVSR itself is still the best synthetic-video LRS3 result.
- Fix: Add one sentence on the best synthetic-input result after the target, and keep USR 2.0 as the task comparison.

### 13. Low: the Appendix mixes count bases and does not justify the narrower boundary
- Location: Appendix, M03 topic.
- Evidence:
  - "Slot-filled 1,526; pattern match 13" are the published counts, which cover all signals and all years. "Prior matches 9" comes from the new VSR/AVSR text pattern, but it reads as a subset of the 13.
  - The published M03 table counts precedents from any signal (the EMG review uses 8 of 13 speech-driven generators). This review narrows the boundary to VSR/AVSR without saying why.
- Fix: State that the 9 come from the VSR/AVSR population pattern. Add one sentence justifying the visual-only boundary, or report how many cross-signal precedents fall before 2022-09.

### 14. Low: the LM status of LP Conformer is missing
- Location: M12 State of the art; 13-components table, M12 row.
- Evidence: LP Conformer states that no external LM was used (Sec. 5). The rule requires the LM condition on state-of-the-art lines.
- Fix: Add "without an external LM".

### 15. Low: reading entries appended to the published topic tables quote table-row fragments
- Location: The appended reading entries in both topic tables, for AV-HuBERT, LP Conformer and USR 2.0.
- Evidence:
  - The quotes are bare table rows. The LP Conformer quote also reproduces broken letter-spacing from the source rendering.
  - Readable sentences are available. AV-HuBERT's abstract: "achieves 32.5% WER with only 30 hours of labeled data". LP Conformer: "a new state-of-the-art of 12.8% WER for visual speech recognition".
- Fix: Replace the fragments with sentence quotes that carry the value and its condition.

### 16. Low: the plan contains process narration
- Location: Plan, the reuse field of each topic, and the design-pattern descriptions.
- Evidence: These fields describe how the tables were handled (appending under slug keys, exclusion of the bibliography) rather than the topic.
- Fix: Reduce them to the inclusion rule and the design definition.

### 17. Info: a published review quotes a SynthVSR gain that mixes LM conditions
- Location: The published EMG review that cites SynthVSR (confidence-based self-training with synthetic EMG), in its M03 State of the art.
- Evidence: That review gives "36.7% to 27.9%" and 24.0% relative. 36.7% is without an LM and 27.9% is with one (target Table 2). This review's like-for-like pair is 36.7% to 28.4% (22.6% relative).
- Fix: No change is needed here. Flag the EMG review for correction when it is next revised.

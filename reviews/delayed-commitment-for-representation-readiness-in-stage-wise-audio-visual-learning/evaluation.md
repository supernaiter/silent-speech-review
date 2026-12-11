Evaluator: a language model separate from the writer

# Evaluation: Delayed Commitment for Representation Readiness in Stage-wise Audio-Visual Learning (arxiv-2605-01673-dpcnet)

Version check: the source in papers/arxiv-2605-01673-dpcnet/source is arXiv:2605.01673 v1 (3 May 2026, sha256 d0b82d15...), the target itself. All target-side numbers checked against Tables V-VIII and Sec. VII-B are correct (AV-RelScore 22% / 7% relative, perturbation 0.54 / recovery 0.36, cross-attention 8.2%, stripped backbone 9.5%, Table VII 9.44 ± 0.13 vs 9.05 ± 0.12, LRS3 tie at clean and loss at 5 dB). All 41 notes.json quotes are verbatim in their stated papers (31 target, 9 comparator; one intentionally empty "unstated" entry). The four DOIs match their titles, venues and pages (AD-AVSR 10.1145/3728425.3759905, pp. 3-11, SVC '25, ACM). The AD-AVSR rows in target Tables V and VI match AD-AVSR Table 1 and Table 2 exactly, as the review says.

## Findings

1. **Major. The LRS2 "best prior result" is wrong.**
   Text: Verdict s1 "level with the best prior result, AD-AVSR's 4.8% and 4.0%"; M06 State of the art "the best prior system is AD-AVSR (2025) at 4.8% (LRS2) ... DPC-Net is 0.2 and 0.1 points lower"; verdict.json `standing.prior_best` "4.8% LRS2, 4.0% LRS3"; `short` "(4.6% vs 4.8% WER on LRS2)"; M06 `sota` cell; first bullet of "claims outrun" ("holds on LRS2"); linkedin.txt.
   Evidence: target Table V, LRS2 block, row "AV AVEC [57] 9.7 5.0 3.4 2.8 2.6 4.7". AD-AVSR's own Table 1 has the same row ("A + V AVEC [6] ... 4.7"), with [6] = Burchi and Timofte, "Audio-Visual Efficient Conformer for Robust Speech Recognition", WACV 2023 (arXiv:2301.01456, in the collection as arxiv-2301.01456 / cvf-burchi23-avec). AVEC's 4.7% is below AD-AVSR's 4.8%, so on LRS2 the best prior is AVEC (2023) and DPC-Net's lead is 0.1 points, not 0.2. AVEC's noise is babble from NoiseX (its Sec. 3.5, "reaching WER of 9.7% at -5 dB"), so it also brings a third noise source into the copied rows.
   Fix: name AVEC [new ref, WACV 2023, arXiv:2301.01456] as the LRS2 prior best (4.7%) and AD-AVSR as the LRS3 prior best (4.0%). Both leads are then 0.1 point, below the 0.12-0.13 run spread. Update the standing, the short line, the M06 sota cell and the State of the art line. Reword the first "claims outrun" bullet: the "lowest average WER" claim is a 0.1-point lead on both corpora, not a clear lead on LRS2. Add babble (NoiseX) for AVEC to the noise-mismatch bullet.

2. **Major. The clean-audio reference is out of date, and robustness with more training data goes unmentioned, so "level with the best ... no later result has passed them" reads broader than it is.**
   Text: Verdict s1 "on clean audio its 2.3% and 2.0% remain well behind the 1.5% and 0.9% that Auto-AVSR reached"; standing.today "clean audio 1.5% LRS2 and 0.9% LRS3"; `short` "Level with the best prior result for noisy audio-visual speech recognition"; linkedin.txt "it trails systems trained on far more data (1.5% and 0.9%)".
   Evidence:
   - Whisper-Flamingo (Interspeech 2024, arXiv:2406.10082; prior) reports clean audio-visual WER of 1.4% on LRS2 and 0.76% on LRS3 (abstract and Sec. 1).
   - Llama-AVSR (arXiv:2409.12319, 2024; prior) reports 0.77% on LRS3.
   - Auto-AVSR is also far stronger under noise, not only on clean audio. Its Table 5 gives A+V WER on LRS3 with babble at 12.5/7.5/2.5/−2.5/−7.5 dB of 1.0/1.0/1.5/2.2/5.6, against DPC-Net's 3.3/4.5/7.8 at 5/0/−5 dB. The SNR grid and training data differ, but its 5.6% at the harsher −7.5 dB is below DPC-Net's 7.8% at −5 dB.
   Fix:
   - Clean reference: replace it with Whisper-Flamingo, 1.4% LRS2 and 0.76% LRS3, stating its training data (LRS3 433 h or LRS2 223 h fine-tuning on a 680k-h pre-trained Whisper). Alternatively, keep Auto-AVSR and add the better prior values.
   - Standing: restrict it in words to "the averaged five-condition protocol of AD-AVSR's table, without large-scale pre-training". Add one sentence saying that systems trained on thousands of hours stay well ahead under noise as well (Auto-AVSR Table 5).
   - `short` and LinkedIn: make the same restriction.

3. **Major (rule for `ahead`). The closest input-dependent multi-layer fusion priors are not named or read, and the count of multi-layer fusion designs is keyword-limited.**
   Text: M06 "3 of 229 earlier decoders fuse at several fixed encoder layers ... none chooses the fusion stage per input"; "none of the three deciding priors selects a stage, no speech decoder in any signal does".
   Evidence:
   - (a) Lim et al., "Improving Noise Robust Audio-Visual Speech Recognition via Router-Gated Cross-Modal Feature Fusion", arXiv:2508.18734 (Aug 2025; prior; in the population as prior[103]). It applies input-dependent, token-level router gates to gated cross-attention "in each decoder layer" and claims "layer-wise adaptation" (abstract, Sec. 1). This is the nearest design to per-input stage weighting. It does not select one stage: the same router reliability vector gates every layer, and the per-layer global gate is a learned scalar. So the `ahead` verdict survives, but this paper is the deciding prior and was not read or cited.
   - (b) Whisper-Flamingo fuses at every decoder layer with input-independent tanh gates, and its Table A4 searches the insertion position offline. MoHAVE (arXiv:2502.10447) routes tokens to modality expert groups per input. Neither is counted in "several fixed layers", because the regex matched only "multi-layer/multi-level fusion" wording. The 3-of-229 figure is a count of keyword-match uses, not of designs.
   - (c) Outside speech, Dynamic Multimodal Fusion (DynMM; Xue and Marculescu, arXiv:2204.00102, CVPR 2023 MULA workshop) makes per-input "fusion-level decisions on-the-fly" with a gating function. The idea of data-dependent fusion depth therefore predates the target. The `ahead` holds for AVSR, but the prose should not imply a new fusion principle.
   Fix:
   - Read 2508.18734 and add it as a prior that was read ("token-level router gates applied identically at every decoder layer; no per-input choice of one stage").
   - Cite DynMM as the out-of-field precedent for per-input fusion-level gating.
   - Re-count multi-layer fusion (encoder or decoder) over the 229, or label the "3 of 229" as keyword-match uses.
   - Reword the verdict as "first per-input choice and correction of one fusion stage in AVSR".

4. **Minor. A concurrent paper reports the same five LRS3 conditions.**
   Text: "no [concurrent] or [later] decoder reports this protocol (Appendix)"; audit state_of_the_art note.
   Evidence: "Purification Before Fusion" (arXiv:2601.12436, v1 Jan 2026, [concurrent]), Table 2, LRS3 babble noise at ∞/15/10/5/0/−5 dB: 2.1/2.4/2.6/3.2/4.5/8.5. Over the target's five conditions this averages 4.2% <!--calc-->, so DPC-Net's 3.9% still leads and the standing does not change.
   Fix: name it as [concurrent], with 4.2% over the matched five conditions, and drop "no concurrent decoder reports this protocol".

5. **Minor. Own arithmetic is unmarked or rounded loosely.**
   Text: "has twice the WER of the AD-AVSR row" (no `<!--calc-->`); "4% and 3% relative".
   Evidence: 9.5/4.8 = 1.98; 0.1/4.0 = 2.5%.
   Fix: add `<!--calc-->` to the "twice" sentence and write "about 4% and 2.5% relative". After finding 1, the LRS2 figure becomes 0.1/4.7 ≈ 2%.

6. **Minor. The AD-AVSR noise description mixes training and test.**
   Text: "AD-AVSR adds random noise [2]".
   Evidence: AD-AVSR Sec. 4.1, "For audio, random noise with SNR∈−5, 0, 5, 10, 15 is added during training". Its Table 1 caption gives test SNRs but no noise type. notes.json p4 records this correctly as training noise.
   Fix: "AD-AVSR trains with unspecified random noise and names no test noise type."
   Also, notes.json p2 gives loc "Sec. 1 contributions" for the TBSM quote, which is in the Sec. 3 overview (text line ~256). Correct the loc.

7. **Minor. The authors' caveat is attributed loosely.**
   Text: "The authors note that degraded video makes local audio-visual agreement a less stable cue (Sec. VI-A)".
   Evidence: the sentence ("These conditions weaken visual reliability and make local audio-visual agreement less stable as an indicator of later fusion support") is in the AVSS separation results (Sec. VI-A, Table III discussion), not in the AVSR results.
   Fix: "in their separation results (Sec. VI-A)".

8. **Minor. The body is at or over the length cap.**
   Evidence: from "## Verdict" to "## Appendix" the text is 7,053 characters by raw count (7,296 including the title block).
   Fix: when applying findings 1-4, trim to under 7,000. For example, shorten the Table VI bullet or the "What the field needs next" items.

9. **Minor. The slot and Appendix count labels are inconsistent.**
   Text: slots.json M06 `"matched": 229, "n": null`; Appendix "229 of 229 prior (keyword matches, classified)".
   Evidence: the 229 is the absence of stage-selection keywords over the population, not 229 designs classified one by one. `n` is null although `matched` is set.
   Fix: set `n` to 229 (the denominator) and drop "classified" from the usual-design count, or state what was classified.

10. **Minor. linkedin.txt repeats findings 1-3 and uses internal wording.**
    Text: "level with the best earlier result (AD-AVSR, 4.8% and 4.0%)"; "On clean audio it trails systems trained on far more data (1.5% and 0.9%)"; "none of 229 earlier audio-visual speech recognizers chooses its fusion stage per input, so the design is ahead".
    Fix:
    - Prior best: "level with the best earlier results (AVEC 4.7% on LRS2, AD-AVSR 4.0% on LRS3), leads of 0.1 point".
    - Clean audio: "large pre-trained systems remain well ahead (1.4% and 0.76% clean; also under babble noise)".
    - Wording: replace "the design is ahead" with plain wording ("the first AVSR system to choose and correct one fusion stage per input").
    The other LinkedIn statements (22% / 7% relative, misaligned citations, unstated noise and training data) match the target.

Checked and correct:
- No Japanese text; no banned wording before the Appendix ("prep" hits are "preprint").
- `short` has no slot codes.
- M12 is not raised as a ritual.
- The AD-AVSR copied-row and Table VII inconsistency is real (Table V has no dagger; Table VII gives a five-run AD-AVSR mean).
- The citation misalignment examples are exact ([62] Rao et al. DPN for AVEL; [45] AV-CrossNet; [43] Lu et al. speech enhancement; Adam is [54]).
- Prior/[concurrent] labels on [2]-[5] are correct for a 2026-05-03 first-public date.

Count: 10 findings (3 major, 7 minor).

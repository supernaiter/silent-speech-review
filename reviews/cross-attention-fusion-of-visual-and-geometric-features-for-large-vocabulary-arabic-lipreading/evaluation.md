**Revision required before publication.** The numerical margins are correct, but the supplied evidence does not establish the headline comparison’s full experimental conditions or the paper’s external standing. The central observation about landmark selection is promising, subject to verification of the table columns.

## Claim check

| No. | Claim | Where checked | Assessment | Note |
|---|---|---|---|---|
| 1 | FusionNet achieves 85.85% and separate attention achieves 85.4%. | [1], Table 7 and discussion, claim 1 | Correct | Both values and the description of separate attention appear in the quotation. |
| 2 | Both attention systems use the same 33 landmarks. | [1], Table 7, claim 1 | Insufficient evidence | The flattened checkmarks lose their column positions. The quotation does not establish identical landmark configurations. |
| 3 | LRW-AR contains 20,000 clips, 100 classes and 36 speakers. | [1], Abstract, claim 12 | Correct | All three quantities match. |
| 4 | The training, validation and test proportions are 80/10/10. | [1], §4.2, claim 13 | Correct | The proportions match. The quotation ends before explicitly identifying the remaining 10% as validation. |
| 5 | The split leaves speaker-independent recognition unresolved. | [1], §4.2, claim 13 | Correct | The quoted proportions cannot establish speaker independence. Whether the complete protocol specifies speaker separation remains unverified. |
| 6 | The image pathway uses landmarks for alignment before mouth cropping. | [1], §3.1, claim 7 | Insufficient evidence | Alignment and resizing are explicit. The cropping sequence and application to the image-only baseline require a fuller quotation. |
| 7 | The best standalone landmark set loses its lead under fusion. | [1], Tables 5 and 7, claims 8–9 | Insufficient evidence | The two-set reversal is numerically plausible. The standalone 20-point result is missing, so the overall superlative is unsupported. |
| 8 | A paired clip count determines whether gains concentrate among speakers. | “Where the claims outrun the evidence” | Wrong | A pooled paired count cannot establish speaker concentration. Speaker identifiers and stratified results are necessary, as the subsequent recommendation recognizes. |
| 9 | The usual visual front end is represented by 106 of 156 historical studies. | Appendix, claims 3, 14–16 | Correct | The supplied tally gives 67.95% mentioning the pattern. This supports a common front-end design within the sample. |
| 10 | The 106 mentions bound confirmed use across the sample. | Appendix, claim 16 | Insufficient evidence | The count bounds confirmations among those 106 matches. The tally alone does not establish an upper bound across all 156 studies. |
| 11 | The target uses a 3D convolutional front end followed by a residual network and a second feature stream. | [1], §§3.2, 3.4, claim 4 | Insufficient evidence | The modified 2D ResNet-18 and two attention modules are explicit. The quoted fragments omit the preceding block type and stream definitions. |
| 12 | Auto-AVSR represents the current state of the art for this comparison. | M06, [2], claim 5 | Insufficient evidence | A 2023 English sentence-recognition experiment cannot establish the current frontier for Arabic isolated-word recognition. |
| 13 | The image-only baseline achieves 83.45%. | [1], Table 7, claim 6 | Correct | The VO row explicitly reports 83.45%. |
| 14 | Concatenation achieves 83.75% with 33 landmarks. | [1], Table 7, claim 10 | Insufficient evidence | The concatenation score matches. The landmark column cannot be recovered reliably from the flattened quotation. |
| 15 | Coordinate-only accuracy is 62.33% for 33 points and 65.45% for 68. | [1], Table 7, claim 8 | Insufficient evidence | Both values appear, but the row label and complete column alignment are missing. |
| 16 | Cross-attention achieves 85.85% for 33 points and 84.0% for 68. | [1], Table 5, claim 9 | Insufficient evidence | The ordering is plausible, but three accuracy values are quoted alongside only two landmark headings. The model label is also absent. |
| 17 | The reported gains are 2.40 points over image-only, 2.10 over concatenation and 0.45 over separate attention. | [1], Table 7, claims 1, 6, 10–11 | Correct | All three subtractions are correct. Matched-condition interpretation remains conditional on the landmark settings. |
| 18 | The preference between the two landmark sets reverses. | [1], Tables 5 and 7, claims 8–9 | Correct | Given the stated mappings, moving from 33 to 68 points adds 3.12 points standalone and subtracts 1.85 under fusion. The change in the contrast is 4.97 points. |
| 19 | The reported 62.33% is compatible with a single pooled accuracy over the stated test split. | [1], Abstract, §4.2 and Table 7 | Insufficient evidence | An exact 2,000-clip test set permits increments of 0.05 percentage points. A score of 62.33% implies 1,246.6 correct clips. Averaging or a different denominator could explain this apparent inconsistency. |
| 20 | Auto-AVSR reports the sequence 33.0, 23.5 and 19.1. | [2], Table 4, claims 2 and 5 | Correct | All three numbers appear. The endpoint difference is 13.9 points if expressed on the same percentage scale. |
| 21 | Those Auto-AVSR results are visual-only LRS3 WER improvements attributable to scaling automatically transcribed data. | [2], §2.1 and Table 4, claim 5 | Insufficient evidence | The quotation lacks the dataset, modality, metric and training-data column headings. The fragment about unlabelled audio does not establish the claimed experimental attribution. |
| 22 | Mean-shape and residual-trajectory controls separate identity cues from movement cues. | “What the field needs next” | Wrong | The decomposition separates temporal averages from deviations. Average shape can encode articulation, and residual motion can retain speaker-specific information. |
| 23 | The opening Verdict establishes standing at publication and today. | Verdict, [1]–[2] | Insufficient evidence | The 85.4% result is an internal comparator. Neither reference establishes the best earlier matched result or the current external ranking. |
| 24 | The chronology and attribution are fair. | References, Verdict and Appendix | Correct | The listed 2023 work precedes the 2024 target. No later work is treated as prior art. Independent bibliographic verification and whether the authors themselves discuss the reversal remain unresolved. |
| 25 | M06 merits a `standard` verdict for cross-attention fusion. | Component table and Appendix | Insufficient evidence | The count concerns the visual backbone, while the verdict describes fusion. There is no demonstrated publication-time lead requiring `ahead`, and no explicit first-or-only claim to substantiate. |

## Required fixes, ordered by impact

1. **Correct the opening statement about external standing.** The strongest available comparison is internal. A defensible opening would be:

   > The cited evidence does not establish how FusionNet’s 85.85% LRW-AR accuracy ranked against earlier systems in 2024 or where it ranks today. The authors’ strongest reported internal comparator achieves 85.4% with separate attention [1].

2. **Establish the landmark configurations underlying the central inference.** Preserve the complete headers, row labels and checkmark positions from Tables 5 and 7. Until these are available, qualify the matched 33-point comparison and restrict the standalone ranking to the two reported landmark sets.

3. **Address the 62.33% denominator discrepancy.** Establish whether the accuracy is averaged over runs, speakers, classes or another evaluation denominator. Preserve the reported value while flagging the unresolved inconsistency.

4. **Retain the baseline-strength analysis and qualify its interpretation.** This is the strongest confound for the claimed architectural advantage. The review correctly distinguishes the 2.10-point gain over concatenation from the 0.45-point gain over separate attention. On exactly 2,000 common test clips, the latter would correspond nominally to nine additional correct classifications. That net difference alone establishes neither statistical reliability nor speaker consistency. Explicitly require speaker-stratified paired results.

5. **Reframe the M06 state-of-the-art comparison.** Describe Auto-AVSR as a historical example of data scaling. Supply the complete Table 4 headings and relevant methodological quotation. No better or more recent matched result can be identified from the supplied evidence. The historical front-end count also needs to be distinguished from evidence about the prevalence of cross-attention fusion.

6. **Narrow the mechanistic interpretation.** The reversal motivates a complementarity experiment, but it does not establish which facial movements contribute information. Describe mean-shape and residual controls as tests of static and time-varying coordinate information. Acknowledge that either representation may retain identity cues.

7. **Tighten the supporting quotations and Appendix wording.** Complete the preprocessing and architecture quotations. Report 106 of 156 as front-end mentions and limit the upper-bound statement to those matches. No candidate-by-candidate audit is necessary.

## Scores

- **Procedure — 6/10.** Useful source locations and numerical coverage, weakened by quotations that omit decisive experimental conditions and by the absence of a matched external benchmark.
- **Final text — 7/10.** The arithmetic and baseline comparison are sound. Publication requires stronger support for the landmark reversal, clearer external standing and narrower claims about speaker identity and movement.

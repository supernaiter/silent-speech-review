## Assessment

**Publication decision: Major revision.** The numerical comparisons are internally consistent, but the review does not establish the paper’s historical standing. Its central inference about recovering trial-specific neural information remains plausible but unproven.

## Claim audit

| No. | Claim | Where checked | Assessment | Note |
|---:|---|---|---|---|
| 1 | T15 rescoring reduces WER from 7.1% to 5.4%. | [1], p. 3, Fig. 3b, N13 | Correct | 1.7 percentage points, or 23.94% relative reduction. The quote alone does not identify the participant or split. |
| 2 | The headline advantage is internal both at publication and today. | Verdict, opening sentence | Insufficient evidence | No matched historical or current best result is established. |
| 3 | The target adapts a pretrained speech recognizer to neural inputs. | [1], p. 2, N04, N06 | Insufficient evidence | The excerpts establish neural bins and synthesized audio. Neither explicitly establishes pretrained-model adaptation. |
| 4 | Direct decoding achieves 6.7% and 13.5%, versus 7.1% and 17.6%. | [1], pp. 1–2, N02, N09, N10 | Correct | Values and participant assignments match. The excerpts omit explicit decoder labels and evaluation-split identification. |
| 5 | The improvement is larger for T12. | M06, N09, N10 | Correct | T12 improves by 4.1 points (23.30% relative), T15 by 0.4 points (5.63% relative). |
| 6 | Separate participant-specific decoders were trained. | [1], p. 1, N01 | Correct | Explicitly supported. This does not demonstrate transfer to a new participant. |
| 7 | Tuned T15 WER is 5.08% validation and 5.67% test. | [1], p. 3, N19 | Correct | Both values and their respective public splits match. |
| 8 | Training increases from 90% to 100%, while the window decreases from 14 to four bins. | [1], p. 3, N18, N20 | Correct | The window changes from 280 to 80 ms. The review correctly identifies the confounded comparison. |
| 9 | Seven of ten historical M06 studies used the stated conventional pipeline. | Appendix, M06 tally | Correct | The count matches. It supports a majority within the historical sample. |
| 10 | Five of eleven historical M07 studies establish the usual approach. | Appendix, M07 tally | Insufficient evidence | 45.45% establishes frequency. Establishing the modal design requires the competing category counts. |
| 11 | BrainWhisperer combined pretrained ASR with direct generation. | [3], p. 2, Table 1, N21 | Insufficient evidence | The quoted numerical row lacks column headers and architectural descriptions. |
| 12 | BIT used pretrained neural representations. | [4], Abstract, N22 | Insufficient evidence | The quoted improvement from 24.69% to 10.22% does not establish the pretraining method. |
| 13 | Earlier systems already generated text directly from cortical activity. | [3], N21; [4], N22 | Insufficient evidence | BIT’s excerpt mentions end-to-end decoding. Neither quotation fully establishes the claimed input-output configuration. |
| 14 | MAS-BIT achieved 3.606% WER on the 2025 benchmark test. | [2], p. 6, N23 | Insufficient evidence | The number is present, but the antecedents of “respectively” are missing. The benchmark and split cannot be assigned from the excerpt. |
| 15 | MAS-BIT did not use external language-model rescoring. | [2], Abstract, N24 | Correct | Explicitly supported. This does not exclude every possible internal scoring mechanism. |
| 16 | MAS-BIT’s result belongs to a different evaluation. | Verdict; [2], N23; [1], N13 | Insufficient evidence | Neither excerpt identifies enough evaluation conditions to establish the mismatch. Avoiding a direct ranking is nevertheless appropriate. |
| 17 | MAS-BIT represents the state of the art for M06 and M07. | Component table; [2], N23–N24 | Insufficient evidence | A reported result alone cannot establish best-in-field status. M06 prose and its table also identify different reference points. |
| 18 | The target scorer consults neural recordings for individual hypotheses. | [1], pp. 2–3, N12–N13 | Insufficient evidence | Candidate count and WER reduction are quoted. The scorer’s conditioning inputs are absent. |
| 19 | Five-decoder rescoring reduces WER from 5.2% to 4.2%. | [1], p. 3, Fig. 3c, N15 | Insufficient evidence | The reduction is correct at 1.0 point, or 19.23% relative. The five-decoder condition is absent from the quote. |
| 20 | Combining scores reduces WER further to 3.8%. | [1], p. 3, Fig. 3c, N16 | Insufficient evidence | The endpoint is quoted. The combination method is missing. The overall reduction from 5.2% is 26.92% relative. |
| 21 | Candidate lists contain up to 100 alternatives per trial. | [1], p. 2, N12 | Correct | Explicitly supported. The maximum does not establish actual list sizes or candidate quality. |
| 22 | The oracle-to-selected gap matters as much as list size. | Limitations, second paragraph; N12 | Insufficient evidence | No oracle WER or comparative sensitivity analysis supports equal importance. |
| 23 | Neural rescoring recovers information lost by the cascade. | Verdict; M07; N13, N15–N16 | Insufficient evidence | **Inference.** The observed gains establish improved selection under the reported conditions. They do not isolate trial-specific information. |
| 24 | MAS-BIT is concurrent, while BrainWhisperer and BIT are earlier works. | References [1]–[4], arXiv identifiers | Correct | The supplied identifiers indicate December 2026, November 2026, March 2026 and November 2025, respectively. The six-month convention is respected for preprint chronology. |
| 25 | Appendix counts and recall values are internally consistent. | Claim-table rows 16–21 | Correct | Both sets of tallies match. Neither recall value establishes comprehensive coverage or historical leadership. |

## Revisions

### Required fixes, ordered by impact

1. **Correct the opening verdict’s historical-standing claim.** The review supplies neither the best matched earlier result nor the best matched current result. Its opening sentence substitutes an internal comparison for the requested historical assessment.

   Suggested replacement:

   > On T15, rescoring reduced WER from 7.1% to 5.4%, a 23.9% relative reduction [1]. The available comparisons do not establish where this result ranked at publication or where it ranks today.

2. **Separate rescoring effectiveness from the proposed mechanism.** The strongest confound is that the alternative scorer may improve candidate selection through its learned linguistic preferences or score calibration independently of trial-specific neural evidence. The review recognizes this uncertainty and proposes an appropriate mismatched-trial control. Its description of the five-decoder experiment as “the decisive control” overstates what that experiment resolves.

3. **Establish the evaluation conditions for every headline comparison.** Supply the participant, split, candidate-generation method and scoring configuration for 7.1%, 5.4%, 5.2%, 4.2%, 3.8% and 3.606%. The tuned public-test result of 5.67% must remain distinct from internal evaluation results. The excerpts establish no numerical contradiction between them.

4. **Repair the state-of-the-art comparisons.** Include the relevant table headers and method descriptions for BrainWhisperer, BIT and MAS-BIT. Resolve the discrepancy between M06 prose and its component-table entry. Until leadership is established, describe these systems as contemporary comparators.

5. **Qualify the M07 usual-approach designation.** Five of eleven is a substantial minority. Describe it as a frequently observed approach unless the remaining category frequencies establish that it is the most common.

6. **Remove the unsupported equal-importance judgment.** Replace “matters as much as list size” with a directly defensible statement.

   > For selection from a fixed candidate list, the lowest attainable WER is determined by the best available candidates.

7. **Strengthen the component verdicts.** The all-`standard` assessment is unsubstantiated for several components, particularly M02, M03, M06 and M07. No supplied evidence establishes that the target led its field at publication, so an `ahead` verdict cannot presently be required. Reconsider it if matched earlier results establish leadership.

8. **Clarify attribution and chronology.** The training-fraction and window changes are explicitly reported by the target authors. Attribute those facts to them and identify the confounding interpretation as the reviewer’s inference. Retain MAS-BIT’s concurrent designation.

### Unverified items

- Complete bibliographic metadata, including author order and the claimed ICLR venue.
- Whether more recent or superior matched systems exist.
- Original table headers, participant assignments and evaluation conditions missing from the quotations.
- Whether the target authors themselves discuss the proposed mismatched-trial control or candidate-list limitations.
- Detailed architecture and supervision claims in the 13-component table.

No explicit first-of-its-kind or exhaustive absence claim requires correction. No arithmetic error is established.

### Scores

| Dimension | Score | Basis |
|---|---:|---|
| Procedure | **6/10** | Traceable numerical locations and consistent tallies, but several quotations omit the conditions needed to verify their associated claims. |
| Final text | **6/10** | Sound numerical reasoning and useful proposed controls, weakened by unresolved historical standing, unsupported leadership labels and an insufficiently isolated causal mechanism. |
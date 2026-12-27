**Revise before publication.** The numerical comparisons are accurate, but the review overstates what the streaming comparison establishes. Its account of alignment supervision and its assessment of historical standing also need stronger evidence.

## Claim table

| No. | Claim | Where checked | Assessment | Note |
|---|---|---|---|---|
| 1 | Verdict — Visual-only WER rises from 38.6% offline to 50.6% online. | [1], Table 1, claim 1 | Correct | Both values match the identified LRS3 visual conditions. |
| 2 | M13 — Streaming costs twelve percentage points. | [1], Table 1 and §5 | Correct | 50.6 − 38.6 = 12.0 percentage points, equivalent to a 31.1% relative increase. The authors themselves report the increase. |
| 3 | Verdict — The comparison estimates the cost of decoder commitment with limited future context. | [1], Table 1 and §4 | Insufficient evidence | The comparison establishes a gap between complete offline and streaming configurations. It does not isolate decoder commitment from encoder context or other configuration changes. |
| 4 | Verdict — Low audiovisual WER obscures the difficulty of visual-only recognition. | [1], Table 1, claims 1 and 8 | Correct | Streaming audiovisual WER is 2.6%, compared with 50.6% visual-only. The descriptive contrast is justified. |
| 5 | Evidence section — Offline audiovisual WER changes from 2.2% to 2.0%. | [1], Table 1 offline, claim 7 | Correct | A reduction of 0.2 percentage points, approximately 9.1% relative. The quoted row also contains 2.3%, which the review correctly excludes from this pair. |
| 6 | Evidence section — Both streaming audiovisual entries report 2.6%. | [1], Table 1 streaming, claim 8 | Correct | The displayed values agree. Equality before rounding remains unknown. |
| 7 | Evidence section — The comparison isolates the addition of auxiliary losses. | [1], Table 1, claims 7–8 | Insufficient evidence | The checkmark column header is missing from both quotations. Its meaning needs to be established. Claim 7 also lacks a reference number in the claim table. |
| 8 | Evidence section — Alignment targets draw on joint audiovisual evidence. | [1], §3, claim 9 | Insufficient evidence | The quotation identifies the visual encoder and ground-truth label sequence. It does not establish the contribution of audio to target construction. |
| 9 | M13 — The visual encoder contributes 580 ms of algorithmic delay. | [1], §4, claim 5 | Correct | 100 ms front-end delay + 480 ms look-ahead = 580 ms. Twelve frames in 480 ms imply 40 ms per frame. |
| 10 | M13 — The decoder adds 480 ms, producing 1,060 ms total delay. | [1], §4, claim 6 | Correct | 580 + 480 = 1,060 ms. This is the stated algorithmic delay. Its applicability to the exact visual-only result requires confirmation. |
| 11 | M13 — The paper separates waiting for future frames from computation time. | [1], §4, claim 3 | Insufficient evidence | The quotation supplies algorithmic latency components. It supplies no computation-time measurement, real-time factor or observed word-finalization latency. |
| 12 | Usual approach — Two of four early reports supplied timing information. | Appendix, claim 10 | Correct | The supplied tally supports 2/4. The wider search tally also matches 25/6,075. |
| 13 | Usual approach — Both reports covered the same system, establishing typical practice. | Appendix and M13 | Insufficient evidence | The tally does not identify the systems. Reporting frequency in this small subset also cannot establish a typical streaming architecture. |
| 14 | Comparator — Afouras et al. precede Ma et al. | References [1] and [2] | Correct | The listed preprint years are 2018 and 2022. No later work is presented as prior work. |
| 15 | Comparator — Afouras et al. report 59.9% visual LRS3-TED WER. | [2], Table 2, visual sequence-decoder row | Correct | The LRS3-TED column without the external language model gives 59.9%. |
| 16 | Comparator — The external language model yields 58.9%. | [2], Table 2, same row | Correct | The external-language-model column gives 58.9%, a 1.0-percentage-point reduction. The 49.8% and 48.3% values belong to LRS2-BBC. |
| 17 | Comparator — Ma et al. improve on both earlier point estimates. | [1], Table 1 and [2], Table 2 | Correct | The 50.6% result is lower by 9.3 and 8.3 percentage points respectively. These are descriptive cross-study differences. |
| 18 | Comparator — Afouras et al. have no matching delay constraint. | [2], Table 2, claim 2 | Insufficient evidence | The quotation contains recognition results and language-model conditions. It provides no evidence about latency constraints. |
| 19 | Comparator — Differences in training data, decoding and language support explain the lack of comparability. | [1], Table 1 and [2], Table 2 | Insufficient evidence | The caution about attribution is justified. The supplied quotations do not document all three asserted differences, particularly the comparator's training data. |
| 20 | State of the art — The 2018 comparator represents the relevant performance frontier. | M13 and references | Insufficient evidence | Neither its status as the strongest earlier comparable result nor its relevance to the current frontier is established. |
| 21 | Standing — The opening sentence establishes the result's position at publication and today. | Verdict, opening two sentences | Wrong | It identifies an internal comparison and subsequently leaves external ranking open. It never establishes either historical or current standing. |
| 22 | Evidence section — Visual-only benefit from alignment supervision remains unresolved. | [1], Table 1 and §3 excerpts | Correct | The supplied comparisons do not demonstrate a visual-only benefit. The question is appropriately framed as unresolved. |
| 23 | Silent deployment — Deliberate mouthing could change recognition and context requirements. | Evidence section and proposed paired experiment | Correct | This is explicitly presented as a hypothesis. The proposed experiment addresses it directly. |
| 24 | M07 — Triggered attention describes the lexicon and language model. | Component table and M13 decoder description | Wrong | Triggered attention is a decoding mechanism. The review itself identifies it as such. The lexicon and language-model configuration remains unspecified. |
| 25 | Component verdicts — The applicable components are all standard. | Component table and Appendix | Insufficient evidence | Comparative evidence is missing for most components. No demonstrated best-at-publication result requires an `ahead` verdict on the supplied evidence. |

## Required fixes, ordered by impact

1. **Narrow the central inference.** The strongest confound is the simultaneous change in the recognition configuration. Holding the research group and benchmark fixed does not isolate the cost of restricting decoder context. Describe the 12.0-point difference as the observed gap between the two systems. Attribute the observation explicitly to [1], §5.

2. **Correct the alignment-supervision claim.** Supply the complete passage describing target construction, including any audio contribution. Restore the Table 1 column header defining the checkmark. Until then, remove the assertion that the alignment targets use joint audiovisual evidence.

3. **Rewrite the opening standing assessment.** A defensible opening would be:

   > The available comparisons establish neither the 2022 nor the current ranking of Ma et al.’s 50.6% streaming visual-only WER on LRS3 at a matched delay. Their offline system achieved 38.6%, a gap of 12.0 percentage points [1].

   Present Afouras et al. as a historical comparator. The evidence does not establish a state-of-the-art ranking.

4. **Separate algorithmic latency from measured responsiveness.** Retain the correct 1,060 ms calculation. Remove the unsupported implication that computation time was characterized, and establish whether the same latency budget applies to the reported visual-only configuration.

5. **Repair the field comparison.** Retain the exact Appendix tallies. Support the assertion that the two reports concern the same system, and distinguish the frequency of timing disclosure from the usual technical design. Document the claimed training-data differences between the comparator and target.

6. **Correct M07 and substantiate component classifications.** Move triggered attention to M06. Identify the actual language-model configuration or mark it unspecified. Avoid treating missing comparative evidence as affirmative evidence of standard practice.

No explicit first-of-its-kind or ledger-wide absence claim requires correction. No chronology violation is apparent. The complete bibliographic metadata, stronger earlier comparators, subsequent performance records and unquoted experimental conditions remain unverified from the supplied excerpts.

## Scores

| Criterion | Score | Rationale |
|---|---:|---|
| Procedure | **6/10** | Accurate numerical extraction and arithmetic, weakened by incomplete quotations, missing experimental conditions and inadequate evidence for standing. |
| Final text | **5/10** | The principal empirical comparison survives scrutiny, but the causal interpretation, alignment attribution and state-of-the-art assessment require substantive revision before publication. |

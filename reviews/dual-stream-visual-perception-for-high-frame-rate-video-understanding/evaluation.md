**Publication recommendation: Revise before publication.** The reported numerical comparisons are internally consistent. The principal weaknesses are the unsupported field positioning, the mismatch between the historical comparison and the actual compression technique, and an interpretation of the ablations that exceeds the available controls.

## Claim verification

| No. | Claim | Where checked | Assessment | Note |
|---:|---|---|---|---|
| 1 | Full system achieves 38.5% WER versus 35.9% without motion. | [1], Table 1 and Table 4, Lip column, claim 1 | Correct | Removing the motion encoder reduces WER by 2.6 percentage points, or 6.75% relative. |
| 2 | The evaluation uses LRS2 validation clips. | [1], Evaluation datasets, claim 13 | Correct | The quoted passage explicitly identifies the validation set. |
| 3 | The fast stream samples at 25 FPS. | [1], Implementation details, claim 7 | Correct | This is the input sampling frequency. The decoder receives temporally merged representations. |
| 4 | The proposed design merges frame pairs through element-wise addition. | [1], Dual stream fusion, claim 4 | Correct | Both pairwise merging and compact token construction are supported. |
| 5 | Eight-frame merging produces 44.9% WER versus 38.5% for pairs. | [1], Tables 1 and 4, claim 8 | Correct | Eight-frame merging increases WER by 6.4 percentage points, or 16.62% relative to pairwise merging. |
| 6 | Adding the slow stream improves WER from 40.3% to 38.5%. | [1], Tables 1 and 3, claim 9 | Correct | The observed improvement is 1.8 percentage points, or 4.47% relative. Its mechanism remains unresolved. |
| 7 | Split achieves 37.2%, compared with 38.5% for Interleave. | [1], Table 2 and discussion, claim 10 | Correct | Split improves WER by 1.3 percentage points. The description of token ordering matches the quotation. |
| 8 | Removing addition and temporal merging yields 36.1% WER and 8,192 dorsal tokens. | [1], Table 4 and discussion, claims 10–11 | Correct | The improvement is 2.4 percentage points. The review correctly identifies that multiple design variables change together. |
| 9 | Removing motion gives the best speech result among the cited target ablations. | [1], Tables 1–4, claim 12 | Correct | 35.9% is the lowest quoted target WER. Its advantage over 36.1% is only 0.2 percentage points. |
| 10 | The remaining lip encoder retains temporal information. | [1], Table 4 discussion, claim 12 | Insufficient evidence | The quotation establishes retention of the lip encoder. Its temporal processing mechanism is not documented in the excerpt. This is a plausible inference. |
| 11 | Auto-AVSR reports 14.6% visual-only LRS2 WER. | [2], Table 3, claim 2 | Correct | The supplied location identifies the metric, modality and dataset. The quoted row alone does not establish the split or full evaluation protocol. |
| 12 | Auto-AVSR extends training labels through automatic transcription. | [2], Abstract, claim 6 | Correct | The quotation explicitly identifies automatic transcription of AVSpeech and VoxCeleb2. |
| 13 | Auto-AVSR establishes an external performance comparison. | [2], Table 3, claim 2 | Correct | Appropriate as a contextual benchmark. The review correctly declines to infer a matched ranking. |
| 14 | F-16 compresses visual tokens within each second. | [3], Abstract, claim 5 | Correct | The quoted abstract directly supports this description. |
| 15 | F-16 combines neighboring features. | [3], §3.1, equations 2–3, claim 5 | Insufficient evidence | Concatenation along the feature dimension is established. Temporal adjacency is not explicit in the supplied quotation. |
| 16 | F-16 and Auto-AVSR do not hold the language model and training data fixed against the target. | [2], Abstract and Table 3; [3], Abstract and §3.1 | Insufficient evidence | The excerpts provide no direct comparison of training sets and language models across all three systems. |
| 17 | Of 266 historical recognizers, 262 lacked recorded model compression. | Appendix, claims 3 and 15 | Correct | The tally supports 262/266, or 98.50%. The remaining four account for 1.50%. |
| 18 | Absence of recognizer compression represents the usual approach to the target's temporal token merging problem. | M06, Usual approach; Appendix | Wrong | The Appendix explicitly states that the tally does not measure temporal token merging. The comparison cannot establish how common that design is. |
| 19 | The literature search produced 83 pattern matches among 7,345 slot-filled studies. | Appendix, claim 14 | Correct | The tally matches. The relationship between these 83 matches and the historical denominator of 266 remains unexplained. |
| 20 | F-16 and Auto-AVSR establish the current state of the art for M06. | M06, State of the art; references [2]–[3] | Insufficient evidence | A general-video compression precedent and a separate speech benchmark do not establish the strongest current speech-specific result. |
| 21 | The opening sentence establishes standing at publication and today. | Verdict, first two sentences | Wrong | It reports an internal ablation ranking. Neither the best earlier matched result nor current external standing is established. |
| 22 | Adding general motion features makes speech recognition worse. | Verdict; [1], Table 4 | Insufficient evidence | The direction of the observed WER difference is correct. Equal token budgets, optimization conditions and uncertainty estimates are not established. |
| 23 | M06 merits a `standard` verdict. | Component table; M06 discussion; Appendix | Insufficient evidence | The established compression precedent supports a conservative classification, but the supplied tally cannot establish the prevalence of this particular design. |
| 24 | The cited comparators are earlier work. | References [1]–[3] | Correct | The supplied years and arXiv identifiers place both comparators more than six months before the target. No later-work attribution error is apparent. |
| 25 | All three cited papers were read in full. | Appendix, claim 16 | Insufficient evidence | The excerpts establish access to particular passages. They cannot independently establish complete reading. This is not evidence that the statement is false. |

## Required fixes, ordered by impact

1. **Correct the opening assessment of historical and current standing.** The first sentence substitutes an internal comparison for an external ranking. The strongest defensible opening from the supplied evidence is:

   > The full system achieved 38.5% WER on LRS2 validation, compared with 35.9% after removing the motion encoder. The available comparisons do not establish its standing against the best earlier or current systems under matched evaluation conditions.

   Retain Auto-AVSR's 14.6% as contextual evidence, with its evaluation protocol identified.

2. **Replace the M06 usual-approach comparison.** Recognizer compression through pruning or distillation and temporal compression of a decoder's input measure different design choices. The 262/266 tally is accurate, but it does not answer the question posed by this component. Use a comparison addressing temporal aggregation, frame subsampling or visual token reduction. Otherwise, explicitly leave the prevalence of temporal merging unresolved.

3. **Narrow the central inference about motion features.** The strongest confound is the comparability of the representations and token budgets entering the decoder. The review recognizes this problem for `w/o Add` and proposes a controlled follow-up, but it does not establish equivalent controls for `w/o Motion`.

   A defensible formulation is:

   > The configuration without the dedicated motion encoder achieved 2.6 percentage points lower WER than the full system. The reported comparison leaves open whether the difference arises from motion features themselves or from their integration with the lip representation.

4. **Distinguish precedents from demonstrated state of the art.** F-16 supports a prior design comparison. Auto-AVSR supports a speech-recognition benchmark comparison. Neither excerpt establishes current leadership. The M06 prose and component table should also consistently identify which work supports each comparison.

5. **Qualify the interpretation of the best ablation.** The 35.9% result is numerically the best among the cited target configurations. Its margin over 36.1% is 0.2 percentage points. Without paired uncertainty estimates, the evidence cannot establish a reliable advantage over that alternative. The proposed untouched-test-set evaluation is appropriate.

6. **Attribute the original ablation finding explicitly.** The target authors themselves report the `w/o Motion` configuration and describe its retained lip encoder. Introduce this as the authors' reported result, then distinguish the reviewer's interpretation concerning temporal information and interface design.

7. **Clarify the Appendix denominators and strengthen thin citations.** Explain how the 266 historical studies relate to the 83 pattern matches. Supply more specific evidence for F-16's temporal adjacency, the lip encoder's temporal processing and the cross-study training-condition comparison. The existing tallies themselves need no correction.

## Remaining checks

- **Bibliography:** The supplied reference entries are internally consistent with their citation numbers. Exact author lists, titles and identifier-to-paper correspondence remain independently unverified.
- **Later work:** No better or more recent matched result can be established from the supplied excerpts.
- **Novelty and fairness:** No explicit first, only or universal absence claim requires correction. No later paper is treated as a missed prior citation.
- **Component verdicts:** There is no demonstrated basis for requiring an `ahead` classification. Historical leadership remains unresolved. No `behind` verdict requires adjudication.
- **Validation bias:** The review correctly presents selection bias as a conditional risk. It does not establish that the authors selected their winning configuration on the validation set.

## Scores

| Category | Score | Reason |
|---|---:|---|
| Procedure | **7/10** | Strong numerical traceability and reasonable treatment of ablations. The field comparison measures the wrong design variable, and historical standing remains unresolved. |
| Final text | **6/10** | Numerically reliable and practically useful, but the opening, state-of-the-art positioning and central causal interpretation require revision before publication. |

## Claim audit

**Publication recommendation: Major revision.** The central methodological criticism is defensible, but the supplied evidence does not establish the headline result, external standing, or several numerical comparisons.

| No. | Claim | Where checked | Assessment | Note |
|---:|---|---|---|---|
| 1 | Zero exact transcripts in either silent view | [1] Table 5, claim 1 | Insufficient evidence | The quote establishes silent conditions and similarity percentages. It contains no exact-recovery count. |
| 2 | Same messages tested at two distances using off-the-shelf systems | [1] §§4.2–4.4, claim 3 | Insufficient evidence | Two silent views are supported. Identical message allocation and off-the-shelf status require fuller quotations. |
| 3 | No examples or answer list | [1] §4.4, claim 3 | Insufficient evidence | “No examples, prefixes” supports the first restriction. It does not establish the absence of an answer list. |
| 4 | Mean similarity of 2.74% near and 1.58% far | [1] Table 5, claim 5 | Insufficient evidence | Both values appear, and 2.74% is explicitly associated with 20 cm. The metric header, aggregation, system identity and far-condition label are missing. |
| 5 | Four of twenty messages scored above zero at each distance, with three shared | [1] §§5.3, 4.3, claim 6 | Insufficient evidence | Twenty messages and three shared messages are quoted. Neither four-message count is quoted. |
| 6 | Five speakers, one speaker per message | [1] §4.3, claim 7 | Insufficient evidence | “We divide the 20 messages” establishes neither the speaker count nor exclusive assignment. |
| 7 | Lower face at 20 cm, upper body at 2–3 m, separate readings | [1] §4.3, Tables 2 and 5, Appendix A, claims 8–10 | Insufficient evidence | Both distances and the near lower-face condition have support. Upper-body framing and independent readings lack adequate quotations. |
| 8 | Chinese characters and English words are scoring units | [1] §4.5, Appendix B, claim 11 | Correct | The quoted unit definitions support the distinction. The complete scoring formula remains unavailable. |
| 9 | Five of seven earlier studies reported neither run spread nor confidence intervals | Appendix, M12 tally | Correct | The supplied historical tally is 5/7, approximately 71.4%. |
| 10 | This reporting pattern represents the usual approach for the target task | M12, Appendix inclusion rule | Insufficient evidence | The historical group includes multilingual and transfer lipreading. Its applicability to general-purpose privacy testing without examples is unestablished. |
| 11 | The 2023 comparator represents current state of the art | M12, [2] | Insufficient evidence | A historical benchmark does not establish the best available result in 2026. The review supplies no contemporary comparison. |
| 12 | 19.1% visual-only WER on LRS3 | [2] Table 2, claim 2 | Insufficient evidence | The quotation is a table caption fragment. It contains no value, dataset, modality or metric. |
| 13 | 14.6% visual-only WER on LRS2 | [2] Tables 3–4, claim 4 | Insufficient evidence | The supplied quotation explicitly mentions audio-only WER. The visual-only row and LRS2 column are absent. This is an evidence mismatch, not proof that 14.6% is false. |
| 14 | 3,448 hours of training and pretraining | [2] Tables 3–4, claim 4 | Insufficient evidence | No hours, dataset composition or training-stage breakdown appears in the quotation. |
| 15 | Comparator published in 2023 and predates the 2026 target | References [1], [2] | Correct | The listed years and arXiv identifier prefixes are chronologically consistent. |
| 16 | Full bibliographic details of both references | Title block, references, claims 1–4 | Insufficient evidence | Internal title and author information is broadly consistent. Independent verification of identifiers, complete authorship and publication records is unavailable. |
| 17 | WER and exact transcript recovery cannot be compared directly | M12 metric discussion | Correct | WER measures word-level editing errors. Exact matching scores an entire transcript as unsuccessful after any discrepancy. |
| 18 | 6,960 slot-filled studies, nine pattern matches | Appendix, claim 12 | Correct | The supplied tally is 9/6,960. The historical denominator of seven is separately identified. |
| 19 | Full texts for the field comparison were [1] and [2] | Appendix, claim 13, evaluator brief | Correct | The brief supports the scope of full-text reading. The quoted source fragments alone do not establish comparison-group membership. |
| 20 | Moving closer left the number of messages with overlap unchanged | M12, claim 6 | Insufficient evidence | Conditional arithmetic is correct. Four of twenty equals 20% in each view. The underlying counts need direct support. |
| 21 | The similarity difference provides weak evidence of a distance effect | M12, limitations, claims 4–10 | Correct | **Inference.** The reported difference is 1.16 percentage points, approximately 73.4% relative to the far value. Neither comparison isolates distance. The proposed confounds are relevant, conditional on the recording details. |
| 22 | Observed overlap might occur without visual articulation | Verdict, limitations, proposed controls | Correct | **Inference.** Incidental textual overlap is a plausible alternative explanation. The review appropriately leaves its magnitude unresolved. |
| 23 | No matched external ranking existed at publication or exists today | Verdict, M12, claim 1, Appendix | Insufficient evidence | The target result cannot establish external absence. The Appendix search concerns uncertainty reporting and supplies no matching criteria for external rankings. |
| 24 | Spoken messages, languages and five speakers describe training-time action, supervision and adaptation | Component table M01–M03, Verdict | Wrong | These entries describe the evaluation material and participants. The review supplies no evidence that the target used them for training, supervision or adaptation. |
| 25 | Every applicable component merits `standard` | Component table, M12 discussion | Insufficient evidence | Only M12 receives a field comparison. The other applicable verdicts lack the required comparative evidence. No supplied evidence establishes that the target led its field and therefore requires `ahead`. |

## Required fixes, ordered by impact

1. **Establish the headline result and narrow the standing claim.** Supply the exact-recovery row, column headings, denominators and conditions for both views. Replace the unsupported universal ranking statement with “The cited comparisons do not establish a matched external ranking at publication or today.”

2. **Repair the principal benchmark citations.** Quote the visual-only rows and dataset columns supporting 19.1% and 14.6% WER, together with the precise source of 3,448 hours. Resolve the audio-only quotation attached to the visual-only claim. Identify the 2023 result as a historical benchmark unless contemporary leadership can be established.

3. **Substantiate the within-study comparison.** Provide the similarity metric header, aggregation rule, both four-of-twenty counts and evidence that only one evaluated system produced nonzero overlap. Preserve the distinction between overlap frequency and overlap magnitude. If the reported counts hold, five distinct messages produced overlap across the two views, three in both and one unique to each.

4. **Correct the component classifications.** Remove evaluation participants and message properties from M01–M03. Mark training-related components inapplicable or undocumented as appropriate. Supply both usual-practice and current-best comparisons for each remaining substantive `standard` judgment.

5. **Document the experimental confounds precisely.** Quote the five-speaker allocation, exclusive message assignment, upper-body framing, separate readings and prompting restrictions. The strongest internal confound is that distance changes together with framing and potentially articulation. The review identifies this correctly, but its documentary support is incomplete.

6. **Limit the historical comparison to its actual population.** Retain the exact 5/7 tally. Explain that it characterizes an earlier multilingual lipreading sample. It cannot independently establish typical practice for general-purpose privacy evaluation or the absence of matched benchmarks.

7. **Qualify the proposed overlap control.** Within-speaker matching by language and length may leave too few alternative messages. Twenty messages across five speakers implies four messages per speaker on average. Specify a fallback when matched alternatives are unavailable, and distinguish a shuffled-reference baseline from a direct visual-input ablation.

8. **Clarify attribution and chronology.** Attribute the three shared messages explicitly to the authors’ reported analysis. Check whether the authors already acknowledge the confounds before presenting them as independent findings. No chronology violation is demonstrated by the supplied references.

## Remaining uncertainty and scores

No later superior benchmark, earlier identical design, omitted author caveat or bibliographic correction can be established from the supplied excerpts. There is no explicit first-or-only novelty claim or nonstandard component verdict requiring a separate ruling. The opening sentence addresses both time periods, but its substantive ranking remains unsupported.

| Score | Rating | Basis |
|---|---:|---|
| Procedure | **5/10** | Traceable locations and consistent ledger arithmetic, weakened by incomplete quotations, insufficient standing evidence and missing component comparisons. |
| Final text | **6/10** | Defensible central inference and appropriate metric distinctions, undermined by unsupported headline evidence, training-component misclassification and unverified benchmark conditions. |

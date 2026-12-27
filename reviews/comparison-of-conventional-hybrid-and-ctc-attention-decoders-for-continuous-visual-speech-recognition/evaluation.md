**Revise before publication.** Both reported performance reversals are numerically consistent with the supplied excerpts. The main weaknesses concern the attribution of those reversals to decoder choice, the evidence for comparable training conditions, and the paper’s standing against prior and current work.

## Claim check

The numerical checks below use hybrid / CTC/Attention order throughout. Differences are expressed in percentage points (pp).

| No. | Claim | Where checked | Assessment | Note |
|---|---|---|---|---|
| 1 | LRS2-BBC reversal between 1 and 223 hours | Verdict, claim 1, [1] Table 1 | Correct | 38.4 / 100.0 gives a 61.6 pp hybrid advantage. 29.8 / 28.0 gives a 1.8 pp CTC/Attention advantage. The one-hour label appears in the locator. |
| 2 | Five-hour results on both corpora | M06, claims 6–7, [1] Tables 1–2 | Correct | LRS2 gives 31.9 / 35.1, a 3.2 pp gap. LRS3 gives 59.4 / 98.0, a 38.6 pp gap. The gaps differ by 35.4 pp. Claim 6 lacks its own reference entry. |
| 3 | LRS3 reversal at 437 hours | M06, claim 9, [1] Table 2 | Correct | 53.5 / 50.0 gives a 3.5 pp CTC/Attention advantage. |
| 4 | Near tie on LRS2 at ten hours | M06, claim 10, [1] Table 1 | Correct | 31.5 / 31.7 differs by 0.2 pp. The quoted LRS3 results do not establish where its crossover occurs. |
| 5 | Nine-hour LIP-RTVE result | Evidence limitations, claim 12, [1] Table 3 | Correct | 66.2 / 89.0 gives a 22.8 pp hybrid advantage. |
| 6 | Decoder labels, WER units and training-hour conditions | Claims 1, 6–7, 9–10, 12, [1] Tables 1–3 | Insufficient evidence | The numerical transcriptions match. The excerpts omit column headers and captions needed to verify the assignments independently. The meaning of the reported ± values is also missing. |
| 7 | Both systems use the same visual representation | M06, claim 4, [1] §3.2 | Insufficient evidence | “A pre-trained encoder is used” establishes pretraining. It leaves shared weights, identical features and whether the encoder was frozen unspecified. |
| 8 | Both corpora contain English speech | M06, claim 8, [1] §3.1 | Insufficient evidence | The excerpts identify BBC and TED sources without identifying their languages. The language argument is reasonable if the premise is documented. |
| 9 | LRS3 was included in visual encoder pretraining | Evidence limitations, claim 11, [1] §4.1 | Insufficient evidence | “Including the LRS3-TED corpus” omits the subject of the clause. The stronger inference that the experiment isolates the cost of learning a readout also needs evidence about encoder updates. |
| 10 | The authors acknowledge possible word-level LM influence | Evidence limitations, claim 13, [1] §5 | Correct | The quoted phrase supports attribution of this concern to the authors. Its direction and magnitude remain unresolved. |
| 11 | The Spanish comparison bundles alignment, output-unit and dictionary differences | Evidence limitations, [1] §5 and Table 3 | Insufficient evidence | The LM fragment does not document those additional design differences or establish that Spanish was absent from pretraining. |
| 12 | Historical sample and attention/sequence-to-sequence counts | M06 and Appendix, claims 3, 14–15 | Correct | The supplied tally gives 633 of 7,345 studies and 291 of 633 mentions, approximately 46.0% of the sample. |
| 13 | Those mentions establish the usual design | M06 and Appendix, claims 3 and 15 | Insufficient evidence | The tally establishes substantial representation. It cannot establish implementation prevalence or relative frequency against competing designs. The upper-bound qualification should specify what is being bounded. |
| 14 | Auto-AVSR results across three training budgets | Verdict and M06, claims 2 and 5, [2] Table 4 | Correct | The quoted pairs are 818 / 33.0, 1,902 / 23.5 and 3,448 / 19.1. The endpoint reduction is 13.9 pp, approximately 42.1% relative. |
| 15 | Auto-AVSR’s figures represent visual-only LRS3 WER and combined training/pretraining hours | Claims 2 and 5, [2] §2.1 and Table 4 | Insufficient evidence | The table headings are missing. “Fed into a pre-trained ASR model” does not establish the accounting of training hours. |
| 16 | Equal-resource ranking remains open | Verdict, claims 1–2 and 5 | Correct | The supplied comparison cannot establish equal-resource superiority. Decoder-training hours and total training or pretraining hours require separate accounting. |
| 17 | The experiment provides a practical decoder-selection rule | Verdict and M06, [1] Tables 1–2 | Insufficient evidence | The observations support budget-dependent selection between the tested systems. The independent contribution of decoder architecture remains unresolved. |
| 18 | Auto-AVSR represents the state of the art today | M06, [2] Table 4 | Insufficient evidence | One 2023 result cannot establish present leadership. No later benchmark or matched-resource comparison is supplied. |
| 19 | Historical and current standing is established in the opening sentence | Verdict, opening sentence | Insufficient evidence | The sentence reports an internal reversal without identifying the best matched predecessor or establishing either external ranking. |
| 20 | Reference chronology and attribution | Title, References [1]–[2], claims 2 and 13 | Correct | The supplied arXiv identifiers indicate February 2024 and March 2023 respectively. The earlier-work classification is consistent. Independent bibliographic verification remains unavailable. |
| 21 | Full-text reading declaration | Appendix, claim 16 and evaluation brief | Correct | The brief supports the declared reading scope. The numerical excerpts alone would not establish it. |
| 22 | Component verdicts are justified | The 13 components | Insufficient evidence | Eleven components receive `standard`, while only M06 has a substantive field comparison. No demonstrated historical leadership requires an `ahead` verdict. No unsupported first-or-only claim appears. |

## Required fixes, ordered by impact

1. **Narrow the central inference.** The strongest within-study confound is the simultaneous variation in decoder design and associated language-model, vocabulary and alignment resources. The review acknowledges this concern in its limitations section, but the Verdict needs the same qualification. A defensible conclusion would be:

   > For the tested systems, the hybrid achieved lower reported WER at five hours on both corpora, while CTC/Attention achieved lower WER at the largest tested budgets. These results support measuring learning curves before selecting a system for a particular corpus and training budget.

2. **Correct the historical and current standing statement.** The opening sentence fails to establish either ranking. A defensible replacement is:

   > The cited comparisons leave the historical and current matched-resource ranking of the 28.0% LRS2-BBC result unresolved [1, 2].

   Describe Auto-AVSR as a historical comparator until evidence establishes its current standing.

3. **Restore the decisive source context.** Include the relevant table headers, corpus captions, budget definitions and uncertainty definitions. Supply complete passages establishing shared features, encoder pretraining, language and decoder-specific resources. Add [1] directly to claim 6.

4. **Separate observed leads from established performance differences.** The 223-hour LRS2 advantage is 1.8 pp, with ±1.5 reported for both systems. Describe this as an observed WER advantage. The excerpts cannot establish statistical significance or a reproducible crossover threshold.

5. **Qualify the pretraining argument.** The distinction between decoder-training data and total prior exposure is important. Establish whether the encoder was frozen before claiming that the five-hour experiment measures readout learning alone. Document the Spanish pretraining condition before using it as a contrasting case.

6. **Align the component judgments with the available evidence.** Retain the exact ledger counts and describe them as mentions. Clarify the upper-bound interpretation and supply comparative support for the remaining `standard` judgments where required.

## Scores

| Dimension | Score | Reason |
|---|---:|---|
| Procedure | **6/10** | Useful numerical traceability, weakened by incomplete quotations, missing experimental conditions and inadequate evidence for external standing. |
| Final text | **7/10** | The numerical argument survives inspection. The practical recommendation, pretraining interpretation and state-of-the-art framing require tighter evidential limits. |

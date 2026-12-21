| Claim | Where checked | Correct / wrong / insufficient evidence | Note |
|---|---|---|---|
| 1. T12 PER: 0.3129 versus 0.3749 | Claim 1; [1], Table II | Correct | Both values and direction match. |
| 2. T15 and T17 improve; T17 remains worse | Claim 9; [1], Table II | Correct | 0.1700→0.1235 and 0.7290→0.6570 support both statements. |
| 3. Delays improve recovery of past activity across three participants | Claim 10; [1], III.A, Figure 3A | Correct | Recovery result is explicit; the quote does not establish every detail about frozen states and linear probes. |
| 4. Each decoder supplies its own emission centers | Claims 3, 12; [1], II.C | Insufficient evidence | Transcript conditioning is explicit; separate model-specific references need a fuller quote. |
| 5. Moving emission later can increase apparent lead without earlier readout | Timing critique | Correct | Logical inference. The stronger empirical conclusion depends on claim 4. |
| 6. Patch duration and membrane time constant differ | Claim 13; [1], Table I, III.B | Insufficient evidence | Quote establishes separately selected hyperparameters, without naming these two parameters or their values. |
| 7. Trials split within sessions; errors averaged across folds | Claim 7; [1], II.C | Insufficient evidence | Five-fold within-session partitioning is supported; averaging is absent from the quote. |
| 8. Concurrent work uses fixed delays | Claim 2; [3], abstract | Correct | Explicitly supported. |
| 9. Concurrent work reports reduced transition uncertainty | Claim 11; [3], abstract | Correct | Explicitly supported. Its insufficiency for proving memory recovery is a reasonable inference. |
| 10. Target “reuses” that design, justifying `standard` | Claim 8; [3], abstract | Insufficient evidence | Shared design does not establish reuse or chronological priority. |
| 11. Four historical studies use GRUs | Claim 4; supplied 4/4 tally | Correct | Supported within the stated historical subset. |
| 12. Those GRUs use overlapping windows | Claim 4; [4], §3.2 | Insufficient evidence | “5-layer GRU” does not establish windowing or overlap. |
| 13. BIT-All T12 PER is 14.39% | Claim 6; [2], Table 4, attempted-speech T12 | Correct | Value matches the supplied row identification. |
| 14. BIT-All T15 PER is 7.12% | Claim 6; [2], Table 4, attempted-speech T15 | Correct | Value matches the supplied row identification. |
| 15. BIT-All is a pretrained Transformer evaluated on validation data | Claim 6; [2], encoder description, Table 4 | Insufficient evidence | Architecture and pretraining are supported; the validation designation needs the table heading or caption. |
| 16. BIT-All is today’s state of the art | M06 state-of-the-art line | Insufficient evidence | Two reported values do not establish current-best status. |
| 17. Opening establishes publication and current standing | First Verdict sentence | Insufficient evidence | It explains noncomparability but identifies no best earlier matched result. |
| 18. Concurrent work is treated fairly | Verdict and M06 rationale | Wrong | The concurrent label conflicts with using this report as established precedent for downgrading novelty. |
| 19. Appendix counts | Claims 14, 17 | Correct | Supplied tallies agree; equal counts are not an error. No “first,” “only,” or zero-count assertion appears. |
| 20. Bibliographic metadata | References [1]–[4] | Insufficient evidence | Supplied excerpts do not independently establish authorship, venue, dates, or identifiers. |
| 21. Remaining component descriptions and verdicts | Component table | Insufficient evidence | Several entries lack supporting excerpts; no `ahead` or `behind` verdict requires special adjudication. |

Required fixes, ordered by impact:

1. Establish the best earlier matched benchmark and current standing, or explicitly leave both unresolved. An `ahead` component becomes required only if best-at-publication status is established.
2. Replace the concurrent-precedent rationale for `standard` with deciding earlier work. The current evidence supports neither mandatory promotion nor this rationale for withholding it.
3. Supply precise evidence for model-specific centers and the two tuning parameters. The strongest causal confound is separate tuning; the review recognizes it, but should acknowledge that the authors themselves disclose this caveat.
4. Substantiate validation labeling and current-best status. Keep the historical usual-approach claim bounded to its subset.
5. Support overlap, averaging, probe construction, component descriptions, and bibliographic details with targeted excerpts or narrow those statements.

Procedure: **7/10**. Final text: **7/10**.

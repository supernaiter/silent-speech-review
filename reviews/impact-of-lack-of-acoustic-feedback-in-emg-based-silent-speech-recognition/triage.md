# Triage of the evaluation (2026-12-10)

Counts: 13 applied, 1 partly applied, 0 rejected (14 findings).

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | [2] results table: whispered/silent cross-modal labeling 50.31% unmapped; [2] Sec. 2 "uses five channels"; corpus table TOTAL 16 (notes p4, p16, p17). | Verdict sentence 1; verdict.json short and standing.prior_best; extra.json standing; row/json via fill_row. |
| 2 | applied | The target gives "averaged over all speakers" without the weighting (t39); EMG-UKA 2014 Table 4 caption gives per-session totals (l8); recomputed per-speaker means 64.27% and 67.63% are correct. The basis cannot be settled, so one position is used everywhere: no shared measure. | Verdict sentence 1; M03 State of the art; standing.at_publication = "no shared measure", standing.basis; M12 note; open_items[0]. |
| 3 | applied | Rule (a) is met: 0 of 5 earlier EMG studies condition the mapping on phone class (audit tally_at_target_time); the deciding priors [2], [5], [6] were read. The missing control and the test-time classes are caveats on the size of the gain, not on design novelty. | M03 verdict ahead (slots, extra verdicts, verdict_rule); Verdict sentence 2; M03 verdict line; Appendix names the deciding priors and states that [8] does not decide the verdict. |
| 4 | partly applied | The cause of the baseline rise is not established. The paper does not give sessions per speaker, so the evaluator's "added sessions come from the best speaker" stays out. | M03: the bare 7.31-point figure and its attribution to corpus growth are removed; the text says the paper leaves the reason open. |
| 5 | applied | Target Sec. 3.3 forced alignment (t60); Sec. 5 frame classes (t50); [2] and Wand 2011 Sec. 2.2: factor "averaged over all utterances of one session" (p1, l16). | Claims bullet 2; Verdict sentence 3. |
| 6 | applied | Wand 2011 Sec. 2.3: 80 training sentences and lattice rescoring (l14, l15); EMG-UKA 2014: 32 multi-mode sessions, no rescoring (l17, l18). "The lowest" is dropped and the claim is limited to the cited later works. | M03 State of the art; standing.today; extra.json state-of-the-art metrics. |
| 7 | applied | Herff 2011 Sec. 4.5 "all but one subject" (l19); Table 3 Sil-Sent. 77.8 to 96 (l20). | Claims bullet 5. |
| 8 | applied | Target Sec. 4 "less obvious" (t59) and "significant difference" (t58). | Verdict sentence 5 credits the caveat; claims bullet 5 flags "significant". |
| 9 | applied | Maier-Hein 2005 Sec. 4.3 pooled training across speech manners (p13). | Claims bullet 4. |
| 10 | applied | M12 omissions decide the ranking and the 11.59% gain. | plan.json and extra.json list M12 as incidental; slots M12 note names the conclusions it affects. |
| 11 | applied | The missing session-wide control is now stated in the Verdict and claims bullet 1 only (removed from the M03 verdict line and the Questions). | Body cut from 6,825 to 6,502 characters. |
| 12 | applied | The interval is derived from the dates (2010-01 and 2010-09). | <!--calc--> added in Verdict sentence 1; "eight months" dropped from short. |
| 13 | applied | Conditions that decide the result. | slots.json M03 sota: per session, joint training, 24 sessions. |
| 14 | applied | The population is EMG-only by inclusion rule. | Verdict sentence 2 "among EMG recognizers"; Usual approach line places class-dependent transforms of acoustic recognizers outside the EMG count. |

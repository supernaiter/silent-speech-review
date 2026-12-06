# Triage of the evaluation

Accepted 21, rejected 1. Body 6,998 characters.

| # | Decision | Evidence | Change |
|---|---|---|---|
| 1 | accepted | Target §II cites the same group's 2019 ICSIE LSTM that maps known visemes to words (ref. [26], doi:10.1145/3328833.3328845, first public 2019-04, prior). | M06 usual approach names it as a same-group prior beside LSVSR; Appendix counts it separately from the pattern-match tally (unit-to-word stage 1, plus this prior, 2 in all); added to the references; M06 audit entry and slot note updated. |
| 2 | accepted | §II says no sentence system decoded "entire sequences of visemes"; Thangthai et al. decode TCD-TIMIT sentences with 13 viseme units (Table 3); 25 of 93 prior decoders name viseme units. | New bullet under "Where the claims outrun the evidence". |
| 3 | accepted | The step from 633 to 488 was not shown. | Appendix and population fields now read 633 unique, 626 after merging versions and removing the target, minus 138 non-decoders = 488. |
| 4 | accepted | 79 of 93 prior decoders name HMMs, against 33 for CTC or encoder-decoder. | M06 usual approach leads with HMMs (79), slot cell and audit entry updated; verdict reason stated (priors for the two-stage layout, no one-stage control). |
| 5 | accepted | USR 2.0 Sec. 4.3 uses a 1,000-token SentencePiece vocabulary and reaches 12.6% LRS2 WER without an LM (Table 8). | M08 state of the art, slot cell and audit entry switched to USR 2.0 12.6% with subword units; Auto-AVSR kept as context in the audit. |
| 6 | accepted | The rule needs repetition; the target reports one LRS2 result with no LM ablation. | M07 verdict now says "ahead" fails on repetition only. |
| 7 | accepted | 1 of 15 [concurrent] decoders names a pre-trained LM, and it is the same group's converter. | Sentence scoped to the [concurrent] tier, the same group and the pattern-match tally. |
| 8 | accepted | Table 1 of Deep Lip Reading: "Greedy denotes decoding without beam search", so 58.0% to 50.0% mixes beam search and LM. | The Deep Lip Reading comparison was removed; the LSVSR 53.6% vs 40.9% pair is kept. |
| 9 | accepted | References 27, 30, 37, 38 and 40 point to unrelated works; Levenshtein is dated 1996. | Inconsistencies bullet lists all five and the 1996 date. |
| 10 | accepted | 48.3% in the TPAMI paper uses an external LM and LRS3 pre-training (Table 2, Sec. 5). | M12 states both conditions; the authors' own rerun of the baseline at 50.8% (Table 7) added. |
| 11 | accepted | Auto-AVSR Table 3: CM-aux 32.9% uses no data beyond LRS2 (223 h); the LRS2 labels-only wording was wrong. | M12 state of the art and M12 audit entry now say "no data beyond LRS2 (223 h)". |
| 12 | accepted | Table 7: +6.1 WER points against +3.1 for the baseline, with absolute WER lower at every gamma. | Verdict reads "parity in lighting robustness"; the bullet notes the lower absolute WER; slot note matches. |
| 13 | accepted | The authors propose beam-width tuning and other optimisation of the viseme-to-word stage (§IV, §V). | M07 next-step bullet credits it: "as the authors propose (§IV, §V)". |
| 14 | accepted | The Disentangling Homophemes paper lists Fenghour, Chen, Xiao, Guo. | Author order corrected in the reference. |
| 15 | accepted | The conversion caveat sits on pp. 215527-215528 of §IV. | Location of that entry corrected; claim table regenerated. |
| 16 | accepted | Both counts are pattern-match mention counts. | Tier written as "(pattern match, Appendix)" in the M06 usual approach and the M07 [concurrent] sentence; the Verdict clause carrying the other count was cut for length. |
| 17 | rejected | Optional; the 2021 Sensors follow-up is [later] and the body is at its limit. Not cited anywhere in the review. | None. |
| 18 | accepted | Thangthai et al. use the Neti 13-viseme map; the target uses Lee and Yook. | M08 now says "13 Neti visemes". |
| 19 | accepted | The second [concurrent] unit-to-word decoder is Peymanfard et al., arXiv 2104.04784. | Named in the Appendix. |
| 20 | accepted | Only the TPAMI paper among the read priors selects on held-out LRS2 data (Sec. 5.4), short of the three that "behind" needs. | M12 verdict reason added. |
| 21 | accepted | The 0 of 93 covers lip-reading decoders only. | M07 verdict says "no prior lip-reading decoder"; Appendix states that novelty is judged within lip-reading decoders. |
| 22 | accepted | The M08 and M12 ledger counts are for the published topic patterns. | Appendix adds "(published topic pattern; this review classifies the population above)" to both. |

Cuts used to stay within the limit: the Deep Lip Reading half of M07, the Deep Lip Reading LM sizes, the LSVSR lexicon quote, the M08 "no phoneme or character head" sentence, the Verdict's LM-absence clause, the relative-change figures in the lighting bullet, the Table 7 split wording in the selection bullet, and two author questions.

# Triage: Time-Masked Transformers with Lightweight Test-Time Adaptation for Neural Speech Decoding

Round 1, 2026-12-11. 18 findings: 18 applied, 0 rejected, 0 unverified.

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | v2 Table 1 caption gives the Linderman Lab GRU as N = 1, and Sec. 4.2 finds no significant difference (notes t31, t93). A 10-seed mean 0.54 points above one run is level, not below. | Verdict sentence 1 (8.06% added); verdict.json standing at_publication "level with the best", prior_best, basis; short |
| 2 | applied | LightBeam Table 2 gives 8.36% for a bounded-cache encoder with the benchmark decoder, which is above the target's 8.18% (l1, l3, t19). | M03 state-of-the-art line and table cell now 8.08% with the LightBeam decoder; the line states that no later causal model with the benchmark decoder is below 8.18%; Verdict names the different decoder |
| 3 | applied | The cost was never measured (v1f, t85). CORP is online handwriting scored as character accuracy (f2). | Verdict: "argued to be cheaper (Sec. 3.7)"; M03: "The evidence for DietCORP is thinner"; the 403 days are now described as a difference in evidence |
| 4 | applied | The abstract's "real-time" refers to the held-out-day results with the 3-gram LM (t83). v1 itself calls the 5-gram setup offline (v1b). | The OPT-headline clause is removed from the Verdict and the claims section; the remaining point is offline replay, no closed-loop run, and the 60 GB 3-gram the authors concede |
| 5 | applied | The standard error of the difference is 0.17, so the lead is about 15 times it. v1 reports p < 0.001 (v1j). | M03 paragraph |
| 6 | applied | v1 gives 8,770 training sentences (v1k). | M03 paragraph |
| 7 | applied | Sec. 4.4 states the extended-training control (t90). v1 trains for 600 epochs (v1i). | The control is credited to the authors; the 600 against 250 epochs difference is added to the versions question |
| 8 | applied | Table 4: 10 seeds for the original model, 4 for the ablations (t92). | M06 paragraph |
| 9 | applied | The held-out-day figures are from v2 Sec. 4.3 (t42, t43). | M03: "(v2 Fig. 2A)" |
| 10 | applied | The Appendix category reads "supervised per session or not stated". | M03 usual-approach line |
| 11 | applied | LightBeam describes BIT as a noncausal encoder pretrained on 367 h of other recordings (l4). | Verdict, verdict.json today |
| 12 | applied | The 5.01% comes from the noncausal encoder with the LightBeam decoder (l6). | M07 table cell |
| 13 | applied | The organisers' lessons paper counts only through its own 8.00% model. | Appendix inclusion rule; inclusion_rule of both new audits |
| 14 | applied | LightBeam reports the masked Transformer on the '25 data without an unmasked control (l5). | Next step 3 |
| 15 | applied | 7.98% appears in neither arXiv version, but BIT attributes it to the paper (b1). | Question 2 now adds the implication for the standing |
| 16 | applied | A 10-point gap against SEMs of at most 0.72 is not undone by the 4 seeds. | Clause deleted from the claims section; seed counts kept in the table note |
| 17 | applied | Writer lessons: no "ledger", and "keyword matches" instead of "pattern match". | Appendix "Counts", "keyword matches" (the gate still finds "slot-filled") |
| 18 | applied | The benchmark baseline is bidirectional (v1l). 11.12% is the authors' own unidirectional retrain. | Verdict, verdict.json basis, M03 table note |

Gates after triage: check_review 0 FAIL, 1 WARN (read budget, 9 papers against 8); verify_quotes 132 found, 0 missing; audit_tally passes on all three audits. Body 6,880 characters.

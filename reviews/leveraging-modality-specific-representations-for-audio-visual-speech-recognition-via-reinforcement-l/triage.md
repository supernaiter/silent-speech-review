# Triage of the evaluation (15 findings)

Summary: 14 accepted, 1 partly accepted, 0 rejected.

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | Accepted | Checked the 15 prior MCE/GPD matches and 20 MMI/discriminative-training matches. Uses: Miyajima 2000 (MCE/GPD HMMs and stream weights, Abstract), Potamianos & Neti 2000 (exponents set by minimising misclassification error on held-out data, Abstract), ICSLP 2000-468 (normalised-likelihood approximation of MCE), JSALT 2000 (discriminative model combination, weights tuned to minimise held-out errors, Sec. 5.5), Yu et al. 2020 (stream integration net trained with MMI, Sec. II.A) and LF-MMI AVSR (arXiv:2001.01656). The 2007 thesis only describes GPD exponents from another study and uses them as a comparison. The [concurrent] and unresolved matches are all citations of the LF-MMI system. Recount: 8 uses, 109 of 117 with no sequence-level or error-criterion objective. | Verdict, M03 usual approach and paragraph, slots M03, extra M03, plan M03 rule, M03 audit (rule, regex, decisions, usual_approach, read_fulltext, tally), Appendix, notes m1-m6, refs (miyajima2000mce, potamianos2000stream, yu2020multimodal) |
| 2 | Accepted | Present in the .md, matched_tier, extra and audit tiers, the extra.json key and the M03 rule. | "keyword matches" in text, JSON and audit tiers; matched_tier "pattern match (unique studies, mention count)"; key renamed to pattern_match_unique_published; plan rules and audit notes cleared of "upper bound" |
| 3 | Accepted | Table 3's -15 to +5 dB average gives 18.9 to 13.2 (30.2%). Over -10 to +5 dB: 12.8 to 10.1 at 433 h and 15.2 to 12.1 at 30 h, both 21%. | Verdict (both gains, SNR range), M12 paragraph (30.2% added), en.key_result, notes t91 |
| 4 | Accepted | Kim Table 1 copies MSRL's cells, and Kim Sec. 4.1 takes speech noise from LRS3 (k6). The published M12 protocol entry is the three-seed mean ± SD (arXiv:2602.19316); its clean entry is 0.76%. | M12 state of the art (USR 2.0 three seeds; Kim scoped to 433 h, labelled as a cross-paper comparison with a copied cell), slots/extra/audit M12 SOTA, Appendix, refs haliassos2026usr2, notes c19, c20, k6 |
| 5 | Accepted | 5 prior matches for a separately trained lip reader are mention counts, and no read prior backs an absence claim. | "New is the pairing" dropped; only the authors' motivation is kept; slots M06 note revised |
| 6 | Accepted | Sec. 4.1 says mixing follows Shi et al. 2022 (t87); only pre-processing and the DEMAND mixing are deferred to the missing appendix. | Claims bullet 3 |
| 7 | Accepted | 17.6% is the 30 h Small row; 433 h Small gives 21.7%, so it is an understatement. | Merged into the "Numbers disagree" bullet |
| 8 | Accepted | Table 4 gives only labelled hours; Sec. 5.3 discloses the copied and re-run cells. | Claims bullet 1 |
| 9 | Accepted | Heckmann 2002 fuses frame-level posteriors; Yu et al. 2021 test on LRS2 only. | Verdict "posteriors", M06 "on LRS2"; slots M06 note |
| 10 | Accepted | Sec. 5.4 range 12.5-27.1% is the 433 h one. | M12 paragraph |
| 11 | Accepted | Kept matched=null and labelled each cell: "keyword matches" (M03), "mention count" (M06, M12). | slots.json fields and matched_tier |
| 12 | Accepted | arXiv:2305.09212, 2306.10563 (UniVPM) and 2306.10567 (MIR-GAN) are in the [concurrent] 23, none with RL fusion; the group has no earlier AVSR decoder in the population. | Appendix, same-group sentence |
| 13 | Accepted | arXiv:2201.02184 reports lip reading and ASR only, so it is not an AVSR decoder. | Appendix (6 of 6) and known_item_recall in all three audits |
| 14 | Accepted | Published verdict.json files carry "position". | verdict.json and <slug>.verdict.json ("position" = Verdict text) |
| 15 | Partly accepted | The margins are confirmed (Table 4, 433 h: clean 1.4 vs 1.3, music +5 dB 1.8 vs 1.7, natural +5 dB 1.9 vs 1.6). Only the clean example is quoted, to stay within the length limit. | M12 paragraph, notes t88-t90, slots M12 note, en.limitations |

Gates: check_review 0 FAIL, 1 WARN (papers read in full, from the reused append-only tables); verify_quotes 132 found, 0 missing; audit_tally passes on all three audits; banned-word scan clean (the only "pattern match" left is the matched_tier label). Body length 6,987 characters. Published tables are append-only: every published key and the tally are unchanged, and read_fulltext grows from 17 to 23 (M03), 108 to 111 (M06) and 148 to 152 (M12).

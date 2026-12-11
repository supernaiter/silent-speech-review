# Triage: LTA-L2S review, independent evaluation of 2026-12-11

Evaluator: a language model separate from the writer. Triage date: 2026-12-11. Round 1 of at most 2 for this revision.
Result: 16 findings (5 major, 11 minor); 13 applied, 2 partly applied, 1 rejected.

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | partly applied | TriVisionTalk (ICASSP 2026, doi 10.1109/ICASSP55912.2026.11463021) is closed access; Semantic Scholar lists it as closed and Crossref has no abstract, so its results passage could not be read. Whatever it reports, the target's FunASR test labels are unpublished (Secs. 3.1 and 3.4), so a later value cannot share the measure. | Verdict now says "today there is no shared measure" and cites TriVisionTalk as [later]; "still stands" removed; standing.today null with the reason in standing.basis; M03 state of the art reads "the best value on its own protocol (Table 1)", with "(Appendix)" dropped; reference meng2026trivisiontalk added; open item kept in verification_status. |
| 2 | applied | Intelligible's own paper reports an AV-HuBERT variant (notes c47); the retrain's initialization is unstated (Sec. 3.3); LTA-L2S with a random encoder scores 74.6% against 74.9% (Table 4). | Verdict sentence 2; standing.prior_best and standing.basis now qualify "new best" as holding only against baselines of unstated initialization; short rewritten; question 2 added. |
| 3 | applied | Cross-lingual encoder transfer is prior: LipSound2 for Mandarin synthesis and Intelligible's AV-HuBERT variant. The cross-system lead is not matched. | M03 verdict ahead changed to standard (review, slots, verdict.json verdicts, extra.json). |
| 4 | applied | The M02 figures were keyword mentions. A strict recount over the 28 prior studies gives HuBERT unit target 6, predicted F0 5, ASR-fine-tuned target 0. | M02 usual approach reworded; slot matched set to null; strict counts appended to the M02 audit under a slug-suffixed key and stated in the Appendix. |
| 5 | applied | CNVSRC 2023 (Secs. 2.2.1 and 2.3; notes n1, n2): the original CN-CVS has no text; the Paraformer labels were manually corrected to transcription CER below 2%. The missing figure is the FunASR labels' CER against those transcripts. | M11 verdict behind changed to not_reported; state of the art cites CNVSRC; next-step and question items ask for that figure; reference chen2024cnvsrc added. |
| 6 | partly applied | NaturalL2S (arXiv 2502.12002, prior) pairs frozen AV-HuBERT features with a video F0 predictor (notes r1, r2). It is named in M06 as the same group's earlier design. It is not added to M03, because its setting is not cross-lingual. LightL2S is not mentioned, so it needs no label. | M06 usual approach; reference liang2025naturall2s; Appendix M06 read list. |
| 7 | applied | Zinonos Sec. 5.3: 1,333 hours of English against 65 hours of Mandarin; at matched hours the monolingual model wins (notes c48, c49). | M03 state of the art. |
| 8 | applied | The 342 prior studies give from scratch 43, English or cross-lingual 31 and AV-HuBERT 24, so no design exceeds 13%. | M03 usual approach reads "no encoder design dominates"; slot choice "No dominant design". |
| 9 | rejected (unverified) | The CN-CVS dataset paper (ICASSP 2023, doi 10.1109/ICASSP49357.2023.10095796) could not be read. Whether it reports baselines on this split remains unknown, so the standing note cannot name a metric for it. | Kept as an open item in verification_status. |
| 10 | applied | The re-transcription is in Sec. 3.1, and TER via g2pM is in Sec. 3.4 (notes t95). | Verdict, M11 usual approach, standing.basis. |
| 11 | applied | Sec. 4.3 calls the HuBERT comparator the one "frequently used in English L2S tasks" (notes t94), so pretraining language is confounded alongside text supervision. | M02 closing paragraph. |
| 12 | applied | The M07 cell carried content that belonged to another slot. | slots M07 choice "No lexicon or LM". |
| 13 | applied | Zero repeated-run studies rests on one keyword expression. | Appendix M12 calls it a bound from a narrow expression; slot note "No repeats reported". |
| 14 | applied | LipSound2 Sec. V-A.3 names tone as the obstacle for Mandarin synthesis (notes l7). | Claims section, "A nascent field" item. |
| 15 | applied | verification_status in extra.json held a process note. | extra.json verification_status rewritten. |
| 16 | applied | The body was at the cap. | Body trimmed to 6,907 characters. |

Reruns after triage: render, build_refs, fill_row and the row patch, then check_review (0 FAIL, 1 WARN on the read budget, body 6,907 characters, 15 references, 1 later); verify_quotes; audit_tally on all five audits; claims.md and compact.md rebuilt. The snapshot was not rerun.

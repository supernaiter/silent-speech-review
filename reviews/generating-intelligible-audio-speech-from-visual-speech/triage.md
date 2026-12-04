# Triage of the evaluation (2026-12-04)

22 findings: 22 applied, 0 rejected, 0 unverified. Verdicts unchanged (M06, M08, M12 standard); the M06 reason and the M08 usual-approach count changed.

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Kaburagi 1998 Sec. 3, Fig. 2: "Phoneme classification using feature subspace" restricts the database search; Hueber 2008 Abstract and Hueber 2010 Sec. 1: an HMM visual phone decoder drives unit selection. No prior has a trained classifier output the entry itself. | Verdict sentence 2; M06 Usual approach and closing; Appendix M06 (gated 2, direct 0); M06 audit inclusion rule and counts; slots M06 note; notes a3, h1, h2 |
| 2 | applied | REG is described only as "the regression only approach" (Sec. VI-C); only REG F against CLA F (77.3 against 84.5) shares context and excitation (Table VIII). | Verdict sentence 4; verdict.short; M06 paragraph (44.3-point claim removed); third outrun bullet |
| 3 | applied | Le Cornu 2015 Sec. 5.2: preliminary tests chose unvoiced excitation; 216 Hz is the monotone option of Sec. 2.1. | M08 closing paragraph (leak sentence replaced); notes p11 |
| 4 | applied | Kefalas Table IV/VII: 4.07, 0.468 and 16.05 are the "End-to-end WGAN (2022) [20]" rows; own best 4.54 and 17.08; best ESTOI 0.535 (Lip2Wav); split s1, s2, s4, s29 (Michelsanti Sec. 2.1). | M06 and M12 State of the art (Mira et al. cited, re-scored by Kefalas); slots sota; audits state_of_the_art; notes k4, k5, k6; refs mira2023endtoend |
| 5 | applied | Crossref: TASLP 32 (2024), 2255-2268. | Text "Kefalas et al. (2024)", key kefalas2024large, refs pages; open item removed |
| 6 | applied | The population list holds 91 exclusions with reasons and 8 concurrent studies. | M06 audit population_decisions (prior groups, concurrent pids, excluded map, named-by-citation study); M08 and M12 entries carry concurrent_pids and point to it; Appendix sentence |
| 7 | applied | Published tables merge Hueber 2007/2008/2010 and Bocquelet 2015/2016; Bocquelet 2015 is the pilot of the 2016 synthesizer; Hueber 2010 is the journal version of the 2007-2008 system and uses a training prosody template (Abstract). Population 23 becomes 20: M06 16/4, M08 8/8/1/3 (tie), M12 16/2/13. | Verdict; all three component sections; Appendix; slots n/matched; audits; extra.json; notes h3 |
| 8 | applied | Banned wording in matched_tier. | slots.json tiers now "slot-filled (no topic table)" |
| 9 | applied | Wording in copied audit keys. | All three audit copies: "redrawn" to "re-dated", "outside the wiki"/"not indexed" to "absent from the ledger", "index" to "ledger", "single runs"/"one run" to "no repeated training"; key renamed to cited_named_by_citation_direct; values unchanged |
| 10 | applied | Sec. VI-C.2 (category size and word duration), Sec. VI-C.1 (latency about half the window; VSR concession). | Letters bullet removed from outrun list; latency bullet credits Sec. VI-C.1 and keeps only the dropped qualifier; M12 credits the VSR concession; notes t86 |
| 11 | applied | Sec. VI-B.1: 0.263, 0.169, 0.201, 0.200. | M06 paragraph: static 0.169-0.263 (Section VI-B.1); notes t88 |
| 12 | applied | Sec. I quote; target reference [4] is Gonzalez et al. 2015 (UK Speech). | M06 closing quotes the authors; inventory count now four after merge; Appendix and audit name Gonzalez 2015 by citation, not counted; notes t89 |
| 13 | applied | Michelsanti Table 3: vid2voc-M-VSR 0.455 / 0.227. | M08 State of the art; audit; notes m5 |
| 14 | applied | Le Cornu 2015 Table 5: 48.6 against 40.0, 37.5 against 26.9. | M08 Usual approach; notes p9, p10 |
| 15 | applied | Sec. IV-B: 4-fold cross-validation of training data; Abstract: "optimised through objective tests". | Verdict last sentence; second outrun bullet; notes t87 |
| 16 | applied | 32 listeners times 3 sentences; item identities not stated. | M12 paragraph: "96 sentence presentations pooled over both speakers" |
| 17 | applied | Sec. VII lower-case "intelligible". | First outrun bullet |
| 18 | applied | Process notes in References. | refs.json notes for target and Kefalas replaced; version kept in extra.json cited_versions |
| 19 | applied | Sessions not reported in the target. | en.json session field |
| 20 | applied | Crossref pages. | refs Diener 2420-2424, Le Cornu 2015 3355-3359, Kefalas 2255-2268 |
| 21 | applied | M06 and M08 counts are one class per study; 0.17 belongs to the reused 144-study table. | Appendix labels "classified design counts" and "pattern match, mentions included"; M08 recall labelled; verification_status item 1 rewritten |
| 22 | applied | Typo. | M08 paragraph rewritten |

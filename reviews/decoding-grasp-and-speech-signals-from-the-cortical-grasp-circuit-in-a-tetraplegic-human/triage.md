# Triage of the evaluation (2026-12-10)

Backup of the pre-triage state: work-aux/<slug>/pre-triage-2026-12-10/.

| # | Decision | Evidence / reason | Where applied |
|---|---|---|---|
| H1 | applied | Zhang et al. 2017 (Neuron, PMC5572762, read in full from PMC BioC) reports AIP single neurons tuned to spoken words and classifies only the eight movement conditions; it is the nearest single-neuron precedent. | refs.json (zhang2017partially); notes z1, z2; M05 audit decision and read_outside_collection; Verdict, M05 body, Appendix |
| H2 | applied | Angrick 2021 shafts are frontal, lateral and temporal macro contacts (c17); Proix lists grid, depth and strip arrays (c18). The boundary is now microelectrodes (7 priors, none parietal). | Verdict, M05 usual approach and body, Appendix design counts, M05 audit design_counts, slots M05 n 28, refs angrick2021real |
| M1 | applied | Martin 2017 thesis reclassified as imagined; all 39 priors have source text; two theses left unclassified. Counts now either 13, neither 24, unclassified 2, summing to 39. | M12 audit prior_tally, M12 usual approach, Appendix, slots M12 n 24, extra.json |
| M2 | applied | standing.task narrowed to SMG or posterior parietal single-neuron classification; Verdict "first" points to the Appendix; Stavisky comparison stated as level after chance correction. | verdict.json standing, Verdict sentence 1 |
| M3 | applied | The M12 section names the Conclusion's implant-site proposal as the claim undone and keeps the Results claim; the 2024 study is framed as removing sound rather than adding a control. | M12 body, M12 state of the art, Verdict sentence 3 |
| M4 | applied | S1 (119 ± 48 units, t8) does not significantly decode words, which answers unit count; PMv (12 ± 9) is a caveat; "no better than shuffled" replaced by "does not significantly decode". | M05 body |
| M5 | applied | `ahead` is limited to a first demonstration at microelectrode resolution; the resolution boundary and the surface-grid parietal precedents (Leuthardt, Makin) are stated in the Appendix. | Verdict, M05 body, Appendix, M05 audit inclusion_rule |
| M6 | applied | Row en fields filled: speaker, session, mode, task, vocabulary, key_result, limitations. | fill_row --en (row.json, <slug>.json) |
| L1 | applied | Claim table rebuilt and mapped row by row; row 19 carries the full t31 sentence; Appendix rows point to the audits; a row for the five-unit versus three-unit code check (t56) added; no quote repeated. | claims.md |
| L2 | applied | Synonym search rerun (supramarginal, SMG, PPC, inferior parietal, intraparietal, AIP, angular gyrus, BA 40 near a speech term): 427 records, 157 dated 2021 or earlier, 25 undated, none decoding speech from parietal microelectrodes. | M05 audit fulltext_tally, Appendix |
| L3 | applied | Known-item recall recomputed against the keyword matches alone (4 of 4). | M05 audit known_item_recall, Appendix |
| L4 | partly applied | The values are labelled as journal Fig. 4C; the bioRxiv v1 full text returned 403, so v1 values could not be checked. | Verdict, extra.json verification_status, row key_result |
| L5 | applied | Tankus 2012 has source text; the "lacking text" entry is removed (all 39 have text). | Appendix, pop39 |
| L6 | applied | M12 state of the art framed as nearest later result on a different condition; the table cell stays "–"; the speaking-versus-listening comparison of Stavisky is named outside the design. | M12 body, M12 audit state_of_the_art and inclusion_rule, Appendix |
| L7 | applied | "folders" replaced by "records" in slug-suffixed audit values; published keys left unchanged. | M05 audit decision_counts_records |
| L8 | applied | plan.json key "unchanged" renamed to "inherited". | <slug>.plan.json |
| L9 | applied | Stavisky's 11 classes stated as 10 words and silence (c16). | Verdict, verdict.json prior_best |
| L10 | applied | Search bound stated as "dated 2021 or earlier"; 2021 hits checked individually against the 2021-05 cut. | Appendix, M05 audit |
| L11 | partly applied | Shuffle wording fixed and the "(of 39)" moved out of the table cells; M05 state-of-the-art cell drops "offline"; the short verdict now gives both accuracies. Other rendering details are left to the shared renderer. | slots.json, verdict.json short |

Accepted: 17 applied, 2 partly applied, 0 rejected.

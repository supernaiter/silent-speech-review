# Triage of evaluator findings

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | §IV.B: cross-entropy "based on the proposed CNN architecture" (t42); raw-EEG comparison only in Supplementary Fig. S2 (t43); batch 500 vs 180 (t44, p7) | Verdict; M06 paragraph 3; verdict.json; slots M06 note |
| 2 | applied | §III.E: one-way ANOVA with post-hoc paired t-tests, Bonferroni (t45); text p < 0.001 is the omnibus test | Claims bullet removed; slots M12 note |
| 3 | applied (option b) | M12 audit known-item recall 0.33, target missed; one same-lab prior | slots M12 n and matched null; M12 usual approach rewritten; Appendix M12; audit and extra.json notes |
| 4 | applied | LipLearner §5.2: 98.75% with 5 shots, 30 commands (r2); Jeon abstract: participant-specific metric learning, new words only (r3) | M03 state of the art; slots M03 sota; refs su2023liplearner (Crossref-checked DOI) |
| 5 | applied | M03 audit note: no any-signal enrollment study prior (earliest 2021-11) | M03 usual approach; verdict branch stated; Appendix M03; audit appended keys |
| 6 | applied | Table V: 17.54 vs 44.50 (t10) | M03 paragraph 3 |
| 7 | applied | [8] §1: competition held with the 9th Winter Conference on BCI 2021 (c5); §2.3.4 allows N-fold CV over all data (c4). The result falls in the [concurrent] window (2021), not prior | M12 state of the art and usual approach; slot sota; appended audit key timing "concurrent"; refs note |
| 8 | applied | Table III Track 3 Coretto et al. 37.24 (t6) | Claim quote completed and lower-cased; Track 3 margins noted; verdict.json "near chance on the Coretto words" |
| 9 | applied | Biswas and Sinha not read; 41% only via [4] Table 1 (s4) | M06 state of the art names DDA 34% as best later read, 41% labelled as tabulated; slots and audit metric |
| 10 | applied | Cooney: three CNNs, EEGNet best 24.90% (q3); Table III credits Cooney et al. 18.89 (t5) | Verdict clause removed; M12 paragraph 3 |
| 11 | applied | §V "more than 22.94% ... over baseline methods" matches no Table III difference | Claims bullet |
| 12 | applied | Inference covers the ± conclusion | Claims bullet; verdict.json |
| 13 | applied | Process wording in md, slots notes, audit (own table and appended keys), extra.json | All listed places; published-table fields left unchanged |
| 14 | applied (session left "Not stated") | §III.D per-subject CV; §III.E six Spanish words; Track 3 five classes | row en via fill_row --en |
| 15 | applied | [8]: hello, help me, stop, thank you, yes; chance inferred | M12 state of the art |
| 16 | partly applied | Role labels sit in the reused published tables (append-only) | Own reads recorded under slug-suffixed audit keys; extra.json lists own reads and published-table reads separately; papers_read_in_full updated; open item added |

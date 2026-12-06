# Triage of the evaluation

19 findings: 18 applied, 1 rejected, 0 unverified.

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| H1 | applied | Vanegas, Tanaka, Tokuda, Kitamura (ICSLP 1998) compares 5×5, 10×5 and 20×5 subsampling blocks on Tulips1, leave-one-subject-out, and reads block size as spatial resolution (Sec. 4.1, 4.2); it is a distinct earlier paper of the 2000 article's group. | Verdict, M05 usual approach (2 of 134, 132 fixed), claims bullet, 13-components M05 count (132), Appendix, extra.json, new M05 topic keys, new reference; ROI-size review gap noted in verification_status. |
| H2 | applied | The SPIE 2014 paper runs no down-sampling experiment and restates the target, its reference 9 (Sec. 1). | M05 evidence now calls it a restatement; Appendix [concurrent] resolution comparison 1; new M05 classification lists it as a restatement; its "couple of hundred pixels" sentence moved to the common-practice bullet. |
| M1 | applied | Five folds of 42 lines need 210 of 108 lines (§3), so test sets overlap; the authors' fold caveats are in §3 and §4. | M12 paragraph credits §3 and §4 first, states the overlap (inference); first question reworded. |
| M2 | applied | The recorded usual approach names both partitions. | M12 table cell "Both partitions named (SI 56, SD 34 mentions)"; reason added to the M12 verdict. |
| M3 | applied | §5 cites two experiments for the practice; the high-definition count matches literal terms only. | Common-practice bullet credits §5 and the companion paper's sentence, labels 5 of 134 as a mention count of high-definition terms, and restates the conclusion. |
| M4 | applied | The lip-pixel count comes from a narrow phrase pattern; the recall figure belongs to the topic's published seed set. | "match the lip-pixel pattern (pattern match, mention count)", "no independent test in lip pixels"; recall labelled as the published seed set. |
| M5 | applied | §2 shows full-resolution AAM fitting, not perfect tracking; the threshold claim rests on Figs. 6–7. | Verdict and claims bullet: "full-resolution tracking"; threshold grounded on Figs. 6–7, Table 4 backs T1 but barely T2. |
| L1 | applied | Two verification items described handling rather than open items. | Replaced by open calculations and the ROI-size count gap. |
| L2 | applied | Entry t1 condition carried a remark about our checking; some entries lacked value and condition fields. | t1 condition restated with the Appendix count; empty strings for missing fields. |
| L3 | applied | New population descriptions carried procedural clauses. | New keys describe the population by content only; earlier entries untouched. |
| L4 | applied | Noda et al. and the SPIE paper are [concurrent]. | New entries carry timing "concurrent" and are marked as deciding comparisons, not prior work; SPIE entry now quotes its practice sentence. |
| L5 | applied | LiteVSR first public 2023-12, ICASSP 2024. | M05 state of the art "first public 2023-12"; new state-of-the-art note gives both. |
| L6 | applied | SyncVSR appeared at Interspeech 2024 (pp. 867–871); LRW has 500 words (Sec. 3). | M12 state-of-the-art line and table cell add 500 words and visual only; reference updated with venue and DOI. Held-out status of LRW test speakers is not stated in the source and was left out. |
| L7 | applied | Table 2 lists 18 resolutions including the original. | "17 down-sampled copies"; table cell "18 resolutions". |
| L8 | applied | Vanegas 2000 values follow location-normalised training; Tulips1 94.8% against 92.7% (Sec. 3.2). | M05 usual approach. |
| L9 | applied | 43.15 against 47.91 is about 10% relative; word-level effect not prominent (Sec. 4). | M05 evidence. |
| L10 | applied | The target cites Bowden et al. (SPIE 8546, 2012; SPIE 8901, 2013) and Lan et al. (ICME 2012) for practice and robustness. | Appendix M05 line naming them as cited same-group works absent from the population; new M05 classification. |
| L11 | rejected | Human image-size studies are perception work outside the decoder population; the optional clause adds no count and the body is at its limit. | None. |
| L12 | applied | Body at limit. | Repeated M05 verdict sentence, deep-model crop sentence and one question shortened or removed; body 6,997 characters. |

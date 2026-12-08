# Triage of the evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | applied | Recomputed from Table 2: unpaired t-tests give t = 2.50 / 2.55 / 2.56, p = 0.031 / 0.029 / 0.028, matching the paper's "paired" values; paired gives p = 0.019 (units), 0.076 (ECoG), 0.100 (LFP); against each subject's best single scale p = 0.23; between-group one-way ANOVA F = 2.81, p = 0.0244 | Verdict, M06, Questions, verdict.json, verification_status |
| 2 | applied in part | Tankus: beep-cued repeated utterances, speech-onset bins, 606 units pooled across 11 patients, sites in rAC/MOF and STG (target Discussion); the sentence "no electrode was placed in the primary or pre-motor cortex" was not found in the source text, so sites are named instead | Verdict, M05, slots M05, M05 audit metric |
| 3 | applied | Stavisky Fig. 1C: "nine different syllables, or silence"; no single-scale accuracy reported; Willett 2023 fuses threshold crossings and spike band power, so it is the M06 state of the art under the rule (23.8% WER, 125,000 words, language model) | M06, slots M06, M06 audit, extra.json |
| 4 | applied | Published table state of the art (MEG, training-set-only selection, 85.8% vs 62.1%, binary) given with conditions; Yoshimura kept as the yardstick | M12, slots M12, M12 audit suffixed key, refs |
| 5 | applied | "term search" replaced by "keyword matches"; matched_tier and JSON tier set to "pattern match"; "folders", the lower-bound sentence, source-text clauses and "Versions merged by title" removed; script-generated count keys in the new table keep their names | Appendix, slots, extra.json, audits |
| 6 | applied | One quantity, one value: "one signal scale" is 19 of 19 | slots M06 matched 19, M06 audit n 19, text |
| 7 | applied | doi-10.3389-fnins.2018.00221 holds the same article (published M05 population P22) | refs.json, extra.json |
| 8 | applied | Population entries carry their ids (P01–P19) and decisions point to the published decision set cut at 2017-10; later papers given role "sota" (allowed roles are target, sota, prior) | M06 audit |
| 9 | applied | F(4,45) = 2.5 gives p = 0.056; estimate changed to 110–220 if independent; "fill the cap" dropped | M12 |
| 10 | applied | Authors' own sentence credited; gain per subject over best single scale: +14, +22, +18, +2.3, −8, −6; S3 and S6 give 36 of 42.3 | Claims section |
| 11 | applied | Tankus counted for its unit subset chosen on separate auditory-control trials; rule met by 3 without it | M12 text, Appendix, M12 audit |
| 12 | applied | Clause added on why the population is intracranial; short verdict now "new among intracranial speech decoders" | Appendix, verdict.json, audits |
| 13 | applied | Claim was already scoped to vowels with ECoG; Bansal described by its title | M06 |
| 14 | applied | "matching the target's steadier LFP and ECoG" cut; M05 now "high-band power" | M05, M06 |
| 15 | applied | Results text and Fig. 4 say right; Tables 1–2 and the MNI list fit left | Claims section, notes t94 |
| 16 | applied | Mispronunciation exclusion (Methods) explains 45 trials; threshold computed for 50 | Claims section |
| 17 | applied | "in three subjects" clause dropped; "uncorrected, as they state" | M06 |
| 18 | applied | Clause dropped from the Verdict | Verdict |
| 19 | applied | Brumberg stored the wideband signal; wording now "decoded spikes only" | M05 |
| 20 | applied | Blakely listed as high-resolution grid (title), micro-ECoG count 1 | Appendix |
| 21 | applied | Concurrent names corrected with ids; date note for pmc-6433278-hdecog under suffixed keys | M05 and M12 audits |
| 22 | applied in part | Today's best on the same penetrating arrays is given under M06 (sentence-level, WER); no later five-vowel result is claimed | M06 |
| 23 | applied | Majima et al. 2014 named and cited | Appendix M12, refs, audits |
| 24 | applied | Leading "[later];" removed from reference notes | refs.json |
| 25 | applied | Matthews thesis uses participant ER data, as do Guenther 2009 and Brumberg 2011 | Appendix M05, M05 audit |

Counts: 23 applied, 2 applied in part, 0 rejected.

# Triage of the evaluation: Oken et al. 2014

Findings: 18. Accepted 15, partly accepted 3, rejected 0.

| No | Severity | Decision | Reason and change |
|---|---|---|---|
| 1 | High | Accepted | The published table's state of the art (Jude 2026, 110 characters per minute, intracortical, 5-gram model) is in the declared setting. Checked in its text: participant T18 has spinal cord injury, and T17 (ALS) reached 47. The M07 state of the art now uses the table's value with its conditions. Metzger 2022 is added for a LIS-type user (29.4 characters per minute, 6.13% CER, pontine stroke; checked in its text). Speier 2017 is kept as the non-invasive line, labelled "selections per minute", which is its Table 3 unit. The slots, audit and extra.json now match. |
| 2 | High | Partly accepted | Ryan 2011 does say "predictive spellers have been used in-home with ALS patients", but that sentence cites no source. The abstracts of Sellers 2010 and Vaughan 2006 describe home BCI use (one ALS user over 2.5 years, and home prototypes) without stating any language assistance. Both are added to the population as "none found or stated", so the count of language-assisted spellers with an LIS or ALS user stays at 1 of 18. The contribution claim is narrowed from "a home cohort" to cohort size, and the Verdict cites Sellers 2010 for earlier home use. The M13 field, verdict.short and the Appendix note on Ryan's statement are updated. |
| 3 | Medium | Accepted | The Table 2 footnote covers AUC and total error only. The correct-characters ranges include 0.0 at levels 2 and 3. The sentence is reworded as the evaluator proposed, and a question about the denominator is added. |
| 4 | Medium | Accepted | The Table 2 footnote says every level pools several sessions of the same participant, so the AUC comparison does not follow. The bullet is deleted, and the weighting question moves to Questions for the authors. |
| 5 | Medium | Accepted | Refs 51 and 52 of Speier 2016 are the same authors in the same year with identical Table 1 rows (6 subjects, offline, 55.3 ITR), so they are merged as one experiment and the counts propagated. The "7 further ... go uncited" sentence is replaced by "Speier et al., first public two years earlier, goes uncited". |
| 6 | Medium | Accepted | Orhan 2012's reference list names Orhan 2011 (EMBC) and Hild 2011 (ACL demonstration). Orhan 2011 was read (PMC3775645): an offline test against a 0-gram (EEG-only) model in two healthy subjects. Both are added as same-group priors, giving 10 fusion studies and 8 offline comparisons. M12 now cites the group's own 2011 test in place of the [concurrent] Orhan 2013 sentence. |
| 7 | Medium | Partly accepted | Speier 2016 Section 1 names Volosyak 2009 (letter-frequency layout) and Höhne 2011 (T9 prediction; read, PMC3163907), and both are added. Hex-o-Spell stays unclassified: neither the target nor any text checked here describes its language use. The wording is now "fusion was published at least 10 times before". Fusion (10) still outnumbers word-level assistance (7). |
| 8 | Medium | Accepted | Changed to "4 online, including a counterbalanced test". |
| 9 | Medium | Accepted | The target's functional definition of LIS is stated in the Verdict and the Appendix. LIS and ALS users are counted together in the audits, and "none fully locked in" is dropped. |
| 10 | Medium | Partly accepted | The basis is now stated: 12 of 18, of which 3 were read and 9 come from Table 1 of Speier 2016. The verdict names Ryan 2011 (online) and Orhan 2011 (offline). The tier label keeps the word "confirmed" because the slot tier vocabulary is fixed, but it now carries the read and Table 1 split. |
| 11 | Low | Accepted | The Abstract quote is removed. The rebuttal now targets the Introduction and the Discussion. |
| 12 | Low | Accepted | Changed to "(refs 26, 30)". |
| 13 | Low | Accepted | verdict.short now reads "M07 standard: 10 earlier spellers fused an n-gram model, the group's 2012 RSVP Keyboard among them; M12 behind: no condition without the language model; new is the size of the LIS cohort." |
| 14 | Low | Accepted | Slot n is now 33 (M07) and 18 (M12). The M04 field is "P300 matrix; RSVP in the group's prototype". The M13 field is "Home use by single ALS users in prior work". |
| 15 | Low | Accepted | The audit note now gives 18 language-assisted spellers. The online metric says "five ALS patients". The M12 candidate notes subject C with selected channels. |
| 16 | Low | Accepted | The coverage labels in the Appendix, extra.json, the row JSON and the audit design counts are replaced by data: study names, "study records", and plain design labels. Coverage notes moved to verification_status. |
| 17 | Low | Accepted | The LIUM-AVS corpus is excluded as a corpus, so the term search now has 5 included and 34 excluded, and the population has 33 after all changes. |
| 18 | Low | Accepted | The label is now "The Abstract's Conclusions". Mainsah 2015 was read (PMC4631027). It ran dynamic stopping with and without a language model online, in randomised order, in ten ALS participants, and found no significant difference (76.39% against 75.40% accuracy). It is now the M12 state of the art. Speier 2017 offline is kept as a candidate. |

## Counts after triage

- **M07:** 33 prior spelling studies.
  - n-gram fusion 10; word completion, prediction or dictionary 7; letter-frequency layout 1; switch scanning 1; recognizer language model or lexicon 2; none found or stated 7; unclassified 5.
  - Language-assisted BCI spellers: 18. Of these, 1 reports an LIS or ALS user.
- **M12:** 18 prior language-assisted BCI spellers.
  - A comparison without the language model is reported by 12 (4 online, 8 offline). None by 4. Unclassified 2.
  - 5 of the 18 were read.
- **Verdicts:** M07 standard; M12 behind; all other slots standard.

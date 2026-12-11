# Triage: A Parallel Ultra-Low Power Silent Speech Interface based on a Wearable, Fully-dry EMG Neckband

| # | Decision | Evidence | Where applied |
|---|---|---|---|
| 1 | accept in part | Wang et al. 2021 uses a tattoo-like working and reference electrode on every channel ("channel includes one reference electrode and one working", Results) and reports 92.64% on 110 silent words with tenfold cross-validation. The one-subject reading rests on a sentence from the running test, not the main dataset, so the review does not state a subject count for it. | Verdict sentence 1 and `standing.prior_best` now lead with Wang 2021; AlterEgo, Liu and Raugas kept; `basis` notes vocabularies up to 14 times larger. |
| 2 | accept | Liu 2020: "ultrathin dry electrodes instead of wet" gel, with a reference electrode in the patch (Results). AlterEgo describes "passive dry Ag/AgCl electrodes" but reports results with paste electrodes. Kapur et al. 2020 (PMLR 116) uses "pre-gelled Ag/AgCl surface electrodes" on 15 silent sentences, so it is a population member. | M05 claim narrowed to the first reported results from a worn object dry throughout (first demonstration); dry patches cited as earlier; population 24 (attached 20, test trials from training 15, no power figure 22); `short`, slots, audits and row text updated; Kapur 2020 added to references. |
| 3 | accept | Wording overstated the pooled split and the 2005 comparison. | M12 paragraph: "does not test repositioning"; "a relative loss the size of 2005's, with different sensors and words". |
| 4 | accept | Wand and Schultz 2011 onward are continuous recognizers, excluded by the closed-set rule. | M12 Appendix line and audit note. |
| 5 | accept | § II-C places only the prompt script on the laptop; § II-E names scikit-learn. Wu 2024 Table 1: maximum recording channels 64, 13 used; 46 mW is a board specification. | Verdict sentence 4, M13 usual approach and paragraph; M13 audit; slot cell "offline decoding". |
| 6 | accept | SilentWear arXiv 2603 falls within six months; Tang 2025 reports 96% on 10 words with silver-paste electrodes. | Verdict sentence 1 adds Tang 2025 [concurrent]; table cells for M05, M12, M13 labelled [concurrent]; `standing.today`. |
| 7 | accept | The evaluator counted about 7,030 characters without the arithmetic markers, above the limit. | Cuts in Verdict, M05, M12, claims and next-steps sections; body now 6,809 characters by the gate count. |
| 8 | accept in part | Crossref gives pages 331-336 for Maier-Hein 2005 and 402-406 for Wu 2024. The proceedings title of Wu 2024 drops "a", but the paper's own first page reads "with a Necklace Form Factor"; the paper's title is kept. | Page ranges added in refs.json. |
| 9 | accept | § I: epidermal devices' "integration with compact and ultra-low-power readout electronics is still not demonstrated". | Quoted and credited in the M05 paragraph. |

Counts: 7 accepted, 2 accepted in part, 0 rejected.

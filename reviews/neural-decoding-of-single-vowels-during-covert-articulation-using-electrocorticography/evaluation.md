# Evaluator: a language model separate from the writer

Target: Ikeda et al., "Neural decoding of single vowels during covert articulation using electrocorticography", Front. Hum. Neurosci. 8:125, 2014 (doi:10.3389/fnhum.2014.00125). Evaluated 2026-11-30.

Version check: the wiki source (papers/pmc-3945950-covertvowel/source, PMC JATS) is the published article. I checked it against the Frontiers publisher PDF (13 pages, sha256 48b66588…d344ded, fetched 2026-11-30, not stored in outputs). Both have the same Tables 1–5 and reference list, including the wrong DaSalla DOI. I read Figure 1 and Figure 4 (high gamma) from the PDF images.

## Claim checks

| # | Claim (review location) | Where checked | Result | Note |
|---|---|---|---|---|
| 1 | 4 subjects, 90 trials (30 per vowel), 3 vowels, 200 ms cue + 1100 ms blank, window starts 300 ms into the blank (M04) | Sec. 2.1, 2.2, 2.4 | correct | |
| 2 | 170 analysed electrodes (M12, M05) | Fig. 1 of the publisher PDF | correct (inference) | Analysed electrodes are numbered 1–36, 1–44, 1–60 and 1–30, which sums to 170. The text gives no count. |
| 3 | 9 significant results in high gamma, 42.2–46.7%; 7 of the 9 at 42.2% (M12) | Table 3, Fig. 4 | correct | The 7 at 42.2% are S1 e16 and e24, S2 e43, S3 e59, and S4 e2, e8 and e18. Fig. 4 colours agree for S1 and S2. |
| 4 | 22 significant results overall | Tables 3 and 5 | correct | 9 high gamma + 1 theta + 2 alpha + 10 beta = 22. |
| 5 | About 680 tests, about 34 expected false positives, 8.5 per band (inference) | Sec. 2.5 | correct (inference) | Under the exact binomial, the per-test size at the 38/90 cut is 0.049, so about 33 are expected. The conclusion does not change. |
| 6 | 38 of 90 is the lowest passing count | Sec. 2.5 normal approximation, c = 1/3 | correct | With the normal approximation, 37/90 gives p = 0.059 and 38/90 gives p = 0.037. Using c = 1/3 reproduces Table 4's p = 0.09 at 40.0%. |
| 7 | Broca's area: five electrodes in two subjects, best 40.0% with p 0.09 | Table 4 | correct | |
| 8 | Beta: S4 e26 (Broca's area) reaches 55.6%, the best in the paper; amygdala 47.8% and anterior hippocampus 50.0% | Table 5 | correct | The amygdala and hippocampus are indeed not discussed in Sec. 4. Posterior hippocampus (44.4%) is also significant and not mentioned. |
| 9 | "The maps do not separate from false positives" (Verdict) | Table 5 and the Sec. 2.5 null | wrong as stated | See Finding 2: one result survives family-wise correction over 680 tests. |
| 10 | Leuthardt 2011 screens covert isolated vowels against rest | Leuthardt Sec. 2.3, Sec. 3 | correct | Patients 3 and 4 covertly produced 'oo', 'ah', 'eh' and 'ee' or rested. Imagined phoneme vs rest was used for control. The screening used r², not cross-validated classification. Patients 1–3 also did overt screening of the same phonemes. |
| 11 | No cross-validated classification among covert isolated vowels in 0 of 7 priors | Leuthardt, Pei Sec. 2.1/3.1; DaSalla is EEG | correct | Pei's covert vowels are embedded in words. Leuthardt has no cross-validated classifier. DaSalla is correctly treated as a cross-signal precedent. |
| 12 | Pei: Broca's area in the overt tasks; covert tasks give small temporal and frontal foci | Pei Sec. 3.2 | correct | |
| 13 | Pei 37.5% for four covert vowel classes, 25% chance | Pei Sec. 3.1 | correct | The comparison method is not like-for-like (Finding 8). |
| 14 | Tankus: FDR over units and vowels; five overt vowels at 93%; 11 patients | Tankus Methods, Results | correct | |
| 15 | Brumberg: Bonferroni-corrected binomial tests | Brumberg Statistical analysis | correct | The correction is over 38 phoneme classes, not over electrodes. |
| 16 | 3 of 7 correct and 4 of 7 do not (Brumberg, Tankus, Matthews / Guenther, Kellis, Leuthardt, Pei), labelled "(pattern match)" | audit prior_tally, pop_tally.json, Matthews thesis p. 111–112, Guenther 2009 Methods | label wrong; Matthews classification doubtful | See Findings 1 and 4. |
| 17 | Population of 7 before 2013-09 and the concurrent dating | audit population, Crossref | mostly correct | Mugler 2014 (2014-05), Martin 2014 (2014-05) and Bouchard 2014 (2014-09) are correctly concurrent with a 2014-03 target, and none is used as a prior. Blakely 2008 is missing (Finding 10). |
| 18 | Zhao 2026 [later]: median 80.4%, chance 16.7%, nine participants, ResNet-34, BH electrode selection, shuffled-label chance | Zhao Abstract, Methods | number correct; condition incomplete | The 16.7% chance holds only for S1–S5 (six classes). S6–S9 had eight classes (12.5%). The [later] tag is right (Crossref 2026-09-29). |
| 19 | Target sits 8.9 to 13.4 points above chance; "2026 decoder 63.7 points with twice the classes" | arithmetic | partly wrong | "Twice the classes" does not hold for four of the nine participants, and the protocols differ (Finding 6). |
| 20 | The target's reference list gives DaSalla 2009 the DOI of Crone 1998 | PMC text and publisher PDF, References | correct | |
| 21 | DOIs of refs [1]–[7] | Crossref API | correct | Titles, venues, volumes and pages match. |
| 22 | The authors concede there is no control condition, that the window being free of visual information is assumed, and that a within-subject test is needed | Sec. 5 | correct and credited | |
| 23 | The authors credit EEG vowel imagery and claim only localization | Sec. 1 | correct | The authors also credit Leuthardt 2011 as prior ECoG vowel identification (Finding 9). |

## Findings

**1. Major. Location: M12 section ("Verdict: behind the best comparable work, not the typical prior"), Verdict paragraph, 13-component table row M12, slots.json M12.**

The problem: the verdict is measured against the best prior only, and the review says so itself. By the review's own tally, the usual approach at the target's time is uncorrected per-site thresholds (4 of 7), which is what the target does. The rule also requires at least 3 comparable earlier papers in the same setting, and that requirement is met only on paper.

Evidence:
- **All three ECoG priors are uncorrected.** Kellis 2010, Leuthardt 2011 (p<0.001 r² cutoff, Fig. 6 caption) and Pei 2011 (bootstrap at the best location) all use uncorrected thresholds.
- **The three "corrected" priors are microelectrode or single-unit studies.**
  - Brumberg 2011 applies Bonferroni over 38 phoneme classes from a two-channel neurotrophic electrode. Its multiplicity is over classes, not over electrodes.
  - Matthews 2012 (thesis, p. 111) adjusts "for multiple testings for each neural unit" when testing each unit against noise. Its 13 of 56 units pass at p<0.05 with no correction across units.
  - Matthews also uses participant ER, the same participant as Brumberg 2011 and Guenther 2009.
- **Without Matthews, 2 of 7 priors correct**, which is below the three-paper minimum.
- **The verdict sentence leans on a result.** It argues from "22 … fewer than the 34 expected by chance", but the rules ask for the protocol to be judged.

Fix: set M12 to `standard`, with the usual approach uncorrected in 4 of 7 priors and in all 3 ECoG priors. Keep the absence of correction and the 22-vs-34 arithmetic as a limitation of the evidence, and keep Tankus 2012 as the named best comparable practice. If `behind` is kept, recount Matthews and state explicitly which three same-setting priors meet the rule. On the current evidence, it is not met.

**2. Major. Location: Verdict ("so the maps do not separate from false positives"); row JSON expert_take_long; short summary ("give no more hits than chance").**

The problem: the aggregate count does not exceed chance, but one result clearly does.

Evidence: S4 e26 in beta reaches 55.6%, which is 50 of 90 trials (Table 5).
- Under the paper's own null (normal approximation, c = 1/3), its p-value is about 3.9e-6. The exact binomial gives 1.2e-5.
- Both are below the Bonferroni threshold over 680 tests, 0.05/680 = 7.4e-5.
- It is also the only result that passes Benjamini–Hochberg at q = 0.05. The next one, 50.0% (p ≈ 4e-4), fails the rank-2 threshold of 1.5e-4. (Evaluator's inference.)

Fix: say that the 22 hits as a set do not exceed the about 34 expected under the null, and that a single result survives family-wise correction: Broca's area, beta, Subject 4. This survivor is also the strongest evidence against the abstract's Broca claim (see Finding 3). Mark it as inference.

**3. Major. Location: M06 section ("The band analysis undercuts the map …"), Verdict last sentence, "Where the claims outrun the evidence" bullet 1.**

The problem: the review presents the beta-band Broca result as its own finding. It does not credit the authors, and it misses an internal contradiction in the target.

Evidence:
- **The authors report and discuss it themselves.** Sec. 4 says: "We found significant decoding accuracies in Broca's area when using the alpha or beta power spectra. This was expected …". The authors then conclude that "ECoG signals over Broca's area contain information about covert articulation of a single vowel" (Sec. 4; Table 5: alpha S1 e34 and S4 e26 at 42.2%, beta S4 e26 at 55.6%).
- **The abstract and Sec. 5 say the opposite.** They state that Broca's area is involved "not in the processing of single vowels", and the abstract's "no electrodes over Broca's area showed significant decoding accuracies" holds only for high gamma.

Fix:
- Credit Sec. 4 and Table 5 as the source.
- State the contradiction between the abstract or Sec. 5 and Sec. 4.
- Rewrite the first bullet so it says that the abstract's "no electrodes" claim is restricted to high gamma without saying so.
- Let the Verdict's Broca sentence rest on this contradiction and on Finding 2, not only on the five non-significant high-gamma electrodes.

**4. Minor. Location: Appendix M12 ("… (pattern match)"), M12 section ("4 of 7 priors (pattern match, Appendix)"), slots.json M12 matched_tier.**

The problem: the 3/4 split is labelled as a pattern match, but it is not one.

Evidence:
- **The pattern tally says something else.** pop_tally.json counts multiple-comparison correction in 5 of 7 priors, including Guenther 2009 and Leuthardt 2011. The 3/4 split is a hand reclassification.
- **Not all seven were read.** The audit's read_prior lists Tankus, Brumberg and Pei; Leuthardt was read for M04. Kellis, Guenther and Matthews were not read.
- **Guenther 2009 is not a plain uncorrected case.** It estimated an effective Bonferroni factor of about 2 by Monte Carlo and reports a 9.5% false-positive rate at p<0.05. That correction is over 100 formant directions within a unit. "Declined" is defensible but should be worded as "quantified, not applied".

Fix: label the split as a hand classification, give the read status of each paper, and align the slots.json tier.

**5. Minor. Location: M06 usual approach ("both covert intracranial priors … 2 of 2, confirmed").**

The problem: the setting is narrowed to the two covert priors without stating a reason, while M04 and M12 use the 7-decoder population.

Evidence: on the 7-decoder population, single-electrode decoding appears in 2 of 7 and multi-electrode in 2 of 7 (Kellis, Tankus; pattern match). The Appendix also cites a published usual approach of "multi-electrode decoding 2 of 3 studies before 2011".

Fix: state why the boundary is covert priors, or report the 7-decoder counts in the section. A `standard` verdict for a per-electrode mapping design remains defensible.

**6. Minor. Location: M04 and M06 state-of-the-art lines ("median 80.4% against 16.7% chance"; "63.7 points with twice the classes (inference)").**

The problem: the Zhao 2026 numbers are compared without the conditions that decide them.

Evidence:
- **Chance is not 16.7% for every participant.** It is 1/6 only for S1–S5. S6–S9 did eight-class tasks with 1/8 chance (Zhao Methods). "Twice the classes" is therefore wrong for four of nine, and 63.7 points is the median pooled over two chance levels minus 16.7.
- **The protocols differ.** Zhao trains a whole 256-channel HD-ECoG decoder on about 360 trials per modality, in awake-surgery tumour patients. The target reports a single 10-mm electrode with 90 trials, in epilepsy monitoring.

Fix: state 6 or 8 classes (chance 16.7% or 12.5%). Say that the target never reports a multi-electrode accuracy, so the comparison sets a per-electrode mapping statistic against a full decoder. Either drop the points-above-chance contrast or label it as across protocols.

**7. Minor. Location: M06 state of the art ("five overt vowels at 93% from unit populations in 11 patients [6]").**

The problem: Tankus 2012 is a prior, two years before the target, with overt speech and single units. It is not today's state of the art.

Fix: move it to the usual-approach or prior context, or drop it from the state-of-the-art line.

**8. Minor. Location: "Where the claims outrun the evidence", bullet 3 (Pei 37.5%, "inside the target's range").**

The problem: the comparison is in points above chance across four versus three classes. It also sets Pei's subject-mean best-location accuracy against the range of the target's significant electrodes.

Evidence: the like-for-like comparison is best location per subject. The target's per-subject best in high gamma (42.2, 46.7, 44.4, 42.2) has a mean of 43.9%, which is 10.6 points above chance. Chance-normalised as (acc − c)/(1 − c), Pei scores 0.167 and the target 0.159. (Evaluator's inference.)

Fix: restate on that basis. The conclusion, that there is no evidence that within-word vowels are harder, still holds.

**9. Minor. Location: M04 usual approach ("vowels in covert words with an overt condition [3], and covert 'oo', 'ah', 'eh', 'ee' against rest [2]"); Verdict sentence on Leuthardt.**

The problem: the description of Leuthardt is incomplete, and the authors' own citation of it is not credited.

Evidence:
- Leuthardt also screened the same phonemes overtly (patients 1–3; patient 3 did both overt and covert). The Appendix already counts "overt condition on the same items 2".
- The authors themselves cite Leuthardt 2011 as prior ECoG vowel identification (Sec. 1: "Some studies have reported successful identification of vowels using … ECoG (Leuthardt et al., 2011)").

Fix: add "with rest and an overt condition" for [2], and credit the authors' Sec. 1 citation where the review states the precedent.

**10. Minor. Location: Appendix M04/M12 prior population.**

The problem: the population leaves out one earlier decoder and does not report the same-group search.

Evidence:
- Blakely et al. 2008 (IEEE EMBC, "Localization and classification of phonemes using high spatial resolution ECoG grids") is a pre-2013 intracranial overt-phoneme classifier. Leuthardt 2011 cites it as Blakely 2008b. It is not in the wiki ledger or the Appendix.
- The rules require a search for the authors' own earlier papers, and none is reported. I know of no earlier Ikeda et al. decoding paper (unverified).

Fix:
- Name Blakely 2008 as outside the ledger. It would add one overt decoder, and very likely one uncorrected one (unverified). The direction of either tally does not change.
- Add one line on the same-group search and its result.

**11. Minor. Location: References entry 4 and refs.json/.bib note.**

The problem: "Later; state of the art for M04, M06 and M12. [later]" carries the timing tag twice.

Fix: keep one.

No process notes, model names or disclaimers were found in the review, references, bib or row JSON. The Appendix tier labels and "(inference)" marks are required by the format and were not counted.

## Required fixes, ordered by impact

1. M12 verdict: change to `standard`, or justify `behind` with three same-setting priors that correct across electrodes or units. As things stand, Matthews does not qualify (Finding 1).
2. Replace "the maps do not separate from false positives" with the aggregate-versus-survivor statement (Finding 2).
3. Credit the authors' Sec. 4 Broca alpha/beta result and name the contradiction between the abstract or Sec. 5 and Sec. 4 (Finding 3).
4. Fix the tier labels and read status of the M12 tally (Finding 4).
5. Fix the Zhao conditions (6 or 8 classes, protocol differences) and remove Tankus from the state-of-the-art line (Findings 6–7).
6. Make the remaining wording fixes (Findings 5, 8–11).

## Scores

- Procedure: 6/10. Numbers are traced carefully to the tables and the figure, and the key comparator passages are read. The weak points are a verdict rule applied against the best prior instead of the usual approach, a hand tally labelled as a pattern match, and an unread prior carrying the threshold.
- Final text: 6/10. The target-side arithmetic is accurate and most author caveats are credited. However, the headline M12 verdict and the "no separation from chance" sentence overstate the evidence, and the authors' own Broca alpha/beta result is presented without credit.

Counts: 3 major, 8 minor.

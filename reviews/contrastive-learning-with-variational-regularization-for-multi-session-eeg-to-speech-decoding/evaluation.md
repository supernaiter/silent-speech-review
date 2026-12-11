Evaluator: a language model separate from the writer

# Evaluation: Contrastive Learning with Variational Regularization for Multi-Session EEG-to-Speech Decoding (arXiv:2608.16360)

Date: 2026-12-11. Inputs: <slug>.md, verdict.json (identical to <slug>.verdict.json), <slug>.slots.json, <slug>.json, extra.json, the M02 audit, notes.json, plan.json, linkedin.txt; target source text (arXiv v1, wiki papers/arxiv-2608.16360/source/text.txt, manifest sha256 ad3e98...); Crossref and the arXiv API for every DOI and arXiv id; prior texts in the wiki for Lee et al. 2024/2025 and DMF2Mel.

Gate rerun: check_review.py 0 FAIL, 0 WARN, body 6,847 characters. Before the Appendix: no pipeline words, no banned phrases, no "single run". All table values checked against Tables I-III (0.968/0.956/0.974/0.948 CER; 0.190/0.173/0.193/0.176 SECS; 5.32/4.86/5.79/7.18 SPA; 0.282/0.262/0.277/0.274 PCC; session probe 25.2/24.8/23.2 and 2.78/2.08/3.01) and the §IV-C chance levels (5.56%, 2.2%). Calc-marked arithmetic is right: (0.968-0.948)/0.968 = 2.07%; (7.18-5.56)/1.24 = 1.31 SE. The §VI quotation "helps extract EEG representations relevant to listened speech" is exact.

## Findings

**1. (major) Standing: "no other system reports a result on this corpus" is contradicted by the target itself.**
Text at fault: Verdict sentence 1, "no other system reports a result on this corpus, at release or today (Appendix)"; verdict.json standing.basis "No earlier, concurrent or later study reports a result on SpREAD or with this measure"; M02 and M12 State-of-the-art lines ("no study up to 2026 reports a result on SpREAD"; "no study up to 2026 shares this measure on SpREAD"); audit `state_of_the_art.note`; `short` and linkedin.txt "No other system reports results on this corpus".
Evidence: target §II: "Baseline experiments reported in [19] applied this framework to the dataset, pooling all sessions without explicitly addressing inter-session variability." [19] is Mizuno, Sakurai, Yoshimura, Nakashika, "SpREAD: A dataset of speech-evoked repeated EEG for auditory decoding of continuous Japanese speech", IEICE Technical Report SP2025-24, vol. 125, June 2025, pp. 130-135. So an earlier same-group report gives decoder results on SpREAD with the same VTN framework, 14 months before the target. The audit excluded it as "dataset without a new decoder", but the rule here is about results on the corpus, not about decoder novelty. Whether [19] used the same split and reported CER is unknown from the target, so "no shared measure" may still be the right category, but not for the stated reason, and "at release or today, no other system" is false as written.
Fix: Name [19] as the earlier same-group SpREAD baseline report (add it to refs with its IEICE locator). Either obtain its numbers and compare (if it gives CER on the same split, set `at_publication` against it, `prior_best` = that value), or keep "no shared measure" with the basis "The only earlier SpREAD result is the authors' own dataset report [19], which pools all sessions with the same Transformer baseline; the target gives no figure from it, so the only like-for-like comparison is its re-run baseline (0.968)". Rewrite Verdict sentence 1, the two State-of-the-art lines, `short` and linkedin.txt to match. Also drop "or with this measure" from the basis: mel PCC is a shared measure in the field (the target says so in §IV-C, citing [4], [7], [8]); it only differs in corpus.

**2. (minor) M12 verdict `not_reported` is correct; `behind` would not be supported, but the table cell hides what is missing.**
Text at fault: slots.json M12 `choice` "ASR CER, SECS, PCC, probes; one listener" with verdict `not_reported`.
Evidence: `behind` needs at least 3 earlier comparable decoders that report a shuffled- or mismatched-EEG CER floor or repeated training runs, with the best read; there is no M12 audit, and the read priors (Lee et al. 2024 reports MCD and mel correlation; Lee et al. 2025 reports phoneme error on the text branch and 95% CIs; DMF2Mel reports correlation) do not establish such a field norm. So `not_reported` (the paper needed a floor and a retraining spread and gives neither, t84) is the right verdict. But the rendered cell lists only what the paper does report next to "not reported". The checklist bans a `not_reported` verdict with a cell that looks filled.
Fix: choice -> "CER, SECS, PCC, probes on one listener; no shuffled-EEG CER, no repeated training runs".

**3. (minor) The M12 section names the conclusion it undoes (§VI), but the retraining clause does not undo it and a stronger point is missing.**
Text at fault: "The paired Wilcoxon tests treat utterances as the unit (§IV-C) and do not show that a 0.020 gap survives retraining, which is not reported."
Evidence: SKILL step 5 allows M12 to undo a conclusion with "a lead smaller than a known run spread". No run spread is known for this benchmark, so the retraining clause carries no weight. The floor argument does. A concrete flaw in the tests the paper does report is missing: the 432 evaluation samples are 144 texts × 3 recordings, because "all three recordings of the same text [are] assigned to the same split" (§IV-A)<!--calc-->. Paired Wilcoxon over 432 samples therefore counts each text three times as an independent unit, which inflates the significance of the CER gain. The review also does not say that the CER gain is reported as significant (Holm-corrected, Table I markers, §V), which fairness requires before it is criticised.
Fix: Replace the clause with: "The paper reports the CER gain as significant in paired Wilcoxon tests over 432 evaluation samples (§IV-C, Table I), but these are three recordings of each of 144 texts (§IV-A)<!--calc-->, so the units are not independent; and no CER is given for shuffled EEG." Keep the floor argument as the main point.

**4. (minor) "one training run" is stated as fact; the paper only does not report reruns.**
Text at fault: Verdict "with one listener and one training run the component is standard"; M02 "one listener, one training run and a 2.1% relative CER change"; slots M02 note "one run"; linkedin.txt "one listener, one training run".
Evidence: notes t84: "The EEG-to-speech training seed, number of independent training runs, and seed-to-seed variability are not reported." The number of runs is unknown, not one.
Fix: "with one listener and no repeated training runs reported"; slot note "one listener; no reruns reported"; linkedin "one listener, no repeated training runs reported".

**5. (minor) CER read as "95% of characters wrong".**
Text at fault: standing.basis "both values leave about 95% of characters wrong"; Verdict "both values mean roughly 95 character errors per 100 reference characters".
Evidence: CER = (S+D+I)/N (§IV-C) counts insertions, so it is not a fraction of characters wrong. Also 0.968 is about 97, not 95. An empty output would score exactly 1.0 (all deletions)<!--calc-->, which is the more telling reference point.
Fix: "both values lie within 0.06 of the 1.0 an empty transcript would score<!--calc-->" in the Verdict; in the basis, "both values are close to the CER of 1.0 that an empty output would give".

**6. (minor) The M02 table cell shows the count twice.**
Text at fault: rendered table cell "Regression loss only, 6 of 11 prior (6)".
Fix: set slots M02 `field` to "Regression loss only, of 11 prior" or "Regression loss only" so that the renderer's "(6)" carries the count. Name the denominator once.

**7. (minor) "Read in full" overstates two of the priors.**
Text at fault: Appendix "Read in full: [2], [3], [6], [8], [9] (prior)".
Evidence: audit read_fulltext records SDN-Net [6] at its Abstract and DMF2Mel [2] at its Sec. 4 passage. The [6] claim ("removes subject identity, not session") rests on the abstract alone.
Fix: "Read at the passage stating the training loss: [2], [3], [8], [9]; [6] at its abstract; CL-SSTER [7] at its abstract."

**8. (minor) Citation venues and locators: three references can be upgraded.**
- [5] SSM2Mel is listed as "arXiv preprint, 2025". Crossref: ICASSP 2025, doi:10.1109/ICASSP49660.2025.10888785.
- [6] SDN-Net is listed as "arXiv preprint, 2025". Crossref: 2024 IEEE BIBM, doi:10.1109/BIBM62325.2024.10821973 (arXiv v1 2025-01-15). Prior either way.
- [4] Mizuno et al. 2024 has only a university portal URL. Crossref: doi:10.1109/APSIPAASC63619.2025.10848702 (APSIPA ASC 2024).
All other DOIs and arXiv ids match their titles (DMF2Mel 10.1145/3746027.3755501, pp. 6977-6985; Bollens Sci Rep 15:28744; CL-SSTER NeuroImage 301:120890, arXiv 2402.14213; Lee Interspeech 2024 pp. 1500-1504, arXiv 2406.08644; Lee ICASSP 2025, arXiv 2501.04844; target arXiv 2608.16360 v1 2026-08-17).
Fix: update refs.json venues and DOIs for [4], [5] and [6], and rebuild.

**9. (minor) Missing-baseline point omits the authors' stated reason.**
Text at fault: "The method is motivated as an alternative to trial averaging (§I), yet no averaged-input baseline is reported".
Evidence: §I argues that averaging continuous speech fails because "latency fluctuations accumulate along the time axis" and the responses cancel. The criticism stands, since this is untested on SpREAD, but the authors' reason should be credited first.
Fix: "The authors argue that trial averaging fails on continuous speech because latency jitter accumulates (§I), but they do not test this on SpREAD, although each utterance has three recordings."

**10. (minor) `short` has a non-sequitur.**
Text at fault: "on one listener, CER falls from 0.968 to 0.948 against its own baseline, so output stays unintelligible."
Evidence: the output is unintelligible because of the CER level, not because there is one listener or a 0.020 gain.
Fix: "One listener; CER falls from 0.968 to 0.948 against the authors' own baseline, and both stay near 1.0. Cross-session positives are new, but there is no shuffled-EEG floor and no reruns are reported." Keep it ≤200 characters, and lead with the corrected standing (finding 1).

Checked and sound: the M02 `standard` verdict, consistent with the strict repetition rule (one listener, no repeated runs; the design is new among the 11 classified priors, the 8 unclassified are stated, and the KL half has precedent in Lee et al. 2024/2025); prior/[concurrent] boundaries (2026-02 to 2027-02 from v1 2026-08-17; all named priors 12 or more months earlier); the session-probe circularity point (§IV-C: probe on utterance-averaged h, the input of the SRM); the speaker-identity point (SECS 0.176 vs 0.190/0.193, SPA p = 0.087 credited to the authors); the M12 section names a specific conclusion (§VI) rather than being a ritual. linkedin.txt numbers match the review. It inherits findings 1 and 4 and needs the same edits.

Count: 10 findings (1 major, 9 minor).

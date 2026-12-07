# Triage: neural-speech-decoding-for-amyotrophic-lateral-sclerosis

Evaluation: 12 findings (1 high, 4 medium, 7 low). Accepted 12 (one in part: finding 10, audit role). Rejected 0.
Verdicts after triage: M13 standard (unchanged), M12 standard (was behind). Other slots unchanged.

## 1. High: Sarmah and Kennedy 2013 counted as a decoder. Accepted
- Evidence: pmc-4437274-silentvoc detects lower beta band peaks with "a minimum 0.2% increase in the power spectrum density"; segments were chosen by "visual examination of the data", and the threshold "was chosen empirically during data perusal". No classifier, no 38-class result and no accuracy against chance. The 16 to 21% figure belongs to Brumberg et al. 2011 only.
- Change:
  - Excluded from the population as a non-decoder, with a note on the decision. The population is now 32 prior studies: intact speech 30/32; speech-impaired 2/32, the same participant; implanted 7; non-invasive 25/32 with 0 impaired. Excluded without a decoder: 31.
  - Citation removed from the Verdict and from the classification sentence ("the other 2 decoded").
  - Reference, notes entry and read entry removed.
  - Updated to match: slots M13 (n 32), Appendix, M13 audit, extra.json, verdict.json and the row.

## 2. Medium: impairment-term arithmetic. Accepted
- Evidence: the audit's `impairment_term_pattern_hits` are wirelesssynth, Brumberg 2011, oa-W3088488915, the JAMT paper and pmc-7154084-megphrases. Sarmah is not among them.
  - The Sereshkeh thesis and the Frontiers 2020 paper name locked-in individuals only as motivation.
- Change: "impairment-term pattern hits 5, read: 2 confirmed, 3 motivation or related-work mentions". The audit note says the same.

## 3. Medium: age confound credited to the authors; site asserted. Accepted
- Evidence: fatigue and posture are raised in the Fig. 1 caption and Sec. 4. Ages appear only in Sec. 2 and are never raised as an explanation. Site per group is not reported.
- Change:
  - Verdict: "confounded by posture and fatigue, which the authors raise (Fig. 1; Sec. 4), and by age (Sec. 2; inference)".
  - M12 paragraph: age is marked "by inference".
  - verdict.json position: same wording.
  - Row limitations: "posture and age differ between groups; site per group not reported".

## 4. Medium: M12 behind met only formally. Accepted; verdict changed to standard
- Evidence:
  - All three read priors are implanted.
  - Martin 2014 tests the identification rank, not classification accuracy.
  - At n = 300 and p = 0.2, the one-sided 95% binomial bound is about 24%. The reported 74.57%, 87.78% and 90.10% would pass any such test.
  - The omitted test therefore cannot change the headline result, so the difference is not supported well enough to call it behind.
  - The real exposures:
    - Pooled ALS results with no per-participant figures (notes t73).
    - Best of seven classifiers chosen over several feature sets (t19).
    - PCA and the Bayesian search may have run outside the folds (t52, t68).
- Change:
  - The M12 paragraph names Brumberg 2011 as the closest prior (attempted speech, binomial test on overall accuracy) and says all three priors are implanted. It labels Martin as a test on identification rank, and gives the bound with the conclusion that the best accuracies would pass. It names per-participant results and best-of-seven selection as untested.
  - Verdict sentence, slots M12 (verdict standard, n 32; note "No stated test; best accuracies exceed the binomial bound."), verdict.json and extra.json verdicts: all updated.

## 5. Medium: wrong date note on ref 2. Accepted
- Evidence: Dash et al. 2018 (BI 2018, LNCS 11309) is first public 2018-12. The note had been copied from the Frontiers 2020 entry.
- Change: the refs.json note for dash2018trials is now "Prior; same group and paradigm, healthy participants." build_refs.py was rerun.

## 6. Low: first-demonstration claim not quoted in full. Accepted
- Evidence: the Abstract reads "To our knowledge, this is the first demonstration of neural speech decoding for a speech disordered population." Sec. 5 words it "from a population with neurological speech disorders" (notes t41, t67).
- Change: the claims item now quotes the full Abstract sentence with "(Abstract; Section 5 similar)" and adds an Appendix reference.

## 7. Low: banned term in verification_status. Accepted
- Change: open_items now reads "body-text pattern matches". The schema enum `review_basis` is unchanged.

## 8. Low: same-group designs incomplete. Accepted
- Evidence from the target's reference list:
  - [12] Wang et al. 2017 ICASSP, cited within [5-17] in Sec. 1.
  - [14] Dash et al. 2019 EMBC and [17] Dash et al. 2018 GlobalSIP, both cited within [13-17] "from healthy subjects" in Sec. 1.
  - [30] Dash et al. 2019 Interspeech (speaker identification), cited in Sec. 3.2.
  - [15] Dash et al. 2019 Interspeech carries doi:10.21437/Interspeech.2019-3109.
- Change: the Appendix gives the 2019 Interspeech DOI for the population member and names the four designs outside the population, with the target's locators. Bare bracket numbers are avoided because the gate flags them.

## 9. Low: "no design term" count. Accepted
- Evidence: Sarmah was the fifth study without a design term. Recount over 32: 4 (doi-10.1088-1741-2560-8-3-036004, doi-10.5220-0003769603700373, arxiv-1904.04352, the JAMT paper).
- Change: all M12 pattern counts are restated "of 32". They are unchanged otherwise (25, 15, 7, 11, 2, 7, 4) because Sarmah contributed no design hit.

## 10. Low: IEEE Access comparison omits best-of-seven; audit role. Accepted in part
- Text accepted: "here healthy imagination reaches 90.10% with the best of seven classifiers after PCA (Sec. 4)".
- Audit role rejected: the pmc-7668411-megsel read entry with role "sota" belongs to the published M12 table, which is append-only for this review. The role is not this review's to change. This review's own use is labelled "[concurrent] comparator" in the Appendix.

## 11. Low: Card 2024 conditions. Accepted
- Evidence:
  - Card et al. 2024, Methods (Decoding speech): "Phoneme sequences were then combined into words using an openly-available language model".
  - Results (Online decoding performance): "we decoded his neural cortical activity in real-time as he tried to speak".
- Change: "99.6% word accuracy online with a language model, 50-word vocabulary, on day 1". Notes c19 and c20 were added. "Its protocol, not its number, is the yardstick." was deleted to offset the added length.

## 12. Low: wrong corpus link on ref 3. Accepted
- Evidence: Crossref resolves 10.3389/fnhum.2020.00290 to "Neural Correlates of Group Versus Individual Problem Solving Revealed by fMRI".
- Change: doi-10.3389-fnhum.2020.00290 was removed from the dash2020frontiers pid list, and build_refs.py was rerun.

## Gates after triage
- check_review: 0 FAIL, 1 WARN (read budget, reused published M12 table). Body 6,997 characters.
- verify_quotes: 79 found, 0 missing, 15 unchecked (unstated or figure-only entries).
- audit_tally: both audits recomputed and written, with no errors.

# Triage: see-me-hear-me-integrating-automatic-speech-recognition-and-lip-reading

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accepted | Meier, Hurst, Duchnowski, ICASSP 1996 (doi:10.1109/ICASSP.1996.543250; KIT repository copy, sha256 ac20b634...): one speaker, 170 training / 30 test sequences, top 32 LDA coefficients (Sec. 2); visual-only 55% and phone-layer fusion best, hidden and input combination suffering more under noise (Sec. 5); noisy training data (Fig. 5). | M06 state of the art and slots cell now 55% [Meier 1996]; Verdict and M12 cite the 1996 rerun for phone-level fusion; standing `today` updated; later count 2; M03 next-step item removed; ref added. Duchnowski et al. 1995 listed as an open item in verification_status. |
| 2 | accepted in part | Bregler et al. 1993 Sec. 6 describes Stork et al. 1992 (markers, no visual feature extraction) and Yuhas et al. 1989 (static images), so 4 of 8 priors are classified from text read. Goldschen, Mase and Pentland, Petajan and Silsbee and Bovik remain unclassified because no text was read; the evaluator's suggested counterexamples (Goldschen PCA of geometric features, Petajan et al. 1988 codebook) are recorded as not supervised pixel projections. | Claim narrowed to phone-supervised projection of lip pixels; counts 0 of 4 classified (of 8); Appendix and audit design counts updated; table cell shows denominator. |
| 3 | accepted | Sec. 3.2: "Comparison of different net structures yields more equivocal conclusions"; abstract says "Results suggest". | Verdict, M12 paragraph and claims bullet reworded: not supported here, settled by the 1996 rerun; "contradicts" removed. |
| 4 | accepted | Bregler 1993 Sec. 5: 11.2% to 6.8% clean, 52.8% to 24.4% noisy (39% and 54% relative, reviewer calculation). | Verdict first sentence and standing `prior_best`. |
| 5 | accepted | Abstract 45-55% vs Table 1 cells 44 and 38; 72% from Sec. 3.1 without test description. | New claims-outrun bullet. |
| 6 | accepted | Sec. 4: "still fairly restrictive (though non-invasive)". | Bullet dropped (authors' own caveat). |
| 7 | accepted | Sec. 3.2: "A better test ...". | "a better test". |
| 8 | accepted | "marginally best" is the authors' wording; "a few letters" was an inference. | Verdict now quotes "marginally best" on about 90 test letters (calc); slots M12 note reworded. |
| 9 | accepted | Denominator is 8 prior decoders. | M06 cell "4 of 8 prior (4 unclassified)", M12 cell "2 of 8 prior (6 unclassified)". |
| 10 | accepted | Crossref pages 1373-1376 for doi:10.21437/ICSLP.1990-207. | Ref. pages added; M06 heading renamed "Processing and decoding". |

Counts: 9 accepted, 1 accepted in part, 0 rejected. Gates after triage: check_review 0 FAIL / 0 WARN (body 6,787 characters); verify_quotes 0 missing; audit_tally 0 FAIL on both audits.

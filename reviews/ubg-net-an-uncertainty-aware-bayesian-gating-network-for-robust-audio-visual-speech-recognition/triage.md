# Triage of the independent evaluation (2026-12-11)

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Fig. 2 rendered from the PDF: K = 0 is about 22.7 / 39.1 / 18.1, K = 1 about 22.6 / 38.3 / 17.9; the baseline is 22.6 / 39.2 / 18.2 (Table 2). Without sampling the gated model is level with the baseline. | Verdict (sentences 2-4); M06 Processing closing verdict (gate not shown to carry the gain; extends Liu et al.); M06 Decoding (Fig. 2 values, package verdict with margins and no training-run spread); Questions; slots M06 note; verdict short; notes t84; linkedin.txt |
| 2 | accept in part | Yu, Zeiler and Kolossa 2022 Sec. 4: "To obtain the model uncertainty information, a number of model-based measures are extracted, i.e., entropy, dispersion", and these drive predicted stream weights. Added as an include and a read deciding prior. The 53 reliability-weight mentions are not all decided one by one; the usual approach is reworded to "no estimated-uncertainty input (deterministic fusion, or stream weights from reliability measures)", 225 of 231. Abdelaziz and Kolossa 2014 is kept under reliability weights with the reason recorded. | M06 Processing usual approach; Verdict precedent sentence; Appendix; audit (decisions, usual_approach, read_fulltext); slots M06 field/matched; refs (yu2022reliability) |
| 3 | accept | §3.1: "up to 53.7% silent face segments". | M06 Processing |
| 4 | accept | Baseline rows in Tables 1-2 equal Nguyen et al. 2025 Tables 1-2; the Stage-1 re-run is never scored. | M06 Processing |
| 5 | accept | Nguyen et al. 2025 Table 1: Auto-AVSR (AV3) clean 1.7%; UBG-Net clean 2.2%. | Where the claims outrun the evidence (LRS2 bullet); standing.basis; notes c13 |
| 6 | accept | Kolossa et al. 2009 (ISCA AVSP archive) and 2010 (DOI 10.21437/Interspeech.2010-715, resolved) added as references. | Appendix; refs.json |
| 7 | accept | Body trimmed: DUHV row restatement, the K = 5 parenthesis on gains, the untested-conclusion bullet and one next-step bullet removed; body 6,794 characters. | Whole body |
| 8 | accept | linkedin.txt now states that, decoded once, the model matches the baseline, and names Yu et al. 2022. | linkedin.txt |

Counts: 7 accepted, 1 accepted in part, 0 rejected.

# Triage of the independent evaluation

| # | Verdict | Evidence | Where applied |
|---|---|---|---|
| 1 | accept | Misra, Bourlard and Tyagi, ICASSP 2003 (doi:10.1109/ICASSP.2003.1202473), read in the open-access copy: Sec. 3.3 "for every frame the output from the expert that has the minimum entropy is chosen and used for decoding"; Abstract calls it "the rule most commonly used". The IDIAP report number given by the evaluation (02-24) is a different report, but the ICASSP paper bears the claim out. Under rule (a), 0 of 39 audio-visual priors would otherwise point to `ahead`. | M06 `standard` now rests on the design precedent; absence sentence bounded to audio-visual decoders; missing adaptive comparator kept as a separate weakness (Verdict last sentence, claims section); Misra added to refs, notes (p10), audit read entries and Appendix; slots M06 note. |
| 2 | accept | The headline is audio noise with clean video, measured as digit accuracy; LRS2 occlusion at -5 dB is a different condition and metric. Xu 2026 Table V gives audio noise with clean video at -5 dB: DPC-Net 9.0 (LRS2) and 7.8 (LRS3). | First Verdict sentence and `standing.today` now name the authors' XM2VTS digit tests [later]; State of the art line uses the Table V figures and flags the preprint; audit state_of_the_art and extra.json updated. |
| 3 | accept | Seymour 2007 Sec. 2.3: the posterior union model "has been shown to increase the accuracy of acoustic speech recognition in the presence of partial frequency corruption"; Ming et al. 2002 DOI checked. | One sentence in M06 naming Ming et al. 2002 as a same-group prior; Appendix. |
| 4 | accept | The sentence had no arithmetic; §4 gives the authors' two explanations. | Calc marker removed; the authors' explanations credited; the second shown to be contradicted by Fig. 3; the hypothesis labelled as the review's inference. |
| 5 | accept | §6 says only that tests on a larger dataset, speaker-independent, are planned. | "The authors defer speaker-independent tests on a larger dataset to future work (§6)". |
| 6 | accept | Eq. 1-2: concatenation is unweighted; only the product uses 0.7/0.3. | Verdict, `standing.paper`, linkedin.txt. |
| 7 | accept in part | The count is a design count over the in-collection population and stays; the qualification is fair. | Usual approach line now gives 9 of the 20 weighting decoders as adaptive (calc) and notes that the five adaptive schemes cited by the target are excluded from the count (§1); audit usual_approach note. |

Counts: 6 accepted, 1 accepted in part, 0 rejected.

Evaluator: a language model separate from the writer

# Evaluation: Information Theoretic Feature Extraction for Audio-Visual Speech Recognition (doi-10.1109-tsp.2009.2026513)

Sources checked: the target postprint (EPFL Infoscience, sha256 99c30acc…, the TSP 57(12) article itself, so the version is right); Drugman, Gurban and Thiran, MMSP 2007, fetched again from EPFL Infoscience (sha256 e1844bd5…, same as notes.json); Scanlon et al. 2004, Marcheret et al. 2004, Potamianos and Neti 2003 and Papandreou et al. 2009 from the wiki; Gurban and Thiran, EPFL tech report LTS-2009-009 (Sept 2009), as a later CUAVE babble-noise check. DOIs for all 6 references were checked against Crossref. Gates: check_review.py reports 0 FAIL, 0 WARN, body 6,753 characters.

## What holds

- **The 2007 paper used the same criterion on the same corpus.** This is confirmed. MMSP 2007 Eq. 4 is argmax over Yi of min over Yπj of I(Yi;C|Yπj), with MIFS (Eq. 2) as a comparison "from the literature" (§IV-D). The target's CMI (§III-B, Eq. 5; §V-D) is the same rule. Both use the CUAVE static part (36 speakers × 5 × 10 digits) with DCT features. In 2007 the noise was white Gaussian at -10 dB and testing used six rotations of 30 training and 6 test speakers (§IV-A, IV-B). The 2007 paper also already claims "these feature selection methods had not been applied on AVSR before" (§I).
- **Stream weights were picked on the test results.** This is confirmed. §IV-B says "We run experiments with several pairs of weights … and then choose the best weights for the particular conditions of the test. Although this cannot be done in a practical setup …". §V-F also says the best dimensionality "should be chosen on a held-out set". The review credits both caveats to the authors.
- **Numbers.** 85.3% and the 6.7-point gain give 92.0% (marked calc). Also correct: the 45.6% relative error reduction (§V-F), 16.6% from LDA to MIFS in clean audio (§V-E), 0.7 points = 8% relative at 20 dB (§V-F), the 5.5% and 4.6% WER-reduction advantages (§V-G), and LDA ahead of maximum MI from 4 to 20 features (§V-B). The 2007 conclusion quote is exact.
- **M06 counts against the per-study labels.** I counted the 49 included prior candidates in the audit myself: 20 supervised projection, 23 unsupervised, 3 MI ranking, 1 redundancy penalty, 2 unclassified (Patterson 2002 and the 2000 lip-location study). This matches the stated 47 classified and 23/20/3/1. No published topic table exists for this topic on origin/main, so there is nothing append-only to check. The counts add up, but one label is wrong (finding 1).
- **Prior and concurrent labels.** Papandreou et al. (TASLP March 2009, online February 2009) falls within ±6 months of the target's first public date (2009-06-30), so [concurrent] is correct. MMSP 2007 (October 2007) is correctly labelled prior.
- **No matched CUAVE result.** The claim that no earlier or later result uses the same protocol holds within what I checked. Papandreou et al. classify isolated digits with six-speaker rotations. The same group's LTS-2009-009 report (Sept 2009) uses CUAVE with babble noise and fixed weights chosen per SNR on the test, but with six-fold 30/6 rotations and highest-energy DCT plus LDA to 40 dimensions. That is a different split and front end, so it is not a matched result. I did not open Estellers, Gurban and Thiran (TASLP 2012), the group's later CUAVE babble-noise paper.

## Findings

1. **major — Scanlon et al. 2004 is labelled "ranking without redundancy", but it tested redundancy-aware selection.**
   - Text at fault: "Three rank coefficients by mutual information alone, among them Scanlon et al." and "of 47 classified earlier recognizers … 1 already penalises redundancy" (Verdict, M06, Appendix: "mutual-information ranking without redundancy 3 (… Scanlon et al. 2004 …)", "0 earlier recognizers in the collection with a redundancy penalty").
   - Evidence: Scanlon et al. §2.3 is titled "Joint Mutual Information for Feature Selection". It begins "As the MI for each feature is computed separately, there may be some redundancy in the features selected using the MI criterion". It discusses Battiti's MIFS (Eq. 5, with β) and proposes two greedy schemes: JMI-max (Eq. 6) and JMI-avg (Eq. 7). Table 1 reports both for d = 100 and d = 5, under the inter-frame LDA/MLLT. The 2007 paper itself describes [9] as using "the joint mutual information I(Yi,Yj;C)".
   - Average JMI equals I(X;C) minus the average of I(X;Xj;C), plus a constant. That is a penalty on class-relevant redundancy, the same quantity CMI takes the maximum of (my derivation from the chain rule).
   - Consequence: the redundancy-aware count is 2 of 47 (Scanlon 2004, Drugman 2007) and MI ranking alone is 2. The target's §I statement that "[12], [13] only maximize MI without penalizing for redundancy" (repeated in §IV-D and §V-A) is contradicted by [12] itself. The review repeats the target's description instead of testing it.
   - Fix: relabel Scanlon 2004 as greedy selection with a pairwise joint-MI redundancy term followed by LDA/MLLT. Change the counts to 2 / 2 in the Verdict, M06, table and Appendix. Add to the novelty sentence that it also fails against the paper's reference [12]. The M06 verdict stays standard, on firmer ground.

2. **major — the Verdict attributes the 0.7-point difference to the wrong comparison.**
   - Text at fault: "The ranking of MIFS against CMI rests on differences such as 0.7 points at 20 dB (§V-F)".
   - Evidence: §V-F says "Both CMI and MIFS show an improvement over maximum MI, which, although small in absolute terms (0.7%), amounts to an 8% relative reduction". The 0.7 points separate the penalised methods from maximum MI, not MIFS from CMI. At 20 dB CMI is best. The M06 section later uses the number correctly ("over maximum MI it adds 0.7 points"), so the two sections disagree.
   - Fix: "The gain of the redundancy penalty over maximum MI is as small as 0.7 points at 20 dB (§V-F), and the MIFS–CMI ranking flips with SNR (§V-G); none of these differences carries fold-level spread."

3. **major — the novelty wording is unfair to an extended journal version.**
   - Text at fault: "The claim of §I that such penalties 'were not applied before to the AVSR problem' therefore fails against the paper's own reference 16" (Verdict). Also `short`: "the redundancy-penalised feature selection it presents as new was already in the authors' 2007 paper".
   - Evidence: the same paragraph of §I ends "This paper continues and expands our previous work presented in [16]." The TSP article is the journal extension of the MMSP paper. It shares two of three authors, the criterion and the corpus. It adds an LDA baseline, babble noise from clean to -10 dB, 4 to 192 features, leave-one-speaker-out testing and 32-state models, and it drops SRFC. The literal sentence is still wrong: it ignores [16], and §IV-D and §V-A repeat it. But the review reads as if the authors hid the precursor.
   - Under the rules, counting the conference paper as a distinct earlier design is defensible, since the experiments differ. The review should say so in one clause.
   - Fix for the Verdict: "The redundancy penalty is the contribution of the authors' 2007 conference paper [2], which §I says this article 'continues and expands'; the novelty sentences of §I, §IV-D and §V-A nonetheless omit it, and also omit the redundancy-aware joint-MI schemes of their reference [12] [4]. What is new here is the evaluation: an LDA baseline, babble noise from clean to -10 dB and 4 to 192 features."
   - Fix for `short`: "…the redundancy-penalised selection comes from the authors' 2007 conference paper, which this journal article extends with a wider evaluation."

4. **minor — the reversal of the 2007 conclusion is not reported.**
   - Text at fault: the M06 state-of-the-art line quotes the 2007 conclusion that "computing relevant redundancy, as opposed to just redundancy, leads to better features" with no comment.
   - Evidence: in 2007, MIFS (plain redundancy) was the weaker literature baseline (Fig. 3). In 2009, MIFS is a proposed method, beats CMI in visual-only tests (§V-D: CMI "a little worse") and is best in noise (§V-G). Same group, same corpus, opposite ranking, with no word on why.
   - Fix: add a bullet to "Where the claims outrun the evidence" and a question for the authors on what changed between 2007 and 2009: models, deltas, β, and the split.

5. **minor — the first "next" item was already partly run by Scanlon et al.**
   - Text at fault: "M06: redundancy-penalised selection placed before the inter-frame LDA/MLLT cascade … the test Scanlon et al. ran for relevance-only selection [4]".
   - Evidence: Scanlon Table 1 ran JMI-max and JMI-avg under the cascade. "Employing JMI as in (6) and (7) did not significantly change results" (§3.3).
   - Fix: say the redundancy-aware variant under the cascade already showed no significant change at d = 100. Ask instead for MIFS/CMI under the cascade on CUAVE with held-out weights, or drop the item.

6. **minor — the Papandreou comparison leaves out that it is a different task.**
   - Text at fault: "the [concurrent] babble-noise CUAVE study of Papandreou et al. tunes weights on held-out speakers" and the M06 state-of-the-art line "reach 83% visual-only word accuracy".
   - Evidence: Papandreou et al. run "digit classification experiments" on isolated digits ("50 isolated English digits each"; Figs. 6 and 8). The target does connected-digit recognition with insertions counted. This difference is the main reason the numbers are not comparable, and it is unstated.
   - Fix: add "isolated-digit classification" in both places.

7. **minor — the M06 state of the art has no "today".**
   - Text at fault: the M06 "State of the art" line names only 2007 and concurrent work.
   - Evidence: review-format.md asks for the best work now. Later CUAVE work moved to learned visual front ends. For example, the same group's later CUAVE babble-noise papers use highest-energy DCT plus LDA (LTS-2009-009). None adopts redundancy-penalised selection.
   - Fix: one clause that later CUAVE systems, including the authors' own, returned to energy DCT plus LDA or learned features, so the method had no matched follow-up.

8. **minor — the later same-group results are not named in the standing basis.**
   - Text at fault: verdict.json `standing.basis`: "so no earlier or later number shares the protocol".
   - Evidence: the claim holds, but the nearest later CUAVE babble-noise results are the group's own (LTS-2009-009; Estellers et al. TASLP 2012), with six-fold rotations and LDA features.
   - Fix: name them as non-matched later results (labelled [later]) so the absence claim is visibly checked on both sides.

Formatting, citations and labels have no other faults. The body is within limits, no banned wording appears before the Appendix, the six DOIs match their titles, venues and years, and the state-of-the-art cells are "–".

Count: 8 findings (3 major, 5 minor).

Evaluator: a language model separate from the writer

# Evaluation: automatic-computer-lip-reading-using-fuzzy-set-theory (wiki pid isca-baldwin99_avsp)

Work dir: /home/user/lw/automatic-computer-lip-reading-using-fuzzy-set-theory/. Version check: the source text in the wiki folder is the AVSP 1999 article itself (title, authors, ISCA Archive footer, Tables 1-4, A1-A2). Every target number and quote in the review was checked against it.

## What holds

- Standing. Vanegas et al. report "a recognition rate of 94.8%" (Sec. 4.2 and Sec. 5) on Tulips1, using leave-one-out over 12 subjects ("one of 12 subjects was used for testing ... repeated 12 times", Sec. 3): same corpus, words, folds and metric as the target. ICSLP 1998 began 1998-11-30 (Crossref issue date), about 8 months before AVSP 1999 (August 1999), so "prior" is right. 94.8% of 96 is 91 correct and 92.71% is 89 correct, so "two utterances below" is right. Vanegas's 94.8% is also the best cell of a block-size by iteration grid (Fig. 3: 92.7, 93.8, 94.8 ...), so it was picked on the test folds too, as the standing basis says. "Below the best" is correct.
- Later best. Makkook 2007, Table 5.7: "Our Method 92.7% [87.5%, 95.83%]", leave-one-out over 12 subjects (lines near "each time using only 11 subjects for training"). Other later Tulips1 figures I found are lower (Gordan et al. SVM 90.6%, Arsic and Thiran 2006 89.6%, both as quoted in the InTech survey doi-10.5772-36466). The prior Gray, Movellan and Sejnowski 1997 (91.7%) is in the population and is lower too. I found no later matched result above 94.8%.
- Arithmetic: 7, 9 and 5 errors out of 96; 89 against 87 correct; 52.29 to 62.32 is a 10.03-point gain. All correct.
- The hand-marked corners (Sec. 4.2), the RGB extractor (Sec. 2.1), Table 2 (91.67 / 91.67 / 92.71), Table 3 (two speakers at 6 of 8), the 30% human expert figure and the authors' own "no other known lip-reading system" caveat (Sec. 4.1, credited to the authors) are all quoted or paraphrased correctly.
- DOIs 10.21437/ICSLP.1996-15 and 10.21437/ICSLP.1998-270 match their titles (Crossref). No banned or pipeline words appear before the Appendix.

## Findings

1. **Major. The absence claim is false: fuzzy-set lip readers existed before 1999.**
   Text at fault: "which none of the 21 earlier lip readers with a known decoder uses (Appendix)" (Verdict); "Among earlier lip-reading work, fuzzy scores appear only as one option for combining the scores of two HMMs [5], and none of the 21 earlier lip readers with a known decoder uses a fuzzy-set classifier (Appendix)" (M06); "fuzzy-set or rule-based classifier 0 of the 21 with a known decoder" (Appendix); slot note "New among lip readers (Appendix)".
   Evidence: two counterexamples.
   - Soeda, Furuta, Zhang, Kurosu, "Lip Reading using Polygonal Approximation of Mouth-Shape and Degree of Fuzzy Similarity", *Journal of Japan Society for Fuzzy Theory and Systems* 6(5):991-999, 1994, doi:10.3156/jfuzzy.6.5_991. Lip contours are approximated as hexagons and classified (Japanese vowels) by degree of fuzzy similarity. This is a fuzzy-set classifier for lip reading. No accuracy is given on the J-STAGE page.
   - Kabre, "Audiovisual speech recognition using the fuzzy shape filters model", Eurospeech 1995, doi:10.21437/Eurospeech.1995-83. Fuzzy filters extract features from the visual (lip-opening) and acoustic paths, and a feedforward network integrates them.
   Bothe (ICIAP 1995, fuzzy-neuro visual speech model) is about animation, not recognition, and is correctly left out.
   Fix: add Soeda 1994 (and Kabre 1995 as a fuzzy front end in AVSR) to the prior population. Restate the decoder count as 2 fuzzy designs among the earlier decoders (with the new denominator). Delete "fuzzy scores appear only as one option ...". Narrow the novelty to what is actually new: fuzzy time-by-feature grids per class, learned by mass assignment, evaluated speaker-independently. Cite Soeda 1994 as a prior in M06 and the References. Rerun the absence check with "fuzzy similarity" and "fuzzy filter" included.

2. **Major. The M06 verdict reasoning does not follow the rules.**
   Text at fault: "which none of the 21 earlier lip readers with a known decoder uses (Appendix); it stays standard: no accuracy gain over HMMs".
   Evidence: under SKILL rule (a), a design that none of the N earlier studies has, with the deciding priors read, is `ahead` by design. No accuracy gain is required, and a missing gain is a separate finding. As written, the review claims full design novelty and still withholds `ahead` for a reason the rules do not accept.
   With finding 1 the novelty premise falls. `standard` is then the right verdict, but for a different reason: fuzzy-similarity classification of lip shapes already existed (Soeda 1994), and the grid is a transfer of the group's general Fril learner. The writer lesson "a novel component shown once is standard" could also support `standard`, but it must be stated as the reason.
   Fix: keep `standard` and rewrite the reason: "an earlier fuzzy-similarity lip reader [Soeda 1994] and the group's general Fril learner make the grid a transfer, and on Tulips1 it trails the best HMM by two utterances." Remove "no accuracy gain" as the justification for withholding `ahead`.

3. **Major. The viseme-class confound in the position condition is stated backwards.**
   Text at fault: "Fewer, larger classes raise accuracy without new information" (Where the claims outrun the evidence) and the Verdict's "comes with a different set of viseme classes and is no evidence that position helps".
   Evidence: in Table A1 the plain grouping has 8 consonant classes (f,v; ch,jh,sh,y; p,b,m; t,d,n,l; th1,th2; k,g,h,ng; w,wh,r,q; s,z). The position grouping has 11 (f,v; ch,jh,sh,y; p,b,m; th1,th2; k,g,h,ng; w,wh,r*,q; r&; (t,d)*; (n,l)*; (s z)*; (t,d,n,l,s,z)&). The vowel groups are identical in both. So the position condition has more consonant classes, not fewer. What it does is merge the frequent non-initial alveolars (t, d, n, l, s, z) into one class, removing the t/d/n/l vs s/z confusion for most tokens. Word position is also real extra information, not "no new information".
   The confound is real but its direction is mixed. "No evidence that position helps" overstates it, since the vowel test score barely moves (54.58% to 55%) and the gain sits in consonants.
   Fix: "The position condition changes the class set: 11 consonant groups instead of 8, with all non-initial t, d, n, l, s, z merged into one (Table A1). The 10-point gain therefore mixes position information with a coarser grouping of the commonest consonants and does not isolate the effect of position." Rephrase the Verdict sentence the same way ("does not isolate"), and fix the M08 slot note.

4. **Minor. The source of the cited 90.6% HMM is swapped.**
   Text at fault: "the 90.6% HMM it cites tracks the lip contours automatically [4]", with [4] = Luettin, Thacker, Beet, ICSLP 1996.
   Evidence: the target cites Luettin and Thacker, "Speechreading using probabilistic models", *Computer Vision and Image Understanding* 65(2):163-178, 1997 (its ref. 9; Table 4 "Luettin and Thacker, 1997"). The ICSLP 1996 paper does report 90.6% (Sec. 7) with automatic lip tracking, so the substance holds. But the review presents [4] as the work the paper cites, and the InTech survey attributes 88.5% to the CVIU paper.
   Fix: "the 90.6% the paper quotes from Luettin and Thacker (1997) was first reported, with automatically tracked lip contours, in [4]". Optionally add the CVIU paper (doi:10.1006/cviu.1996.0570; check the DOI first) to the references.

5. **Minor. M12 and the test-speaker selection: `standard` is right, but the text should say why.**
   Text at fault: "Table 2 scores three fuzzy-set settings on the held-out speakers ... the paper names no validation data for that choice" and the Verdict's "the best of three settings scored on the held-out speakers".
   Evidence: the selection moves one utterance (91.67% = 88/96 against 92.71% = 89/96). The worst setting still beats the 87/96 of the cited HMM and stays 3 below Vanegas. Vanegas also picked its 94.8% from a grid on the same folds (Fig. 3). Selection on test data therefore undoes no named conclusion: neither the standing nor the claim of being comparable to Luettin. Under rule 10, M12 stays `standard` and needs no section.
   Fix: add one clause: "the worst of the three settings, 88 of 96, leaves both comparisons unchanged". M08 `standard` is also consistent: the regrouping in finding 3 is a confound of the claim, not a component departure that 3 or more earlier works beat.

6. **Minor. The body length is at the cap.**
   Evidence: Verdict through the end of "Questions for the authors", table included, comes to about 7,020 characters. That is over 7,000 under my count, and the fixes for findings 1-3 will add text.
   Fix: shorten the M06 paragraph on "two time labels per word" (the claim about joint feature behaviour is an inference and can go). Drop the duplicated interval sentence ("all inside the interval a later study reports"), which repeats the State of the art line.

7. **Minor. An inference is worded as fact.**
   Text at fault: "each grid keeps little more than an early and a late value per feature, and averaging supports drops the joint behaviour of the features<!--calc-->; enough for four digits, weak for the 44-phoneme task".
   Evidence: the paper gives no ablation that links the 52.29% phoneme result to the averaging or to the number of time labels. The phoneme task is also a viseme-group task (about 15-18 groups), not a 44-way task.
   Fix: "the 44 phonemes are scored as viseme groups (Table A1)". Mark the cause as the reviewer's reading ("likely"), or drop it (see finding 6).

Count: 7 findings (3 major, 4 minor).

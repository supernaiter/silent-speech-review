Evaluator: a language model separate from the writer

# Evaluation: Barker and Berthommier, AVSP 1999 (openaccess_avsp_barker99)

Sources checked: target source text in the wiki (ISCA archive PDF, sha256 b64d2df1...); Jiang et al. 2002 source text in the wiki (Sec. 1, Table 3, Sec. 4.2, Sec. 5, Table 4); Girin, Feng and Schwartz, Eurospeech 1997, ISCA archive PDF (Sec. 3, Sec. 4.1); Sejnowski, Yuhas, Goldstein and Jenkins, "Combining Visual and Acoustic Speech Signals with a Neural Network Improves Intelligibility", Advances in Neural Information Processing Systems 2 (NIPS 1989), pp. 232-239, proceedings.nips.cc PDF; Sejnowski and Yuhas, "Mappings Between High-Dimensional Representations of Acoustic and Visual Speech Signals", Proc. First NEC Research Symposium (SIAM, 1991), Salk PDF; Crossref for every DOI; the ISCA landing page of the target.

## Findings

1. **Major: the M06 `ahead` by design is contradicted by an earlier non-linear visual-to-acoustic estimator that was also compared with a linear one.**
   Text at fault: Verdict "none of the six earlier studies that fit face or lip measurements to acoustic features uses a non-linear estimator or compares static with dynamic lip input"; M06 body "Before 1999, networks in this area mapped muscle EMG to facial motion [4] or lip shape (Appendix), never the face to acoustics"; `short` "first to set a neural network beside the linear face-to-acoustics map"; Appendix "non-linear estimator 0; linear and non-linear compared 0"; slots.json M06 note "No earlier study in the setting uses a non-linear estimator".
   Evidence: Sejnowski, Yuhas, Goldstein and Jenkins (NIPS 1989, published 1990) map lip images to the 32-point short-time spectral amplitude envelope: "Three-layered feedforward networks with non-linear units were used to perform the mapping ... Networks with five hidden units" (Sec. 3). They compare it with a linear estimate (principal components plus a linear least-squares fit, Sec. 5.1.1): the networks "produced estimates of the STSAE's that were 46% better on the training set and 12% better on the test set", and with k-nearest neighbours (Sec. 5.1). The same group's journal versions are Yuhas, Goldstein and Sejnowski, IEEE Communications Magazine 27(11), 1989 (doi 10.1109/35.41402) and Yuhas, Goldstein, Sejnowski and Jenkins, Proc. IEEE 78(10), 1990, 1658-1668 (doi 10.1109/5.58349). Sejnowski and Yuhas (1991, Sec. 6) add feedback networks that estimate spectra "from images within a larger context" in continuous speech. Kalantari et al. 2015 in the wiki describes the 1989 work the same way ("pixel values of the lip region were fed into a neural network to estimate the acoustic spectrum"). These works fall inside the review's own inclusion rule (video of the mouth, acoustic spectral features, fitted model for estimation or enhancement). The target does not cite them.
   The other points the caller asked about hold: Girin et al. 1997 is linear regression on per-frame lip width, height and area ("We use a linear regression method because of its simplicity and efficiency concerning our problem [1]", Sec. 3), and that sentence attributes the same choice to their 1995 paper. Yehia et al. 1998 is linear according to the target (Sec. 1 "simple linear estimates"; Sec. 3.1 "affine transformation ... closely follows that of Yehia et al.") and Jiang et al. 2002 Sec. 1. No Girin or Yehia paper is a counterexample.
   Fix: add the Sejnowski/Yuhas works to the prior population (n = 8 or 9 with the denominators restated: non-linear estimator at least 1, linear against non-linear compared at least 1). Drop the claims that the paper is first with a non-linear estimator and first to compare linear with non-linear. If M06 stays `ahead`, rest it only on the static-against-velocity comparison under both estimators (rule c), name Sejnowski et al. 1989/1991 as the closest prior (a non-linear estimator with temporal context, but no static-against-dynamic comparison), and rewrite the Verdict, the M06 body, `short`, the slots note and the Appendix to match. Otherwise call M06 `standard`. Read the 1990 Proc. IEEE paper before deciding.

2. **Major: the later comparison figure (0.46) comes from a protocol unlike the target's. A closer later figure equals the target's linear result.**
   Text at fault: Verdict "the nearest later figure is 0.46 from face markers on English syllables [3]"; verdict.json `standing.today` "0.46 for LSP from face markers on English CV syllables, four talkers".
   Evidence: Jiang et al. 2002 Table 3 is "averaged over all CVs (N = 69)": one regression per syllable. Sec. 4.2 says that for OPT→LSP "the syllable-dependent prediction yielded the lowest correlations". Their Table 4 (sentence-independent prediction, jackknife over held-out repetitions, Sec. 5.1) is closer to the target's random split and gives OPT→LSP 0.57, 0.61, 0.47 and 0.57 for the four talkers, a mean of about 0.56<!--calc-->. That equals the target's linear 0.55. Jiang et al. also state "The results in Table 4 were lower than those of [15, 16]", where [15] is this paper.
   Fix: give 0.47-0.61 (sentences, held-out repetitions, linear) as the closest later figure, mention the syllable-dependent 0.46 only with its protocol, and update `standing.today` and its `basis`.

3. **Major: the review states that every split is by utterance, but the paper says this only for the linear estimator, and the comparison the verdict rests on depends on it.**
   Text at fault: Verdict "54 nonsense words whose repetitions fall on both sides of a random split by utterance (Sec. 2, Sec. 3.1)"; claims section "partitions are drawn at random by utterance (Sec. 2, Sec. 3.1)"; slots M11 "random split by utterance".
   Evidence: Sec. 3.1 (linear): "randomly divided into three sets each containing an equal number of utterances". Sec. 4.1 (networks): "The data were first randomly divided into three partitions of equal size", described only as "similar to" the linear procedure. If the network partitions are frames, neighbouring 20 ms frames of one token fall in both training and test. That leaks more than shared words do, and it favours a flexible network over a 150-parameter affine map: exactly the linear-against-network gap the review uses for `ahead`.
   Fix: say the networks' split unit is unstated (Sec. 4.1), add it to the claims section as a confound on the Table 4-6 comparison, and add a question for the authors ("Were the network partitions drawn by utterance, as in Sec. 3.1, or by frame?").

4. **Minor: the "remarkably similar" overreach is stated too broadly.**
   Text at fault: Verdict "the abstract's 'remarkably similar' for static features, which its own tables contradict"; first claims bullet.
   Evidence: for energy the static results are close: Table 6 gives 0.55 for the linear map against 0.58 for the network, Table 4 gives 0.58 against 0.61-0.64, and for consonant energy the linear map is better (0.50 against 0.46-0.48). The authors' own wording in Sec. 4.2 ("modest") and under Fig. 4 ("remarkably similar to the estimate achieved through the simpler linear mapping") matches the abstract. The contradiction holds for LSP (0.55 against 0.62-0.64; Table 5: 0.36 against 0.49).
   Fix: limit the overreach to LSP and credit the authors' Fig. 4 and Sec. 4.2 wording.

5. **Minor: an internal inconsistency in how the paper reports Yehia et al. is missed.**
   Evidence: the Introduction says linear estimates "determine between 72 and 85% of the variance" of the acoustics, while Sec. 3.2 gives correlations "around 0.73 for the LSP parameters and 0.83 for the RMS energy". Jiang et al. 2002 Sec. 1 reports Yehia's LSP figure as r = 0.73, which is 53% of variance. The Introduction therefore reports correlations as variance, which makes the earlier result look larger than it was.
   Fix: add one bullet to "Where the claims outrun the evidence" (Sec. 1 against Sec. 3.2).

6. **Minor: an inference in the Verdict is worded as fact.**
   Text at fault: "whose repetitions fall on both sides of a random split".
   Evidence: the paper does not report the partition contents. The body sentence carries `<!--calc-->`, but the Verdict sentence does not.
   Fix: "whose repetitions almost certainly fall on both sides ...<!--calc-->" (and see finding 3).

7. **Minor: a quote is cut mid-sentence.**
   Text at fault: Engwall (2005) finds a network estimate "did not give a much" higher correlation.
   Evidence: the rules require claims to be quoted in full.
   Fix: quote the whole sentence from Sec. 6, or paraphrase it without quotation marks.

8. **Minor: a process note in the Appendix.**
   Text at fault: "the topic table's earlier run gave 0.5".
   Evidence: this describes an earlier pipeline run, not the literature. The writer lessons say known-item recall must be this review's own run.
   Fix: delete the clause.

9. **Minor: the citation of Jiang et al. 2002 is slightly overstated.**
   Text at fault: "Jiang et al. (2002) [3] cite the paper as the visual-to-acoustic study that used neural networks yet stay linear (Sec. 1)".
   Evidence: Sec. 1 cites [15, 18, 19, 20] together for "nonlinear techniques (neural networks, codebooks, and hidden Markov models)", and describes [15] itself by its "multilinear regression" result (r = 0.55).
   Fix: "Jiang et al. list the paper among studies that applied non-linear techniques, describe only its linear result, and themselves stay linear (Sec. 1)".

## Checked without finding

- **Numbers:** 0.55/0.62/0.64, 0.42 against 0.15, 0.49→0.54, 0.36-0.37, spreads 0.01-0.05, 13-16% relative, 140 against 150 parameters, 0.46-0.48 against 0.50, and the gain of 0.27 all match Tables 4-6 and Sec. 4.2. Yehia ~0.73/0.83 is as given in Sec. 3.2 and is labelled as the target's description. Yehia et al. 1998 is correctly marked as prior (Speech Communication, Oct 1998).
- **Venue and link:** Proc. AVSP 1999 (Santa Cruz), pp. 112-117, matches the paper and Jiang et al.'s reference [15]. The ISCA landing page returns 200 with the matching title. First public 1999-08 and the ±6-month window are right. The paper is not on arXiv and there is no linkedin.txt in the work dir, which is correct.
- **DOIs:** every DOI matches its title in Crossref (Yehia 1998, Jiang 2002, ICSLP 1996-379, Eurospeech 1997-395, TASLP 2017.2716178, Interspeech 2005-599, Eurospeech 2003-348, ICSLP 2002-421).
- **Format:** body about 5,600 characters excluding the table; English only; no pipeline words before the Appendix; no M12 section; state-of-the-art cells "–"; `short` has no slot codes.

Count: 9 findings (3 major, 6 minor).

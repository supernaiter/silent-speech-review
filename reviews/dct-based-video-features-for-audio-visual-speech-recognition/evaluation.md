Evaluator: a language model separate from the writer

# Evaluation: DCT-based video features for audio-visual speech recognition (isca-heckmann02_icslp)

Checked against: target source text (papers/isca-heckmann02_icslp/source/text.txt), Heckmann et al. AVSP 2001 (isca-heckmann01_avsp, Table 2 and Sec. 3), Heckmann et al. AVSP 2003 (isca-heckmann03_avsp, Secs. 2.3, 2.4 and 3.2.3), Matthews et al. 1998 (isca-matthews98_avsp, Table 2), Wojdeł and Rothkrantz 2001 (isca-wojdel01_eurospeech, Secs. 1 and 3), both audits, slots.json, verdict.json and the DOIs (all 7 DOIs resolve to the right titles, venues and pages). Body length is 6,915 characters as the length gate counts it: within limits. No banned or pipeline words before the Appendix; `short` has no slot codes.

## Findings

1. **Major: the standing compares across speakers, which is the confound the review itself condemns.**
   Text at fault (Verdict, sentence 1, and `verdict.json` `standing.at_publication` = "below the best", `short`): "was below the group's earlier 22.1% with chroma-key geometric lip features on another speaker of the same 30-number task".
   Evidence: AVNB-John (22.1%) has a different speaker, different visual features (blue-lip chroma-key geometry), about 856 training utterances against Laurie's 516, and a test half of about 3,200 words against about 680 (AVSP 2001 Sec. 3: "1712 sentences or 6432 words ... two subsets of similar size"; target Sec. 2). The review's own M12 section says that the paper's comparison of these two corpora proves nothing about features ("missing control"). Using the same comparison to rank the headline as "below the best" breaks rule 1 (same task, data, split, metric). No earlier result exists on AVNB-Laurie or on any matched condition. The "today" anchor (28.9%) also uses a different, larger test set (692 utterances, AVSP 2003 Sec. 2.3), so it is not on the same split either.
   Fix: set `at_publication` to "no shared measure" (or "first of its kind" for the corpus) and set `prior_best` to null. Rewrite sentence 1 along these lines: "No earlier result shares the headline's condition: the 28% video-only WER is the first on AVNB-Laurie; the group's 22.1% on AVNB-John [2] comes from another speaker, other features and a larger training set, and the [later] 28.9% [3] from an enlarged test set of the same speaker." Rewrite `short` to match, for example: "First video-only result on its one-speaker number corpus (28% WER); its finding that DCT beats geometric lip features rests on two different speakers and corpora."

2. **Major: the M12 "usual approach" presents a minority as the usual approach, with the wrong denominator.**
   Text at fault (M12 section and table): "**Usual approach:** 4 of the 33 classified earlier recognizers compare appearance and shape features, all on the same speakers and recordings", and the table cell "Appearance and shape compared on the same recordings (4 of 33)". The Verdict also says "while 4 of the 33 classified earlier recognizers compared the two on the same recordings".
   Evidence: in the audit, 29 of 33 earlier recognizers make no appearance-against-shape comparison at all. The audit's own tally says the usual design is "no appearance-versus-shape comparison; when one is made, it is on the same speakers and recordings". The count that carries the `behind` verdict is that 4 of the 4 earlier comparisons used the same recordings and 0 compared across corpora. The `behind` rule itself is met: there are 4 such priors. Three were read (Luettin 1996, Matthews 1998, Wojdeł 2001), and the best one, Matthews 1998, is named. The fourth, Potamianos 1998, is counted only from the target's description of it, and the Appendix says so.
   Fix: write "**Usual approach:** 29 of the 33 classified earlier recognizers compare no feature families; all 4 that compare appearance with shape do so on the same speakers and recordings, and none compares across corpora (Appendix)." In the table, write "Same-recording comparison (4 of 4 earlier comparisons; 29 of 33 make none)" and set `n` to 4 and `matched` to 4 in slots.json. Change the Verdict clause the same way.

3. **Minor: the M12 section overstates which conclusion is undone and how.**
   Text at fault: "the missing control undoes the paper's main stated conclusion". The Verdict says "The conclusion ... therefore rests on argument".
   Evidence: the paper's main stated result (Abstract, Sec. 4.1, Sec. 5 paragraph 1) concerns coefficient selection. "Clearly superior" is a Sec. 5 discussion sentence. The authors base it on "simplicity and stability" and on an expected real-life degradation of geometric features, not on the 28.1% against 22.1% numbers, which they concede favour geometry. They introduce the comparison as "One attempt to answer this question" and name both confounds themselves. The M12 section is justified, because the claim needs a matched comparison and the paper's only data point runs against it. But "main" is wrong, and "undoes" contradicts the Verdict's own "rests on argument".
   Fix: "the missing control leaves the Sec. 5 claim that DCT features are 'clearly superior' without data: the only measured comparison favours geometry, and the authors themselves introduce it as 'One attempt to answer this question'."

4. **Minor: Table 1 is misdescribed.**
   Text at fault: "energy and variance trade places from one coefficient count to the next" (M06). Also "its two new rules tie with it or lose" (Verdict).
   Evidence: in Table 1, energy beats variance at 20 coefficients (32 against 35), 30 (28 against 31) and 60 (33 against 35). The two tie at 40 (32 each). Variance wins only at 100 (30 against 32). So the rules do not alternate, and variance does beat energy at one count.
   Fix: "variance ties energy at 40 coefficients and beats it only at 100 (30% against 32%)". In the Verdict: "its two new rules lose on average (32.6% and 41.2% against 31.6%)".

5. **Minor: the sampling-error inference is worded as fact and mixes paired and unpaired comparisons.**
   Text at fault: "Its 1-point lead of energy over variance selection is smaller than the sampling error of a test set of about 680 words<!--calc-->". The bullet also gives "the binomial standard error near 30% WER is about 1.8 points".
   Evidence: the arithmetic is right (2,508/708 × 192 ≈ 680 words; √(0.3·0.7/680) ≈ 1.8 points). But both rules are scored on the same test words, so the spread of the difference is not the binomial standard error of one WER. The 1-point figure is also the mean over five cells, not a single cell.
   Fix: "is within the binomial standard error of one WER on about 680 test words (about 1.8 points)<!--calc-->, and no repeated trainings are reported".

6. **Minor: the M12 state of the art is a prior result, not the best work today.**
   Text at fault: "**State of the art:** On matched recordings, Matthews et al. (1998) report 41.9% ...", and the matching table cell.
   Evidence: the format requires the best work now, with later work included. Later same-recording comparisons of shape against appearance or combined features exist in the collection, for example Hilder, Harvey and Theobald, AVSP 2009 (isca-hilder09_avsp), which compares AAM shape parameters with full shape-and-appearance features. Within Matthews 1998, MSA is the best feature set (44.6%, Table 2), not AAM. The cell is fair as a shape-against-appearance gap, but it is not "the best".
   Fix: label the 1998 result as the best earlier matched comparison and add a [later] matched comparison. Alternatively, say plainly that later matched comparisons keep the same ordering, cite one, and put "–" in the table if no single result fits.

7. **Minor: the automatic-weight comparison is selective.**
   Text at fault: "the group's earlier automatic weight came within 0.5 points of the hand-set one at -6 dB babble noise<!--calc-->".
   Evidence: AVSP 2001 Table 2 (babble) gives a manual-minus-automatic gap of 0.5 points at -6 dB, 0.3 at -3 dB, 0.2 at 3 dB, 1.0 at 6 dB, 0.6 at 9 dB and 0.0 clean. The figure is correct but is the most favourable kind of choice.
   Fix: "came within 1 point of the hand-set weight at every SNR in its babble table [2]".

8. **Minor: the Wojdeł 2001 descriptor is wrong.**
   Text at fault (reference 12): "geometric features with and without area features on the same recordings".
   Evidence: Wojdeł and Rothkrantz's "aerial" features are intensity-based measures of teeth and tongue visibility taken from the mouth image (Sec. 3, "aerial features extraction"), so they are appearance cues, not area measures. Counting the paper as an appearance-against-shape comparison is right, but the label misleads.
   Fix: "geometric features with and without intensity-based teeth and tongue ('aerial') features, same recordings".

9. **Minor: the M06 denominator hides that the 4 energy users are one front end.**
   Text at fault: "the energy rule the paper keeps is the one 4 of the 5 earlier DCT recognizers with a stated rule used".
   Evidence: the 4 are the 2000 Johns Hopkins workshop report and three Potamianos and Neti papers from 2000 and 2001, all using the IBM front end. The M06 section says "all from one IBM group", but the Verdict and table give a bare "4 of 5". Separately, the DCT source that the target builds on, Potamianos et al. 1998, has an unclassified selection rule. So the claims "none selects by variance" and "none compares rules" cover 5 of the 6 earlier DCT front ends. The Appendix states this, but the M06 section does not.
   Fix: in the Verdict, write "4 of the 5 earlier DCT recognizers with a stated rule, all from one IBM group". In M06, add "(the rule of Potamianos et al. 1998 [13] is not stated in the target's description)" or similar non-process wording.

Standing labels: prior/[concurrent]/[later] are correct. First public is 2002-09 (ICSLP, 16 September 2002), the concurrent window runs from 2002-03 to 2003-03, AVSP 2003 is [later], and all priors date from 1996 to 2001. The numbers 28%, 28.1%, 22.1%, 516/192, 708, 2,508, 851/692, 28.9%, 31.6/32.6/41.2, 41.9/26.9 and 78 × 64 at 50 frames/s all match their sources.

Count: 9 findings (2 major, 7 minor).

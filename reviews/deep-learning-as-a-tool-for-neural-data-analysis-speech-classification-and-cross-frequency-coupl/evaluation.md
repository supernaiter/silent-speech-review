Evaluator: a language model separate from the writer

# Evaluation: Livezey, Bouchard, Chang (PLOS Comput Biol 2019; arXiv:1803.09807v1, 2018-03-26)

What was checked: target text (pmc-6762206-dlspeech, journal version) against every number and quote in the body. arXiv v1 PDF (sha256 fc51bf8f…cd4, the same as the hash in the JSON) for the first-public numbers and preprocessing. S1 Table and the S1 Appendix YAML archive (PLOS supplementary s001 and s004). The M06 audit (16-study prior population, 496 candidate decisions). A main-text search of every ECoG or intracortical wiki paper from 2018 or earlier for neural-network terms. PubMed abstracts for intracranial speech decoders that are not in the wiki. Crossref for all DOIs. check_review.py: 0 FAIL, 0 WARN, body 6,680 characters.

Confirmed correct: 38.3 ± 2.9% vs 23.6 ± 2.1% (v1, p. 9), 55.1/44.6 and the swapped "respectively" labels (journal Results; the consonant labels are swapped too), 24.0% stated vs 23.5% computed, the 21.0-point and 10.5-point differences, 89% and 44% relative gains, 5.9x/0.8x/1.6x/4.3x, SVM 10.4%, LDA 16.0%, LR 28.0%, Mugler 36.1% on 24 consonants and CC 0.75 (target Table 1; Mugler Results), 2.25 (3.92 exact), the 75 words per minute extrapolation, 2,572 trials for Subject 1, v1 high gamma at 75-150 Hz with no 400 Hz downsampling step, the v1 data-scaling claim of 4.9x vs 2.5x, one hidden layer of 282/396/595/632 units in the four `*_hg.yaml` files, `pm_aug_range: 10` in all 60 YAMLs, Kanas 95.25% vs 92.90%, Chakrabarti one hidden layer and 7 of 8 subjects, Metzger median 54.2% and LFS 0.3-16.67 Hz. All six DOIs resolve to the stated titles, venues, volumes and years; the Chakrabarti DOI resolves to the ODU 2015 dissertation.

## Findings

1. **Major: the stated basis for the M06 `ahead` does not meet rule (c). The verdict holds under rule (a).**
   Text at fault: Verdict, "The changed component, the classifier (M06), is ahead as a first demonstration"; M06 section, "The paper first shows the gain for many-class speech-unit classification, across participants: ahead (first demonstration), depth untested."
   Evidence: Rule (c) requires a capability that no prior system showed at any accuracy. Many-class speech-unit classification from intracranial signals was shown before 2017-09: Brumberg 2011 classified 38 phonemes at 16-21% against 2.6% chance (pmc-3096823-phonintent, Results), and Mugler 2014 classified 24 consonants at 36.1%. A neural-network decoder is a design choice, not a capability. Beating the paper's own logistic-regression baseline is not a comparison with prior work, so rule (b) does not apply either. What the review actually shows is rule (a): none of the earlier intracranial decoders uses a network to classify speech units, and the deciding priors (Kanas 2014, Chakrabarti 2015, Mugler 2014, Bouchard and Chang 2014) were read. I searched for counterexamples and found none before 2017-09 (finding 4). The nearest network decoder, Chartier 2018, is [concurrent].
   Fix: Relabel the verdict as "ahead (design)" in the Verdict, the M06 section, the `slots.json` note and `verdict.json` `position`. For example: "is ahead by design: none of the N earlier intracranial speech decoders (Appendix) classifies speech units with a neural network". Drop "first shows the gain".

2. **Major: the Verdict and Appendix say no later study reports the 57-syllable task, but one does.**
   Text at fault: Verdict, "no later study reports the task (Appendix), so the journal's 55.1% (Table 1) stands alone"; State of the art, "No later study classifies a 54-57-syllable set (Appendix)"; Appendix, "the one later study using the public recordings detects speech onset"; `verdict.json` standing `basis`, "No earlier or later study reports classification of a 54-57-syllable set".
   Evidence: Mao, Krishna, Ryoo, Perich, Lajoie, "Leveraging unlabelled data for generalizable neural population decoding", arXiv:2607.14086 (2026-07), [later]. It uses this dataset (Bouchard and Chang, figshare 2019), which has "57 syllable types". It trains decoders "to predict the corresponding vowel, consonant, and full syllable pairs from ECoG activity" and reports syllable accuracy in Fig. 3c, with a POYO baseline and a Du-IN comparison (Sec. 3 and App. A). Its protocol is not matched: it pools all 30 sessions across participants, tests on the last 20% of trials in time, and reports means over 5 seeds. So `today` can stay null, but the absence claim is false.
   Fix: Replace the clause with: "a [later] network trained on the same public recordings across participants with a temporal split [Mao 2026] reports the task under another protocol, so no matched later value exists". Add the reference with the [later] label. Correct the Appendix sentence and the `basis` field.

3. **Minor: the Verdict states as fact that preprocessing caused the preprint-to-journal jump. The paper does not say so, and the review asks the authors about it.**
   Text at fault: "Preprocessing moved the numbers more than the classifier did: between preprint and journal, logistic regression on the best participant rose by 21.0 points". Also "after pipeline changes (400 Hz downsampling before re-referencing, high gamma from 70 instead of 75 Hz…)" and the first Question, "Which pipeline change raised logistic regression…?".
   Evidence: v1 and the journal also differ in band definitions (v1: theta 4-8, alpha 9-14, low and high beta; journal: 4-7, 8-14, 15-29). Neither version reports whether the search or training code changed. The arithmetic is right; the attribution is an inference.
   Fix: "Revisions between preprint and journal, which include preprocessing changes, moved the baseline more than the classifier lead: …" and mark the inference with `<!--calc-->`.

4. **Minor: the prior population misses earlier intracranial speech decoders, including two on the same CV recordings with a Chang co-author. The 0-network result holds, but the denominator and usual-approach count are understated.**
   Text at fault: "Of 16 intracranial speech decoders first public before 2017-09, 14 use a trained linear or probabilistic decoder"; Appendix, "Prior population: 16 unique studies"; "One cited same-group prior (Bouchard and Chang 2014, EMBC) is absent from the collection and left unclassified."
   Evidence (PubMed abstracts):
   - Jiang, Pailla, Dichter, Chang, Gilja 2016, EMBC (10.1109/EMBC.2016.7591002): HMM vowel decoding from this group's vSMC ECoG.
   - Pailla et al. 2016, EMBC (10.1109/EMBC.2016.7592024): a vowel decoding model on the same data.
   - Bouchard and Chang 2014, EMBC (10.1109/EMBC.2014.6945185): "adaptive principal components regression". This is linear, so it can be classified rather than left unclassified.
   - Blakely 2008, EMBC (10.1109/IEMBS.2008.4650328): SVM on 4 phonemes.
   - Zhang et al. 2012, EMBC (10.1109/EMBC.2012.6346668): DTW template on sentences.
   - Herff et al. 2016, EMBC (10.1109/EMBC.2016.7591004): spectrogram reconstruction.
   None of these uses a network, so 0 of about 22 still holds. The rules ask for same-group priors to be counted and named. Separately, Martin 2016 uses an SVM with a Gaussian DTW kernel, which is nonlinear (pmc-4863149-wordpair, Methods), so "trained linear or probabilistic" mislabels it.
   Fix: Extend the population to the studies above, or add them as an explicit addendum with their labels. Restate the count, for example "0 of 22", with denominators. Name Jiang 2016 as a same-group prior on the same recordings. Relabel Martin 2016 as "kernel SVM (nonlinear)". Remove the "absent from the collection" process wording from the Appendix and from `verification_status`.

5. **Minor: the [concurrent] tally says no concurrent decoder used a network, but one did.**
   Text at fault: Appendix, "[concurrent]: 5 intracranial speech decoders (Ramsey, Mugler, Ibayashi, Conant, Salari, all 2017-2018), 0 with a network."
   Evidence: Chartier, Anumanchipalli, Johnson, Chang, Neuron 2018 (pmc-5992088-articulkin; online 2018-05, inside the window) decoded vocal-tract movements from vSMC ECoG during sentence production "with a long short-term memory recurrent neural network (LSTM)". It is from the same group, and it is not among the 496 audit candidates. Stavisky et al. 2018, EMBC (10.1109/EMBC.2018.8512199; 2018-07), 9 phonemes plus silence from intracortical arrays, is also missing.
   Fix: Add both as [concurrent]. Write "1 of 7 with a network (LSTM regression of articulator kinematics, not unit classification)". This does not affect the `ahead`, which rests on prior work.

6. **Minor: the depth bullet miscounts the S1 Appendix configurations.**
   Text at fault: "only 5 of 61 configurations, all for lower bands, have two."
   Evidence: The S1 Appendix archive holds 60 YAML files; the 61st file is README.txt. Five have more than one hidden layer: EC2_a_ds, EC9_b_ds, GP31_b_ds and GP33_b_ds have two, and EC9_a_ds has three (f0 512, f1 141, f2 98). S1 Table gives the hidden-layer range as "1: 2", so the three-layer alpha-band network falls outside the paper's own stated search space.
   Fix: "only 5 of 60 configurations, all for lower bands, have more than one hidden layer, and one alpha-band network has three, outside the 1-2 range of S1 Table." This is another internal inconsistency in the paper.

7. **Minor: the channel-capacity bias argument assumes per-fold estimation, which the paper does not state.**
   Text at fault: "The exact 3.92 bits per syllable maximize mutual information over a test confusion matrix of about 257 trials per fold for Subject 1, about 4.5 per class<!--calc-->, where plug-in estimates are biased upward." Also in the Verdict: "The 3.92 bits per syllable come from small test folds".
   Evidence: Materials and methods, Eq. 6, defines CC as a supremum over P(Y) of I(Ŷ;Y). It does not say whether the confusion matrix is per fold or pooled over the 10 folds. Pooled, it would be about 2,572 trials, about 45 per class<!--calc-->. The upward bias is real either way, since the estimate is a plug-in and a supremum, but its size depends on this choice.
   Fix: Write "if computed per fold (the paper does not say), the confusion matrix holds about 257 trials…". Add a question to the authors asking whether the exact CC is computed per fold or pooled. Soften the Verdict clause to "rest on a plug-in maximum over small confusion matrices".

8. **Minor: the "first of its kind" standing is defined only by the syllable set and leaves out the shared measure the authors use.**
   Text at fault: Verdict sentence 1, "the first classifier of a 54-57-syllable set from ECoG"; `standing.at_publication` "first of its kind".
   Evidence: Earlier many-class unit classifiers exist: Brumberg 2011 with 38 phonemes (16-21%, intracortical) and Mugler 2014 with 24 consonants. The authors compare systems in bits per symbol (Wolpaw approximation): v1 Table gives 1.3 (3.09 exact) against 0.75 for Mugler. The review reports the journal's 2.25 against 0.75 under "Channel capacity" but not the v1 value at first public. The label is defensible, but the reader is not told that many-class unit classification already existed.
   Fix: Keep "first of its kind" and add Brumberg 2011 as an earlier many-class unit classifier in the standing basis. Alternatively, state the first-public comparison on the authors' shared measure: approximate CC 1.3 bits (v1) vs 0.75 bits for Mugler 2014, with unit sets that are not matched.

9. **Minor: `short` repeats the unqualified "First".**
   Text at fault: "First ECoG classifier of 54-57 spoken syllables (38.3% in the preprint, 55.1% published)…"
   Evidence: Same as finding 8. The wording is acceptable only if the syllable-set qualifier stays.
   Fix: No change needed if findings 1 and 8 are applied. Optionally write "First ECoG classifier of a 57-syllable set…".

Format: English only. No pipeline words before the Appendix. Slot codes appear only in the table and in "What the field needs next", which is permitted. The Verdict has 5 sentences. `<!--calc-->` marks are present on the reviewer's own arithmetic. The M12 section is absent, which is correct. Every state-of-the-art cell is "–", which is consistent with the absence of a matched result.

Count: 9 findings (2 major, 7 minor).

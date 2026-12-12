Evaluator: a language model separate from the writer

# Evaluation: Decoding English Alphabet Letters Using EEG Phase Information (pmc-5808334-alphaegg)

The source text was checked against the target (Frontiers in Neuroscience 12:62, 2018, PMC5808334). These figures match the paper: 36.70 ± 4.43 (theta phase, 12 subjects), 46.61% (wide-band phase, highest value), chance 20%, 28.42 vs 22.89 (wide-band, 17 electrodes × 12 subjects), theta power 35.08 and P = 0.89, alpha phase 35.40 against alpha power 31.67 with P = 0.0341, 35.50 ± 5.08 for 14 subjects, shuffled mean 23.81% with three-sigma level 29.09%, 351 ± 55 trials, and the 450-trial, 30-fold, 15-trial-per-fold description. Every DOI resolves to the right title, venue, volume and year in Crossref. The body is 6,950 characters, counted the way check_review counts it. No banned or pipeline wording appears before the Appendix.

## Findings

1. **major: standing. A closer five-class seen-item prior was missed, so "no shared measure" and "closest, Suppes et al." do not hold as written.**
   - Text at fault (Verdict sentence 1 and verdict.json `standing.basis`): "the closest, Suppes et al., recognized one of seven seen or heard words from 10-trial averages at 34% to 97%"; also "Seen items: 2 of 8, both on averaged trials" (Appendix).
   - Evidence: Chan, Halgren, Marinkovic and Cash, "Decoding word and category-specific spatiotemporal representations from MEG and EEG", NeuroImage 54(4):3028–3039, 2011 (online October 2010; PMC3020243). They decoded individual words in a visual (SV) and an auditory (SA) version of the task. The decoder was an SVM on scalp EEG plus MEG, the word set was five repeated words, and chance was 20%. With 5-trial averages, the visual task gave 32–79% (mean 60 ± 5%). The paper reports EEG alone only relative to the combination (combining improved SV accuracy by 18% over EEG alone).
   - This is a five-class decoder of seen language items with a 20% chance level, earlier than the target. It is a closer match than Suppes' seven words, and it is absent from the population, which therefore undercounts seen-item priors. It still is not single-trial and not letters, so "no shared measure" can stand only if it is bounded explicitly: no single-trial, letter-level result.
   - Fix:
     - Name Chan et al. 2011 as the closest prior: five seen words, 5-trial averages, EEG+MEG, 60% mean against 20% chance.
     - State why it is not like-for-like (averaging, MEG, words).
     - Update the seen-item count to "3 of 9". Chan et al. also used amplitude features, so the amplitude count becomes 5 of 9.
     - Add the reference (doi:10.1016/j.neuroimage.2010.10.073, to be confirmed in Crossref).

2. **minor: standing today. Later EEG decoding of displayed letters exists and is not named.**
   - Text at fault: "no later study in that population reports a single-trial result on displayed letters" (Verdict); "No study in the population, earlier or later up to 2026, reports a single-trial accuracy on displayed letters" (M06 State of the art).
   - Evidence: Winsler and Luck, "Experience-dependent Changes in the Visual Processing of Letters: Evidence from Electroencephalography Decoding", J Cogn Neurosci 38(2):226–241, 2026 (doi:10.1162/JOCN.a.99). They decoded letter identity from scalp EEG for 6 displayed letters (chance 1/6) in 30 participants. Decoding ran on averaged ERPs (three averages per letter), and the paper reports onset latencies rather than a single accuracy.
   - The "single-trial" qualifier keeps the sentence literally true. Even so, a reader is left thinking that nobody returned to displayed-letter EEG decoding. The P300, SSVEP and c-VEP spellers the target cites select a flashed target; they do not decode letter identity, so excluding them is correct.
   - Concurrent imagined-character work is also outside the population without comment: Kumar et al., "Envisioned speech recognition using EEG sensors", Pers Ubiquit Comput, online 2017, doi:10.1007/s00779-017-1083-4, with characters, digits and images, 14-channel EPOC.
   - Fix:
     - Add Winsler and Luck as [later] in the M06 State-of-the-art line: averaged ERPs, 6 letters, no comparable single-trial accuracy.
     - Keep `today: null` with that basis stated.
     - Say in one Appendix clause that imagined-character decoders, such as Kumar et al. 2017 [concurrent], fall outside the presented-item boundary.

3. **major: the M06 verdict rests on three phase priors the review never examined.**
   - Text at fault: "3 of the 8 earlier classifiers already used phase patterns (Appendix), among them Wang et al. on EEG at 53%…" and the `standard` verdict. Reference entries 7–8 read "MEG phase patterns, heard sentences; cited by the target".
   - Evidence: the audit `read_fulltext` for M06 lists only Suppes 1997 and 1999, Brandmeyer, Correia and Yi. All three phase priors (Luo & Poeppel 2007, Howard & Poeppel 2010, Wang et al. 2012) are known only through the target's Introduction.
   - That description says only that Luo & Poeppel showed "the phase pattern of theta-band (5–8 Hz) activities from the human auditory cortex contains information used to discriminate spoken sentence signals". It does not say MEG, and it does not say classifier. "MEG" and "heard sentences" in the references are correct, but they come from outside the target.
   - The characterization is factually right: Luo & Poeppel 2007 and Howard & Poeppel 2010 classified heard sentences from MEG phase patterns, and Wang et al. 2012 classified heard phonemes from EEG phase. The verdict `standard` is therefore probably correct. The rules, however, forbid resting a verdict on unread papers, and the deciding prior is exactly these three.
   - Fix:
     - Read Luo & Poeppel 2007 (open on PMC) and Wang et al. 2012 (PNAS, open) at the deciding passage: phase-dissimilarity classification of 3 sentences, and phase-based recognition of 8 phonemes.
     - Record both in the audit `read_fulltext`.
     - Keep the verdict. In the Verdict, cite Luo & Poeppel as the earliest phase-pattern classifier and Wang et al. 2012 as the earliest on EEG.
     - Also check whether Wang 2012's 53% was single-trial or computed on averaged/bootstrap samples. The target calls it "bootstrap-based", which matters for any comparison.

4. **major: the M12 verdict label contradicts the review's own evidence.**
   - Text at fault: "The verdict is not reported, since the paper does not state on which data the settings were chosen", with slots.json M12 `not_reported` and note "Selection data not stated."
   - Evidence: the paper states the selection on scored results explicitly for four settings:
     - "For a particular band and time period, the highest accuracy among all 17 electrodes was chosen" (Fig. 3 legend).
     - "the best performing time block was chosen based on the highest classification significance level for each frequency band" (Results).
     - "Hence, the following results analysis were mainly based on the 12 subjects", after the significance test (Results).
     - Sigma "adaptively adjusted according to the changes in classification accuracy to ensure that it can be maximized" (Methods).
   - Only sigma's data source is ambiguous. The review itself asserts the selection in its first M12 paragraph and in the Verdict ("chosen on the scored data"). `not reported` is therefore wrong.
   - Fix: set M12 to `standard`. The design is the same as Suppes 1997 and 1999 (2 of 4 classified priors), and only 2 earlier designs fix settings in advance, so `behind` is not reachable under the ≥3 rule. State that in one sentence, change the note to "Electrode, band, window and subjects chosen on scored results", and update the table row and claims.

5. **minor: the conclusion M12 claims to undo is not the one selection undoes.**
   - Text at fault: "This undoes the Abstract's conclusion that decoding was best from 180 to 380 ms at PO7 and PO8: these are maxima of the selection that produced them, with no held-out estimate."
   - Evidence: a "best window / best electrode" statement is a description of the maximum, and selection on scored data does not falsify it. What selection inflates is the level of the headline accuracies (36.70%, 46.61%) and the count of 12 of 14 "significant" subjects.
   - The electrode claim is undermined by the paper's own test instead. PO8 exceeds only P1, P2, P5 and Pz (0.01 < P < 0.05), and "no significant difference was observed between any pair of accuracy values of other electrodes" (Results). PO7 has no significant advantage at all.
   - The Abstract's 180–380 ms is also the alpha-phase window. The theta peak, the band the paper recommends, is 220–420 ms (Results).
   - Fix: make the undone conclusion the Abstract's and Conclusion's accuracy claims, with the 36.70% headline as an upper bound and the 35.50% all-subject figure. Ground the PO7/PO8 point on the paper's own multiple-comparison result, not on selection.

6. **minor: the null-distribution yardstick is mis-stated.**
   - Text at fault: "its three-sigma level of 29.09% comes from the best electrode of one random subject: a yardstick for the 46.61% peak, not for the 17-electrode means drawn against it".
   - Evidence: 46.61% is the maximum over 12 subjects × 17 electrodes. Fig. 2A error bars are "the upper and lower limit", and the text says "The highest accuracy was 46.61%". The null is the maximum over 17 electrodes of one subject, so it fits neither quantity: it is too lenient for the peak (no subject maximum) and too strict for the means.
   - Also worth stating: the wide-band power mean (22.89%) lies below the shuffled-label mean (23.81%). By the paper's own null, wide-band power carries no information. This strengthens the M06 point about a weak power baseline.
   - Fix: "a yardstick matched to neither the 46.61% maximum over 204 subject-electrode pairs<!--calc--> nor the electrode means". Optionally add the 22.89% vs 23.81% comparison.

7. **minor: an inference about electrode selection is stated as fact.**
   - Text at fault: "each band and window takes the highest of 17 electrodes (Fig. 3 legend)" used to support "The absolute accuracies are upper bounds, because … electrode … chosen on the scored data".
   - Evidence: the Fig. 3 legend applies the electrode maximum to the significance diagram (Fig. 3A/C). For Fig. 3B/D the Results say only that "the corresponding accuracy value was obtained for the same time block". Whether 36.70% is a best-electrode value or an electrode mean is not stated.
   - Fix: word it as an inference ("the 36.70% appears to take the best electrode of the best block") or drop electrode from the list for that figure. Window, band, sigma and subject selection suffice for the upper-bound claim.

8. **minor: the population of earlier classifiers is too small to carry design counts.**
   - Text at fault: "Of 8 earlier classifiers that assign scalp EEG or MEG responses to presented language items".
   - Evidence: beyond Chan et al. 2011 (finding 1), known pre-2017 non-invasive classifiers of presented language items include the following, none of them a candidate:
     - Suppes, Han and Lu 1998, "Brain-wave recognition of sentences", PNAS 95:15861;
     - Guimaraes et al. 2007, single-trial MEG classification of words and sentences, IEEE TBME;
     - Sudre et al. 2012, MEG decoding of seen concrete nouns, NeuroImage;
     - Simanova et al. 2010, EEG category decoding across spoken and written words and pictures, PLoS ONE.
   - Known-item recall of the keyword search was 0.4.
   - The target's own reference list also holds an intracranial letter-identity decoder (van Gerven et al. 2013, "Decoding the memorization of individual stimuli with direct human brain recordings", NeuroImage). It is rightly outside the scalp population but should be named as the invasive precedent for letter identity. Its absence makes "first on letters" read stronger than it is.
   - Fix:
     - Screen the four papers above (with their versions) and add those that pass the inclusion rule.
     - Recount amplitude, phase and spectral designs with the new denominator.
     - Name van Gerven et al. 2013 in one clause as an invasive letter-identity prior cited by the target.

9. **minor: the M12 "usual approach" is a tie.**
   - Text at fault: the table cell "Of 8 prior: settings chosen on the evaluated samples (2 of 4 classified) (2)", and "The paper follows the first practice."
   - Evidence: the split is 2 vs 2 with 4 unclassified, so no design is "usual". The cell also repeats the count.
   - Fix: "Split: 2 chosen on evaluated samples, 2 fixed (of 4 classified, 8 prior) (2)", or classify the remaining 4. Chan et al. 2011, for example, fixed windows from prior N400 literature.

10. **minor: the 53% for Wang et al. 2012 is used without its condition.**
    - Text at fault: "Wang et al. on EEG at 53% for eight heard phonemes, as the paper itself reports".
    - Evidence: the target calls it "a complicated bootstrap-based method". The reader cannot tell whether 53% is single-trial or computed on averaged/bootstrap samples, and the number sits beside the target's single-trial 36.70% as if comparable.
    - Fix: give the evaluation condition once Wang 2012 has been examined (finding 3), or drop the number from the Verdict and keep it in the M06 section with "on bootstrap-averaged samples" if confirmed.

Count: 10 findings (3 major, 7 minor).
